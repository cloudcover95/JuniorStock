# JuniorStock

Free, MIT, local-first quant **research** SDK for the ~45 W edge.

Not investment advice. Not a broker. No performance claims. No payment for inference. Own-capital / paper use at your own risk. NFA.

Protocol: `goldend-osai-omega/1` — rate 0.05, `mint/socket/model_pull` false, loopback / stdio.

## Capabilities

| Capability | Where |
|------------|--------|
| I2_S / trit pack (Winsor-P95 → trit → I2_S) | `src/juniorstock/core/trit_pack.py` |
| UniversalAssetNode (equity + web3 telemetry) | `src/juniorstock/core/universal_asset.py` |
| Research swarm (PROPOSE / HOLD only, never EXECUTE_*) | `src/juniorstock/engines/swarm/` |
| Equity path blocks HID / crispy-mouse | `engines/swarm/gate_patch.py` |
| Safe feed helpers (no 1D index crash) | `src/juniorstock/feeds/safe_yf.py` |
| Phase self-check | `make phase-check` |
| Synthetic dry-run (no network) | `examples/synthetic_dry_run.py` |

Deterministic pre-trade gates (paper default, wash guard, notional + aggregate caps, rate throttle), tritvec ingest, Gaia receipts, FieldCore tick, and the loopback viewport live in **JuniorHome** `kernel/stock/`.

Optional MLX via the `apple_silicon` extra. The trit path does not need it.

## Quick start

```bash
pip install -e ".[dev]"
make phase-check
python examples/synthetic_dry_run.py
```

Installable package is `src/juniorstock`. A root `juniorstock/` shim exists so accidental imports fail closed; `make phase-check` inserts `src` first.

## Out of scope

- Live broker wiring (operator-gated, not enabled)
- HID macros on equity trades
- Model pull
- Third-party capital or personalized advice

## License

MIT. Always free to use.

Tech sheet: `docs/TECH.md`
