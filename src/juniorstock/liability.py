"""API liability rails.
Protocol: goldend-osai-omega/1

These are constraints on what the SDK claims. They are not a waiver
and they do not eliminate liability. They stop the API from presenting
as advice, a broker, or an execution service.
"""
from __future__ import annotations

from typing import Any

RAILS = {
    "research_only": True,
    "not_advice": True,
    "not_a_broker": True,
    "no_guarantees": True,
    "no_payment_for_inference": True,
    "own_capital_paper": True,
    "user_responsible": True,
    "nfa": True,
    "legal_shield": False,
}


def stamp(payload: dict[str, Any]) -> dict[str, Any]:
    row = dict(payload)
    row["liability"] = dict(RAILS)
    row["paper"] = True
    row["broker"] = False
    return row
