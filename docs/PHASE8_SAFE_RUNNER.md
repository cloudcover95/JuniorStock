# Phase 8 — Safe Research Runner

Protocol: goldend-osai-omega/1

## Changes

- `run_juniorstock.py` no longer binds `0.0.0.0` or serves a missing dashboard.
- Uses `feeds/safe_yf.py` so 1D frames do not crash on `[0]`.
- Emits a research payload with qty 0. Paper only.
- `src/juniorstock/stubs/` marks entropy, drm, zero_trust, betti, and topo_lsh as explicit stubs.

No execute. No model pull. Loopback mindset.
