"""Research path invariants. No broker. No network."""
from juniorstock.engines.swarm.gate_patch import equity_hardware_allowed, research_action
from juniorstock.engines.swarm.research_runner import run_research


def test_actions_never_execute():
    for score in (0.0, 0.5, 0.9):
        action = research_action(score)
        assert not action.startswith("EXECUTE")


def test_equity_blocks_hid():
    assert equity_hardware_allowed("EQUITY") is False
    assert equity_hardware_allowed("EQUITY", allow_hid=True) is False


def test_research_payload():
    payload = run_research("T", {"close": 10.0, "volume": 5.0}, consensus_score=0.8, qty=1.0)
    assert payload["paper"] is True
    assert payload["model_pull"] is False
    assert payload["hardware_allowed"] is False
    assert payload["action"] == "PROPOSE_BUY"
    assert payload["protocol"] == "goldend-osai-omega/1"
