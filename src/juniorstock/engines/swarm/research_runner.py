"""Swarm research runner.
Protocol: goldend-osai-omega/1

Produces a layer-1 research payload. Does not execute.
Home paper_gate_runtime and ingest_trit consume the result.
"""
from __future__ import annotations

from typing import Any

from juniorstock.core.signal_emit import research_signal
from juniorstock.engines.swarm.gate_patch import equity_hardware_allowed, research_action


def run_research(
    ticker: str,
    raw: dict,
    asset_type: str = "EQUITY",
    consensus_score: float = 0.5,
    qty: float = 1.0,
) -> dict[str, Any]:
    side = "buy" if research_action(consensus_score) == "PROPOSE_BUY" else "sell"
    if research_action(consensus_score) == "HOLD":
        side = "hold"
    payload = research_signal(ticker, asset_type, raw, side=side if side != "hold" else "buy", qty=qty)
    payload["consensus_score"] = consensus_score
    payload["action"] = research_action(consensus_score)
    payload["hardware_allowed"] = equity_hardware_allowed(asset_type, allow_hid=False)
    payload["handoff"] = {
        "paper_gate": "JuniorHome/kernel/train/paper_gate_runtime.py",
        "tritvec": "JuniorHome/kernel/stock/ingest_trit.py",
    }
    if payload["action"] == "HOLD":
        payload["side"] = "hold"
        payload["qty"] = 0.0
    return payload
