"""Summarize research cycle results. No broker.
Protocol: goldend-osai-omega/1
"""
from __future__ import annotations

from typing import Any


def summarize(rows: list[dict[str, Any]]) -> dict[str, Any]:
    counts = {"PROPOSE_BUY": 0, "PROPOSE_SELL": 0, "HOLD": 0, "OTHER": 0}
    for row in rows:
        action = row.get("action", "OTHER")
        counts[action] = counts.get(action, 0) + 1
    return {
        "n": len(rows),
        "counts": counts,
        "paper": all(r.get("paper", True) for r in rows),
        "broker": any(r.get("broker", False) for r in rows),
        "submitted": any(r.get("submitted", False) for r in rows),
        "hardware_allowed": any(r.get("hardware_allowed", False) for r in rows),
        "protocol": "goldend-osai-omega/1",
        "model_pull": False,
    }
