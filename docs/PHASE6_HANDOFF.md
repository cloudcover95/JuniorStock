# Phase 6 — Research Handoff

Protocol: goldend-osai-omega/1

`src/juniorstock/engines/swarm/research_runner.py`

- Builds a layer-1 research payload from telemetry
- Sets `hardware_allowed: false` for equity
- Points at Home paper-gate runtime and tritvec ingest
- HOLD sets qty to 0

No broker call. No HID. No model pull.
