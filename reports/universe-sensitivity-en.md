# ETF Universe Sensitivity

[Research index](experiments-en.md) · [Chinese edition](universe-sensitivity.md)

> Historical research record. The parameter variants are experimental controls. The public entry point uses the current 20-session volatility estimate and 10-percentage-point buffer.

**Expanding the universe did not improve the original monthly strategy in this sample.** Industry ETFs added momentum opportunities and increased overlapping exposures. Broad-market and style ETFs improved the expanded universe on some measures. The original 11-sector universe still led in full-period net return and Sharpe.

## Common-period comparison

All three groups use 1,874 sessions and 90 month-end targets from **2019-07-01 to 2026-12-11**, with 5 bps of trading cost per side. Each uses the original market filter, positive-momentum top-three selection, inverse-volatility weighting, a 50% target cap, a 5-percentage-point buffer, and next-session close fills. Only the eligible equity universe changes.

| Metric | A · Original sectors | B · Industry expansion | C · Broad expansion |
|---|---:|---:|---:|
| Equity ETF count | 11 | 17 | 24 |
| Cumulative net return | **178.67%** | 66.69% | 80.75% |
| CAGR | **14.78%** | 7.11% | 8.29% |
| Annualized volatility | **16.04%** | 19.88% | 20.10% |
| Sharpe Ratio | **0.815** | 0.344 | 0.397 |
| Max drawdown | **−15.73%** | −27.84% | −27.90% |
| Annualized two-way turnover | **826.60%** | 1,047.15% | 1,019.25% |
| Cumulative fees / initial NAV | **5.40%** | 5.45% | 5.52% |
| Trade days | **57** | 66 | 61 |

All three groups share SHY, TLT, and GLD as defensive assets, excluded from the universe counts. SPY is investable only in C. The cumulative cost metric divides total simulated fees by initial NAV. Two-way turnover uses each day's trading notional relative to NAV on that day. Group A reproduces the original month-end weights, daily ledger, returns, Sharpe, and drawdown.

## Full list of eligible ETFs

A contains the first 11 rows. B adds the next 6 funds. C adds the final 7. Names follow the issuers' current or commonly used fund names. The study uses actual fund prices.

| Added in | Ticker | Fund name | Category |
|---|---|---|---|
| A | XLK | Technology Select Sector SPDR ETF | Information technology |
| A | XLV | Health Care Select Sector SPDR ETF | Health care |
| A | XLF | Financial Select Sector SPDR ETF | Financials |
| A | XLE | Energy Select Sector SPDR ETF | Energy |
| A | XLY | Consumer Discretionary Select Sector SPDR ETF | Consumer discretionary |
| A | XLP | Consumer Staples Select Sector SPDR ETF | Consumer staples |
| A | XLI | Industrial Select Sector SPDR ETF | Industrials |
| A | XLB | Materials Select Sector SPDR ETF | Materials |
| A | XLRE | Real Estate Select Sector SPDR ETF | Real estate |
| A | XLU | Utilities Select Sector SPDR ETF | Utilities |
| A | XLC | Communication Services Select Sector SPDR ETF | Communication services |
| B | XSD | State Street SPDR S&P Semiconductor ETF | Semiconductors |
| B | XBI | State Street SPDR S&P Biotech ETF | Biotechnology |
| B | KBE | State Street SPDR S&P Bank ETF | Banks |
| B | KIE | State Street SPDR S&P Insurance ETF | Insurance |
| B | XSW | State Street SPDR S&P Software & Services ETF | Software and services |
| B | REZ | iShares Residential and Multisector Real Estate ETF | U.S. residential, health care, and self-storage real estate |
| C | SPY | State Street SPDR S&P 500 ETF Trust | U.S. broad market / large cap |
| C | MDY | State Street SPDR S&P MidCap 400 ETF Trust | U.S. mid cap |
| C | IWM | iShares Russell 2000 ETF | U.S. small cap |
| C | VUG | Vanguard Morningstar Growth ETF | U.S. large-cap growth |
| C | VTV | Vanguard Morningstar Value ETF | U.S. large-cap value |
| C | USMV | iShares MSCI USA Min Vol Factor ETF | U.S. minimum volatility |
| C | QUAL | iShares MSCI USA Quality Factor ETF | U.S. quality |

[State Street sector ETFs](https://www.ssga.com/us/en/individual/capabilities/equities/sector-investing/select-sector-etfs) · [State Street industry ETFs](https://www.ssga.com/us/en/institutional/capabilities/equities/sector-investing/sector-and-industry-etfs) · [REZ](https://www.ishares.com/us/products/239545/ishares-residential-and-multisector-real-estate-etf) · [SPY](https://www.ssga.com/us/en/intermediary/capabilities/spdr-core-equity-etfs/spy-sp-500) · [MDY](https://www.ssga.com/us/en/institutional/etfs/state-street-spdr-sp-midcap-400-etf-trust-mdy) · [IWM](https://www.ishares.com/us/products/239710/ishares-russell-2000-etf) · [VUG](https://advisors.vanguard.com/investments/products/vug/vanguard-morningstar-growth-etf) · [VTV](https://advisors.vanguard.com/investments/products/vtv/vanguard-value-etf) · [USMV](https://www.ishares.com/us/products/239695/ishares-msci-usa-value-factor-etf) · [QUAL](https://www.ishares.com/us/products/256101/ishares-msci-usa-quality-factor-etf-qual)

Before reviewing strategy results, the study selected one established U.S. equity index ETF per predefined category, excluding international exposures and leveraged, inverse, or single-stock ETFs. Estimated daily dollar volume was closing price times volume. The median over the 60 sessions before the backtest had to reach **USD 1 million**. All 13 passed. The two lowest were REZ at about USD 1.73 million and XSW at about USD 2.79 million. The screen applied to the fixed list without searching peer funds, ranking historical returns, or swapping funds afterward.

The original pool, defensive assets, and SPY use the archived snapshot. New funds use separately downloaded Yahoo adjusted histories for the same dates, with each trading session checked. All three groups use the archived SPY as the market filter, and C uses it for SPY holding returns as well. Eligibility begins after 253 consecutive valid closes, covering 252 sessions for momentum and 60 for volatility. There is no pre-listing backfill. All added funds were trading at the snapshot start and had enough history at the first signal. The list was constructed retrospectively from surviving funds. Missing records of withdrawn, merged, and liquidated ETFs leave survivorship bias.

## Findings

1. **Industry ETFs entered actual simulated targets.** B selected a new industry ETF in **62 of 90** month-end targets. XSD appeared **42** times and XBI **22** times. Average closing equity exposure was **75.89%** in B and **75.76%** in A. B took more volatility, drawdown, and turnover without improving risk-adjusted returns.
2. **C's additions primarily mattered through one style exposure.** VUG was the only one of the seven additions with a positive target weight. It was selected **16** times and averaged **6.62%** of NAV over the full sample. C had slightly higher CAGR and Sharpe and lower turnover than B, with similar drawdown. The other six never entered the portfolio, so the study cannot judge their individual value.
3. **Adding tickers can increase concentrated exposure.** B held XLK and XSD together for about **484 days**. They averaged **62.50%** of NAV on those days and had a full-period adjusted daily return correlation of about **0.872**. C held XLK and VUG together for **292 days**, at an average **70.22%** of NAV and about **0.959** daily return correlation. These are proxies based on co-holdings and return correlations. Historical constituent-level overlap was not available. With a fixed top three, maximum selection rates fell from **27.3% to 17.6% to 12.5%**. The results therefore reflect both broader coverage and stricter relative selection. The 50% cap only governs individual targets. It does not stop weight drift or cap combined exposure to correlated names.

### Market periods

| Period and metric | A | B | C |
|---|---:|---:|---:|
| 2019–2022 Sharpe | 0.732 | 0.356 | 0.334 |
| 2023 through snapshot end, Sharpe | 0.905 | 0.334 | 0.457 |
| 2020 pandemic shock and early rebound, cumulative net return | +0.90% | −0.59% | −0.59% |
| 2022 cumulative net return | −7.30% | −14.58% | −14.58% |
| 2023–2024 Sharpe | 0.950 | 0.472 | 0.718 |

A led in Sharpe in both historical splits. C was slightly weaker than B in the earlier period and stronger in the later one. The results favor retaining the original 11-sector baseline and treating the expanded universes as research controls. A had lower turnover and fewer overlapping exposures, while missing most industry-specific opportunities. With a fixed top three, a broader list may displace original sectors and duplicate risk. Test persistence on future prices after freezing the candidate list and rules.

## Reproduction

> The original experiment scripts, price snapshots, and daily results remain in the local research archive. The public repository reproduces the current configuration with `python backtest.py`.

```powershell
python universe.py
python -m unittest -q
```

The SHA-256 of `data_cache/prices.csv` is `9921d4ebd5c9f73150e5a5817cbaf8eb1a0282d8df8f4adbeebb2c43cf27e6e6`. The additions use `data_cache/universe/new-prices.csv` with SHA-256 `d1c05e367f7829f0f357a9665937c2fc328bf1a8daf97db215cfc0ac3fe5aa2b`. The same directory contains metrics, liquidity, holdings, overlap diagnostics, and equity. A full repeat yielded five byte-identical outputs and passed 18 tests.
