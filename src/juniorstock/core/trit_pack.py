"""Winsor-P95 → trit → I2_S pack for JuniorStock signals.
Protocol: goldend-osai-omega/1

Matches the JuniorHome / JuniorDrive trit path. No MLX required.
"""
from __future__ import annotations

from typing import Sequence


def winsor_p95_i2s(values: Sequence[float]) -> dict:
    vals = [float(v) for v in values]
    pad = (4 - (len(vals) % 4)) % 4
    if pad:
        vals.extend([0.0] * pad)
    n = len(vals)
    if n == 0:
        return {"gamma": 0.0, "i2s_hex": "", "active": 0, "total": 0}
    abs_sorted = sorted(abs(v) for v in vals)
    cap = abs_sorted[int((n - 1) * 0.95)]
    gamma = sum(min(abs(v), cap) for v in vals) / float(n)
    packed = bytearray(n // 4)
    active = 0
    if gamma >= 1e-9:
        thresh = 0.5 * gamma
        for b in range(n // 4):
            acc = 0
            for k in range(4):
                x = max(-cap, min(cap, vals[(b << 2) + k]))
                code = 1 if x > thresh else (2 if x < -thresh else 0)
                if code:
                    active += 1
                acc |= code << (k << 1)
            packed[b] = acc
    return {
        "gamma": round(gamma, 6),
        "i2s_hex": bytes(packed).hex(),
        "active": active,
        "total": n,
        "precision": "I2_S",
        "protocol": "goldend-osai-omega/1",
        "model_pull": False,
    }


def pack_telemetry(price: float, volume: float, extra: Sequence[float] | None = None) -> dict:
    """Pack a normalized telemetry vector."""
    vec = [price, volume]
    if extra:
        vec.extend(float(x) for x in extra)
    return winsor_p95_i2s(vec)
