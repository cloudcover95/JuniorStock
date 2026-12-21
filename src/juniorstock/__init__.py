"""JuniorStock research SDK.
Protocol: goldend-osai-omega/1
"""
__version__ = "6.3.0"

from juniorstock.core.trit_pack import pack_telemetry, winsor_p95_i2s
from juniorstock.core.universal_asset import UniversalAssetNode
from juniorstock.cycle import cycle
from juniorstock.engines.swarm.research_runner import run_research
from juniorstock.gate.local_paper import evaluate

__all__ = [
    "UniversalAssetNode",
    "pack_telemetry",
    "winsor_p95_i2s",
    "run_research",
    "cycle",
    "evaluate",
]
