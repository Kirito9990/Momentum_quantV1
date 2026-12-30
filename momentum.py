"""月末手动运行一次。"""
import argparse
from decimal import Decimal, InvalidOperation
from pathlib import Path

from src.etf_momentum import config as cfg
from src.etf_momentum.data_loader import load_prices, read_cached_snapshot
from src.etf_momentum.sizing import estimate, parse_holdings
from src.etf_momentum.strategy import targets, backtest, metrics


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--backtest", action="store_true", help="对照 SPY 回测")
    parser.add_argument("--shares", action="store_true", help="交互输入模拟现金及股数，仅供估算")
    parser.add_argument("--snapshot", type=Path, help="使用本地快照做历史复核")
    parser.add_argument("--baseline", action="store_true", help="复核旧版 60 日估波、5 点缓冲")
    args = parser.parse_args()
    snapshot = read_cached_snapshot(args.snapshot) if args.snapshot else load_prices(refresh=True)
    vol_window = cfg.VOL_WINDOW if args.baseline else cfg.ACTIVE_VOL_WINDOW
    buffer = cfg.BUFFER if args.baseline else cfg.ACTIVE_BUFFER
    weights = targets(snapshot, vol_window=vol_window)
    date = weights.index[-1]
    target = weights.loc[date]
    planned = snapshot.calendar[snapshot.calendar > date][0]
    last = snapshot.adjusted.index[-1]
    profile = "旧版 Baseline" if args.baseline else "当前策略"
    print(f"{profile}  |  估波 {vol_window} 日  |  调仓缓冲 {buffer * 100:g} 个百分点")
    print(f"月末信号 {date.date()}  |  次场收盘 {planned.date()}  |  行情截至 {last.date()}（美东）")
    if args.snapshot or last >= planned:
        print("历史信号复核，不能视作当前成交计划。")
    print("目标权重（股数估算另计现金预留与调仓缓冲）")
    for ticker, weight in target[target > 1e-12].sort_values(ascending=False).items():
        print(f"  {ticker:<6} {weight:7.2%}")
    if args.shares:
        cash = Decimal(input("可用模拟现金 USD（不含证券市值、借款额度和应收）> "))
        holdings = parse_holdings(input("当前整股，例如 XLP:10,XLV:5，空仓直接回车 > "))
        changes = estimate(target, snapshot.latest_close, cash, holdings, buffer=buffer)
        print(f"以 {last.date()} 名义收盘估算，假设卖款可用。请自行核实结算与价格。")
        for ticker in sorted(changes, key=changes.get):
            n = changes[ticker]
            print(f"  {ticker:<6} {holdings.get(ticker, 0)} → {holdings.get(ticker, 0)+n} 股（{n:+d}）")
        if not changes:
            print("按当前假设无需调整整股。")
    if args.backtest:
        result = backtest(snapshot, weights, buffer=buffer)
        print(f"研究回测 {result.index[0].date()} 至 {last.date()}，分数份额，单边 {cfg.FEE*10000:g} bp")
        for name in ["Momentum", "SPY"]:
            fields = metrics(result[name])
            print(name, "  ".join(f"{k} {v:.3f}" if k == "Sharpe" else f"{k} {v:.2%}" for k, v in fields.items()))
        print(f"策略年化双边换手 {result.turnover.mean()*cfg.YEAR:.2%}")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, InvalidOperation) as error:
        raise SystemExit(f"本次未完成，请核对行情或输入。{error}") from None
