"""Compatibility adapter for old swarm call shapes.
Protocol: goldend-osai-omega/1

Maps a market-node style call onto the research entry.
Does not touch CrispyMouseExecute or any hardware path.
"""
from __future__ import annotations

from typing import Any

from juniorstock.engines.swarm.entry import process


def process_market_node(ticker: str, market_context: dict[str, Any]) -> dict[str, Any]:
    close = float(market_context.get("close", market_context.get("price", 0.0)))
    volume = float(market_context.get("volume", 0.0))
    score = float(market_context.get("consensus_score", market_context.get("score", 0.5)))
    qty = float(market_context.get("qty", 1.0))
    payload = process(ticker, {"close": close, "volume": volume}, consensus_score=score, qty=qty)
    payload["compat"] = "process_market_node"
    payload["hardware_allowed"] = False
    return payload
