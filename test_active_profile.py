"""Check that the manual entry passes the same buffer to sizing and replay."""
import contextlib
import io
import unittest
from unittest.mock import patch

import momentum
from src.etf_momentum import config as cfg
from test_monthly import market


class ActiveProfileTests(unittest.TestCase):
    def test_manual_entry_selects_consistent_profile(self):
        snap = market()
        snap.latest_close = snap.adjusted.iloc[-1]
        for extra_args, window, buffer in [
            ([], cfg.ACTIVE_VOL_WINDOW, cfg.ACTIVE_BUFFER),
            (["--baseline"], cfg.VOL_WINDOW, cfg.BUFFER),
        ]:
            with self.subTest(profile=extra_args), contextlib.redirect_stdout(io.StringIO()), \
                    patch("sys.argv", ["momentum.py", "--snapshot", "history.csv", "--shares", "--backtest", *extra_args]), \
                    patch("builtins.input", side_effect=["100000", ""]), \
                    patch.object(momentum, "read_cached_snapshot", return_value=snap), \
                    patch.object(momentum, "targets", wraps=momentum.targets) as signal, \
                    patch.object(momentum, "estimate", wraps=momentum.estimate) as sizing, \
                    patch.object(momentum, "backtest", wraps=momentum.backtest) as replay:
                momentum.main()
                self.assertEqual(signal.call_args.kwargs["vol_window"], window)
                self.assertEqual(sizing.call_args.kwargs["buffer"], buffer)
                self.assertEqual(replay.call_args.kwargs["buffer"], buffer)
