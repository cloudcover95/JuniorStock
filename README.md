# JuniorStock

Free, MIT, local-first quant **research** SDK for the ~45 W edge.

Not investment advice. Not a broker. No performance claims. No payment for inference. Own-capital / paper use at your own risk. NFA.

Protocol: `goldend-osai-omega/1` — rate 0.05, `mint/socket/model_pull` false, loopback / stdio.

## Pair with JuniorHome

JuniorStock **researches**. JuniorHome **gates and records**.

| JuniorStock | JuniorHome |
|-------------|------------|
| Trit pack, UniversalAssetNode, research cycle | Privilege-split gate (canonical) |
| Local paper mirror, schema, batch, ledger | Paper runtime, tritvec, Gaia receipt, FieldCore tick |
| Optional Robinhood Grok research hook (no MCP call) | Optional live adapter skeleton, `RH_LIVE=1` only |
| `handoff.to_home()` shapes the consume payload | `kernel/stock/consume_research.py` consumes it |
| No broker, no HID, no model pull | Viewport at 127.0.0.1:8765, read-only |

JuniorStock does not place orders. JuniorHome does not invent signals.

## Capabilities

| Capability | Where |
|------------|--------|
| I2_S / trit pack | `src/juniorstock/core/trit_pack.py` |
| Research cycle + schema | `src/juniorstock/cycle.py` |
| Home handoff | `src/juniorstock/handoff.py` |
| Local paper gate | `src/juniorstock/gate/local_paper.py` |
| Research swarm entry | `src/juniorstock/engines/swarm/entry.py` |
| Optional paper hook | `src/juniorstock/hooks/robinhood_grok.py` |

## Quick start

```bash
pip install -e ".[dev]"
make check
python examples/synthetic_dry_run.py
```

## Out of scope

- Live broker wiring (operator-gated in JuniorHome, not enabled)
- HID macros on equity trades
- Model pull
- Third-party capital or personalized advice

## License

MIT. Always free to use.

Tech sheet: `docs/TECH.md`
