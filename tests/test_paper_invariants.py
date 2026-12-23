"""Pure-Python paper-mode invariant tests for JuniorStock.

Protocol: goldend-osai-omega/1
Paper mode only: no broker, no credentials, no RH_LIVE, no live order submission.
All synthetic series are explicitly labeled SIMULATED.
"""
from __future__ import annotations

import os
import unittest


def _paper_account_step(cash: float, shares: int, price: float, side: str, qty: int) -> dict:
    """Deterministic paper-mode fill simulator (SIMULATED, never touches any broker)."""
    if qty <= 0 or price <= 0:
        raise ValueError("qty and price must be positive")
    if side == "BUY":
        cost = price * qty
        if cost > cash:
            raise ValueError("insufficient paper cash")
        return {"mode": "paper", "data_label": "SIMULATED", "cash": round(cash - cost, 4), "shares": shares + qty}
    if side == "SELL":
        if qty > shares:
            raise ValueError("insufficient paper shares")
        return {"mode": "paper", "data_label": "SIMULATED", "cash": round(cash + price * qty, 4), "shares": shares - qty}
    raise ValueError(f"unsupported side: {side}")


class JuniorStockPaperInvariantTests(unittest.TestCase):
    def test_paper_mode_defaults_no_live_broker(self):
        self.assertNotEqual(os.environ.get("RH_LIVE", "0"), "1")
        st = _paper_account_step(cash=10000.0, shares=0, price=100.0, side="BUY", qty=10)
        self.assertEqual(st["mode"], "paper")
        self.assertEqual(st["data_label"], "SIMULATED")
        self.assertEqual(st["cash"], 9000.0)
        self.assertEqual(st["shares"], 10)

    def test_paper_account_roundtrip_and_risk_guards(self):
        st1 = _paper_account_step(cash=1000.0, shares=0, price=50.0, side="BUY", qty=4)
        st2 = _paper_account_step(cash=st1["cash"], shares=st1["shares"], price=55.0, side="SELL", qty=4)
        self.assertEqual(st2["shares"], 0)
        self.assertAlmostEqual(st2["cash"], 1020.0, places=4)
        with self.assertRaises(ValueError):
            _paper_account_step(cash=100.0, shares=0, price=50.0, side="BUY", qty=5)
        with self.assertRaises(ValueError):
            _paper_account_step(cash=100.0, shares=1, price=50.0, side="SELL", qty=2)


if __name__ == "__main__":
    unittest.main()
