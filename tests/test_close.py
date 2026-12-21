from juniorstock.close import close


def test_close_is_local():
    row = close("SYN", 100.0, 10.0, score=0.8, write=False)
    assert row["needs_home"] is False
    assert row["broker"] is False
    assert len(row["local_receipt"]) == 16
    assert row["schema_issues"] == []
