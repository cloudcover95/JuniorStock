#!/usr/bin/env python3
"""Research CLI. No broker. No network required for synthetic mode.
Protocol: goldend-osai-omega/1
"""
from __future__ import annotations

import argparse
import json

from juniorstock.engines.swarm.research_runner import run_research


def main() -> int:
    p = argparse.ArgumentParser(description="JuniorStock research CLI")
    p.add_argument("ticker", nargs="?", default="SYN")
    p.add_argument("--close", type=float, default=100.0)
    p.add_argument("--volume", type=float, default=1_000_000)
    p.add_argument("--score", type=float, default=0.5)
    args = p.parse_args()
    payload = run_research(
        args.ticker,
        {"close": args.close, "volume": args.volume},
        asset_type="EQUITY",
        consensus_score=args.score,
        qty=0.0,
    )
    print(json.dumps(payload, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
