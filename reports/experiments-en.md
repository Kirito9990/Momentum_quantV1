# Research Process and Findings

[English README](../README.md) · [Chinese overview and reports](experiments.md) · [Current strategy and reproduction](research-en.md)

The research question was whether a monthly U.S. sector ETF rotation strategy could improve after-cost performance through better signal timing, risk controls, and portfolio construction. The experiments led to the current **20-session volatility window and 10-percentage-point rebalance buffer**. The original configuration is retained below as a historical control.

## Research design

The common evaluation window covered **1,874 U.S. trading sessions from July 1, 2019 through December 11, 2026**. The primary comparison used **5 bps per side**, with 0, 10, and 20 bps scenarios where applicable. Signals were computed at the close of the signal session and fills were simulated at the next session's close. Comparisons changed one variable at a time where feasible, used matched settings for grid comparisons, and reused results when the configuration and data snapshot matched.

| Stage | Question and test | What the result changed |
|---|---|---|
| 1 · Replication and ablation | Reproduced 90 month-end target portfolios and the daily NAV and turnover paths on two snapshots. Tested frequency, momentum construction, weighting, and defense separately. | Removing the SPY entry gate increased drawdown. Equal and inverse-volatility weighting produced similar full-period Sharpe, so the evidence for the weighting rule was modest. [Full ablation study](original-ablation-en.md) |
| 2 · Trend state | Compared immediate defense when either SPY condition failed with a rule that retained the prior state when the two conditions disagreed. | State changes fell from 10 to 6, while max drawdown widened from 15.73% to 30.46%. Fewer switches came with delayed protection. The strict entry gate stayed in the strategy. [Trend filter study](trend-filter-experiment-en.md) |
| 3 · Parameter sensitivity | Crossed three rebalance frequencies, three momentum horizon sets, and six SPY moving-average pairs for 54 configurations. | At 5 bps, monthly rebalancing had the highest Sharpe in 17 of 18 matched comparisons. Short horizons performed especially poorly with frequent trading. [Full 54-cell grid](parameter-sensitivity-en.md) |
| 4 · ETF universe | Expanded the candidate universe from 11 to 17 and then 24 ETFs while holding the number of target positions at three. | Historical Sharpe was 0.815, 0.344, and 0.397 across the three pools. Broader coverage introduced correlated positions without improving results in this sample. [Constituents and results](universe-sensitivity-en.md) |
| 5 · Volatility lookback | Fixed the SPY filter at SMA50/200 and compared 20-, 60-, and 120-session volatility estimates. Reused nine 60-session cells and ran 18 new cells. | The 20-session estimate improved Sharpe in 8 of 9 matched comparisons at 5 bps and raised turnover in all 9. This motivated a direct test of a wider buffer. [Full 27-cell comparison](volatility-lookback-en.md) |
| 6 · Final controls | Tested volatility windows jointly with rebalance buffers. Tested position count, weight cap, and trend logic separately. | The 10-point buffer reduced turnover for the 20-session configuration with little change in historical CAGR. Top 3 and the strict trend rule were retained. [Core parameter experiments](core-research-summary-en.md) |

## Why 20 sessions and a 10-point buffer?

Historical simulations net of 5 bps per side.

| Monthly configuration | CAGR | Sharpe | Max drawdown | Annualized two-way turnover | Trade days |
|---|---:|---:|---:|---:|---:|
| Original research control · 60 sessions / 5 pp | 14.78% | 0.815 | −15.73% | 826.60% | 57 |
| 20 sessions / 5 pp | 15.60% | 0.862 | −15.73% | 874.32% | 71 |
| **Adopted · 20 sessions / 10 pp** | **15.57%** | **0.861** | **−15.73%** | **823.21%** | **64** |

The wider buffer reduced annualized turnover by **51.11 percentage points** versus the 20-session, 5-point variant, with a **0.02 percentage-point** change in CAGR calculated before rounding. Relative to the original research control, the adopted configuration had slightly lower turnover but still traded on **seven more days**. Turnover measures dollars traded relative to NAV, so it can fall while trade frequency rises. The adopted configuration was backtested directly as a pair of parameter changes.

## Limits and next validation

The same historical sample informed the configuration choice. The time splits and cost scenarios show sensitivity within that sample. Independent validation requires freezing the configuration and observing new data. Next-close fractional fills and proportional fees simplify execution, and the fixed ETF lists introduce universe selection bias. Research design and interpretation were led by the project owner, with Codex assistance for implementation and experimental validation.

[View the current strategy and SPY chart](equity-drawdown.svg) · [Aggregate results CSV](summary.csv)
