# JuniorStock

Free, MIT, local-first quant **research** SDK. Works on its own.

Not investment advice. Not a broker. No performance claims. No payment for inference. Own-capital / paper use at your own risk. NFA.

Protocol: `goldend-osai-omega/1` — rate 0.05, `mint/socket/model_pull` false.

You do **not** need JuniorHome to use this repo. Clone, install, run. Research, local paper gate, schema check, and a local ledger all live here.

## Standalone

```bash
pip install -e ".[dev]"
make check
python -m juniorstock.cli SYN --close 100 --score 0.7 --report
```

```python
from juniorstock import cycle, close
row = close("SYN", 100.0, 1_000_000, score=0.7)  # writes a local JSONL receipt
```

Local ledger: `~/.juniorhome/notes/quant_brain/juniorstock_research.jsonl`

## What is in this repo

| Capability | Where |
|------------|--------|
| I2_S / trit pack | `core/trit_pack.py` |
| Research cycle + schema | `cycle.py` |
| Local paper gate | `gate/local_paper.py` |
| Local close + ledger | `close.py`, `ledger.py` |
| Batch + report | `batch.py`, `report.py` |
| Optional paper hook | `hooks/robinhood_grok.py` (no MCP call, no order) |

## Optional companion

JuniorHome can consume a handoff (`handoff.to_home()`) for a shared vault, viewport, and canonical gate. That is optional. This SDK does not require it, and nothing here places an order either way.

## Out of scope

- Live broker wiring
- HID on equity
- Model pull
- Third-party capital or personalized advice

## License

MIT. Always free to use.

Tech sheet: `docs/TECH.md`
