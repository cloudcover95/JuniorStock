#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
# Copyright (c) 2026 JuniorCloud LLC (cloudcover95).
"""ProfitOracle tracking tests: synthetic labelled, deterministic."""
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "engine"))

from engine.profit_oracle_tracking import (  # noqa: E402
    PaperLedger, consensus_fields, inference_record, score_outcomes,
    verify_chain)

import math as _math
UP = [100.0 * _math.exp(0.0004 * i * i) for i in range(30)]  # synthetic accelerating
FLAT = [100.0] * 30                                 # synthetic ghosting
SHORT = [100.0, 101.0]                              # synthetic insufficient


class TestConsensus(unittest.TestCase):
    def test_described_agreement_no_advice(self):
        c = consensus_fields(UP)
        self.assertEqual(c["status"], "described")
        self.assertEqual(c["direction_trit"], 1)
        self.assertTrue(c["agreement"]["momentum"]["all_met"])
        self.assertNotIn("call", str(c).lower().replace("recall", ""))

    def test_abstains(self):
        self.assertEqual(consensus_fields(SHORT)["reason"],
                         "insufficient history")
        self.assertEqual(consensus_fields(FLAT)["reason"], "ghosting")


class TestPaperLedger(unittest.TestCase):
    def test_caps_and_kill_switch(self):
        led = PaperLedger()
        self.assertTrue(led.record("AAPL", 250.0)["accepted"])
        self.assertFalse(led.record("AAPL", 250.01)["accepted"])
        self.assertFalse(led.record("AAPL", float("nan"))["accepted"])
        for _ in range(3):
            self.assertTrue(led.record("MSFT", 250.0)["accepted"])
        self.assertFalse(led.record("MSFT", 1.0)["accepted"])  # aggregate
        self.assertFalse(PaperLedger(kill_switch=True)
                         .record("AAPL", 1.0)["accepted"])
        self.assertTrue(all(not e["executed"] for e in led.entries))


class TestRecordsAndScoring(unittest.TestCase):
    def test_chain_and_tamper(self):
        r1 = inference_record("AAPL", UP, "synthetic", "2026-12-31T00:00:00Z")
        r2 = inference_record("MSFT", FLAT, "synthetic",
                              "2026-12-31T00:00:00Z",
                              prev_close=r1["close_256"])
        self.assertTrue(verify_chain([r1, r2])["ok"])
        r2["direction_trit"] = 1
        self.assertEqual(verify_chain([r1, r2])["first_bad"], 1)

    def test_scoring_denominators(self):
        recs = [inference_record("AAPL", UP, "synthetic", "t"),
                inference_record("MSFT", FLAT, "synthetic", "t"),
                inference_record("NVDA", UP, "synthetic", "t")]
        s = score_outcomes(recs, {"AAPL": UP[-1] + 5.0, "NVDA": None})
        self.assertEqual((s["total"], s["abstained"], s["scored"],
                          s["hits"]), (3, 1, 1, 1))
        self.assertEqual(s["hit_rate"], 1.0)
        self.assertAlmostEqual(s["coverage"], 0.3333, places=4)


if __name__ == "__main__":
    unittest.main()
