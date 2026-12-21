# Local Paper Gate

Protocol: goldend-osai-omega/1

`src/juniorstock/gate/local_paper.py` mirrors side, qty, and price checks before handoff.

`engines/swarm/entry.py` is the swarm entry. It cannot reach hardware. Equity stays `hardware_allowed: false`.

Home privilege-split remains the canonical gate.
