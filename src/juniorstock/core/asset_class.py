"""Asset-class normalizer for the research hook.
Protocol: goldend-osai-omega/1
"""
from __future__ import annotations

CLASSES = {
    "equity": "EQUITY",
    "stock": "EQUITY",
    "option": "OPTION",
    "opt": "OPTION",
    "crypto": "CRYPTO",
    "web3": "CRYPTO",
}


def normalize_class(name: str) -> str:
    key = name.strip().lower()
    if key not in CLASSES:
        raise ValueError(f"unsupported_asset_class:{name}")
    return CLASSES[key]
