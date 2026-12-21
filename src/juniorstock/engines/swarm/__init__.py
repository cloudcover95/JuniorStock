"""JuniorStock swarm.
Protocol: goldend-osai-omega/1

Default path is the research entry. The older consensus graph is still
importable but is not the supported equity path.
"""
from juniorstock.engines.swarm.compat import process_market_node
from juniorstock.engines.swarm.entry import process

try:
    from juniorstock.engines.swarm.consensus_graph import JCSwarmOrchestrator
except ImportError:
    JCSwarmOrchestrator = None

RESEARCH_ENTRY = "juniorstock.engines.swarm.entry.process"

__all__ = ["process", "process_market_node", "RESEARCH_ENTRY", "JCSwarmOrchestrator"]
