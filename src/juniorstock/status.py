"""Local status. Reads the standalone ledger. No JuniorHome.
Protocol: goldend-osai-omega/1
"""
from __future__ import annotations

import json
from pathlib import Path

from juniorstock.ledger import DEFAULT
from juniorstock.liability import RAILS
from juniorstock.report import summarize
from juniorstock.version import __version__


def status(path: Path | None = None, n: int = 20) -> dict:
    target = path or DEFAULT
    rows = []
    if target.is_file():
        for line in target.read_text().splitlines()[-n:]:
            if not line.strip():
                continue
            try:
                rows.append(json.loads(line))
            except Exception:
                continue
    return {
        "sdk": __version__,
        "ledger": str(target),
        "exists": target.is_file(),
        "recent": len(rows),
        "summary": summarize(rows) if rows else {"n": 0, "paper": True, "broker": False},
        "needs_home": False,
        "liability": RAILS,
        "protocol": "goldend-osai-omega/1",
        "model_pull": False,
    }
