"""Root shim. Does not shadow src/juniorstock.

The installable package lives in src/juniorstock (see pyproject.toml).
This file exists so an accidental import from the repo root fails closed
instead of loading placeholder text.
"""
import sys
from pathlib import Path

_SRC = Path(__file__).resolve().parent.parent / "src"
if _SRC.is_dir() and str(_SRC) not in sys.path:
    sys.path.insert(0, str(_SRC))

try:
    from juniorstock import *  # noqa: F401,F403 — real package under src/
except Exception:
    __all__ = []
