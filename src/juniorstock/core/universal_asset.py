"""UniversalAssetNode — updated from April 2026 SDK.
Protocol: goldend-osai-omega/1

Normalizes WEB3 and EQUITY telemetry into a small float vector.
Does not route orders. Research / signal only.
"""
from __future__ import annotations

import time
from typing import Any


class UniversalAssetNode:
    def __init__(self, asset_id: str, asset_type: str) -> None:
        self.asset_id = asset_id
        self.asset_type = asset_type.upper()

    def normalize_telemetry(self, raw_data: dict[str, Any]) -> list[float]:
        if self.asset_type == "WEB3":
            price = float(raw_data.get("reserve_ratio", 0.0))
            volume = float(raw_data.get("liquidity_depth", 0.0))
        else:
            price = float(raw_data.get("close", 0.0))
            volume = float(raw_data.get("volume", 0.0))
        return [price, volume, time.time()]
