#!/usr/bin/env python3
"""Research CLI. No broker. No network required for synthetic mode.
Protocol: goldend-osai-omega/1
"""
from __future__ import annotations

import argparse
import json

from juniorstock.engines.swarm.research_runner import run_research
from juniorstock.hooks.robinhood_grok import hook
from juniorstock.report import summarize


def main() -> int:
    p = argparse.ArgumentParser(description="JuniorStock research CLI")
    p.add_argument("ticker", nargs="?", default="SYN")
    p.add_argument("--close", type=float, default=100.0)
    p.add_argument("--volume", type=float, default=1_000_000)
    p.add_argument("--score", type=float, default=0.5)
    p.add_argument("--hook", choices=("none", "robinhood-grok"), default="none")
    p.add_argument("--class", dest="asset_class", default="equity")
    p.add_argument("--report", action="store_true")
    args = p.parse_args()

    if args.hook == "robinhood-grok":
        payload = hook(
            args.ticker,
            args.close,
            args.volume,
            asset_class=args.asset_class,
            score=args.score,
            write=False,
        )
    else:
        payload = run_research(
            args.ticker,
            {"close": args.close, "volume": args.volume},
            asset_type="EQUITY",
            consensus_score=args.score,
            qty=0.0,
        )
    if args.report:
        print(json.dumps(summarize([payload]), indent=2))
    else:
        print(json.dumps(payload, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
