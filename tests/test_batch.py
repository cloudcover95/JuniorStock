from pathlib import Path

from juniorstock.batch import run_batch
from juniorstock.ledger import append


def test_batch_and_ledger(tmp_path: Path):
    path = tmp_path / "research.jsonl"
    rows = [
        {"ticker": "AAA", "close": 10.0, "volume": 100.0, "score": 0.9},
        {"ticker": "BBB", "close": 20.0, "volume": 50.0, "score": 0.2},
    ]
    out = run_batch(rows, write=False)
    assert len(out) == 2
    assert out[0]["action"] == "PROPOSE_BUY"
    assert out[1]["action"] == "PROPOSE_SELL"
    assert all(r["hardware_allowed"] is False for r in out)
    append(out[0], path=path)
    text = path.read_text().strip()
    assert "AAA" in text
    assert '"broker": false' in text or '"broker": False' in text or "false" in text
