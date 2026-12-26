"""Small deterministic checks for the research variants and ledger."""
import unittest

import numpy as np
import pandas as pd

from research import check_dates, fixed_targets
from src.etf_momentum.strategy import execute_buffered_rebalance, simulate, targets
from test_monthly import market


class ResearchTests(unittest.TestCase):
    def test_calendar_holiday_and_unfinished_periods(self):
        snap = market()
        # Independence Day was Thursday in 2019, so the week closed Friday.
        weekly = check_dates(snap, "Weekly")
        self.assertIn(pd.Timestamp("2019-07-05"), weekly)
        self.assertEqual(weekly[-1], pd.Timestamp("2019-08-09"))
        self.assertEqual(check_dates(snap, "Biweekly")[-1], pd.Timestamp("2019-08-09"))
        self.assertEqual(check_dates(snap, "Monthly")[-1], pd.Timestamp("2019-07-31"))
        # A Friday closure promotes Thursday to the final observed session.
        gun = snap.calendar.difference(pd.DatetimeIndex(["2019-07-05"]))
        snap.calendar = gun
        self.assertIn(pd.Timestamp("2019-07-03"), check_dates(snap, "Weekly"))
        self.assertNotIn(pd.Timestamp("2019-07-05"), check_dates(snap, "Weekly"))

    def test_future_perturbation_for_all_check_frequencies(self):
        for frequency in ("Daily", "Weekly", "Biweekly", "Monthly"):
            snap = market()
            dates = check_dates(snap, frequency)
            before = targets(snap, dates=dates)
            ledger = simulate(snap, before)
            snap.adjusted.loc["2019-08-02":, "XLK"] *= 2
            after = targets(snap, dates=dates)
            pd.testing.assert_frame_equal(before.loc[:"2019-08-01"], after.loc[:"2019-08-01"])
            pd.testing.assert_frame_equal(ledger.loc[:"2019-08-01"],
                                          simulate(snap, after).loc[:"2019-08-01"])

    def test_fill_follows_signal_and_fee_uses_executed_notional(self):
        snap = market()
        weights = fixed_targets(pd.DatetimeIndex(["2019-06-28", "2019-07-31"]),
                                {"XLK": 1., "SHY": 0.})
        weights.loc["2019-07-31"] = [0., 1.]
        rate = .002
        ledger = simulate(snap, weights, cost_rate=rate)
        self.assertAlmostEqual(ledger.iloc[0].Momentum, 1 / (1 + rate))
        self.assertAlmostEqual(ledger.iloc[0].fees, rate / (1 + rate))
        self.assertEqual(ledger.loc["2019-07-31", "SHY"], 0.)
        sell_value = ledger.loc["2019-07-31", "XLK"] * (
            snap.adjusted.loc["2019-08-01", "XLK"] / snap.adjusted.loc["2019-07-31", "XLK"]
        )
        bought = sell_value * (1 - rate) / (1 + rate)
        self.assertAlmostEqual(ledger.loc["2019-08-01", "SHY"], bought)
        self.assertAlmostEqual(ledger.loc["2019-08-01", "fees"], rate * (sell_value + bought))

    def test_no_reversal_after_execution_day_gap(self):
        current = np.array([.6, .4])
        result, _, turnover, fees = execute_buffered_rebalance(
            current, 0., np.array([.5, .5]), np.array([1., -1.]), .0005)
        np.testing.assert_allclose(result, current)
        self.assertEqual((turnover, fees), (0., 0.))
