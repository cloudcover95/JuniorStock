# Research Payload Schema

Protocol: goldend-osai-omega/1

`schema.validate(payload)` requires `asset_id`, `action`, `paper`, `protocol`.

Rejects:

- `broker`, `submitted`, `hardware_allowed`, or `model_pull` set true
- any action starting with `EXECUTE`

Supported swarm entry is `engines/swarm/entry.py`. The older hardware path in `consensus_graph.py` is not the research contract.
