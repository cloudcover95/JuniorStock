#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Copyright (c) 2026 JuniorCloud LLC (cloudcover95).
# Protocol: goldend-osai-omega/1
"""SovereignEngine: kinematic fields from real daily closes.

Primary home: JuniorStock (slot10). JuniorHome markets page is the
package sync of this surface. Computed, never simulated: fields
derive from operator-fetched free delayed Stooq daily history
(stooq.com/q/d/l/?s=aapl.us&i=d, no key, no account).

Definitions (deterministic):
- velocity: mean daily log return, last 5 sessions (%/day)
- acceleration: velocity(last5) - velocity(prior5) (%/day)
- zscore: (close - mean20) / sd20
- mesh_fold: sd(daily log returns,20) / efficiency, where
  efficiency = |net log move| / sum|daily log moves|; high fold =
  path churns without progress (topological stress)
- phase: octant of atan2(acceleration, velocity), 8-stage ontology
Fewer than 21 closes -> null fields, phase "insufficient history".
Paper only. Flags fetch/socket false for autonomous lanes; history
fetch is operator-initiated in the UI layer, never here.
"""
from __future__ import annotations

import csv
import io
import math
from typing import Any, Dict, List

PHASES = ["Bull Accel", "Early Recovery", "Stabilizing", "Late Bear",
          "Bear Accel", "Market Bottom", "Market Top", "Bear Onset"]
SECTORS = {
    "AAPL": "Technology", "MSFT": "Technology", "NVDA": "Technology",
    "GOOGL": "Technology", "META": "Technology", "AMD": "Technology",
    "AMZN": "Consumer", "TSLA": "Consumer", "HD": "Consumer",
    "JPM": "Financials", "BAC": "Financials", "GS": "Financials",
    "XOM": "Energy", "CVX": "Energy", "UNH": "Healthcare",
    "LLY": "Healthcare", "SPY": "Index", "QQQ": "Index",
    "GLD": "Commodity", "SLV": "Commodity", "BTC": "Crypto proxy",
}


def parse_stooq_history(text: str) -> List[float]:
    closes: List[float] = []
    for row in csv.DictReader(io.StringIO(text)):
        raw = (row.get("Close") or "").strip()
        if raw in ("", "N/D"):
            continue
        try:
            v = float(raw)
        except ValueError:
            continue
        if math.isfinite(v) and v > 0:
            closes.append(v)
    return closes


def sovereign_fields(closes: List[float]) -> Dict[str, Any]:
    if len(closes) < 21:
        return {"velocity_pct_day": None, "acceleration_pct_day": None,
                "zscore": None, "mesh_fold": None,
                "phase": "insufficient history",
                "history_sessions": len(closes)}
    rets = [math.log(closes[i] / closes[i - 1])
            for i in range(1, len(closes))]
    vel = sum(rets[-5:]) / 5.0
    accel = vel - sum(rets[-10:-5]) / 5.0
    window = closes[-20:]
    mean = sum(window) / 20.0
    sd = math.sqrt(sum((c - mean) ** 2 for c in window) / 20.0)
    z = (closes[-1] - mean) / sd if sd > 0 else 0.0
    r20 = rets[-20:]
    rmean = sum(r20) / 20.0
    rsd = math.sqrt(sum((r - rmean) ** 2 for r in r20) / 20.0)
    path = sum(abs(r) for r in r20)
    efficiency = abs(sum(r20)) / path if path > 0 else 0.0
    fold = rsd / max(efficiency, 1e-9) if rsd > 0 else 0.0
    octant = int((math.atan2(accel, vel) % (2 * math.pi))
                 / (math.pi / 4.0)) % 8
    return {"velocity_pct_day": round(vel * 100.0, 4),
            "acceleration_pct_day": round(accel * 100.0, 4),
            "zscore": round(z, 4), "mesh_fold": round(fold, 6),
            "phase": PHASES[octant], "history_sessions": len(closes)}


def sector_of(symbol: str) -> str:
    return SECTORS.get(symbol.upper(), "Unclassified")


def treemap_rows(tiles: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """Treemap input from computed tiles: area weight = 1+|z|,
    grouped by sector. Tiles without fields are excluded, never
    given invented weight."""
    rows = []
    for t in tiles:
        if t.get("zscore") is None:
            continue
        rows.append({"symbol": t["symbol"],
                     "sector": sector_of(t["symbol"]),
                     "weight": round(1.0 + abs(t["zscore"]), 4),
                     "phase": t.get("phase"),
                     "velocity_pct_day": t.get("velocity_pct_day")})
    return sorted(rows, key=lambda r: (r["sector"], -r["weight"]))
