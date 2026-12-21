# Batch Research

Protocol: goldend-osai-omega/1

```python
from juniorstock.batch import run_batch, schema_ok
rows = run_batch([{"ticker": "AAA", "close": 10.0, "volume": 100.0, "score": 0.8}], write=False)
assert schema_ok(rows)
```

Each row is a schema-checked cycle. No broker. No hardware.
