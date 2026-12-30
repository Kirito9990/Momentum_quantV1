"""Reproduce the strategy and SPY benchmark on a shared historical snapshot."""
import argparse
from hashlib import sha256
from pathlib import Path

import pandas as pd

from src.etf_momentum import config as cfg
from src.etf_momentum.data_loader import read_cached_snapshot
from src.etf_momentum.strategy import metrics, simulate, targets


def replay(snapshot, weights, *, cost_rate=cfg.FEE):
    first_signal = weights.index[weights.index < cfg.EVALUATION_START][-1]
    spy = pd.DataFrame({"SPY": [1.]}, index=pd.DatetimeIndex([first_signal]))
    return (simulate(snapshot, weights, buffer=cfg.ACTIVE_BUFFER, cost_rate=cost_rate),
            simulate(snapshot, spy, buffer=0., cost_rate=cost_rate))


def draw_chart(strategy, benchmark, output):
    import matplotlib.pyplot as plt
    import matplotlib.dates as mdates

    fig, (nav_ax, dd_ax) = plt.subplots(2, 1, figsize=(11, 6.5), sharex=True,
                                       gridspec_kw={"height_ratios": [2, 1], "hspace": .14})
    for line, label, color, width, style, z in [
        (benchmark.Momentum, "SPY buy and hold", "#798697", .95, "-", 2),
        (strategy.Momentum, "Monthly momentum | 20 sessions / 10 pp", "#0759AE", 1.85, "-", 3),
    ]:
        drawdown = 100 * (line / line.cummax().clip(lower=1.) - 1.)
        nav_ax.plot(line.index, line, label=label, color=color, linewidth=width, linestyle=style, zorder=z)
        dd_ax.plot(line.index, drawdown, color=color, linewidth=width, linestyle=style, zorder=z)
    handles, labels = nav_ax.get_legend_handles_labels()
    nav_ax.legend(handles[::-1], labels[::-1], loc="upper left", frameon=False, fontsize=11)
    nav_ax.set_ylabel("Growth of $1")
    dd_ax.set_ylabel("Drawdown (%)")
    for axis in (nav_ax, dd_ax):
        axis.grid(axis="y", color="#DDE5EF", linewidth=.75, zorder=0)
        axis.spines[["top", "right"]].set_visible(False)
        axis.spines[["left", "bottom"]].set_color("#9EABBB")
        axis.tick_params(colors="#263750", labelsize=10)
        axis.margins(x=.012)
    dd_ax.xaxis.set_major_locator(mdates.YearLocator())
    dd_ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))
    fig.suptitle("U.S. Sector ETF Momentum", x=.10, y=.968, ha="left", fontsize=20,
                 fontweight="bold", color="#172C48")
    first, last = strategy.index[0], strategy.index[-1]
    fig.text(.10, .895, f"Historical simulation  |  {first:%b %Y} to {last:%b %Y}  |  Net of 5 bps per side",
             fontsize=10.5, color="#43566F")
    fig.subplots_adjust(left=.10, right=.97, bottom=.10, top=.852)
    output.parent.mkdir(parents=True, exist_ok=True)
    if output.suffix.lower() == ".svg":
        with plt.rc_context({"svg.hashsalt": "sector-momentum"}):
            fig.savefig(output, facecolor="white", metadata={"Date": None})
        lines = output.read_text(encoding="utf-8").splitlines()
        output.write_text("\n".join(line.rstrip() for line in lines) + "\n", encoding="utf-8")
    else:
        fig.savefig(output, facecolor="white")
    plt.close(fig)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--snapshot", type=Path, default=cfg.MONTHLY_CACHE)
    parser.add_argument("--output", type=Path, default=Path("data_cache/backtest-summary.csv"))
    parser.add_argument("--figure", type=Path, help="Optional equity/drawdown chart, preferably SVG")
    args = parser.parse_args()
    snapshot = read_cached_snapshot(args.snapshot)
    weights = targets(snapshot, vol_window=cfg.ACTIVE_VOL_WINDOW)
    records = []
    for bps in (0, 5, 10, 20):
        strategy, benchmark = replay(snapshot, weights, cost_rate=bps / 10_000)
        for label, ledger in (("Monthly momentum", strategy), ("SPY buy and hold", benchmark)):
            m = metrics(ledger.Momentum)
            records.append(dict(strategy=label, start=ledger.index[0].date(), end=ledger.index[-1].date(),
                                sessions=len(ledger), cost_bps_per_side=bps, cumulative_pct=100*m["累计"],
                                cagr_pct=100*m["年化"], annual_volatility_pct=100*m["年化波动"],
                                sharpe=m["Sharpe"], max_drawdown_pct=100*m["最大回撤"],
                                annual_two_way_turnover_pct=100*cfg.YEAR*ledger.turnover.mean(),
                                trade_days=int((ledger.turnover > 1e-10).sum()),
                                fees_pct_initial_nav=100*ledger.fees.sum()))
        if bps == 5 and args.figure:
            draw_chart(strategy, benchmark, args.figure)
    output = pd.DataFrame(records)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    output.to_csv(args.output, index=False, encoding="utf-8", float_format="%.6f")
    print(output[output.cost_bps_per_side.eq(5)].to_string(index=False))
    print(f"Snapshot SHA-256 {sha256(args.snapshot.read_bytes()).hexdigest()}")


if __name__ == "__main__":
    main()
