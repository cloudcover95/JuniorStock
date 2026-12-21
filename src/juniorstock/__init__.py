"""JuniorStock research SDK.
Protocol: goldend-osai-omega/1

Standalone. JuniorHome is optional.
"""
from juniorstock.version import __version__

from juniorstock.about import about
from juniorstock.banner import BANNER
from juniorstock.batch import run_batch, schema_ok
from juniorstock.close import close
from juniorstock.contract import CONTRACT
from juniorstock.core.asset_class import normalize_class
from juniorstock.core.trit_pack import pack_telemetry, winsor_p95_i2s
from juniorstock.core.universal_asset import UniversalAssetNode
from juniorstock.cycle import cycle
from juniorstock.engines.swarm.research_runner import run_research
from juniorstock.gate.local_paper import evaluate
from juniorstock.hooks.robinhood_grok import hook as robinhood_grok
from juniorstock.identity import write_identity
from juniorstock.layers import probe, select
from juniorstock.liability import RAILS, stamp
from juniorstock.report import summarize
from juniorstock.schema import validate
from juniorstock.status import status

__all__ = [
    "__version__",
    "about",
    "write_identity",
    "probe",
    "select",
    "CONTRACT",
    "BANNER",
    "RAILS",
    "UniversalAssetNode",
    "pack_telemetry",
    "winsor_p95_i2s",
    "run_research",
    "cycle",
    "close",
    "status",
    "stamp",
    "evaluate",
    "run_batch",
    "schema_ok",
    "summarize",
    "robinhood_grok",
    "normalize_class",
    "validate",
]
