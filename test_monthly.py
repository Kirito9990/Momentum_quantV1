"""Run with python -m unittest. Uses only invented prices."""
import unittest
from decimal import Decimal
from types import SimpleNamespace

import numpy as np
import pandas as pd

from src.etf_momentum import config as c
from src.etf_momentum.data_loader import trading_calendar, validate_snapshot
from src.etf_momentum.sizing import estimate, parse_holdings
from src.etf_momentum.strategy import simulate, capped_inverse_volatility, targets


def market():
    cal = trading_calendar(pd.Timestamp("2019-08-30"))
    dates = cal[cal <= "2019-08-12"]
    prices = pd.DataFrame({s: np.linspace(100., 110., len(dates)) for s in c.MONTHLY_ETFS}, index=dates)
    return SimpleNamespace(calendar=cal, adjusted=prices)


class MonthlyTests(unittest.TestCase):
    def test_month_end_only_and_stable_ties(self):
        w = targets(market())
        self.assertEqual(str(w.index[-1].date()), "2019-07-31")
        np.testing.assert_allclose(w.iloc[-1, :3], [1 / 3] * 3)
        np.testing.assert_allclose(w.sum(axis=1), 1.)

    def test_no_future_signal_or_midmonth_exit(self):
        snap = market()
        w = targets(snap)
        snap.adjusted.loc["2019-07-10":"2019-07-15", ["XLK", "SPY"]] = 30.
        after = targets(snap)
        pd.testing.assert_frame_equal(w.loc[:"2019-06-28"], after.loc[:"2019-06-28"])
        ledger = simulate(snap, after)
        self.assertGreater(ledger.turnover.iloc[0], 0)
        self.assertTrue(ledger.turnover.loc["2019-07-02":"2019-07-31"].eq(0).all())
        self.assertLess(ledger.Momentum.loc["2019-07-10"], 0.85)

    def test_next_close_not_signal_close(self):
        snap = market()
        w = targets(snap)
        w.loc["2019-07-31"] = 0.
        w.loc["2019-07-31", "SHY"] = 1.
        result = simulate(snap, w)
        self.assertEqual(result.turnover.loc["2019-07-31"], 0)
        self.assertGreater(result.turnover.loc["2019-08-01"], 1.9)

    def test_monthly_defense_and_fallback(self):
        snap = market()
        snap.adjusted["SPY"] = 100.
        self.assertEqual(targets(snap).iloc[-1].TLT, 1.)
        snap.adjusted[["TLT", "GLD"]] = 100.
        self.assertEqual(targets(snap).iloc[-1].SHY, 1.)

    def test_cap(self):
        w = capped_inverse_volatility(pd.Series([.01, .10, .10]), .50)
        np.testing.assert_allclose(w, [.5, .25, .25])

    def test_cash_and_shares(self):
        self.assertEqual(estimate(pd.Series({"XLK": 1.}), {"XLK": 100.}, Decimal(10000), {}), {"XLK": 97})
        self.assertEqual(estimate(pd.Series({"XLK": 1.}), {"XLK": 100.}, Decimal(0), {"XLK": 10}), {})
        with self.assertRaises(ValueError):
            parse_holdings("XLK:1,XLK:2")

    def test_reject_incomplete_prices(self):
        snap = market()
        frame = snap.adjusted.copy()
        for ticker in c.MONTHLY_ETFS:
            frame["close_" + ticker] = 100.
        validate_snapshot(frame, frame.index[-1])
        with self.assertRaises(ValueError):
            validate_snapshot(frame.drop(frame.index[-2]), frame.index[-1])


if __name__ == "__main__":
    unittest.main()
