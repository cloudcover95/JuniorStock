"""Write the public identity next to the local ledger.
Protocol: goldend-osai-omega/1
"""
from __future__ import annotations

import json
from pathlib import Path

from juniorstock.about import about
from juniorstock.ledger import DEFAULT


def write_identity(path: Path | None = None) -> str:
    target = path or DEFAULT.parent / "juniorstock_identity.json"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(about(), indent=2) + "\n")
    return str(target)
