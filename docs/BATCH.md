# Batch Research

Protocol: goldend-osai-omega/1

```python
from juniorstock.batch import run_batch
run_batch([
    {"ticker": "AAA", "close": 10.0, "volume": 100.0, "score": 0.8},
])
```

Writes paper rows to `~/.juniorhome/notes/quant_brain/juniorstock_research.jsonl`.
No broker. No hardware.
