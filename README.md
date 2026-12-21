# JuniorStock

Free, MIT, local-first quant **research** SDK. Works on its own.

Not investment advice. Not a broker. No performance claims. No payment for inference. Own-capital / paper use at your own risk. NFA. Not a legal shield.

Protocol: `goldend-osai-omega/1` — rate 0.05, `mint/socket/model_pull` false.

You do **not** need JuniorHome. Clone, install, run.

## Standalone

```bash
pip install -e ".[dev]"
make check
python -m juniorstock.cli --about
python -m juniorstock.cli SYN --close-px 100 --score 0.7 --report
```

```python
from juniorstock import about, close
about()          # version, banner, rails, legal_shield false
close("SYN", 100.0, 1_000_000, score=0.7)
```

## What is in this repo

| Capability | Where |
|------------|--------|
| Identity / rails | `about()`, `liability.py`, `banner.py` |
| Research cycle + schema | `cycle.py` |
| Local paper gate | `gate/local_paper.py` |
| Local close + ledger | `close.py`, `ledger.py` |
| Optional paper hook | `hooks/robinhood_grok.py` (no MCP call, no order) |

## Optional companion

JuniorHome can consume `handoff.to_home()` later. Skip it if you only have this repo. Nothing here places an order.

## License

MIT. Always free to use.
