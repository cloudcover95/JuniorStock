"""Local phase self-check. No network. No broker.
Protocol: goldend-osai-omega/1
"""
from __future__ import annotations

from juniorstock.core.trit_pack import pack_telemetry
from juniorstock.core.universal_asset import UniversalAssetNode
from juniorstock.engines.swarm.gate_patch import equity_hardware_allowed, research_action
from juniorstock.engines.swarm.research_runner import run_research


def main() -> int:
    node = UniversalAssetNode("CHK", "EQUITY")
    vec = node.normalize_telemetry({"close": 10.0, "volume": 100.0})
    pack = pack_telemetry(vec[0], vec[1])
    assert pack["protocol"] == "goldend-osai-omega/1"
    assert pack["model_pull"] is False
    assert research_action(0.9) == "PROPOSE_BUY"
    assert research_action(0.5) == "HOLD"
    assert equity_hardware_allowed("EQUITY") is False
    payload = run_research("CHK", {"close": 10.0, "volume": 100.0}, consensus_score=0.2, qty=1.0)
    assert payload["action"] == "PROPOSE_SELL"
    assert payload["hardware_allowed"] is False
    assert payload["paper"] is True
    print("phase_check: PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
