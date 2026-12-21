"""One research cycle. Pack + swarm entry + local gate.
Protocol: goldend-osai-omega/1

No broker. No hardware.
"""
from __future__ import annotations

from typing import Any

from juniorstock.core.trit_pack import pack_telemetry
from juniorstock.engines.swarm.entry import process


def cycle(ticker: str, close: float, volume: float, score: float = 0.5, qty: float = 1.0) -> dict[str, Any]:
    raw = {"close": close, "volume": volume}
    payload = process(ticker, raw, consensus_score=score, qty=qty)
    payload["pack_check"] = pack_telemetry(close, volume)
    payload["cycle"] = True
    return payload
