"""Research payload contract.
Protocol: goldend-osai-omega/1
"""
from __future__ import annotations

from typing import Any

REQUIRED = ("asset_id", "action", "paper", "protocol")
FORBIDDEN_TRUE = ("broker", "submitted", "hardware_allowed", "model_pull")


def validate(payload: dict[str, Any]) -> list[str]:
    issues = []
    for key in REQUIRED:
        if key not in payload:
            issues.append(f"missing:{key}")
    if payload.get("protocol") != "goldend-osai-omega/1":
        issues.append("protocol")
    if payload.get("paper") is not True:
        issues.append("paper_must_be_true")
    for key in FORBIDDEN_TRUE:
        if payload.get(key) is True:
            issues.append(f"{key}_must_not_be_true")
    action = str(payload.get("action", ""))
    if action.startswith("EXECUTE"):
        issues.append("execute_forbidden")
    return issues
