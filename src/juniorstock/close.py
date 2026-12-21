"""Close a research cycle locally. No JuniorHome required.
Protocol: goldend-osai-omega/1
"""
from __future__ import annotations

import hashlib
import time
from typing import Any

from juniorstock.cycle import cycle
from juniorstock.ledger import append


def close(ticker: str, close_px: float, volume: float, score: float = 0.5, qty: float = 1.0, write: bool = True) -> dict[str, Any]:
    payload = cycle(ticker, close_px, volume, score=score, qty=qty)
    material = f"{payload.get('asset_id')}|{payload.get('action')}|{payload.get('sdk')}"
    receipt = hashlib.sha256(material.encode()).hexdigest()[:16]
    row = dict(payload)
    row["local_receipt"] = receipt
    row["closed_ts"] = time.time()
    row["needs_home"] = False
    row["paper"] = True
    row["broker"] = False
    if write:
        append(row)
    return row
