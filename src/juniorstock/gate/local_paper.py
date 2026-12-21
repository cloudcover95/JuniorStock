"""Local paper-gate mirror. No broker. No Home import required.
Protocol: goldend-osai-omega/1

Home privilege-split remains the canonical gate. This mirror lets
JuniorStock reject bad intents before handoff.
"""
from __future__ import annotations

from typing import Any


def normalize_side(side: str) -> str:
    s = side.strip().lower()
    if s in ("buy", "b", "long"):
        return "buy"
    if s in ("sell", "s", "short"):
        return "sell"
    raise ValueError(f"invalid_side:{side}")


def evaluate(ticker: str, side: str, qty: float, limit_price: float) -> dict[str, Any]:
    try:
        side_n = normalize_side(side)
    except ValueError as e:
        return {"pass": False, "reason": str(e), "paper": True}
    if qty <= 0 or limit_price <= 0:
        return {"pass": False, "reason": "invalid_qty_or_price", "paper": True}
    return {
        "pass": True,
        "reason": "ok",
        "paper": True,
        "ticker": ticker,
        "side": side_n,
        "qty": qty,
        "limit_price": limit_price,
        "protocol": "goldend-osai-omega/1",
        "model_pull": False,
        "broker": False,
    }
