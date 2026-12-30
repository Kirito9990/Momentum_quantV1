"""Check that manual signals, whole-share sizing, and replay use the active profile."""
import contextlib
import io
import unittest
from unittest.mock import patch

import backtest
import momentum
from src.etf_momentum import config as cfg
from test_monthly import market


class ActiveProfileTests(unittest.TestCase):
    def test_manual_entry_uses_active_profile(self):
        snap = market()
        snap.latest_close = snap.adjusted.iloc[-1]
        with (
            contextlib.redirect_stdout(io.StringIO()),
            patch("sys.argv", ["momentum.py", "--snapshot", "history.csv", "--shares", "--backtest"]),
            patch("builtins.input", side_effect=["100000", ""]),
            patch.object(momentum, "read_cached_snapshot", return_value=snap),
            patch.object(momentum, "targets", wraps=momentum.targets) as signal,
            patch.object(momentum, "estimate", wraps=momentum.estimate) as sizing,
            patch.object(backtest, "simulate", wraps=backtest.simulate) as fills,
        ):
            momentum.main()
        self.assertEqual(signal.call_args.kwargs["vol_window"], cfg.ACTIVE_VOL_WINDOW)
        self.assertEqual(sizing.call_args.kwargs["buffer"], cfg.ACTIVE_BUFFER)
        self.assertEqual(fills.call_args_list[0].kwargs["buffer"], cfg.ACTIVE_BUFFER)
        self.assertEqual(fills.call_args_list[1].kwargs["buffer"], 0.)
