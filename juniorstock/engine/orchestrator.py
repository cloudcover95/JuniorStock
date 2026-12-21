"""Shim. Real orchestrator lives in src/juniorstock/engine.

This file replaces the previous placeholder. Import the src package.
"""

def run(*_args, **_kwargs):
    raise RuntimeError(
        "Use src/juniorstock. This root orchestrator is a shim."
    )
