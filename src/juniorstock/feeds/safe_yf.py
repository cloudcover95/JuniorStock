"""Safe yfinance helpers.
Protocol: goldend-osai-omega/1

Avoids 1D index crashes. Research only.
"""
from __future__ import annotations

from typing import Any


def as_scalar(value: Any, default: float = 0.0) -> float:
    """Extract a float from a numpy scalar, 0-d, or 1-element array."""
    try:
        if hasattr(value, "shape") and getattr(value, "size", 1) == 1:
            return float(value.reshape(-1)[0])
        if hasattr(value, "__len__") and not isinstance(value, (str, bytes)):
            if len(value) == 0:
                return default
            return float(value[0])
        return float(value)
    except Exception:
        return default


def closes_from_download(raw, ticker: str):
    """Return Close series for one ticker from a yfinance download frame."""
    import pandas as pd

    if raw is None or getattr(raw, "empty", True):
        return None
    if isinstance(raw.columns, pd.MultiIndex):
        if ticker not in raw.columns.get_level_values(0):
            return None
        df = raw[ticker].dropna()
    else:
        df = raw.dropna()
    if "Close" not in df.columns or len(df) < 2:
        return None
    return df
