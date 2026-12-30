# U.S. Sector ETF Momentum

English | [简体中文](README.zh-CN.md)

Monthly sector rotation with a reproducible next-close backtest. The latest revision adopts **20-session volatility and a 10-percentage-point rebalance buffer**. The original 60-session/5-point profile remains available for comparison.

## Results at a glance

Historical simulation, **July 2019–December 2026**, 1,874 trading sessions, net of **5 bps per side**.

| Profile | CAGR | Sharpe | Max drawdown | Annualized two-way turnover | Trade days |
|---|---:|---:|---:|---:|---:|
| **Active monthly · 20 / 10 pp** | **15.57%** | **0.861** | −15.73% | 823.21% | 64 |
| Original monthly · 60 / 5 pp | 14.78% | 0.815 | −15.73% | 826.60% | 57 |
| SPY buy and hold | 13.99% | 0.662 | −33.72% | 13.44% | 1 |

![Historical net equity and drawdown for the active profile, original baseline, and SPY](reports/equity-drawdown.png)

## How it works

1. Rank 11 U.S. sector ETFs by the mean of 63-, 126-, and 252-session returns. Consider the top three when both SPY's price and SMA50 exceed SMA200.
2. Allocate by inverse realized volatility, with a 50% target cap per sector. Remove nonpositive momentum candidates. Allocate residual weight to eligible TLT or GLD, with SHY as fallback.
3. At the completed month-end close, record trade directions for weight gaps above the buffer. Simulate fills at the next session's close and charge costs on executed buys and sells.

## What the research found

- A 54-configuration grid tested signal frequency, momentum horizons, and the SPY trend filter. Monthly checks led in 17 of 18 matched cases at 5 bps per side. [Parameter grid](reports/parameter-sensitivity.md)
- Shorter volatility estimation improved historical Sharpe in most matched comparisons and increased trading. A wider buffer reduced turnover from 874.32% to 823.21% in the 20-session profile. The active profile still traded on seven more days than the original. [Consolidated research](reports/core-research-summary.md)
- Expanding the universe from 11 to 17 and 24 ETFs lowered historical Sharpe in this study. [Universe study](reports/universe-sensitivity.md)
- The sample already informed parameter selection. Independent validation requires new data. Fractional next-close fills, a fixed ETF universe, and different market exposures limit interpretation. [Baseline and methods](reports/research.md) · [Aggregate results CSV](reports/summary.csv)

## Reproduce

Use Python 3.12. The historical snapshot is kept locally and excluded from Git. A fresh Yahoo Finance download may change the cutoff or revised history.

```sh
python -m pip install -r requirements.txt
python -m unittest -q
python momentum.py --backtest
python research.py --compare-profiles --snapshot data_cache/prices.csv
```

Use `python momentum.py --baseline` to inspect the original profile, or add `--shares` for manual whole-share estimates with hypothetical cash and positions.
