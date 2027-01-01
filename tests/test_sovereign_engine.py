#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from engine.sovereign_engine import (  # noqa: E402
    PHASES, parse_stooq_history, sector_of, sovereign_fields,
    treemap_rows)


class TestSovereignEngine(unittest.TestCase):
    def test_fields_deterministic(self):
        f = sovereign_fields([100.0 * 1.01 ** i for i in range(30)])
        self.assertAlmostEqual(f["velocity_pct_day"], 0.9950, places=3)
        self.assertAlmostEqual(f["acceleration_pct_day"], 0.0, places=3)
        self.assertGreater(f["zscore"], 0)
        self.assertIn(f["phase"], PHASES)

    def test_down_and_short(self):
        f = sovereign_fields([100.0 * 0.99 ** i for i in range(30)])
        self.assertLess(f["velocity_pct_day"], 0)
        short = sovereign_fields([1.0, 2.0])
        self.assertIsNone(short["velocity_pct_day"])
        self.assertEqual(short["phase"], "insufficient history")

    def test_parse_history(self):
        text = ("Date,Open,High,Low,Close,Volume\n"
                "2026-12-30,1,1,1,10.5,1\n2026-12-31,1,1,1,N/D,1\n"
                "2027-01-01,1,1,1,11.0,1\n")
        self.assertEqual(parse_stooq_history(text), [10.5, 11.0])

    def test_treemap_rows_exclude_uncomputed(self):
        rows = treemap_rows([
            {"symbol": "AAPL", "zscore": 1.5, "phase": "Bull Accel",
             "velocity_pct_day": 0.5},
            {"symbol": "XXXX", "zscore": None, "phase": "no_data"}])
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["sector"], "Technology")
        self.assertEqual(rows[0]["weight"], 2.5)
        self.assertEqual(sector_of("ZZZZ"), "Unclassified")


if __name__ == "__main__":
    unittest.main()
