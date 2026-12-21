import pytest

from juniorstock.core.asset_class import normalize_class


def test_classes():
    assert normalize_class("equity") == "EQUITY"
    assert normalize_class("option") == "OPTION"
    assert normalize_class("crypto") == "CRYPTO"
    assert normalize_class("web3") == "CRYPTO"


def test_bad_class():
    with pytest.raises(ValueError):
        normalize_class("forex")
