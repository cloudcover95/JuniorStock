from juniorstock.batch import run_batch
from juniorstock.report import summarize


def test_summary_stays_clean():
    rows = run_batch(
        [
            {"ticker": "AAA", "close": 10.0, "volume": 1.0, "score": 0.9},
            {"ticker": "BBB", "close": 10.0, "volume": 1.0, "score": 0.5},
        ],
        write=False,
    )
    summary = summarize(rows)
    assert summary["n"] == 2
    assert summary["paper"] is True
    assert summary["broker"] is False
    assert summary["submitted"] is False
    assert summary["hardware_allowed"] is False
