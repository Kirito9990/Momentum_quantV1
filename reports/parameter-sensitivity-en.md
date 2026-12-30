# Sector ETF Momentum: A 54-Configuration Parameter Study

[Research index](experiments-en.md) · [Chinese edition](parameter-sensitivity.md)

> Historical research record. The parameter variants are experimental controls. The public entry point uses the current 20-session volatility estimate and 10-percentage-point buffer.

**The original monthly baseline remains a useful control.** At 5 bps, it ranked first in CAGR and second in Sharpe. The top Sharpe led by 0.006, with CAGR 0.26 percentage points lower and more trading days. The baseline ranked first in full-period Sharpe at 10 and 20 bps. Stronger configurations clustered around monthly signals, the original or intermediate momentum horizons, and SMA200 as the long average.

## Design and baseline replication

The archived Yahoo Finance adjusted prices span 2018-06-19 through 2026-12-11. All strategies start on 2019-07-01 and use the same 1,874 trading sessions. The baseline reproduced **14.776519% CAGR, 0.815090 Sharpe, and −15.727710% maximum drawdown**. Month-end targets and daily ledgers match on the same snapshot before and after parameterization. [Previously published results](https://github.com/Kirito9990/Momentum_quantV1/blob/d79f0471559710478ffab8ff6953186031463b42/reports/summary.csv)

- Frequency changes when a rebalance signal is allowed. Daily uses every completed session, weekly the week's final session, and monthly the month's final session. Signals use completed closes and trades use the next trading day's close.
- Momentum is the arithmetic mean of three simple returns. Sector ETFs, TLT, and GLD share the same horizons, so changing them also affects defensive eligibility and ranking.
- Both SPY's close and its short moving average must be strictly above its long average. In defense, TLT and GLD still use their own **SMA200** for eligibility. The study retains the original sector pool, removes nonpositive momentum names after selecting the top three, and uses 60-session inverse volatility, a 50% sector target cap, the SHY fallback, the 5-percentage-point buffer, and the same execution engine.
- Start NAV at 1 and test 0, 5, 10, and 20 bps per side. Sharpe uses daily returns, 252 sessions, and a 2% annual reference rate. Annualized two-way turnover is the daily mean of gross trading notional over pre-trade NAV, times 252. Cumulative fees use initial NAV as the denominator. Trade days count actual simulated fills.

## Matched comparisons by parameter

The group means weight every combination of the other variables equally. Paired wins compare full-period Sharpe at 5 bps while holding the other two variables fixed. The means summarize experiment cells.

| Variable | Setting | Mean CAGR | Mean Sharpe | Mean max drawdown | Mean annualized turnover | Sharpe wins vs. matched baseline |
|---|---|---:|---:|---:|---:|---:|
| Rebalance frequency | Daily | 5.37% | 0.264 | −22.24% | 7594.10% | 0 / 18 |
| Rebalance frequency | Weekly | 7.70% | 0.418 | −19.25% | 3189.32% | 1 / 18 |
| Rebalance frequency | **Monthly** | **11.97%** | **0.681** | **−17.51%** | 1272.72% | Reference |
| Momentum horizons | 5/10/20 | 3.50% | 0.164 | −20.73% | 6367.29% | 0 / 18 |
| Momentum horizons | 21/42/63 | 9.67% | 0.543 | −19.73% | 3344.18% | 4 / 18 |
| Momentum horizons | **63/126/252** | **11.87%** | **0.656** | **−18.53%** | 2344.67% | Reference |
| SPY trend filter | 20/50 | 7.39% | 0.391 | −23.04% | 4644.91% | 1 / 9 |
| SPY trend filter | 20/100 | 7.50% | 0.405 | −20.73% | 4107.80% | 1 / 9 |
| SPY trend filter | 20/200 | **9.90%** | 0.546 | −18.02% | 3813.37% | 5 / 9 |
| SPY trend filter | 50/100 | 7.10% | 0.384 | −19.91% | 4024.92% | 0 / 9 |
| SPY trend filter | **50/200** | 9.84% | **0.546** | **−17.57%** | 3740.13% | Reference |
| SPY trend filter | 100/200 | 8.33% | 0.453 | −18.73% | 3781.15% | 0 / 9 |

The mean Sharpe for 20/200 and 50/200 was **0.5456** and **0.5461**, respectively. Holding the short SMA at 50 and shortening the long SMA from 200 to 100 sessions reduced Sharpe in all 9 pairs. Shortening the short SMA from 50 to 20 with the long SMA fixed at 200 had mixed effects.

### Frequency interacts with momentum horizon

The table averages net Sharpe across the six SMA pairs at 5 bps per side for each frequency and momentum combination.

| Frequency | 5/10/20 | 21/42/63 | 63/126/252 |
|---|---:|---:|---:|
| Daily | −0.186 | 0.346 | **0.631** |
| Weekly | 0.106 | 0.542 | **0.607** |
| Monthly | 0.571 | **0.741** | 0.731 |

Moving from the original momentum horizons to 5/10/20 reduced mean daily Sharpe by about 0.817 and mean monthly Sharpe by about 0.160. Intermediate horizons slightly led the original at monthly frequency and lagged it at daily and weekly frequencies. The SMA pair also affected a handful of comparisons. With the original momentum horizons and 20/200, weekly Sharpe exceeded monthly Sharpe by about 0.0017, the only matched case where monthly did not rank first.

## Robustness and findings

1. **Daily rebalancing and short horizons were most sensitive to costs.** Raising fees from 0 to 20 bps moved daily mean CAGR from +9.34% to −5.58% and monthly from +12.68% to +9.86%. Short-horizon mean CAGR fell from +6.78% to −5.46%. The original horizon set fell from +13.17% to +8.11%. At zero cost the highest Sharpe came from daily, original horizons, and 20/200. At 5 bps the leader was monthly, intermediate horizons, and 20/200. The baseline led at 10 and 20 bps.
2. **A cluster of related configurations did well.** At 5 bps, all top six used SMA200 as the long average. Four used the original momentum horizons and two used intermediate horizons. Sharpe ranged from 0.788 to 0.821, and the top five shared a −15.73% maximum drawdown. Among the leader's nine one-parameter neighbors, two reached 0.80 Sharpe, with a full range of 0.420–0.812. The evidence favored particular frequency and horizon combinations.
3. **Rankings shifted over time.** Spearman correlation between the 54 Sharpe ranks in 2019–2022 and 2023–2026 was about 0.333, with no overlap in the top ten. Segment Sharpe for the leader was 0.630 / 1.039 versus 0.732 / 0.905 for the baseline. Weekly with the original windows and 20/200 reached 1.271 in the later period, versus 0.392 in the earlier one. In 2022, when stocks and bonds both fell, average Sharpe was negative for all three frequencies.
4. **The baseline balanced return, costs, and drawdown.** It earned about 0.26 percentage points more CAGR than the top-Sharpe result, with 13 fewer trade days and the same drawdown. Its slower reaction lagged during parts of the later period. The original study retained it and kept monthly intermediate momentum with 20/200 as an observation candidate. Selecting the highest score among 54 historical runs creates selection bias. The splits are stability diagnostics. Independent validation requires new data after freezing the rules.

## Reproduction

> The original experiment scripts, price snapshots, and daily results remain in the local research archive. The public repository reproduces the current configuration with `python backtest.py`.

```powershell
python sensitivity.py --snapshot data_cache/prices.csv
python -m unittest -q
```

The snapshot SHA-256 is `9921d4ebd5c9f73150e5a5817cbaf8eb1a0282d8df8f4adbeebb2c43cf27e6e6`. In `data_cache/sensitivity`, `main-5bps.csv` holds the main table, and `all-costs-and-periods.csv` holds 54 × 4 × 6 = **1,296** results. The six periods are the full sample, early and late splits, the 2020 COVID-19 shock and early rebound, 2022, and 2023–2024. The original study passed 16 unit tests. Rerunning the full grid produced byte-identical CSVs. A separate signal generation check using each frequency's own dates replicated the metrics for 24 configuration and cost combinations.

## All 54 configurations ranked by Sharpe at 5 bps per side

Cumulative costs are measured against initial NAV. Every tested configuration appears in the table.

|Rank|Frequency|Momentum horizons|SPY SMA|Cumulative net return|CAGR|Annualized volatility|Sharpe ratio|Max drawdown|Annualized two-way turnover|Trade days|Cumulative fees|
|---:|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
|1|Monthly|21/42/63|20/200|174.04%|14.52%|15.55%|0.821|-15.73%|1107.16%|70|7.56%|
|2|Monthly|63/126/252|50/200 (baseline)|178.67%|14.78%|16.04%|0.815|-15.73%|826.60%|57|5.40%|
|3|Weekly|63/126/252|20/200|174.35%|14.54%|15.75%|0.813|-15.73%|1648.88%|146|9.51%|
|4|Monthly|63/126/252|20/200|177.57%|14.72%|16.04%|0.812|-15.73%|834.97%|58|5.29%|
|5|Monthly|21/42/63|50/200|169.14%|14.24%|15.54%|0.806|-15.73%|1100.35%|69|7.67%|
|6|Weekly|63/126/252|50/200|165.08%|14.01%|15.67%|0.788|-15.73%|1566.52%|138|9.01%|
|7|Monthly|63/126/252|20/50|172.56%|14.43%|16.33%|0.785|-18.24%|1157.56%|65|6.46%|
|8|Monthly|21/42/63|20/50|163.94%|13.94%|15.70%|0.783|-20.26%|1388.55%|71|8.51%|
|9|Daily|63/126/252|20/200|159.85%|13.70%|15.80%|0.765|-20.57%|3661.19%|333|19.70%|
|10|Monthly|63/126/252|100/200|165.37%|14.02%|16.33%|0.763|-15.73%|839.01%|56|5.04%|
|11|Daily|63/126/252|50/200|150.66%|13.15%|15.61%|0.742|-20.57%|3553.51%|319|19.37%|
|12|Weekly|21/42/63|20/200|146.00%|12.87%|15.30%|0.737|-15.73%|2490.79%|208|14.62%|
|13|Monthly|21/42/63|20/100|140.86%|12.55%|15.40%|0.715|-20.66%|1249.63%|71|7.19%|
|14|Weekly|21/42/63|50/200|132.40%|12.01%|15.22%|0.690|-15.73%|2411.37%|205|14.22%|
|15|Monthly|21/42/63|50/100|127.64%|11.70%|15.21%|0.672|-16.68%|1161.90%|66|6.90%|
|16|Daily|63/126/252|100/200|130.49%|11.88%|15.78%|0.664|-20.57%|3726.55%|322|19.19%|
|17|Monthly|21/42/63|100/200|124.96%|11.52%|15.64%|0.648|-15.73%|1153.17%|69|6.92%|
|18|Monthly|63/126/252|20/100|125.72%|11.57%|15.93%|0.642|-18.44%|1029.28%|62|5.16%|
|19|Monthly|5/10/20|20/200|108.65%|10.40%|14.00%|0.633|-15.73%|1696.37%|77|10.67%|
|20|Weekly|63/126/252|100/200|119.57%|11.16%|15.83%|0.621|-16.10%|1685.49%|137|8.64%|
|21|Monthly|5/10/20|20/100|104.49%|10.10%|13.99%|0.615|-20.27%|1695.87%|77|9.83%|
|22|Monthly|5/10/20|20/50|106.61%|10.25%|15.08%|0.590|-20.13%|1796.48%|78|11.05%|
|23|Monthly|5/10/20|50/200|99.06%|9.70%|14.04%|0.587|-15.73%|1677.28%|75|10.48%|
|24|Daily|63/126/252|20/100|110.24%|10.51%|15.89%|0.583|-19.70%|4326.22%|335|20.99%|
|25|Monthly|63/126/252|50/100|107.19%|10.29%|15.96%|0.568|-15.73%|952.26%|58|4.94%|
|26|Weekly|21/42/63|100/200|100.33%|9.79%|15.27%|0.557|-17.62%|2547.70%|202|14.09%|
|27|Monthly|5/10/20|50/100|88.94%|8.93%|13.84%|0.543|-17.86%|1591.44%|73|9.33%|
|28|Daily|63/126/252|50/100|99.54%|9.74%|15.84%|0.540|-18.78%|4323.02%|328|20.89%|
|29|Weekly|63/126/252|20/100|93.15%|9.26%|16.22%|0.504|-20.73%|1973.92%|152|8.99%|
|30|Daily|63/126/252|20/50|89.86%|9.00%|15.95%|0.495|-21.81%|5734.08%|362|27.55%|
|31|Weekly|21/42/63|50/100|84.85%|8.61%|15.49%|0.482|-20.49%|2596.65%|201|13.55%|
|32|Weekly|63/126/252|20/50|83.29%|8.49%|16.20%|0.461|-25.06%|2551.74%|156|11.31%|
|33|Daily|21/42/63|50/200|77.19%|8.00%|14.92%|0.456|-20.84%|5565.81%|527|28.16%|
|34|Monthly|5/10/20|100/200|74.21%|7.75%|14.26%|0.455|-21.04%|1651.13%|73|9.16%|
|35|Weekly|63/126/252|50/100|81.47%|8.34%|16.16%|0.453|-18.70%|1813.27%|144|8.58%|
|36|Weekly|21/42/63|20/100|78.55%|8.11%|15.91%|0.444|-19.69%|2688.62%|202|12.62%|
|37|Daily|21/42/63|20/200|71.34%|7.51%|15.27%|0.420|-20.84%|5757.08%|539|27.24%|
|38|Daily|21/42/63|100/200|61.46%|6.65%|15.01%|0.371|-20.84%|5749.62%|516|28.30%|
|39|Weekly|21/42/63|20/50|58.15%|6.36%|16.06%|0.340|-27.50%|3208.22%|204|14.39%|
|40|Daily|21/42/63|50/100|49.19%|5.53%|15.27%|0.298|-24.97%|6191.13%|513|28.94%|
|41|Daily|21/42/63|20/100|48.57%|5.47%|15.61%|0.291|-22.58%|6321.74%|527|28.06%|
|42|Daily|21/42/63|20/50|39.90%|4.62%|15.84%|0.238|-23.52%|7505.69%|519|32.59%|
|43|Weekly|5/10/20|50/200|27.64%|3.34%|13.62%|0.162|-19.39%|4923.57%|302|22.19%|
|44|Weekly|5/10/20|100/200|25.63%|3.12%|13.71%|0.146|-19.39%|4786.11%|294|21.20%|
|45|Weekly|5/10/20|20/200|19.64%|2.44%|13.67%|0.098|-19.39%|5016.55%|308|21.44%|
|46|Weekly|5/10/20|20/50|17.44%|2.19%|14.83%|0.085|-20.26%|5381.63%|297|21.44%|
|47|Weekly|5/10/20|50/100|17.90%|2.24%|13.85%|0.085|-19.80%|4994.29%|294|21.80%|
|48|Weekly|5/10/20|20/100|14.35%|1.82%|14.35%|0.058|-19.42%|5122.41%|302|19.77%|
|49|Daily|5/10/20|50/200|-4.67%|-0.64%|13.37%|-0.131|-18.64%|12036.15%|984|45.66%|
|50|Daily|5/10/20|100/200|-6.57%|-0.91%|13.52%|-0.148|-21.53%|11891.56%|953|45.68%|
|51|Daily|5/10/20|50/100|-10.43%|-1.47%|13.63%|-0.187|-26.19%|12600.29%|944|47.09%|
|52|Daily|5/10/20|20/200|-11.03%|-1.56%|13.77%|-0.190|-22.69%|12107.35%|992|42.74%|
|53|Daily|5/10/20|20/100|-13.02%|-1.86%|14.16%|-0.203|-25.11%|12562.55%|970|43.64%|
|54|Daily|5/10/20|20/50|-18.66%|-2.74%|14.58%|-0.255|-30.59%|13080.20%|915|44.28%|
