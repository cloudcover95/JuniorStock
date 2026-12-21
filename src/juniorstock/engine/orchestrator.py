"""JuniorStock orchestrator — research path.
Protocol: goldend-osai-omega/1

Debate no longer hardcodes EXECUTE_LONG. Emits a research proposal only.
"""
from __future__ import annotations

from typing import Any

from juniorstock.engines.swarm.gate_patch import research_action


def debate_research(state: dict[str, Any]) -> dict[str, Any]:
    score = float(state.get("consensus_score", 0.5))
    state["final_signal"] = research_action(score)
    state["execution_status"] = "research_only"
    state["paper"] = True
    return state
