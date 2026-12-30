# U.S. Sector ETF Momentum

English | [简体中文](README.zh-CN.md)

A monthly rotation strategy across 11 U.S. sector ETFs. The portfolio uses **20-session inverse-volatility sizing** and a **10-percentage-point rebalance buffer**. Completed month-end signals are executed at the next session's close in the backtest.

## Historical simulation

July 1, 2019 to December 11, 2026 · 1,874 trading sessions · Net of 5 bps per side

| Strategy | CAGR | Ann. volatility | Sharpe | Max drawdown |
|---|---:|---:|---:|---:|
| **Monthly momentum** | **15.57%** | 15.96% | **0.861** | **−15.73%** |
| SPY buy and hold | 13.99% | 19.69% | 0.662 | −33.72% |

![Net equity and maximum drawdown comparison for monthly momentum and SPY](reports/equity-drawdown.svg)

[Open the vector chart](reports/equity-drawdown.svg) · [Research report and reproduction](reports/research-en.md) · [Results and costs CSV](reports/summary.csv)

## Strategy and research

- Rank sectors by the mean of 63-, 126-, and 252-session adjusted returns. Consider the top three when SPY's close and its 50-session average both exceed its 200-session average.
- Size by inverse realized volatility with a 50% sector target cap, then remove candidates with nonpositive momentum. Unallocated weight goes to eligible TLT or GLD, with SHY as fallback.
- Research compared rebalancing frequencies, signal windows, and market filters across 54 configurations, with follow-up tests on sizing, rebalance buffers, and the ETF universe. The wider buffer reduced turnover relative to the narrower-buffer variant.

### Research findings and experiment log

Start with the [English research overview](reports/experiments-en.md) for the hypotheses, controls, findings, and rationale for the current configuration.

- [Baseline replication, rebalancing frequency, and ablations](reports/original-ablation-en.md)
- [SPY trend-filter comparison](reports/trend-filter-experiment-en.md)
- [All 54 parameter configurations](reports/parameter-sensitivity-en.md)
- [ETF universe comparison and full constituent lists](reports/universe-sensitivity-en.md)
- [All 27 volatility lookback configurations](reports/volatility-lookback-en.md)
- [Core parameter study and the choice of a 20-session window and 10-point buffer](reports/core-research-summary-en.md)

The [Chinese research overview and reports](reports/experiments.md) contain the same studies and tables.

The return and risk figures are simulated. SPY has different equity exposure. Parameter selection uses the historical sample shown, while independent validation requires new observations.

## Reproduce

Python 3.12. The public data download is cached locally. A refreshed snapshot may have a different cutoff or revised prices.

```sh
python -m pip install -r requirements.txt
python -m unittest -q
python momentum.py --backtest
python backtest.py --snapshot data_cache/prices.csv
```

Add `--figure reports/equity-drawdown.svg` to the last command to regenerate the chart with that snapshot. Run `python momentum.py --shares` for hypothetical whole-share estimates.
