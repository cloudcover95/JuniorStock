"""Build the payload JuniorHome consume_research expects.
Protocol: goldend-osai-omega/1

JuniorStock researches. JuniorHome gates, records, and ticks.
This module does not call Home. It only shapes the handoff.
"""
from __future__ import annotations

from typing import Any

from juniorstock.cycle import cycle
from juniorstock.schema import validate


def to_home(ticker: str, close: float, volume: float, score: float = 0.5, qty: float = 1.0) -> dict[str, Any]:
    payload = cycle(ticker, close, volume, score=score, qty=qty)
    handoff = {
        "asset_id": payload.get("asset_id"),
        "asset_type": payload.get("asset_type", "EQUITY"),
        "action": payload.get("action"),
        "side": payload.get("side"),
        "qty": payload.get("qty"),
        "telemetry": payload.get("telemetry"),
        "pack": payload.get("pack"),
        "paper": True,
        "protocol": "goldend-osai-omega/1",
        "model_pull": False,
        "broker": False,
        "hardware_allowed": False,
        "sdk": payload.get("sdk"),
        "consumer": "JuniorHome/kernel/stock/consume_research.py",
    }
    handoff["schema_issues"] = validate(handoff)
    return handoff
