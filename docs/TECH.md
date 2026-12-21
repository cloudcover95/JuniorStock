# JuniorStock Tech Sheet

Protocol: goldend-osai-omega/1  
License: MIT  
Envelope: ~45 W, local-first, air-gapped by default

## Identity

- Research SDK. Not a broker. Not advice.
- Paper / own-capital default.
- No payment for inference.
- `model_pull` false. Loopback / stdio only.

## Stack

| Layer | Tech |
|-------|------|
| Protocol | `goldend-osai-omega/1`, rate 0.05 |
| Pack | Winsor-P95 → trit `{-1,0,1}` → I2_S |
| Telemetry | UniversalAssetNode (`WEB3` or `EQUITY`) |
| Signals | Research swarm: `PROPOSE_BUY` / `PROPOSE_SELL` / `HOLD` |
| Gates | JuniorHome privilege-split: wash, caps, rate, paper default |
| Vault | tritvec insert + Gaia receipt + FieldCore tick |
| UI | JuniorHome stock viewport, 127.0.0.1:8765, read-only |
| Optional | MLX (`apple_silicon` extra) |

## Checks

```bash
make phase-check
python examples/synthetic_dry_run.py
```

Home-side: `python -m kernel.checks.stock_phase_check`

## Boundaries

- Equity never uses HID.
- No unsolicited model download.
- Live execution requires an explicit operator toggle and is not shipped enabled.
