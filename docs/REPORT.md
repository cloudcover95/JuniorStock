# Research Report

Protocol: goldend-osai-omega/1

```python
from juniorstock import run_batch, summarize
rows = run_batch([{"ticker": "AAA", "close": 10, "volume": 1, "score": 0.8}], write=False)
print(summarize(rows))
```

Counts propose/hold. Asserts paper, no broker, no submit, no hardware.
