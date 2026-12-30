# U.S. Sector ETF Momentum: Core Parameter Study

[Research index](experiments-en.md) · [Chinese edition](core-research-summary.md)

> Historical research record. The parameter variants are experimental controls. The public entry point uses the current 20-session volatility estimate and 10-percentage-point buffer.

**The manual signal tool defaults to a 20-session volatility estimate and a 10-percentage-point buffer.** The original monthly baseline remains a historical control. Universe, signal frequency, momentum horizons, and the market gate had relatively large historical effects. Testing 20 sessions and a 10-point buffer together brought turnover back near the original level while keeping higher historical return and Sharpe. Independent forward validation awaits new data.

## Original rules and common research assumptions

- **Assets.** The 11 U.S. sector ETFs are XLK, XLV, XLF, XLE, XLY, XLP, XLI, XLB, XLRE, XLU, and XLC. Defensive assets are TLT, GLD, and SHY. SPY determines the market regime and serves as a standalone benchmark.
- **Signals.** Use adjusted closes from completed month-ends. Average the simple 63-, 126-, and 252-session returns for each sector ETF and for TLT and GLD. Sector allocation is permitted only when SPY's close and its 50-session average are both strictly above its 200-session average. Equality fails the condition.
- **Selection and weights.** Rank by momentum and take three, breaking ties in configuration order. Annualize the sample standard deviation of 60 daily returns by $\sqrt{252}$ and weight by its inverse. Iteratively redistribute weight above the 50% cap among uncapped names by inverse volatility. Then remove any name with a nonpositive score, without promoting the fourth name or scaling up remaining equity exposure. The cap applies to each sector target. It does not constrain later weight drift or concentration in the defensive allocation.
- **Defense.** Allocate the equity shortfall to whichever eligible TLT or GLD has the highest positive momentum. When the market gate fails, the defensive candidate must also be above its own SMA200. Use SHY if neither qualifies. The monthly strategy has no additional intra-month exit.
- **Execution.** At the signal close, lock the trade direction if the absolute gap between the current and target weight exceeds 5 percentage points. Mark the existing holdings to the next trading day's close, then simulate trades in the planned direction. Sell first and cap buys by available cash. Charge fees on total traded notional. The backtest uses fractional shares and no interest on cash. The manual whole-share calculator uses its own cash reserve and adverse price buffer.
- **Measurement.** All runs use 1,874 sessions from 2019-07-01 to 2026-12-11. The main scenario uses 5 bps per side. Sharpe is annualized from daily returns with 252 sessions and a 2% annual reference rate. Annualized two-way turnover is the mean daily buy and sell notional divided by pre-trade NAV, times 252. Cumulative cost divides simulated fees by initial NAV.

The original reproduced **14.78% CAGR, 0.815 Sharpe, and −15.73% maximum drawdown**. Before consolidating, the research checked overlapping baseline results from the 54-case grid, the volatility study, ablations, trend rules, and universe tests. The A–D table has 19 rows because the original appears as a control across experiments. Only 12 distinct new configurations were backtested. The remaining results came from the historical archive.

## Results by core parameter

| Parameter | Configurations | Historical findings |
|---|---|---|
| Rebalancing frequency | Daily, weekly, biweekly, monthly | In the 54-case grid, monthly led 17 of 18 matched groups at 5 bps per side. Daily led none. The separate four-frequency study gave biweekly Sharpe of 0.525. Daily and weekly led in some later periods. Costs and dates affected the ranking. |
| Momentum construction | 5/10/20, 21/42/63, 63/126/252, neighboring horizons, and 126 alone | Mean Sharpe in the 54-case grid was 0.164 / 0.543 / 0.656. Intermediate horizons were competitive monthly and lagged the original at higher frequencies. Sharpe was 0.412 with 126 alone, 0.809 with nearby shorter horizons 58/116/232, and 0.663 with nearby longer horizons 65/130/258. |
| SPY SMA horizons | 20/50, 20/100, 20/200, 50/100, 50/200, 100/200 | The mean Sharpe of 20/200 and 50/200 was about 0.546. Keeping SMA50 as the short line and shortening the long SMA from 200 to 100 reduced Sharpe in all 9 pairs. |
| Volatility lookback | 20/60/120 sessions | 20 sessions won 8 of 9 comparisons against the reference window. 120 sessions won 3. With 20 sessions, weights moved more and turnover increased. For consecutive signals holding the same three ETFs, the original monthly configuration's mean one-way target change rose from 2.39% to 7.82%. |
| Buffer and volatility lookback | 0/2.5/5/10 pp × 20/60 sessions | **20 sessions and a 10 pp buffer** reduced turnover from 874.32% to 823.21%, with CAGR moving from 15.60% to 15.57%. The same 10 pp buffer with 60-session volatility reduced CAGR to 14.17%. The buffer's effect depends on how quickly weight estimates move. |
| Number of target positions | Top 2/3/4/5 | Top 3 had the highest full-period Sharpe at all four cost levels. The 50% cap forces Top 2 to 50/50 if both names pass, limiting inverse-volatility weighting. Top 4/5 had lower volatility and turnover, with lower full-period returns. |
| Single-sector target cap | 40/50/60/100%, with Top 3 fixed | Sharpe at 5 bps ranged from 0.810 to 0.815. The 60% and 100% caps produced identical targets on all 90 signals, so 60% never bound a positive target. The 40% cap limited concentrated targets without improving full-period drawdown. |
| Trend trigger | Both conditions, either condition, state retention, and the prior entry-gate ablation | The strict, either-condition, and state-retention rules enabled sector exposure at 69 / 79 / 75 valid month-ends, switching 10 / 8 / 6 times after initialization. The latter two widened drawdown to −30.46%. The earlier entry-gate ablation had Sharpe of about 0.574. |
| Weighting, absolute filter, and defense | Equal weights, no positive-momentum condition, fixed SHY | Equal weights had Sharpe of 0.803, close to the original. Removing the absolute filter changed no targets across 90 signals. Fixed SHY improved maximum drawdown to −14.50%, while CAGR fell to 11.21% and Sharpe to 0.727. |
| ETF universe | 11 original sectors / 17 with industry funds / 24 with broad-market and style funds | Sharpe at 5 bps per side was 0.815 / 0.344 / 0.397. Expanding the pool added overlapping exposures and turnover. Among C's seven broad-market and style additions, only VUG ever received a positive target. The earlier universe experiment used 5 bps only. |

The state-retention rule starts in defense and updates only on warmed-up, completed month-ends. Two true conditions turn it risk-on, two false conditions turn it defensive, and disagreement carries the previous state forward. The either-condition rule allows sector exposure when at least one passes. All three execute at the next trading day's close under the same remaining rules. On 2020-02-28, only SMA50 passed. The strict rule shifted to defense at the next close, while the other two continued to allow sector exposure. Looser rules switched less often and delayed protection.

## Representative results and market periods

- **Wider buffer with similar return.** At 5 bps, 20 sessions and 10 pp produced **15.57% CAGR**, **0.861 Sharpe**, and the same −15.73% drawdown as the original. Relative to 20 sessions and 5 pp, trade days fell from **71 to 64** and fees from **5.82% to 5.52%** of initial NAV. Relative to the original, two-way turnover fell from **826.60% to 823.21%**, with 7 more trade days and about 0.12 percentage points more cumulative fees.
- **Highest historical Sharpe.** At 5 bps, 20 sessions and 2.5 pp scored **0.871**. It led the 10 pp version by about 0.010, with 11 more trade days and 77.84 percentage points more annualized turnover. At 20 bps, the two scored **0.787 and 0.785** versus **0.739** for the original. Both 20-session versions led the original in full-period Sharpe at 0, 5, 10, and 20 bps. The original itself had substantial turnover and the fewest trade days of the three, with an established validation record.
- **Rankings varied by period.** For the original, 20 sessions with 2.5 pp, and 20 sessions with 10 pp, earlier-period Sharpe was **0.732 / 0.754 / 0.761**, with later Sharpe **0.905 / 0.997 / 0.966**. In the 2020 shock and early rebound the original's 0.181 led the two candidates at 0.173. In 2023–2024, Top 4 reached 1.054 versus 0.950 for Top 3 and trailed over the full period at all four cost levels. The looser trend rules improved on strict filtering in 2022 with both Sharpe values still negative. Both also offered weaker protection in 2020.
- **Largest effects.** Momentum horizons, frequency, universe, and trend triggers mattered more historically than a 40–100% cap. Top 3 held up better across costs, while changing the tested 50% cap had little effect. Short momentum and frequent rebalancing amplified costs together. A wider buffer partly offset faster volatility weights. Both findings apply to the tested combinations.

The table includes every A–D control-variable comparison. Cumulative costs are simulated fees as a percentage of initial NAV.

|Experiment|Configuration|CAGR|Sharpe ratio|Annualized volatility|Max drawdown|Annualized two-way turnover|Trade days|Cumulative fees|Source|
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
|A|20 sessions / 0 pp buffer|15.84%|0.870|16.11%|-15.73%|910.74%|77|6.11%|New run|
|A|20 sessions / 2.5 pp buffer|15.84%|0.871|16.08%|-15.73%|901.05%|75|6.05%|New run|
|A|20 sessions / 5 pp buffer|15.60%|0.862|15.97%|-15.73%|874.32%|71|5.82%|Reused|
|A|20 sessions / 10 pp buffer|15.57%|0.861|15.96%|-15.73%|823.21%|64|5.52%|New run|
|A|60 sessions / 0 pp buffer|14.75%|0.811|16.10%|-15.73%|853.62%|77|5.58%|Reused|
|A|60 sessions / 2.5 pp buffer|14.80%|0.814|16.09%|-15.73%|843.52%|59|5.51%|New run|
|A|60 sessions / 5 pp buffer (original)|14.78%|0.815|16.04%|-15.73%|826.60%|57|5.40%|Reused|
|A|60 sessions / 10 pp buffer|14.17%|0.782|16.05%|-15.73%|785.05%|54|5.06%|New run|
|B|Top 2|10.12%|0.518|17.83%|-21.88%|946.71%|52|5.56%|New run|
|B|Top 3 (original)|14.78%|0.815|16.04%|-15.73%|826.60%|57|5.40%|Reused|
|B|Top 4|12.56%|0.722|15.22%|-15.73%|763.63%|58|4.87%|New run|
|B|Top 5|10.67%|0.625|14.75%|-15.73%|705.50%|63|4.42%|New run|
|C|Cap 40%|14.74%|0.810|16.11%|-15.73%|813.38%|57|5.31%|New run|
|C|Cap 50% (original)|14.78%|0.815|16.04%|-15.73%|826.60%|57|5.40%|Reused|
|C|Cap 60%|14.72%|0.812|16.03%|-15.73%|827.75%|57|5.40%|New run|
|C|Cap 100%|14.72%|0.812|16.03%|-15.73%|827.75%|57|5.40%|New run|
|D|Both conditions (original)|14.78%|0.815|16.04%|-15.73%|826.60%|57|5.40%|Reused|
|D|Either condition|10.57%|0.542|17.80%|-30.46%|809.01%|64|3.94%|New run|
|D|State retention|11.13%|0.575|17.60%|-30.46%|794.11%|62|4.04%|Reused|

## Limitations and forward validation

The research used all historical segments. Splits help compare stability within the existing sample. The fixed universe and use of surviving ETFs introduce selection bias, and the expanded pool adds underlying overlap while missing delisted ETFs. Adjusted data and fractional next-close fills provide no live-fill, market-impact, or cash-settlement validation. Repeated comparisons raise the risk of overestimating the best Sharpe, and the individual winners have not been tested in arbitrary combinations. Keep the original as a control and freeze the **20-session and 10 pp** configuration, next-session fills, and four cost levels. Record every signal and track turnover and costs for at least 12 months, then reassess return and risk after 24 months or more.

## Reproduction and sources

> The original experiment scripts, price snapshots, and daily results remain in the local research archive. The public repository reproduces the current configuration with `python backtest.py`.

[Research index and snapshot references](experiments-en.md)
