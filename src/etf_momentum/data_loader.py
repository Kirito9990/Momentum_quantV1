"""Load a complete US ETF price snapshot with an atomic, one-day CSV cache."""

import os
from dataclasses import dataclass
from pathlib import Path
from tempfile import NamedTemporaryFile

import exchange_calendars as xcals
import numpy as np
import pandas as pd

from .config import DATA_START_DATE, MONTHLY_CACHE, MONTHLY_ETFS, SECTORS

CACHE_TTL_SECONDS = 86_400


@dataclass(frozen=True)
class PriceSnapshot:
    """Adjusted history for signals and unadjusted closes for sizing."""

    adjusted: pd.DataFrame
    latest_close: pd.Series
    calendar: pd.DatetimeIndex


def trading_calendar(end: pd.Timestamp, start_date: str = DATA_START_DATE) -> pd.DatetimeIndex:
    """Include the full final month to distinguish it from an unfinished month."""
    month_end = end + pd.offsets.MonthEnd(0)
    exchange = xcals.get_calendar("XNYS", start=start_date,
                                  end=month_end + pd.Timedelta(days=7))
    return exchange.sessions


def latest_completed_session(now: pd.Timestamp) -> pd.Timestamp:
    """Use XNYS close timestamps, including holidays and early closes."""
    date = now.tz_convert("America/New_York").tz_localize(None).normalize()
    exchange = xcals.get_calendar("XNYS", start=date - pd.Timedelta(days=14),
                                  end=date + pd.Timedelta(days=7))
    sessions = exchange.sessions[exchange.sessions <= date]
    session = sessions[-1]
    if exchange.session_close(session) > now:
        return sessions[-2]
    return session


def download_snapshot(
    last_session: pd.Timestamp, cache_dir: Path, tickers: tuple[str, ...] = MONTHLY_ETFS,
    *, start_date: str = DATA_START_DATE,
) -> pd.DataFrame:
    """Fetch the entire adjusted history plus nominal prices of the last session."""
    import yfinance as yf

    yf.set_tz_cache_location(str(cache_dir / "yfinance"))
    end = (last_session + pd.Timedelta(days=1)).date().isoformat()

    def fetch(start: str, adjust: bool) -> pd.DataFrame:
        response = yf.download(
            list(tickers), start=start, end=end, interval="1d",
            auto_adjust=adjust, ignore_tz=True, progress=False, threads=False,
            repair=False, keepna=True, multi_level_index=True,
        )
        if response is None or response.empty or "Close" not in response:
            raise ValueError("Yahoo Finance returned no closing prices")
        close = response["Close"]
        if set(close.columns) != set(tickers):
            raise ValueError("Yahoo Finance returned an incomplete ticker universe")
        return close.loc[:, list(tickers)]

    history = fetch(start_date, True)
    nominal = fetch(last_session.date().isoformat(), False)
    if not nominal.index.equals(pd.DatetimeIndex([last_session])):
        raise ValueError("Latest completed session's nominal closes are unavailable")
    if not np.isfinite(nominal.to_numpy()).all() or (nominal <= 0).any().any():
        raise ValueError("Latest nominal closes must be finite and positive")
    quote_columns = [f"close_{symbol}" for symbol in tickers]
    history = history.assign(**dict.fromkeys(quote_columns, np.nan))
    history.loc[last_session, quote_columns] = nominal.iloc[0].to_numpy()
    return history


def validate_snapshot(
    frame: pd.DataFrame, last_session: pd.Timestamp, tickers: tuple[str, ...] = MONTHLY_ETFS,
    *, start_date: str = DATA_START_DATE,
) -> PriceSnapshot:
    """Reject partial price histories before using or replacing the cache."""
    quote_columns = [f"close_{symbol}" for symbol in tickers]
    if list(frame.columns) != [*tickers, *quote_columns]:
        raise ValueError("Unexpected cache columns")
    calendar = trading_calendar(last_session, start_date)
    expected = calendar[calendar <= last_session]
    if not frame.index.equals(expected):
        raise ValueError(f"Prices do not match every expected trading session from {start_date}")
    adjusted = frame.loc[:, list(tickers)].astype(float)
    adjusted.index = expected.rename("date")
    close = frame.loc[last_session, quote_columns].astype(float)
    close.index = list(tickers)
    if not np.isfinite(adjusted.to_numpy()).all() or (adjusted <= 0).any().any():
        raise ValueError("Adjusted prices must be finite and positive for every ETF and session")
    if not np.isfinite(close.to_numpy()).all() or (close <= 0).any():
        raise ValueError("Latest nominal closing prices are unavailable or invalid")
    return PriceSnapshot(adjusted, close, calendar)


def read_cached_snapshot(
    cache_path: Path, last_session: pd.Timestamp | None = None, *, tickers: tuple[str, ...] = MONTHLY_ETFS,
    start_date: str = DATA_START_DATE,
) -> PriceSnapshot:
    """Read and validate a saved CSV, using its final session for offline replay."""
    frame = pd.read_csv(cache_path, index_col="date", parse_dates=["date"], float_precision="round_trip")
    if frame.empty or not isinstance(frame.index, pd.DatetimeIndex) or frame.index.hasnans:
        raise ValueError("Cache must contain valid trading dates")
    # Accept the original sector research snapshot without adding old benchmarks to the universe.
    legacy = ("SPY", "QQQ", "IWM", "MDY", "SHY", "TLT", "GLD", *SECTORS)
    if list(frame.columns) == [*legacy, *(f"close_{t}" for t in legacy)]:
        frame = frame.loc[:, [*tickers, *(f"close_{t}" for t in tickers)]]
    return validate_snapshot(frame, frame.index[-1] if last_session is None else last_session, tickers, start_date=start_date)


def load_prices(
    cache_path: Path = MONTHLY_CACHE, *, refresh: bool = False,
    now: pd.Timestamp | None = None,
    tickers: tuple[str, ...] = MONTHLY_ETFS,
    start_date: str = DATA_START_DATE,
) -> PriceSnapshot:
    """Reuse eligible cache entries or replace the entire CSV after validation."""
    now = now if now is not None else pd.Timestamp.now(tz="UTC")
    session = latest_completed_session(now)
    if not refresh and cache_path.is_file():
        age = now.timestamp() - cache_path.stat().st_mtime
        if 0 <= age <= CACHE_TTL_SECONDS:
            try:
                return read_cached_snapshot(cache_path, session, tickers=tickers, start_date=start_date)
            except (ValueError, KeyError):
                # A new session, corrupt file, or schema change requires a full reload.
                pass

    cache_path.parent.mkdir(parents=True, exist_ok=True)
    frame = download_snapshot(session, cache_path.parent, tickers, start_date=start_date)
    snapshot = validate_snapshot(frame, session, tickers, start_date=start_date)
    temp_path: Path | None = None
    try:
        with NamedTemporaryFile(dir=cache_path.parent, suffix=".csv", delete=False) as temp:
            temp_path = Path(temp.name)
        frame.to_csv(temp_path, index_label="date", date_format="%Y-%m-%d")
        os.replace(temp_path, cache_path)
    finally:
        if temp_path is not None:
            temp_path.unlink(missing_ok=True)
    return snapshot
