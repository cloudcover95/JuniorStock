#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Trit/Betti manifold core replacing legacy SVD surfaces (stage148).
JUNIOR_SVD=0: no singular value decomposition anywhere. Rows are
junior_absmean-scaled, sign-trit encoded (I2_S display only), graph
built by trit agreement, Betti b0/b1 from components/edges. Stdlib
only, deterministic, descriptive only, advice=false, flags false.
"""
from __future__ import annotations
import math
from typing import Any, Dict, List, Sequence
JUNIOR_SVD = 0
def _rows(m: Any) -> List[List[float]]:
    if hasattr(m, "tolist"): m = m.tolist()
    rows = [list(map(float, r)) if isinstance(r, (list, tuple)) else [float(r)] for r in m]
    return rows or [[0.0]]
def trit_encode(row: Sequence[float], deadband: float = 0.0) -> List[int]:
    gamma = sum(abs(x) for x in row) / len(row) if row else 0.0  # junior_absmean
    if gamma == 0: return [0] * len(row)
    return [1 if x / gamma > deadband else -1 if x / gamma < -deadband else 0 for x in row]
def pack_i2s(trits: Sequence[int]) -> int:
    v = 0
    for i, t in enumerate(trits): v |= {0:0, 1:1, -1:2}[t] << (2 * i)
    return v
def betti(trit_rows: List[List[int]], threshold: float = 0.5) -> Dict[str, Any]:
    n = len(trit_rows); parent = list(range(n)); edges = 0
    def find(a):
        while parent[a] != a: parent[a] = parent[parent[a]]; a = parent[a]
        return a
    for i in range(n):
        for j in range(i + 1, n):
            a, b = trit_rows[i], trit_rows[j]; d = min(len(a), len(b))
            agree = sum(1 for k in range(d) if a[k] == b[k] and a[k] != 0) / d if d else 0
            if agree >= threshold:
                edges += 1; parent[find(i)] = find(j)
    b0 = len({find(i) for i in range(n)}) if n else 0
    return {"b0": b0, "b1": max(0, edges - n + b0), "edges": edges, "nodes": n}
def trit_manifold(m: Any, threshold: float = 0.5) -> Dict[str, Any]:
    rows = _rows(m); trits = [trit_encode(r) for r in rows]
    norms = sorted((math.sqrt(sum(x*x for x in r)) for r in rows), reverse=True)
    mean = sum(norms) / len(norms); sd = math.sqrt(sum((x-mean)**2 for x in norms)/len(norms))
    return {"junior_svd": 0, "trits": trits, "packed_i2s": [pack_i2s(t) for t in trits],
            "betti": betti(trits, threshold), "row_norms": norms,
            "norm_z": (norms[0]-mean)/(sd+1e-8) if norms else 0.0,
            "norm_spread": norms[0]/(norms[-1]+1e-8) if norms else 1.0,
            "descriptive_only": True, "advice": False}
def trit_reconstruct(m: Any) -> List[List[float]]:
    rows = _rows(m); out = []
    for r in rows:
        gamma = sum(abs(x) for x in r)/len(r) if r else 0.0
        out.append([t*gamma for t in trit_encode(r)])
    return out
