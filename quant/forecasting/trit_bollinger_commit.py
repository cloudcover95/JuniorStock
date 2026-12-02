# juniorstock/quant/forecasting/trit_bollinger_commit.py
"""Bollinger %B trits next to trit_side_commit.py: %B over a close window -> balanced trits -> pack -> side_commit. Pure math, stdlib only.

%B = (close - lower) / (upper - lower), bands = SMA +/- k * population stdev. %B above hi -> +1, below lo -> -1, otherwise 0.
Per-port commits chain through the five ports in order, each prev being the last commit.
Ports (names only, no addresses): Home, OSai, FieldCore, Flagstaff, JuniorLLM.
"""
from __future__ import annotations

import hashlib
import math
import random

try:
    from .trit_side_commit import LAYER_ONE, MINT, RATE, SOCKET, pack, side_commit, unpack
except ImportError:
    from trit_side_commit import LAYER_ONE, MINT, RATE, SOCKET, pack, side_commit, unpack

FETCH = False
UE5_LAUNCH = False
PORTS = ("Home", "OSai", "FieldCore", "Flagstaff", "JuniorLLM")
GENESIS = "0" * 16


def percent_b(closes, window: int = 5, k: float = 2.0) -> list[float]:
    """%B per index i >= window - 1; zero-width bands -> 0.5."""
    if window < 2:
        raise ValueError("need window >= 2")
    if k <= 0:
        raise ValueError("need k > 0")
    out = []
    for i in range(window - 1, len(closes)):
        w = closes[i - window + 1 : i + 1]
        m = sum(w) / window
        sd = math.sqrt(sum((x - m) ** 2 for x in w) / window)
        out.append((closes[i] - (m - k * sd)) / (2 * k * sd) if sd > 0 else 0.5)
    return out


def bollinger_trits(closes, window: int = 5, k: float = 2.0, lo: float = 0.2, hi: float = 0.8) -> list[int]:
    """One trit per full window: +1 above hi, -1 below lo, 0 between."""
    if lo > hi:
        raise ValueError("need lo <= hi")
    return [1 if b > hi else (-1 if b < lo else 0) for b in percent_b(closes, window, k)]


def bollinger_commit(closes, text: str, prev: str = GENESIS, **kw) -> dict:
    t = bollinger_trits(closes, **kw)
    pk = pack(t)
    return {"prev": prev, "trits": t, "text": text, "pack": pk.hex(), "commit": side_commit(prev, pk, text)}


def port_commits(closes, prev: str = GENESIS, **kw) -> dict:
    """Chain one commit per port: text = port name, prev = previous port's commit."""
    pk = pack(bollinger_trits(closes, **kw))
    out, c = {}, prev
    for port in PORTS:
        c = side_commit(c, pk, port)
        out[port] = c
    return out


def rate_bollinger(trits, s0: float = 0.0) -> float:
    """Accumulator: s <- (1 - RATE) * s + RATE * t."""
    s = s0
    for t in trits:
        s = (1.0 - RATE) * s + RATE * t
    return s


def _pack_local(trits) -> bytes:
    """Independent engine: 4-byte big-endian count + 2 bits per trit (t + 1)."""
    n = len(trits)
    bits = 0
    for t in trits:
        bits = (bits << 2) | (t + 1)
    return n.to_bytes(4, "big") + bits.to_bytes((2 * n + 7) // 8 or 1, "big")


def _side_commit_local(prev: str, pk: bytes, text: str) -> str:
    return hashlib.sha256(prev.encode() + pk + text.encode()).hexdigest()[:16]


def engines_agree(trits, prev: str = GENESIS, text: str = "juniorstock") -> bool:
    a, b = pack(trits), _pack_local(trits)
    return a == b and unpack(a) == list(trits) and side_commit(prev, a, text) == _side_commit_local(prev, b, text)


if __name__ == "__main__":
    cl = [10.0, 10.0, 10.0, 10.0, 10.0, 14.0, 10.0, 10.0, 10.0, 10.0, 6.0, 10.0]
    t = bollinger_trits(cl)
    assert len(t) == len(cl) - 4 and 1 in t and -1 in t, t
    assert bollinger_trits([5.0] * 8) == [0] * 4
    assert bollinger_trits([]) == [] and bollinger_trits([1.0], window=3) == []
    for bad in ({"window": 1}, {"k": 0.0}, {"lo": 0.9}):
        try:
            bollinger_trits(cl, **bad)
            raise AssertionError("expected ValueError")
        except ValueError:
            pass
    d = bollinger_commit(cl, "AAA")
    assert len(d["commit"]) == 16 and d["commit"] == side_commit(GENESIS, pack(t), "AAA")
    pc = port_commits(cl)
    assert tuple(pc) == PORTS and len(set(pc.values())) == 5
    assert pc["Home"] == _side_commit_local(GENESIS, _pack_local(t), "Home")
    assert pc["OSai"] == _side_commit_local(pc["Home"], _pack_local(t), "OSai")
    rng = random.Random(1202)
    for _ in range(500):
        rt = [rng.choice((-1, 0, 1)) for _ in range(rng.randrange(0, 40))]
        assert engines_agree(rt, text=rng.choice(PORTS))
    assert abs(rate_bollinger([1]) - 0.05) < 1e-12
    assert RATE == 0.05 and not (MINT or SOCKET or LAYER_ONE or FETCH or UE5_LAUNCH)
    print({"trits": t, "pack": d["pack"], "commit": d["commit"], "ports": pc, "agree": True, "ok": True})
