# Phase 1 — Paper Gate

Protocol: goldend-osai-omega/1

Paper-mode risk gate runtime lives in:

**cloudcover95/JuniorHome** → `kernel/train/paper_gate_runtime.py`

Ledger: `~/.juniorhome/notes/quant_brain/paper_gate.jsonl`

JuniorStock emits intents. Home runs the gate and records. Live remains behind an explicit toggle.

UI (legacy FastAPI dashboard / terraforming agent) moves to a JuniorHome module. Model-pull agent is archived.
