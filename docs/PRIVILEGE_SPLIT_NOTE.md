# Privilege Split Note

Protocol: goldend-osai-omega/1

JuniorStock remains a local-first research/analytics SDK for own-capital use via a regulated broker API.

Canonical three-layer implementation lives in:
**cloudcover95/JuniorHome** → `kernel/stock/privilege_split.py`

- Layer 1: TradeIntent (read-only, no broker keys)
- Layer 2: Deterministic gate (caps, wash guard, paper default, kill switch, JSONL)
- Layer 3: Least-privilege execution adapter (paper-first)

web3node on-chain paths stay fully decoupled from U.S. equity routing. No HID/UI-macro for equity. No hosted multi-user execution. No personalized advice. No live-return claims.
