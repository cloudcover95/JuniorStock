"""Batch research cycles. No broker.
Protocol: goldend-osai-omega/1
"""
from __future__ import annotations

from typing import Any

from juniorstock.cycle import cycle
from juniorstock.ledger import append


def run_batch(rows: list[dict[str, Any]], write: bool = True) -> list[dict[str, Any]]:
    """rows: {ticker, close, volume, score?, qty?}"""
    out = []
    for row in rows:
        result = cycle(
            str(row["ticker"]),
            float(row["close"]),
            float(row.get("volume", 0.0)),
            score=float(row.get("score", 0.5)),
            qty=float(row.get("qty", 1.0)),
        )
        if write:
            append(result)
        out.append(result)
    return out


def schema_ok(rows: list[dict[str, Any]]) -> bool:
    return all(not row.get("schema_issues") for row in rows)
