"""Emit a research signal as TradeIntent + trit pack.
Protocol: goldend-osai-omega/1

Layer 1 only. No broker keys. Optional tritvec insert happens on the Home side.
"""
from __future__ import annotations

from typing import Any

from juniorstock.core.trit_pack import pack_telemetry
from juniorstock.core.universal_asset import UniversalAssetNode


def research_signal(
    asset_id: str,
    asset_type: str,
    raw: dict,
    side: str = "buy",
    qty: float = 1.0,
) -> dict[str, Any]:
    node = UniversalAssetNode(asset_id, asset_type)
    vec = node.normalize_telemetry(raw)
    pack = pack_telemetry(vec[0], vec[1])
    return {
        "asset_id": asset_id,
        "asset_type": asset_type.upper(),
        "side": side.strip().lower(),
        "qty": qty,
        "telemetry": vec,
        "pack": pack,
        "layer": 1,
        "paper": True,
        "protocol": "goldend-osai-omega/1",
        "model_pull": False,
    }
