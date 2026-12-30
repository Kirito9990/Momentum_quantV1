"""Reproduce the pre-defined ETF momentum comparisons from a local snapshot."""
import argparse
from hashlib import sha256
from pathlib import Path

import numpy as np
import pandas as pd

from src.etf_momentum import config as cfg
from src.etf_momentum.data_loader import read_cached_snapshot
from src.etf_momentum.strategy import completed_month_ends, metrics, simulate, targets


def check_dates(snapshot, frequency):
    prices, calendar = snapshot.adjusted, snapshot.calendar
    if frequency == "Daily":
        return prices.index.intersection(calendar)
    if frequency == "Monthly":
        return completed_month_ends(prices, calendar)
    friday = calendar.to_period("W-FRI")
    if frequency == "Weekly":
        periods = friday
    else:
        # Label each pair of weeks by the week that ends the pair.
        anchor = pd.Period(cfg.STUDY_BIWEEK_ANCHOR, freq="W-FRI").ordinal
        periods = (friday.asi8 - anchor + 1) // 2
    scheduled = calendar[~pd.Index(periods).duplicated(keep="last")]
    return prices.index.intersection(scheduled)


def fixed_targets(dates, weights):
    return pd.DataFrame([weights] * len(dates), index=dates, dtype=float)


def scenarios(snapshot):
    monthly = targets(snapshot)
    cases = [("Baseline", "baseline", monthly, cfg.BUFFER)]
    for frequency in ("Daily", "Weekly", "Biweekly"):
        dates = check_dates(snapshot, frequency)
        cases.append((frequency, "frequency", targets(snapshot, dates=dates), cfg.BUFFER))
    for name, options in (
        ("126-day only", {"lookbacks": (cfg.LOOKBACKS[1],)}),
        ("No positive filter", {"absolute": False}),
        ("Equal weighting", {"inverse_vol": False}),
        ("No market gate", {"market_filter": False}),
        ("Fixed SHY defense", {"defense_rotation": False}),
    ):
        cases.append((name, "ablation", targets(snapshot, **options), cfg.BUFFER))
    cases.append(("No buffer", "ablation", monthly, 0.))
    for name, windows in (("Shorter windows", cfg.STUDY_SHORT_WINDOWS), ("Longer windows", cfg.STUDY_LONG_WINDOWS)):
        cases.append((name, "parameter", targets(snapshot, lookbacks=windows), cfg.BUFFER))

    first = monthly.index[monthly.index < cfg.EVALUATION_START][-1]
    spy = fixed_targets(pd.DatetimeIndex([first]), {"SPY": 1.})
    equal = fixed_targets(monthly.index, {s: 1 / len(cfg.SECTORS) for s in cfg.SECTORS})
    split = cfg.STUDY_SPY_WEIGHT
    mix = fixed_targets(monthly.index, {"SPY": split, "SHY": 1 - split})
    simple = targets(snapshot, lookbacks=(cfg.LOOKBACKS[1],), inverse_vol=False,
                     absolute=False, market_filter=False)
    cases.extend([
        ("SPY buy & hold", "benchmark", spy, 0.),
        ("Equal-sector monthly", "benchmark", equal, 0.),
        ("Simple momentum", "benchmark", simple, cfg.BUFFER),
        ("70% SPY / 30% SHY", "benchmark", mix, 0.),
    ])
    return cases


def summarize(ledger, section, spy_returns):
    start, end = section
    daily = ledger.loc[start:end]
    previous = ledger.loc[ledger.index < daily.index[0], "Momentum"]
    capital = previous.iloc[-1] if not previous.empty else 1.
    result = metrics(daily.Momentum / capital)
    returns = daily.Momentum.pct_change()
    returns.iloc[0] = daily.Momentum.iloc[0] / capital - 1
    market = spy_returns.loc[daily.index]
    result.update(
        Observations=len(daily),
        Turnover=daily.turnover.mean() * cfg.YEAR,
        Costs=daily.fees.sum() / capital,
        Checks=int(daily.checked.sum()),
        Trade_days=int((daily.turnover > 1e-10).sum()),
        Beta=returns.cov(market) / market.var(),
        Equity_ETF_weight=(
            daily.reindex(columns=[*cfg.SECTORS, "SPY"], fill_value=0.).sum(axis=1)
            / daily.Momentum
        ).mean(),
    )
    return result


def median_completed_holds(ledger):
    """Median consecutive closing sessions with positive sector exposure, closed spells only."""
    lengths = []
    for ticker in set(cfg.SECTORS).intersection(ledger.columns):
        streak = 0
        for held in (ledger[ticker] / ledger.Momentum > 1e-10):
            if held:
                streak += 1
            elif streak:
                lengths.append(streak)
                streak = 0
    return float(np.median(lengths)) if lengths else np.nan


def make_figure(curves, destination):
    import matplotlib.pyplot as plt

    fig, (upper, lower) = plt.subplots(2, 1, figsize=(10, 6), sharex=True,
                                        gridspec_kw={"height_ratios": [2, 1]})
    colors = ("#007D78", "#AA4A3D", "#524B8A", "#71808D")
    for (name, nav), color in zip(curves.items(), colors):
        upper.plot(nav, label=name, color=color, linewidth=1.5)
        lower.plot(100 * (nav / nav.cummax().clip(lower=1) - 1), color=color, linewidth=1.2)
    upper.set(ylabel="Growth of $1", title="US sector momentum | net of 5 bps per side")
    lower.set(ylabel="Drawdown (%)", xlabel="XNYS session")
    upper.legend(frameon=False, ncol=2)
    for axis in (upper, lower):
        axis.grid(axis="y", color="#DDE3E8", linewidth=.7)
        axis.spines[["top", "right"]].set_visible(False)
        axis.axvline(pd.Timestamp("2023-01-01"), linestyle=":", color="#758092", linewidth=.9)
        axis.margins(x=.01)
    fig.tight_layout()
    fig.savefig(destination, dpi=160, bbox_inches="tight")
    plt.close(fig)


def run(snapshot, output, figure=None):
    periods = {"Full": (cfg.EVALUATION_START, None), **cfg.STUDY_REGIMES}
    spy_returns = snapshot.adjusted.SPY.pct_change(fill_method=None).loc[cfg.EVALUATION_START:].copy()
    spy_returns.iloc[0] = 0.
    cases = scenarios(snapshot)
    rows, curves = [], {}
    for cost in cfg.STUDY_COST_BPS:
        for name, group, weights, buffer in cases:
            ledger = simulate(snapshot, weights, buffer=buffer, cost_rate=cost / 10_000)
            for period, section in periods.items():
                if ledger.loc[slice(*section)].empty:
                    continue
                stats = summarize(ledger, section, spy_returns)
                if period == "Full" and cost == round(cfg.FEE * 10_000):
                    stats["Median_completed_sector_hold"] = median_completed_holds(ledger)
                rows.append(dict(Strategy=name, Group=group, Period=period, Cost_bps=cost, **stats))
            if cost == round(cfg.FEE * 10_000):
                curves[name] = ledger.Momentum
    output.mkdir(parents=True, exist_ok=True)
    summary = pd.DataFrame(rows)
    summary.to_csv(output / "metrics.csv", index=False, encoding="utf-8-sig")
    pd.DataFrame(curves).to_csv(output / "equity-5bps.csv", index_label="date")
    if figure:
        figure.parent.mkdir(parents=True, exist_ok=True)
        make_figure({n: curves[n] for n in ("Baseline", "SPY buy & hold", "Equal-sector monthly",
                                            "70% SPY / 30% SHY")}, figure)
    return summary


def compare_profiles(snapshot, output, figure=None):
    """Compare the active settings with the original monthly defaults."""
    dates = snapshot.adjusted.loc[cfg.EVALUATION_START:].index
    spy_returns = snapshot.adjusted.SPY.pct_change(fill_method=None).loc[dates].copy()
    spy_returns.iloc[0] = 0.
    active = targets(snapshot, vol_window=cfg.ACTIVE_VOL_WINDOW)
    baseline = targets(snapshot)
    first_signal = baseline.index[baseline.index < dates[0]][-1]
    spy = fixed_targets(pd.DatetimeIndex([first_signal]), {"SPY": 1.})
    profiles = (
        ("Active monthly (20/10)", active, cfg.ACTIVE_BUFFER),
        ("Original monthly (60/5)", baseline, cfg.BUFFER),
        ("SPY buy & hold", spy, 0.),
    )
    periods = {"Full": (cfg.EVALUATION_START, None),
               "Earlier": cfg.STUDY_REGIMES["Earlier"], "Later": cfg.STUDY_REGIMES["Later"]}
    records, nav = [], {}
    for fee in cfg.STUDY_COST_BPS:
        for name, weights, buffer in profiles:
            ledger = simulate(snapshot, weights, buffer=buffer, cost_rate=fee / 10_000)
            for period, section in periods.items():
                if not ledger.loc[slice(*section)].empty:
                    records.append(dict(Strategy=name, Period=period, Cost_bps=fee,
                                        **summarize(ledger, section, spy_returns)))
            if fee == round(cfg.FEE * 10_000):
                nav[name] = ledger.Momentum
    output.mkdir(parents=True, exist_ok=True)
    result = pd.DataFrame(records)
    result.to_csv(output / "profile-comparison.csv", index=False, encoding="utf-8-sig")
    if figure:
        figure.parent.mkdir(parents=True, exist_ok=True)
        make_figure(nav, figure)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--snapshot", type=Path, default=cfg.MONTHLY_CACHE)
    parser.add_argument("--output", type=Path, default=Path("data_cache/study"))
    parser.add_argument("--figure", type=Path, help="Optional PNG. Requires Matplotlib.")
    parser.add_argument("--compare-profiles", action="store_true", help="Compare active and original monthly settings")
    args = parser.parse_args()
    snapshot = read_cached_snapshot(args.snapshot)
    if args.compare_profiles:
        summary = compare_profiles(snapshot, args.output, args.figure)
    else:
        summary = run(snapshot, args.output, args.figure)
    used = summary.query("Period == 'Full' and Cost_bps == 5")
    print(used[["Strategy", "累计", "年化", "年化波动", "Sharpe", "最大回撤",
                "Turnover", "Costs"]].to_string(index=False, float_format=lambda x: f"{x:.4f}"))
    print(f"Snapshot SHA-256 {sha256(args.snapshot.read_bytes()).hexdigest()}")
    print(f"Session dates {snapshot.adjusted.index[0].date()} to {snapshot.adjusted.index[-1].date()}")


if __name__ == "__main__":
    main()
