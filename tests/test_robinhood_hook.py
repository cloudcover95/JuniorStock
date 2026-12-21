from juniorstock.hooks.robinhood_grok import hook


def test_hook_stays_paper():
    row = hook("SYN", 100.0, 1_000_000, score=0.8, write=False)
    assert row["paper"] is True
    assert row["broker"] is False
    assert row["submitted"] is False
    assert row["hook"] == "robinhood-grok-bot"
    assert row["hardware_allowed"] is False


def test_hook_rejects_unknown_class():
    row = hook("SYN", 100.0, 1.0, asset_class="forex", write=False)
    assert row["ok"] is False
    assert row["broker"] is False


def test_hook_hold_not_submitted():
    row = hook("SYN", 100.0, 1.0, score=0.5, write=False)
    assert row["action"] == "HOLD"
    assert row["submitted"] is False
