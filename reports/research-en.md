# Monthly U.S. Sector ETF Momentum

[Research index](experiments-en.md) · [Chinese edition](research.md)

This study asks whether cross-sector momentum can deliver competitive returns and drawdowns after simulated trading costs. The repository presents a fixed monthly configuration. SPY buy-and-hold provides a same-period market comparison with different risk exposure.

## Strategy rules

1. Compute the average of the 63-, 126-, and 252-session simple returns from adjusted closes for 11 sector ETFs. Take the top three when SPY's close and SMA50 both strictly exceed SMA200. Break ties by the fixed universe order.
2. Estimate volatility with the sample standard deviation of 20 available daily returns. Normalize inverse-volatility weights and redistribute any excess above the 50% cap. Then drop names with nonpositive momentum. Allocate the remainder to the eligible TLT or GLD with the highest positive momentum, using SHY as the fallback. In defense, TLT and GLD must also exceed their own SMA200.
3. At the completed month-end, record trade directions only when the target gap exceeds 10 percentage points. Mark prior holdings to the next trading day's close before simulating fills. The fractional-share backtest charges fees on gross traded notional and caps buys by available cash. Whole-share estimates for manual use take unadjusted prices, a 0.5% reserve, and a 2% price buffer.

## Findings

The 54-configuration study compared three rebalancing frequencies, three momentum horizon sets, and six market-trend pairs. Fees had a larger effect at higher frequencies, and monthly checking gave better net results in most matched comparisons. Follow-ups tested volatility estimates, buffers, position count, weight caps, and the ETF universe. Expanding the universe increased exposure to correlated ETFs in the same portfolio. At a 20-session volatility window, widening the buffer reduced turnover while preserving similar returns. The sample informed parameter selection, so all reported returns and Sharpe ratios are historical simulations. [Full experiment log and reports](experiments-en.md)

## Results and reproduction

Across 1,874 evaluation sessions, net of 5 bps per side, the strategy recorded **15.57% CAGR**, **0.861 Sharpe**, **−15.73% maximum drawdown**, **823.21% annualized two-way turnover**, and **64 trade days**. Sharpe assumes 252 sessions and a 2% annual reference rate. Drawdown is measured from the running peak of closing NAV.

[Equity and drawdown chart](equity-drawdown.svg) · [Four cost scenarios in CSV](summary.csv)

~~~sh
python backtest.py --snapshot data_cache/prices.csv
python backtest.py --snapshot data_cache/prices.csv --figure reports/equity-drawdown.svg
~~~

The Yahoo Finance adjusted-price snapshot spans 2018-06-19 through 2026-12-11, with evaluation starting on 2019-07-01. Its SHA-256 is `9921d4ebd5c9f73150e5a5817cbaf8eb1a0282d8df8f4adbeebb2c43cf27e6e6`. Raw prices remain in the local archive. Fresh downloads can differ because of vendor changes or the date range.

Fixed sectors and surviving ETFs introduce selection bias. Fractional shares, close-price fills, and proportional fees make simplifying assumptions about quotes and settlement. Independent validation requires freezing the rules and observing future data the study has never used.
