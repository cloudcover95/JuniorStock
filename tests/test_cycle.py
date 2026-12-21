from juniorstock.cycle import cycle


def test_cycle_hold():
    row = cycle("T", 10.0, 100.0, score=0.5)
    assert row["cycle"] is True
    assert row["action"] == "HOLD"
    assert row["hardware_allowed"] is False
    assert row["pack_check"]["model_pull"] is False


def test_cycle_propose():
    row = cycle("T", 10.0, 100.0, score=0.9, qty=1.0)
    assert row["action"] == "PROPOSE_BUY"
    assert row["gate"]["pass"] is True
    assert row["gate"]["broker"] is False
