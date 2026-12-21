# JuniorStock

Free, MIT, local-first quant **research** SDK. ~45 W edge envelope.

Not investment advice. Not a broker. No performance claims. Own-capital / paper use at your own risk. NFA.

Protocol: `goldend-osai-omega/1` — rate 0.05, `mint/socket/model_pull` false, loopback / stdio.

## What it does

- **I2_S / trit pack** — Winsor-P95 → trit → I2_S (`src/juniorstock/core/trit_pack.py`). No MLX required.
- **UniversalAssetNode** — normalize equity or web3 telemetry (`core/universal_asset.py`).
- **Research swarm** — propose / hold only. Never `EXECUTE_*`. Equity path does not use HID (`engines/swarm/`).
- **Deterministic gates** — paper default, wash guard, notional + aggregate caps, rate throttle. Enforced in JuniorHome `kernel/stock/privilege_split.py`.
- **Handoff** — research payload → Home paper ledger + tritvec + Gaia receipt.
- **Optional MLX** — `apple_silicon` extra. Not required for the trit path.

## Quick check

```bash
pip install -e ".[dev]"
make phase-check
python examples/synthetic_dry_run.py
```

Installable package is `src/juniorstock`. A root `juniorstock/` shim exists so accidental imports fail closed; `make phase-check` inserts `src` first.

## Layout

| Path | Role |
|------|------|
| `src/juniorstock/core/` | Asset node, trit pack, signal emit |
| `src/juniorstock/engines/swarm/` | Research runner, gate patch |
| `src/juniorstock/feeds/` | Safe yfinance helpers |
| `src/juniorstock/stubs/` | Explicit stubs (entropy, drm, betti, lsh) |
| `src/juniorstock/checks/` | Local phase self-check |
| `examples/synthetic_dry_run.py` | No-network dry run |

Home-side gate, viewport, tritvec ingest, and Robinhood **skeleton** live in `cloudcover95/JuniorHome`. Live broker wiring is operator-gated and not enabled here.

## License

MIT. Always free to use. No payment for inference.
