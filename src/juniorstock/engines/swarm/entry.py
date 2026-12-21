"""Swarm entry. Research only. Cannot reach hardware.
Protocol: goldend-osai-omega/1
"""
from __future__ import annotations

from typing import Any

from juniorstock.engines.swarm.research_runner import run_research
from juniorstock.gate.local_paper import evaluate


def process(ticker: str, raw: dict, consensus_score: float = 0.5, qty: float = 1.0) -> dict[str, Any]:
    payload = run_research(ticker, raw, asset_type="EQUITY", consensus_score=consensus_score, qty=qty)
    if payload["action"] == "HOLD" or payload["qty"] <= 0:
        payload["gate"] = {"pass": False, "reason": "hold", "paper": True}
        return payload
    price = float((payload.get("telemetry") or [0])[0] or 0)
    payload["gate"] = evaluate(ticker, payload["side"], payload["qty"], price)
    payload["hardware_allowed"] = False
    return payload
