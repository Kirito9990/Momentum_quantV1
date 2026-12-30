# Original Baseline, Rebalancing Frequency, and Module Ablations

[Research index](experiments-en.md) · [Chinese edition](original-ablation.md)

> Historical research record. The parameter variants are experimental controls. The public entry point uses the current 20-session volatility estimate and 10-percentage-point buffer.

**Retain the monthly baseline as a research control.** From 2019-07-01 through 2026-12-11, it returned a **14.78% CAGR** and **0.815 Sharpe** with a **−15.73% maximum drawdown**, net of 5 bps per side. Results vary with frequency, market regime, and costs. The project used both historical segments during research.

## Signals and execution

- **Universe.** XLK, XLV, XLF, XLE, XLY, XLP, XLI, XLB, XLRE, XLU, and XLC. SPY provides the market filter. TLT and GLD are candidates for the defensive allocation, with SHY as the fallback. Prior work motivates studying both relative strength and an asset's own trend. The evidence for these ETFs, horizon averages, and portfolio controls still depends on the sample. [Jegadeesh and Titman, 1993](https://doi.org/10.1111/j.1540-6261.1993.tb04702.x) · [Moskowitz et al., 2012](https://doi.org/10.1016/j.jfineco.2011.11.003)
- **Score and entry rule.** Let $P_{i,t}$ be the adjusted close and define $m_{i,t}=\frac{1}{3}\sum_{n\in\{63,126,252\}}(P_{i,t}/P_{i,t-n}-1)$. When SPY's close and SMA50 are both strictly above SMA200, rank the ETFs and take the top three, breaking ties in configuration order. Keep shortlisted names only if $m_{i,t}>0$, without promoting the fourth name. Multiple horizons reduce dependence on a single lookback, and the signal can still lag a sharp reversal.
- **Weights and defense.** Estimate $\hat\sigma_i=\sqrt{252}\,\mathrm{SD}_{60}(P_{i,t}/P_{i,t-1}-1)$ with a sample standard deviation (denominator 59). Allocate in proportion to $1/\hat\sigma_i$ and iteratively redistribute any weight above 50% by inverse volatility. Cap weights before zeroing those with nonpositive momentum. Allocate the full residual to the eligible TLT or GLD with the highest positive momentum. When the SPY gate fails, the defensive ETF must also exceed its own SMA200. Use SHY if neither qualifies. The 50% cap applies to individual sector targets. Inverse volatility ignores covariance, and defensive assets can lose value.
- **Execution.** At the month-end close, use $|w_i^*-w_i|>5$ percentage points to lock in trade direction. On the next trading day, mark existing holdings to the close before simulating trades in the authorized direction. Sell first and cap purchases by cash available. Apply the cost rate $c$ to aggregate buy and sell notional. Two-way turnover divides that notional by pre-trade NAV. The manual whole-share planner uses unadjusted prices, a 0.5% cash reserve, and a 2% price buffer. The research engine models fractional shares and immediate reuse of sale proceeds.

## Backtest audit

| Severity | Check and treatment |
|---|---|
| High · Execution evidence | Signal inputs consist of observed closes, and the exchange calendar determines period ends. Perturbing future prices left pre-cutoff signals and ledgers identical for all four frequencies. Actual unadjusted close fills depend on order timing, spread, slippage, and the closing auction. The backtest applies explicit cost scenarios and has no actual fill validation. |
| High · Sample limitations | The full period informed the research. The 2019–2022 and 2023–2026 splits measure historical stability. Independent out-of-sample evidence is unavailable. The fixed universe reflects retrospective ETF selection and changes in GICS classifications. Funds launched in 2018 limit the shared history. Prices begin at listing. [XLC fund documentation](https://www.ssga.com/library-content/products/factsheets/etfs/emea/factsheet-emea-en_gb-xlc.pdf) |
| Medium · Valuation and comparisons | Yahoo adjusted prices reflect splits and dividends. The checks covered each session, column coverage, and positive values. No values were imputed and dividends were not added separately. Adjusted prices proxy for total returns. An independent corporate actions ledger, point-in-time vendor versions, and live settlement verification were unavailable. The strategy's dynamic exposure differs from SPY, so the study adds equal-weight sectors and SPY/SHY as benchmarks. [Yahoo adjusted close documentation](https://help.yahoo.com/kb/SLN28256.html) |
| Low · Benchmark costs | The original manual CLI initialized SPY at $1-c$. The research uses the cash-constrained value $1/(1+c)$ throughout. At 5 bps the initial difference is about 0.0025 bps. The original output is archived, and the new research benchmarks use the same fill function. |

**Before-and-after reconciliation.** Both snapshots produced 90 month-end signals. The 2026-11-30 snapshot covered 1,865 sessions and the 2026-12-11 snapshot covered 1,874. Refactoring left target weights, daily strategy NAV, legacy SPY NAV, and two-way turnover unchanged, with a maximum absolute difference of 0. The 2026-12-11 baseline reproduced a 14.78% CAGR, 0.815 Sharpe, and −15.73% drawdown. [Archived verification record in Chinese](https://github.com/Kirito9990/Momentum_quantV1/blob/d79f0471559710478ffab8ff6953186031463b42/reports/verification.md)

## Results over the common period



Cumulative cost is the simulated fee total divided by initial capital, with starting NAV normalized to 1. Annualized volatility is the sample standard deviation of daily returns times $\sqrt{252}$. Sharpe is $(252\bar r-0.02)/\sigma_{ann}$. CAGR is $V_T^{252/N}-1$. Maximum drawdown is $\min_t(V_t/\max_{s\le t}V_s-1)$, including starting NAV 1 as a possible peak. Annualized turnover is mean daily two-way turnover times 252.

| 5 bps per side | Cumulative net return | CAGR | Annualized volatility | Sharpe ratio | Max drawdown | Annualized turnover | Cumulative fees |
|---|---:|---:|---:|---:|---:|---:|---:|
| **Monthly baseline** | **178.67%** | **14.78%** | 16.04% | **0.815** | −15.73% | 826.60% | 5.40% |
| Daily | 150.66% | 13.15% | 15.61% | 0.742 | −20.57% | 3553.51% | 19.37% |
| Weekly | 165.08% | 14.01% | 15.67% | 0.788 | −15.73% | 1566.52% | 9.01% |
| Biweekly | 96.33% | 9.50% | 15.88% | 0.525 | −28.89% | 1194.02% | 5.70% |
| 126-session momentum only | 72.52% | 7.61% | 16.09% | 0.412 | −19.87% | 945.08% | 5.00% |
| No absolute filter | 178.67% | 14.78% | 16.04% | 0.815 | −15.73% | 826.60% | 5.40% |
| Equal-weight sectors | 178.96% | 14.79% | 16.36% | 0.803 | −15.73% | 771.31% | 5.12% |
| No SPY entry gate | 122.72% | 11.37% | 18.16% | 0.574 | −30.46% | 748.84% | 3.81% |
| Fixed SHY defense | 120.32% | 11.21% | 13.02% | 0.727 | −14.50% | 745.96% | 4.11% |
| No rebalance buffer | 178.17% | 14.75% | 16.10% | 0.811 | −15.73% | 853.62% | 5.58% |
| Shorter horizons 58/116/232 | 172.83% | 14.45% | 15.75% | 0.809 | −15.73% | 874.07% | 5.80% |
| Longer horizons 65/130/258 | 132.95% | 12.04% | 16.10% | 0.663 | −16.96% | 867.77% | 5.35% |
| SPY buy and hold | 164.73% | 13.99% | 19.69% | 0.662 | −33.72% | 13.44% | 0.05% |
| 11 sectors, monthly equal weight | 135.40% | 12.20% | 18.34% | 0.611 | −36.17% | 46.80% | 0.25% |
| Simple 126-session momentum, top three equal weight | 109.13% | 10.43% | 19.41% | 0.506 | −29.08% | 723.66% | 4.27% |
| 70% SPY / 30% SHY | 110.84% | 10.55% | 13.58% | 0.659 | −23.62% | 32.75% | 0.15% |

### Frequency, costs, and market periods

| Frequency | Signal checks / trade days | Median completed sector holding period | CAGR at 0 / 5 / 10 / 20 bps | Early / late Sharpe |
|---|---:|---:|---|---:|
| Daily | 1874 / 319 | 3 sessions | 15.15 / 13.15 / 11.15 / 7.32% | 0.242 / 1.261 |
| Weekly | 389 / 138 | 15 sessions | 14.92 / 14.01 / 13.12 / 11.54% | 0.412 / 1.188 |
| Biweekly | 195 / 100 | 29 sessions | 10.15 / 9.50 / 8.84 / 7.56% | 0.148 / 0.931 |
| Monthly | 90 / 57 | 43 sessions | 15.25 / 14.78 / 14.31 / 13.37% | 0.732 / 0.905 |

Weekly signals fall on the week's final session. The biweekly schedule uses the week containing 2019-06-28 as its anchor and takes the final session every other week. Signal checks include the one that produces the initial trade. The holding-period median includes completed, continuous sector positions and excludes positions open at the end. Each segment uses the positions carried by the full backtest and resets the base for reporting. From 2020-02-19 to 2020-06-30, the baseline Sharpe was about 0.181 versus −0.193 for SPY. When stocks and bonds fell together in 2022, CAGR was −7.3% for the baseline, −3.8% for fixed SHY defense, and about +2.7% for simple momentum. In 2023–2024, SPY's Sharpe of 1.691 exceeded the baseline's 0.950.

## Findings and forward validation

1. **Higher frequency produced no full-period net improvement.** At 0 bps per side, daily Sharpe was 0.854 versus 0.840 monthly. The ordering reversed at 5 bps. Daily and weekly Sharpe led from 2023 onward, so the period matters.
2. **The SPY gate and defensive allocation made the largest differences.** Removing the entry gate widened drawdown from −15.73% to −30.46%. Fixed SHY slightly reduced drawdown at a cost of 3.57 percentage points of CAGR. The SPY gate ablation kept the defensive eligibility rule to isolate the entry condition.
3. **Other modules made smaller or uneven contributions.** Using only 126 days underperformed the three-horizon score. The shorter neighboring windows were close to the baseline, and the longer ones lagged. Equal and inverse-volatility weights produced similar results. The buffer saved relatively little in costs. The absolute filter changed no targets across 90 month-ends because the three shortlisted names were already positive when sector exposure was permitted.
4. **The SPY comparison reflects asset allocation.** The baseline averaged about 75.8% sector exposure at the close, with a daily return beta to SPY of about 0.25. The 70/30 benchmark had similar nominal equity exposure and a beta of about 0.69. The drawdown difference therefore includes exposure effects, and the study makes no significance claim for risk-matched alpha.

Freeze rules, the code commit, and the four cost assumptions before recording timestamped signals, data fingerprints, next-session simulated fills, and four benchmarks, starting at the first complete month-end after the freeze. Check costs and turnover after 12 months, then relative Sharpe and drawdown after 24 months. Keep the windows fixed during observation. The study had no independent historical sample and did no retrospective walk-forward tuning. It makes no statistically significant winner claim.

## Historical research archive

> The original experiment scripts, price snapshots, and daily results remain in the local research archive. The public repository reproduces the current configuration with `python backtest.py`.

Original snapshot SHA-256 `9921d4ebd5c9f73150e5a5817cbaf8eb1a0282d8df8f4adbeebb2c43cf27e6e6`.
