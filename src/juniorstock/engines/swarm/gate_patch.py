"""Phase-5 gate helpers for the swarm.
Protocol: goldend-osai-omega/1

- HITL fails closed until an explicit confirm flag is passed.
- Crispy-mouse is not used for equity.
- Final signal is a research proposal, not an execute command.
"""
from __future__ import annotations

from typing import Any


def hitl_allows(hitl_enabled: bool, confirmed: bool) -> bool:
    """If HITL is on, require confirmed=True. Otherwise allow the research path."""
    if hitl_enabled and not confirmed:
        return False
    return True


def equity_hardware_allowed(asset_type: str, allow_hid: bool = False) -> bool:
    """HID / crispy-mouse is never allowed for EQUITY."""
    if asset_type.upper() == "EQUITY":
        return False
    return bool(allow_hid)


def research_action(consensus_score: float) -> str:
    """Map a score to a research label. Never returns EXECUTE_*."""
    if consensus_score > 0.68:
        return "PROPOSE_BUY"
    if consensus_score < 0.32:
        return "PROPOSE_SELL"
    return "HOLD"
