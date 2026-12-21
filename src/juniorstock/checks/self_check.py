#!/usr/bin/env python3
"""Run research invariants without pytest.
Protocol: goldend-osai-omega/1
"""
from __future__ import annotations

from juniorstock.batch import run_batch, schema_ok
from juniorstock.contract import CONTRACT
from juniorstock.core.meta import crypto_meta, option_meta
from juniorstock.hooks.robinhood_grok import hook
from juniorstock.report import summarize
from juniorstock.schema import validate
from juniorstock.version import __version__


def main() -> int:
    assert CONTRACT["sdk"] == __version__
    assert CONTRACT["paper"] is True
    assert CONTRACT["broker"] is False
    assert CONTRACT["execute"] is False
    assert CONTRACT["model_pull"] is False
    assert option_meta(1, "2026-12-31")["broker"] is False
    assert crypto_meta("SOL")["asset_class"] == "CRYPTO"
    row = hook("SYN", 100.0, 10.0, asset_class="option", score=0.8, strike=150.0, expiry="2026-12-31", write=False)
    assert row["submitted"] is False
    assert row["sdk"] == __version__
    assert validate(row) == []
    rows = run_batch(
        [
            {"ticker": "A", "close": 1.0, "volume": 1.0, "score": 0.9},
            {"ticker": "B", "close": 1.0, "volume": 1.0, "score": 0.5},
        ],
        write=False,
    )
    assert schema_ok(rows)
    summary = summarize(rows)
    assert summary["broker"] is False
    assert summary["hardware_allowed"] is False
    print("self_check: PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
