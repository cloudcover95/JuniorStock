from juniorstock.engines.swarm.entry import process
from juniorstock.gate.local_paper import evaluate


def test_gate_rejects_bad_side():
    assert evaluate("T", "hodl", 1, 10)["pass"] is False


def test_gate_rejects_zero():
    assert evaluate("T", "buy", 0, 10)["pass"] is False


def test_entry_hold_blocks():
    row = process("T", {"close": 10.0, "volume": 1.0}, consensus_score=0.5, qty=1.0)
    assert row["action"] == "HOLD"
    assert row["hardware_allowed"] is False
    assert row["gate"]["reason"] == "hold"


def test_entry_propose_passes_mirror():
    row = process("T", {"close": 10.0, "volume": 1.0}, consensus_score=0.9, qty=1.0)
    assert row["action"] == "PROPOSE_BUY"
    assert row["gate"]["pass"] is True
    assert row["gate"]["broker"] is False
