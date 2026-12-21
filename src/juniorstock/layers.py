"""Hardware layer envelope for JuniorStock research.
Protocol: goldend-osai-omega/1

Compute may step up. Equity execution does not.
HID / crispy-mouse is not a layer on this path.
"""
from __future__ import annotations

LAYERS = (
    {"id": "L0", "name": "stdlib-i2s", "required": True, "hid": False, "broker": False},
    {"id": "L1", "name": "numpy", "required": False, "hid": False, "broker": False},
    {"id": "L2", "name": "mlx", "required": False, "hid": False, "broker": False},
    {"id": "L3", "name": "c-kernel", "required": False, "hid": False, "broker": False},
)


def probe() -> dict:
    present = {"L0": True, "L1": False, "L2": False, "L3": False}
    try:
        import numpy  # noqa: F401
        present["L1"] = True
    except ImportError:
        pass
    try:
        import mlx.core  # noqa: F401
        present["L2"] = True
    except ImportError:
        pass
    # L3 is an optional local dylib. Presence is operator-side; default false.
    return {
        "layers": LAYERS,
        "present": present,
        "active": "L0",
        "envelope_w": 45,
        "hid_on_equity": False,
        "broker": False,
        "model_pull": False,
        "protocol": "goldend-osai-omega/1",
    }


def select(prefer: str = "L0") -> str:
    """Pick the highest available layer at or below prefer. Never enables HID."""
    order = ["L0", "L1", "L2", "L3"]
    snap = probe()
    if prefer not in order:
        prefer = "L0"
    cap = order.index(prefer)
    chosen = "L0"
    for lid in order[: cap + 1]:
        if snap["present"].get(lid):
            chosen = lid
    return chosen
