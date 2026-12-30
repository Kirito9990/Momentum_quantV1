"""月末信号和历史回测共享同一组目标。"""
import numpy as np
import pandas as pd

from . import config as cfg


def capped_inverse_volatility(volatility: pd.Series, cap: float) -> pd.Series:
    """Allocate to lower-volatility assets and redistribute excess above the cap."""
    allocated = pd.Series(0.0, index=volatility.index)
    remaining = list(volatility.index)
    # Exact zero volatility is treated as near-zero for finite inverse weights.
    inverse = 1 / volatility.clip(lower=1e-12)
    budget = 1.0
    while remaining and budget > 0:
        weights = inverse.loc[remaining]
        proposed = budget * weights / weights.sum()
        capped = list(proposed[proposed > cap].index)
        if not capped:
            allocated.loc[remaining] = proposed
            break
        allocated.loc[capped] = cap
        budget -= cap * len(capped)
        remaining = [symbol for symbol in remaining if symbol not in capped]
    return allocated


def completed_month_ends(prices: pd.DataFrame, calendar: pd.DatetimeIndex) -> pd.DatetimeIndex:
    """Return observed closes that match the last exchange session of each month."""
    observed = prices.groupby(prices.index.to_period("M")).tail(1).index
    scheduled = calendar[~calendar.to_period("M").duplicated(keep="last")]
    return observed.intersection(scheduled)


def targets(snapshot, *, dates=None, lookbacks=cfg.LOOKBACKS, absolute=True,
            inverse_vol=True, market_filter=True, defense_rotation=True, vol_window=cfg.VOL_WINDOW):
    prices = snapshot.adjusted
    assets = prices.loc[:, list(cfg.ASSETS)]
    momentum = sum(assets / assets.shift(n) - 1 for n in lookbacks) / len(lookbacks)
    if vol_window < 2:
        raise ValueError("样本标准差至少需要两个日收益")
    vol = assets.pct_change(fill_method=None).rolling(vol_window).std(ddof=1) * np.sqrt(cfg.YEAR)
    slow = prices.rolling(cfg.SLOW).mean()
    allowed = (prices.SPY > slow.SPY) & (prices.SPY.rolling(cfg.FAST).mean() > slow.SPY)
    if dates is None:
        dates = completed_month_ends(prices, snapshot.calendar)
    valid = momentum.notna().all(axis=1) & vol.notna().all(axis=1) & slow.notna().all(axis=1)
    weights = pd.DataFrame(0., index=dates.intersection(prices.index[valid]), columns=cfg.ASSETS)
    for date in weights.index:
        scores = momentum.loc[date]
        if allowed.at[date] or not market_filter:
            top = scores.loc[list(cfg.SECTORS)].sort_values(ascending=False, kind="stable").head(cfg.TOP_K)
            # Cap before dropping nonpositive candidates, as in the original monthly rule.
            allocation = (capped_inverse_volatility(vol.loc[date, top.index], cfg.CAP)
                          if inverse_vol else pd.Series(1 / cfg.TOP_K, index=top.index))
            weights.loc[date, top.index] = allocation.where(top > 0, 0.) if absolute else allocation
        chosen = "SHY"
        if defense_rotation:
            defense = scores.loc[list(cfg.DEFENSIVE)]
            eligible = defense > 0
            if not allowed.at[date]:
                eligible &= prices.loc[date, defense.index] > slow.loc[date, defense.index]
            if eligible.any():
                chosen = defense[eligible].idxmax()
        weights.at[date, chosen] = max(0., 1. - weights.loc[date].sum())
    if weights.empty:
        raise ValueError("完整月末历史不足")
    return weights


def execute_buffered_rebalance(
    positions: np.ndarray, cash: float, targets: np.ndarray, directions: np.ndarray, cost_rate: float,
) -> tuple[np.ndarray, float, float, float]:
    """Execute the selected deltas, with sales financing buys and proportional fees."""
    nav = cash + positions.sum()
    gaps = nav * targets - positions
    deltas = np.where(np.sign(gaps) == directions, gaps, 0.0)
    sales = np.maximum(-deltas, 0.0)
    buys = np.maximum(deltas, 0.0)
    cash_after_sales = cash + sales.sum() * (1.0 - cost_rate)
    requested_buys = buys.sum()
    if requested_buys > 0:
        buys *= min(1.0, cash_after_sales / ((1.0 + cost_rate) * requested_buys))
    traded = sales.sum() + buys.sum()
    fees = traded * cost_rate
    remaining_cash = max(0.0, cash_after_sales - buys.sum() * (1.0 + cost_rate))
    return positions - sales + buys, remaining_cash, traded / nav, fees


def simulate(snapshot, weights, *, buffer=cfg.BUFFER, cost_rate=cfg.FEE):
    """Record previous-close decisions, next-close fills, and post-fill values."""
    prices = snapshot.adjusted.loc[cfg.EVALUATION_START:]
    if prices.empty:
        raise ValueError("回测历史不足")
    calendar = snapshot.calendar
    prior = calendar[calendar < prices.index[0]][-1]
    if prior not in weights.index:
        raise ValueError("缺少评估起点前的月末信号")
    symbols = list(weights.columns)
    positions = np.zeros(len(symbols))
    cash = 1.
    records = []
    factors = prices.loc[:, symbols].pct_change(fill_method=None) + 1
    factors.iloc[0] = 1.
    for day, change in zip(prices.index, factors.to_numpy()):
        direction = None
        if prior in weights.index:
            target = weights.loc[prior].to_numpy()
            gap = target - positions / (cash + positions.sum())
            direction = np.where(abs(gap) > buffer + 1e-12, np.sign(gap), 0.)
        positions *= change
        traded, fees = 0., 0.
        if direction is not None:
            positions, cash, traded, fees = execute_buffered_rebalance(
                positions, cash, target, direction, cost_rate)
        records.append((positions.sum() + cash, traded, fees, direction is not None, *positions))
        prior = day
    return pd.DataFrame(records, index=prices.index,
                        columns=["Momentum", "turnover", "fees", "checked", *symbols])


def backtest(snapshot, weights, *, buffer=cfg.BUFFER):
    """Original CLI outputs, including its legacy SPY entry-cost approximation."""
    prices = snapshot.adjusted.loc[cfg.EVALUATION_START:]
    result = simulate(snapshot, weights, buffer=buffer)[["Momentum", "turnover"]].copy()
    result["SPY"] = (1 - cfg.FEE) * (prices.SPY / prices.SPY.iloc[0])
    return result


def metrics(nav):
    returns = nav / nav.shift(1, fill_value=1.) - 1
    vol = returns.std(ddof=1) * np.sqrt(cfg.YEAR)
    sharpe = (returns.mean() * cfg.YEAR - cfg.RISK_FREE) / vol if vol > 0 else np.nan
    return {"累计": nav.iloc[-1] - 1, "年化": nav.iloc[-1] ** (cfg.YEAR / len(nav)) - 1,
            "年化波动": vol, "Sharpe": sharpe, "最大回撤": (nav / nav.cummax().clip(lower=1) - 1).min()}
