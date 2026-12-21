# Phase 5 — Swarm

Protocol: goldend-osai-omega/1

## Changes

- `gate_patch.py` — HITL fails closed; equity never uses HID; signals are `PROPOSE_*` / `HOLD` only
- `engine/orchestrator.py` — `debate_research()` replaces hardcoded `EXECUTE_LONG`
- `bitnet_bridge.py` — `global` fixed; no automatic model load or pull
- Crispy-mouse stays optional and off the equity path

## Stubs

entropy_loop, drm_verifier, zero_trust_kernel, betti, topo_lsh remain marked stub until a later pass. Swarm no longer depends on them for the research path.

## Next

Wire `process_market_node` to call Home `paper_gate_runtime` / `ingest_trit` instead of `CrispyMouseExecute` when asset type is EQUITY.
