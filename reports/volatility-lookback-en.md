# Sector ETF Momentum: Volatility Lookback Sensitivity

[Research index](experiments-en.md) · [Chinese edition](volatility-lookback.md)

> Historical research record. The parameter variants are experimental controls. The public entry point uses the current 20-session volatility estimate and 10-percentage-point buffer.

**The 20-session estimate warranted forward observation.** With SPY SMA50/200 fixed and costs at 5 bps per side, it won 8 of 9 comparisons against 60 sessions, increasing mean Sharpe from 0.546 to 0.571. The faster estimate also made weights and trading more variable. This follow-up supported monthly rebalancing in the baseline. Reusing the same history gave insufficient evidence to change the default volatility window on its own.

## Experimental design

The common backtest covers 1,874 sessions from 2019-07-01 to 2026-12-11. Signals are generated at the designated completed close and trades are simulated at the next trading day's close. The study retains the 11 equity ETFs, top-three ranking, absolute filter, 50% cap, 5-percentage-point buffer, and TLT/GLD/SHY defense. The three lookbacks each use available daily returns through the signal date, annualize sample standard deviation by $\sqrt{252}$, weight the top three by inverse volatility, and redistribute weights above the cap.

The study reads the nine 60-session cases with SMA50/200 directly from the prior grid's four cost scenarios and six periods. Only the 18 new cases for 20 and 120 sessions were backtested. The 60-session targets were regenerated for the weight diagnostics only. The baseline retains a 14.78% CAGR, 0.815 Sharpe, and −15.73% maximum drawdown.

## Effect of the volatility lookback

The means weight the 9 frequency and momentum pairs equally. Each win requires strictly higher full-period Sharpe at 5 bps versus the 60-session case with the same frequency and momentum horizons.

| Volatility lookback | Mean CAGR | Mean Sharpe | Mean max drawdown | Mean annualized two-way turnover | Sharpe wins vs. 60 sessions |
|---|---:|---:|---:|---:|---:|
| 20 sessions | 10.24% | 0.571 | −17.45% | 3,816.89% | 8 / 9 |
| 60 sessions | 9.84% | 0.546 | −17.57% | 3,740.13% | Reference |
| 120 sessions | 9.74% | 0.539 | −17.70% | 3,731.31% | 3 / 9 |

To isolate weight movement, compare consecutive signals that use the same three sector ETFs. One-way target weight change is half the sum of absolute changes across sector weights. The table averages across the three momentum horizon sets after calculating the metric within each configuration.

| Rebalance frequency | 20 sessions | 60 sessions | 120 sessions |
|---|---:|---:|---:|
| Daily | 1.32% | 0.41% | 0.20% |
| Weekly | 3.70% | 1.25% | 0.59% |
| Monthly | 8.00% | 2.80% | 1.78% |

**Shorter estimation produces larger weight changes even with identical holdings.** All nine 20-session cases increased annualized two-way turnover. Mean cumulative fees rose from 18.02% to 18.69% of initial NAV and mean trade days from 297 to 330. High-turnover cases receive the same weight in those means, so the numbers summarize the grid. In the original monthly configuration alone, a switch to 20 sessions raised trade days from **57 to 71**, turnover from **826.60% to 874.32%**, and fees from **5.40% to 5.82%** of initial NAV.

## Interactions, costs, and market periods

- **The 60-session estimate affects faster strategies, and frequency still matters.** With the original momentum horizons, the 20-session estimate raised daily Sharpe from 0.742 to 0.782 and weekly Sharpe from 0.788 to 0.824. Monthly Sharpe increased from 0.815 to 0.862. At 5 bps, monthly Sharpe exceeded daily and weekly Sharpe at each of the nine matched combinations of momentum and volatility horizons. At daily frequency with intermediate momentum horizons, 20 sessions reduced Sharpe from 0.456 to 0.440.
- **Short-horizon momentum gained relatively little.** Using 20 sessions with 5/10/20 momentum improved daily, weekly, and monthly Sharpe relative to 60-session volatility. Daily Sharpe was still −0.067 and weekly Sharpe reached only 0.169. Both lagged the original momentum horizons at the same frequency. The follow-up supported the earlier finding that short momentum horizons were weak with high-frequency rebalancing.
- **120 sessions stabilized weights without improving average risk-adjusted returns.** The three frequencies had the smallest target changes when they carried the same three ETFs. Annualized turnover and cumulative fees declined slightly. Sharpe improved in only 3 of 9 comparisons and average drawdown was slightly deeper than at 60 sessions.
- **The advantage was more sensitive to the period than to the cost setting.** At 0, 5, 10, and 20 bps per side, the 20-session mean Sharpe was 0.706, 0.571, 0.435, and 0.168. The 60-session values were 0.677, 0.546, 0.414, and 0.154. The 20-session window won 8 of 9 comparisons at each fee, though its mean Sharpe advantage narrowed from about 0.029 to 0.014. At zero cost, the best case used daily rebalancing, original momentum horizons, and 20-session volatility. At 5, 10, and 20 bps, monthly rebalancing won with those same horizon sets.
- **The shorter window improved more cases in the later period.** In 2019–2022, it won 4 of 9 with mean Sharpe 0.406 versus 0.405. From 2023 through the end of the snapshot, it won 9 of 9, with mean Sharpe 0.750 versus 0.701. In the 2020 shock and early rebound, mean Sharpe was slightly lower than for 60 sessions. Both groups had negative Sharpe in 2022. Selecting and evaluating on the same history can inflate the best score. The splits are robustness diagnostics. Independent evidence requires new data after freezing.

**Conclusion.** Two findings from the 54-case grid held up. Monthly was more competitive after costs, and fees particularly hurt short momentum horizons at frequent rebalancing. Fixing volatility at 60 sessions understated the historical results of some configurations, especially with the original momentum horizons. The 60-session monthly baseline retains lower observed turnover and an established validation record. At this stage the study proposed keeping the baseline and freezing a 20-session-only control to see whether the after-cost advantage persists.

## Reproduction

> The original experiment scripts, price snapshots, and daily results remain in the local research archive. The public repository reproduces the current configuration with `python backtest.py`.

```powershell
python volatility_sensitivity.py --snapshot data_cache/prices.csv
python -m unittest -q
```

The fixed snapshot SHA-256 is `9921d4ebd5c9f73150e5a5817cbaf8eb1a0282d8df8f4adbeebb2c43cf27e6e6`. The prior 54-grid CSV across costs and periods has SHA-256 `9e9e436ea83999d352888d890d55c9caa30c775e2ec7df1af6d75f5445705836`. Outputs in `data_cache/volatility-sensitivity` include 27 main results, 648 cost and history results, and 27 target-weight diagnostics. All 216 reused results match the prior archive. A full repeat ran only the 18 new configurations and yielded three byte-identical CSVs. The original study passed 20 tests.

## All 27 configurations at 5 bps per side

Cumulative cost divides total fees by initial NAV. Annualized two-way turnover uses trading notional relative to NAV at execution. Sharpe uses a 2% annual reference rate.

|Rank|Rebalancing|Momentum horizons|Volatility lookback|Cumulative net return|CAGR|Annualized volatility|Sharpe ratio|Max drawdown|Annualized two-way turnover|Trade days|Cumulative fees|Source|
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
|1|Monthly|63/126/252|20|193.82%|15.60%|15.97%|0.862|-15.73%|874.32%|71|5.82%|New run|
|2|Weekly|63/126/252|20|176.16%|14.64%|15.63%|0.824|-15.73%|1658.30%|184|9.81%|New run|
|3|Monthly|21/42/63|20|173.06%|14.46%|15.48%|0.821|-15.73%|1149.33%|74|7.93%|New run|
|4|Monthly|63/126/252|60|178.67%|14.78%|16.04%|0.815|-15.73%|826.60%|57|5.40%|Reused, baseline|
|5|Monthly|21/42/63|60|169.14%|14.24%|15.54%|0.806|-15.73%|1100.35%|69|7.67%|Reused|
|6|Monthly|63/126/252|120|174.88%|14.56%|16.05%|0.803|-15.73%|812.98%|56|5.25%|New run|
|7|Monthly|21/42/63|120|166.34%|14.08%|15.55%|0.796|-15.73%|1106.34%|67|7.61%|New run|
|8|Weekly|63/126/252|60|165.08%|14.01%|15.67%|0.788|-15.73%|1566.52%|138|9.01%|Reused|
|9|Weekly|63/126/252|120|165.09%|14.01%|15.69%|0.787|-15.73%|1534.49%|127|8.74%|New run|
|10|Daily|63/126/252|20|162.79%|13.87%|15.62%|0.782|-20.38%|3669.53%|417|20.72%|New run|
|11|Daily|63/126/252|60|150.66%|13.15%|15.61%|0.742|-20.57%|3553.51%|319|19.37%|Reused|
|12|Daily|63/126/252|120|147.28%|12.95%|15.63%|0.729|-20.91%|3506.97%|299|19.05%|New run|
|13|Weekly|21/42/63|20|137.28%|12.32%|15.19%|0.709|-15.73%|2491.38%|221|14.89%|New run|
|14|Weekly|21/42/63|120|135.31%|12.20%|15.23%|0.700|-15.73%|2406.59%|197|14.24%|New run|
|15|Weekly|21/42/63|60|132.40%|12.01%|15.22%|0.690|-15.73%|2411.37%|205|14.22%|Reused|
|16|Monthly|5/10/20|20|101.49%|9.88%|14.03%|0.599|-15.73%|1689.08%|77|10.44%|New run|
|17|Monthly|5/10/20|120|98.94%|9.69%|14.02%|0.587|-15.73%|1672.45%|75|10.39%|New run|
|18|Monthly|5/10/20|60|99.06%|9.70%|14.04%|0.587|-15.73%|1677.28%|75|10.48%|Reused|
|19|Daily|21/42/63|60|77.19%|8.00%|14.92%|0.456|-20.84%|5565.81%|527|28.16%|Reused|
|20|Daily|21/42/63|120|74.15%|7.74%|14.92%|0.441|-20.94%|5597.63%|516|28.25%|New run|
|21|Daily|21/42/63|20|73.89%|7.72%|14.87%|0.440|-21.00%|5728.50%|601|28.64%|New run|
|22|Weekly|5/10/20|20|28.58%|3.44%|13.61%|0.169|-18.98%|4973.53%|309|22.52%|New run|
|23|Weekly|5/10/20|60|27.64%|3.34%|13.62%|0.162|-19.39%|4923.57%|302|22.19%|Reused|
|24|Weekly|5/10/20|120|24.05%|2.94%|13.64%|0.134|-19.68%|4903.48%|299|21.68%|New run|
|25|Daily|5/10/20|20|1.63%|0.22%|13.33%|-0.067|-18.04%|12118.01%|1012|47.47%|New run|
|26|Daily|5/10/20|120|-3.98%|-0.55%|13.38%|-0.123|-19.10%|12040.88%|975|45.61%|New run|
|27|Daily|5/10/20|60|-4.67%|-0.64%|13.37%|-0.131|-18.64%|12036.15%|984|45.66%|Reused|
