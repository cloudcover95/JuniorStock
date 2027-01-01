#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
# Copyright (c) 2026 JuniorCloud LLC (cloudcover95).
# Protocol: goldend-osai-omega/1
"""SovereignEngine: kinematic fields from real daily closes.

Compliance: descriptive math only. No unique/personalized calls,
no buy/sell/tax advice, no ProfitOracle tax_strategy_call surface.
Paper gate only; predictions, if ledgered, are scored vs outcomes.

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
- trit: sign encoding of velocity/acceleration/zscore with deadband,
  plus last-20 daily-return trit vector packed I2_S (0->0, +1->1,
  -1->2, LSB first; display only, never a key or address)
- stellation: asset-graph pair filter; bound-prune pairs whose
  trit-count upper bound cannot reach the agreement threshold,
  exact-score survivors (pruned fraction labelled, never inverted)
- coral: polyp per asset (extended/retracted/dormant from velocity
  trit), skeleton sector strut graph (b0/b1), bleaching readout =
  deterministic weakest-first node loss, survivor velocity decay
  and fragmentation (analogue readout, not an accuracy claim)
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


def trit_sign(value: float, deadband: float) -> int:
    """Balanced-ternary sign: +1 above deadband, -1 below, else 0."""
    if value > deadband:
        return 1
    if value < -deadband:
        return -1
    return 0


_I2S = {0: 0, 1: 1, -1: 2}


def pack_i2s(trits: List[int]) -> str:
    """I2_S pack, LSB first, 4 trits/byte, hex display only."""
    out = bytearray()
    for i in range(0, len(trits), 4):
        byte = 0
        for j, t in enumerate(trits[i:i + 4]):
            byte |= _I2S[t] << (2 * j)
        out.append(byte)
    return out.hex()


def sovereign_fields(closes: List[float]) -> Dict[str, Any]:
    if len(closes) < 21:
        return {"velocity_pct_day": None, "acceleration_pct_day": None,
                "zscore": None, "mesh_fold": None,
                "phase": "insufficient history",
                "trit": None, "polyp": None,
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
    trit = {"velocity": trit_sign(vel, 0.0005),
            "acceleration": trit_sign(accel, 0.0005),
            "zscore": trit_sign(z, 0.25),
            "returns20": [trit_sign(r, 0.001) for r in r20]}
    trit["returns20_i2s"] = pack_i2s(trit["returns20"])
    polyp = ("extended" if trit["velocity"] > 0 else
             "retracted" if trit["velocity"] < 0 else "dormant")
    return {"velocity_pct_day": round(vel * 100.0, 4),
            "acceleration_pct_day": round(accel * 100.0, 4),
            "zscore": round(z, 4), "mesh_fold": round(fold, 6),
            "phase": PHASES[octant], "trit": trit, "polyp": polyp,
            "history_sessions": len(closes)}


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


def stellation_pairs(trit_vectors: Dict[str, List[int]],
                     threshold: float = 0.5) -> Dict[str, Any]:
    """Bound-prune asset pairs, exact-score survivors.

    Score = trit dot / n. Upper bound from sign counts alone:
    max dot <= min(pos_a,pos_b)+min(neg_a,neg_b)+min(zero_a,zero_b)
    counted with zero-zero agreement 0 in dot terms, so bound uses
    pos/neg matches only. Pairs whose bound/n < threshold are
    pruned without exact scoring; exact_vs_brute asserted in tests.
    Pruned fraction is pruned/all pairs, never a scan rate.
    """
    symbols = sorted(trit_vectors)
    counts = {s: (sum(1 for t in trit_vectors[s] if t > 0),
                  sum(1 for t in trit_vectors[s] if t < 0))
              for s in symbols}
    pairs = pruned = 0
    edges = []
    for i, a in enumerate(symbols):
        for b in symbols[i + 1:]:
            va, vb = trit_vectors[a], trit_vectors[b]
            n = min(len(va), len(vb))
            if n == 0:
                continue
            pairs += 1
            bound = (min(counts[a][0], counts[b][0])
                     + min(counts[a][1], counts[b][1])) / n
            if bound < threshold:
                pruned += 1
                continue
            score = sum(x * y for x, y in zip(va, vb)) / n
            if score >= threshold:
                edges.append({"a": a, "b": b, "score": round(score, 4)})
    return {"pairs": pairs, "pruned": pruned,
            "evaluated": pairs - pruned,
            "pruned_fraction": round(pruned / pairs, 4) if pairs else 0.0,
            "threshold": threshold, "edges": edges}


def _components(nodes: List[str], edges: List[Dict[str, Any]]):
    parent = {n: n for n in nodes}

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for e in edges:
        ra, rb = find(e["a"]), find(e["b"])
        if ra != rb:
            parent[ra] = rb
    return len({find(n) for n in nodes}) if nodes else 0


def coral_readout(tiles: List[Dict[str, Any]],
                  edges: List[Dict[str, Any]]) -> Dict[str, Any]:
    """Coral analogue on the asset graph (readout, not rescoring).

    Polyp state comes from each tile; skeleton aggregates stellation
    edges into sector struts with b0/b1; bleaching removes weakest
    polyps first (retracted, then dormant, then extended; ties by
    |velocity| ascending, symbol) at 0/12.5/25/50% loss and reads
    survivor mean velocity decay + fragmentation. Decay is the
    index, b0 alone is not (coral136 lesson).
    """
    live = [t for t in tiles if t.get("polyp")]
    polyps = {t["symbol"]: t["polyp"] for t in live}
    struts: Dict[str, Dict[str, Any]] = {}
    for e in edges:
        sa, sb = sector_of(e["a"]), sector_of(e["b"])
        key = "|".join(sorted([sa, sb]))
        row = struts.setdefault(key, {"sectors": sorted([sa, sb]),
                                      "weight": 0.0, "links": 0})
        row["weight"] = round(row["weight"] + e["score"], 4)
        row["links"] += 1
    nodes = sorted(polyps)
    b0 = _components(nodes, edges)
    skeleton = {"struts": [struts[k] for k in sorted(struts)],
                "b0": b0, "b1": max(0, len(edges) - len(nodes) + b0)}
    rank = {"retracted": 0, "dormant": 1, "extended": 2}
    weakest = sorted(live, key=lambda t: (
        rank[t["polyp"]], abs(t.get("velocity_pct_day") or 0.0),
        t["symbol"]))
    bleaching = []
    for frac in (0.0, 0.125, 0.25, 0.5):
        drop = {t["symbol"] for t in weakest[:int(len(live) * frac)]}
        surv = [t for t in live if t["symbol"] not in drop]
        surv_edges = [e for e in edges
                      if e["a"] not in drop and e["b"] not in drop]
        mean_vel = (round(sum(t["velocity_pct_day"] for t in surv)
                          / len(surv), 4) if surv else None)
        bleaching.append({
            "loss_fraction": frac, "survivors": len(surv),
            "mean_velocity_pct_day": mean_vel,
            "b0": _components(sorted(t["symbol"] for t in surv),
                              surv_edges)})
    return {"polyps": polyps, "skeleton": skeleton,
            "bleaching": bleaching}


def asset_graph(histories: Dict[str, List[float]],
                threshold: float = 0.5) -> Dict[str, Any]:
    """Full readout: per-asset fields+trit+polyp, stellation pairs,
    coral skeleton/bleaching. Insufficient-history assets excluded
    from pairs, never given invented vectors."""
    tiles, vectors = [], {}
    for symbol in sorted(histories):
        fields = sovereign_fields(histories[symbol])
        tile = {"symbol": symbol, "sector": sector_of(symbol)}
        tile.update(fields)
        tiles.append(tile)
        if fields.get("trit"):
            vectors[symbol] = fields["trit"]["returns20"]
    stellation = stellation_pairs(vectors, threshold)
    return {"tiles": tiles, "stellation": stellation,
            "coral": coral_readout(tiles, stellation["edges"])}
