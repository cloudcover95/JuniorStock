#!/usr/bin/env python3
"""Run research invariants without pytest.
Protocol: goldend-osai-omega/1
"""
from __future__ import annotations

import json
import tempfile
from pathlib import Path

from juniorstock.about import about
from juniorstock.banner import BANNER
from juniorstock.batch import run_batch, schema_ok
from juniorstock.close import close
from juniorstock.contract import CONTRACT
from juniorstock.core.meta import crypto_meta, option_meta
from juniorstock.hooks.robinhood_grok import hook
from juniorstock.identity import write_identity
from juniorstock.layers import probe
from juniorstock.report import summarize
from juniorstock.schema import validate
from juniorstock.status import status
from juniorstock.version import __version__


def main() -> int:
    ident = about()
    assert ident["legal_shield"] is False
    assert ident["needs_home"] is False
    snap = probe()
    assert snap["hid_on_equity"] is False
    assert snap["broker"] is False
    assert snap["present"]["L0"] is True
    path = Path(tempfile.mkdtemp()) / "id.json"
    write_identity(path)
    assert json.loads(path.read_text())["legal_shield"] is False
    assert CONTRACT["banner"] == BANNER
    row = close("SYN", 10.0, 1.0, score=0.8, write=False)
    assert row["needs_home"] is False
    assert row["hid_on_equity"] is False
    assert row["layer"] in ("L0", "L1", "L2", "L3")
    assert row["schema_issues"] == []
    assert status()["needs_home"] is False
    assert option_meta(1, "2026-12-31")["broker"] is False
    assert crypto_meta("SOL")["asset_class"] == "CRYPTO"
    hooked = hook("SYN", 100.0, 10.0, asset_class="option", score=0.8, strike=150.0, expiry="2026-12-31", write=False)
    assert hooked["submitted"] is False
    assert validate(hooked) == []
    rows = run_batch(
        [
            {"ticker": "A", "close": 1.0, "volume": 1.0, "score": 0.9},
            {"ticker": "B", "close": 1.0, "volume": 1.0, "score": 0.5},
        ],
        write=False,
    )
    assert schema_ok(rows)
    assert summarize(rows)["broker"] is False
    print("self_check: PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
