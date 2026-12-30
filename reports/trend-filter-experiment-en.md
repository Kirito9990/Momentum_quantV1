# Monthly SPY Trend Filter: A Three-Way Comparison

[Research index](experiments-en.md) · [Chinese edition](trend-filter-experiment.md)

> Historical research record. The parameter variants are experimental controls. The public entry point uses the current 20-session volatility estimate and 10-percentage-point buffer.

**State retention reduced full-period two-way turnover and increased the number of trading days.** Over the same historical sample, returns and Sharpe fell, and maximum drawdown widened.

## Experimental rules

At each completed month-end, test A (SPY adjusted close > SMA200) and B (SPY SMA50 > SMA200). Equality fails the condition.

| Month-end conditions | Original | State retention | No SPY filter |
|---|---|---|---|
| Both pass | Risk-on | Risk-on | Risk-on allowed |
| Exactly one passes | Defensive | Keep previous regime | Risk-on allowed |
| Neither passes | Defensive | Defensive | Risk-on allowed |

The state-retention variant starts in defense and applies the table at the first valid month-end signal. All variants use the original sector universe, three-horizon momentum, positive-momentum screen, top-three selection, inverse-volatility weights, 50% sector cap, and 5-percentage-point buffer. The regime controls whether sector exposure is allowed and whether the extra moving-average condition applies to defensive candidates. Rankings, weight gaps, or defensive-asset changes can trigger trades within an unchanged regime. The unfiltered control removes SPY from sector entry and defensive eligibility while preserving ETF momentum screening and defensive allocation. Its 90 targets on this snapshot match the earlier entry-gate ablation exactly.

The study reused the original Yahoo adjusted daily prices, with 1,874 sessions and 90 month-end signals from 2019-07-01 to 2026-12-11. Month-end data determine direction, and fractional-share fills are simulated at the next close. Base costs are 5 bps per side with no separate slippage. Stress scenarios use 0, 10, and 20 bps per side. The Sharpe reference rate is 2% annually. Annualized two-way turnover is mean daily gross trading notional divided by pre-trade NAV, times 252. Trade days count sessions with any simulated fill.

## Main results

| Strategy | Cumulative net return | CAGR | Annualized volatility | Annualized Sharpe | Max drawdown | Annualized two-way turnover | Trade days | Risk-on month-ends / regime switches |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Original | +178.67% | 14.78% | 16.04% | 0.815 | −15.73% | 826.60% | 57 | 69 / 10 |
| State retention | +119.23% | 11.13% | 17.60% | 0.575 | −30.46% | 794.11% | 62 | 75 / 6 |
| No SPY filter | +122.72% | 11.37% | 18.16% | 0.574 | −30.46% | 748.84% | 69 | — |

The first signal initializes the regime and does not count as a switch. Of 90 month-ends, 10 passed exactly one condition. The state-retention rule kept sector exposure enabled for 6 of them while the original went defensive. Annualized two-way turnover fell 32.49 percentage points, or about 3.9% relative. Average closing sector exposure rose from 75.76% to 82.44%.

### Results by period

| Period | Metric | Original | State retention | No SPY filter |
|---|---|---:|---:|---:|
| 2020-02-19 to 2020-06-30 | Cumulative net return | +0.90% | −24.25% | −19.90% |
| 2022 | Cumulative net return | −7.30% | −1.15% | −1.16% |
| 2023–2024 | Annualized Sharpe | 0.950 | 1.006 | 0.832 |
| 2023 to snapshot end | Annualized Sharpe | 0.905 | 0.861 | 0.879 |

On 2020-02-28, SPY closed below SMA200 while SMA50 remained above it. The original shifted to defensive targets at the March 2 close. The state-retention rule stayed risk-on until both conditions failed on March 31, then executed defensive trades at the April 1 close. Its full-period drawdown trough occurred on March 23. Staying risk-on helped in 2022, illustrating how the cost of delayed defense depends on the market path.

### Cost sensitivity by CAGR

| Fees per side | Original | State retention | No SPY filter |
|---|---:|---:|---:|
| 0 bps | 15.25% | 11.58% | 11.79% |
| 5 bps | 14.78% | 11.13% | 11.37% |
| 10 bps | 14.31% | 10.69% | 10.95% |
| 20 bps | 13.37% | 9.75% | 10.07% |

The original led full-period CAGR and Sharpe at every cost level. State retention achieved fewer switches. The return, Sharpe, and drawdown evidence did not support replacing the original rule. The study reused historical data and has no independent forward results.

## Reproduction and validation

> The original experiment scripts, price snapshots, and daily results remain in the local research archive. The public repository reproduces the current configuration with `python backtest.py`.

```powershell
python research.py --trend-filter --snapshot data_cache/prices.csv
python -m unittest -q
```

The local output directory `data_cache/trend-filter` contains `metrics.csv`, `signals.csv`, and `equity-5bps.csv`. The snapshot SHA-256 is `9921d4ebd5c9f73150e5a5817cbaf8eb1a0282d8df8f4adbeebb2c43cf27e6e6`. Original targets and daily simulation outputs match the previously published code. The original study passed 14 tests, including state initialization, conflicting signals, next-session execution, and perturbations to future data.
