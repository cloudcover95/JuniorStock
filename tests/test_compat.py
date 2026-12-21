from juniorstock.engines.swarm.compat import process_market_node


def test_compat_stays_research():
    row = process_market_node("T", {"close": 10.0, "volume": 5.0, "score": 0.9})
    assert row["compat"] == "process_market_node"
    assert row["hardware_allowed"] is False
    assert row["action"] == "PROPOSE_BUY"
    assert not str(row["action"]).startswith("EXECUTE")
