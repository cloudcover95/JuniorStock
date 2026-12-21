# T0 — Import Hygiene

Protocol: goldend-osai-omega/1

## What changed

- Root `juniorstock/__init__.py` is now a shim that prefers `src/` on `sys.path`.
- Root `juniorstock/engine/orchestrator.py` is a valid module that fails closed.
- `config/default.yaml` added so `config/loader.py` has a file to read.
- `pyproject.toml` optional deps extended with `research` extra (`yfinance`, `requests`).
- `ROADMAP.md` and `SETUP_GITHUB.md` no longer contain placeholder text.

## Still open (later phases)

- `bitnet_bridge.py` global-before-use
- Missing typing imports in second_brain
- Nonexistent `parquet_schema_evolution` import
- Privilege-split gate wiring
- UI move to Home
