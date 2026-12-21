"""One research cycle. Pack + swarm entry + local gate + schema + liability + layer.
Protocol: goldend-osai-omega/1
"""
from __future__ import annotations

from typing import Any

from juniorstock.core.trit_pack import pack_telemetry
from juniorstock.engines.swarm.entry import process
from juniorstock.layers import select
from juniorstock.liability import stamp
from juniorstock.schema import validate
from juniorstock.version import __version__


def cycle(ticker: str, close: float, volume: float, score: float = 0.5, qty: float = 1.0) -> dict[str, Any]:
    raw = {"close": close, "volume": volume}
    payload = process(ticker, raw, consensus_score=score, qty=qty)
    payload["pack_check"] = pack_telemetry(close, volume)
    payload["cycle"] = True
    payload["sdk"] = __version__
    payload["layer"] = select("L1")
    payload["hid_on_equity"] = False
    payload = stamp(payload)
    payload["schema_issues"] = validate(payload)
    return payload
