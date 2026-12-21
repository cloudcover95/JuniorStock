# Trit Signal Path

Protocol: goldend-osai-omega/1

## Modules

- `src/juniorstock/core/trit_pack.py` — Winsor-P95 → I2_S
- `src/juniorstock/core/signal_emit.py` — research signal + pack
- `src/juniorstock/core/universal_asset.py` — telemetry normalize

## Flow

1. Normalize raw WEB3 or EQUITY data
2. Pack to I2_S
3. Emit a layer-1 research payload (no broker)
4. Home paper-gate runtime and tritvec can consume the pack

MLX ATML remains optional. This path needs no MLX.
