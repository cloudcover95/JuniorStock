"""Optional research hook for the Robinhood Grok Bot / Trading MCP plugin.
Protocol: goldend-osai-omega/1

Context: Robinhood launched a Grok Bot plugin on 2026-12-17 connected to its
Trading MCP server for equities, options, and crypto.

This hook does not call that server. It records a research intent and runs
the local paper gate. Live use stays operator-gated in JuniorHome.
"""
from __future__ import annotations

from typing import Any

from juniorstock.core.meta import crypto_meta, option_meta
from juniorstock.cycle import cycle
from juniorstock.gate.local_paper import evaluate
from juniorstock.ledger import append

PLUGIN = "robinhood-grok-bot"
PLUGIN_DATE = "2026-12-17"
ASSET_CLASSES = ("equity", "option", "crypto")


def hook(
    ticker: str,
    close: float,
    volume: float,
    asset_class: str = "equity",
    score: float = 0.5,
    qty: float = 1.0,
    write: bool = True,
    strike: float | None = None,
    expiry: str = "",
    chain: str = "",
) -> dict[str, Any]:
    klass = asset_class.strip().lower()
    if klass not in ASSET_CLASSES:
        return {"ok": False, "reason": "unsupported_asset_class", "paper": True, "broker": False}

    payload = cycle(ticker, close, volume, score=score, qty=qty)
    payload["hook"] = PLUGIN
    payload["hook_date"] = PLUGIN_DATE
    payload["asset_class"] = klass
    payload["mcp"] = "robinhood-trading"
    payload["submitted"] = False
    payload["broker"] = False
    payload["paper"] = True

    if klass == "option" and strike is not None:
        payload["meta"] = option_meta(strike, expiry or "")
    elif klass == "crypto":
        payload["meta"] = crypto_meta(ticker, chain=chain)

    if payload.get("action") == "HOLD" or float(payload.get("qty", 0)) <= 0:
        payload["gate"] = {"pass": False, "reason": "hold", "paper": True}
    else:
        price = float((payload.get("telemetry") or [close])[0] or close)
        payload["gate"] = evaluate(ticker, payload.get("side", "buy"), float(payload.get("qty", 0)), price)

    if write:
        append(payload)
    return payload
