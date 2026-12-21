"""Local research ledger. Paper only.
Protocol: goldend-osai-omega/1
"""
from __future__ import annotations

import json
import time
from pathlib import Path
from typing import Any

DEFAULT = Path.home() / ".juniorhome" / "notes" / "quant_brain" / "juniorstock_research.jsonl"


def append(row: dict[str, Any], path: Path | None = None) -> str:
    target = path or DEFAULT
    target.parent.mkdir(parents=True, exist_ok=True)
    record = dict(row)
    record.setdefault("ts", time.time())
    record.setdefault("paper", True)
    record.setdefault("broker", False)
    record.setdefault("protocol", "goldend-osai-omega/1")
    record.setdefault("model_pull", False)
    with target.open("a") as f:
        f.write(json.dumps(record) + "\n")
    return str(target)
