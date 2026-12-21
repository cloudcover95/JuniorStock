"""Optional research metadata for option and crypto.
Protocol: goldend-osai-omega/1

Does not price or execute. Fields are recorded only.
"""
from __future__ import annotations

from typing import Any


def option_meta(strike: float, expiry: str, right: str = "call") -> dict[str, Any]:
    return {
        "asset_class": "OPTION",
        "strike": float(strike),
        "expiry": expiry,
        "right": right.lower(),
        "paper": True,
        "broker": False,
    }


def crypto_meta(symbol: str, chain: str = "") -> dict[str, Any]:
    return {
        "asset_class": "CRYPTO",
        "symbol": symbol,
        "chain": chain,
        "paper": True,
        "broker": False,
    }
