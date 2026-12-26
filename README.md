# U.S. Sector ETF Momentum

A quantitative research project on long-only U.S. sector rotation, developed for the FundConnectHK simulated trading competition. The study asks whether faster signal checks or added risk controls improve historical performance after transaction costs.

**The full-period evidence supports keeping the monthly baseline.** It had a higher net Sharpe than the faster variants at 5 basis points per side, with markedly fewer trade days. Daily and weekly checks led in the later historical segment, so the result depends on the period.

## Strategy

1. Rank 11 sector ETFs by the mean of their 63-, 126-, and 252-session adjusted-price returns.
2. Select the top three when SPY's close and 50-session moving average both exceed its 200-session moving average. Allocate using inverse 60-session volatility, capped at 50% per sector, then redirect weights assigned to nonpositive momentum.
3. Allocate residual weight to eligible TLT or GLD, with SHY as fallback. At a completed month-end close, a weight gap above five percentage points qualifies for a trade at the next session's close.

## Historical results

The common window spans **July 1, 2019 to December 11, 2026**, covering 1,874 trading sessions. The table shows **historical simulated** performance net of **5 bps per side**. Sharpe uses a 2% annual reference rate.

| Strategy | CAGR | Annualized volatility | Sharpe | Max drawdown |
|---|---:|---:|---:|---:|
| Monthly momentum | **14.78%** | 16.04% | **0.815** | −15.73% |
| SPY buy and hold | 13.99% | 19.69% | 0.662 | −33.72% |
| Monthly equal-weight sectors | 12.20% | 18.34% | 0.611 | −36.17% |
| Simple 126-session momentum | 10.43% | 19.41% | 0.506 | −29.08% |
| 70% SPY / 30% SHY | 10.55% | 13.58% | 0.659 | −23.62% |

[Full research report (Chinese)](reports/research.md) · [Net equity and drawdown chart](reports/equity-drawdown.png) · [Aggregate results CSV](reports/summary.csv)

![Net equity and drawdowns for monthly momentum and three benchmarks](reports/equity-drawdown.png)

## Rebalancing and trading costs

| Signal check | Trade days at 5 bps | Sharpe at 5 bps | CAGR at 0 bps | CAGR at 5 bps | CAGR at 10 bps | CAGR at 20 bps |
|---|---:|---:|---:|---:|---:|---:|
| Daily | 319 | 0.742 | 15.15% | 13.15% | 11.15% | 7.32% |
| Weekly | 138 | 0.788 | 14.92% | 14.01% | 13.12% | 11.54% |
| Biweekly | 100 | 0.525 | 10.15% | 9.50% | 8.84% | 7.56% |
| Monthly | **57** | **0.815** | 15.25% | 14.78% | 14.31% | 13.37% |

Daily checking had a slightly higher full-period Sharpe at zero cost, 0.854 versus 0.840. Applying 5 bps per side reversed the ranking. The comparison holds the signal, allocation, and execution rules fixed across frequencies.

## Ablation findings

- Removing the SPY entry gate widened maximum drawdown from **−15.73% to −30.46%**.
- Using 126-session momentum alone reduced CAGR from **14.78% to 7.61%** in this window.
- Equal weighting and inverse-volatility weighting gave similar full-period results. Using SHY for all defensive exposure lowered drawdown slightly and reduced CAGR to 11.21%.
- The positive-momentum filter did not change the 90 monthly targets in this snapshot. The buffer had a modest effect on trading costs.

## Limits

The fixed ETF universe and different market exposures affect benchmark comparisons. The model uses fractional shares and next-close execution, with no broker fill or market-impact validation. Both historical segments had already been examined. **Independent out-of-sample validation** requires new observations after the rules are frozen.

## Reproduce locally

Use Python 3.12. Install dependencies in a virtual environment, then run the offline tests.

```sh
python -m pip install -r requirements.txt
python -m unittest -q
```

```sh
# Build a fresh, local Yahoo Finance snapshot and inspect the monthly signal.
python momentum.py --backtest

# Run the study with a locally saved, validated snapshot.
python research.py --snapshot data_cache/prices.csv

# Optionally regenerate the equity and drawdown chart.
python research.py --snapshot data_cache/prices.csv --figure reports/equity-drawdown.png
```

The chart and CSV are derived research outputs. The raw price snapshot stays local. The report records the original snapshot's end date and SHA-256. A fresh download may have a different cutoff and revised vendor data, so it can reproduce the method with different numbers. [Original baseline verification](reports/verification.md)
