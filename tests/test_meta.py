from juniorstock.core.meta import crypto_meta, option_meta


def test_option_meta():
    row = option_meta(150.0, "2026-12-31", "call")
    assert row["asset_class"] == "OPTION"
    assert row["broker"] is False


def test_crypto_meta():
    row = crypto_meta("SOL", chain="solana")
    assert row["asset_class"] == "CRYPTO"
    assert row["broker"] is False
