#!/usr/bin/env python3
"""Research CLI. Standalone. No broker.
Protocol: goldend-osai-omega/1
"""
from __future__ import annotations

import argparse
import json

from juniorstock.about import about
from juniorstock.banner import BANNER
from juniorstock.close import close
from juniorstock.hooks.robinhood_grok import hook
from juniorstock.identity import write_identity
from juniorstock.report import summarize
from juniorstock.status import status


def main() -> int:
    p = argparse.ArgumentParser(description=BANNER)
    p.add_argument("ticker", nargs="?", default="SYN")
    p.add_argument("--close-px", dest="close_px", type=float, default=100.0)
    p.add_argument("--volume", type=float, default=1_000_000)
    p.add_argument("--score", type=float, default=0.5)
    p.add_argument("--hook", choices=("none", "robinhood-grok"), default="none")
    p.add_argument("--class", dest="asset_class", default="equity")
    p.add_argument("--report", action="store_true")
    p.add_argument("--status", action="store_true")
    p.add_argument("--about", action="store_true")
    p.add_argument("--identity", action="store_true")
    p.add_argument("--write", action="store_true")
    args = p.parse_args()

    if args.about:
        print(json.dumps(about(), indent=2))
        return 0
    if args.identity:
        print(write_identity())
        return 0
    if args.status:
        snap = status()
        snap["banner"] = BANNER
        print(json.dumps(snap, indent=2))
        return 0

    if args.hook == "robinhood-grok":
        payload = hook(
            args.ticker,
            args.close_px,
            args.volume,
            asset_class=args.asset_class,
            score=args.score,
            write=args.write,
        )
    else:
        payload = close(args.ticker, args.close_px, args.volume, score=args.score, write=args.write)
    payload["banner"] = BANNER

    if args.report:
        print(json.dumps(summarize([payload]), indent=2))
    else:
        print(json.dumps(payload, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
