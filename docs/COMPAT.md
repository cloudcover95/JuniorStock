# Compat Adapter

Protocol: goldend-osai-omega/1

`engines/swarm/compat.py` maps old `process_market_node(ticker, context)` calls onto the research entry.

It does not call the hardware path in `consensus_graph.py`. Equity stays `hardware_allowed: false`.
