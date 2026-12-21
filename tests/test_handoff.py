from juniorstock.handoff import to_home


def test_handoff_shape():
    row = to_home("SYN", 100.0, 1_000_000, score=0.8)
    assert row["consumer"].endswith("consume_research.py")
    assert row["schema_issues"] == []
    assert row["broker"] is False
    assert row["hardware_allowed"] is False
    assert "pack" in row and "telemetry" in row
