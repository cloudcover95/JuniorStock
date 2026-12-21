"""Public research contract.
Protocol: goldend-osai-omega/1
"""
from __future__ import annotations

from juniorstock.banner import BANNER
from juniorstock.liability import RAILS
from juniorstock.version import __version__

CONTRACT = {
    "sdk": __version__,
    "protocol": "goldend-osai-omega/1",
    "paper": True,
    "broker": False,
    "model_pull": False,
    "execute": False,
    "standalone": True,
    "entry": "juniorstock.close",
    "hook": "juniorstock.hooks.robinhood_grok.hook",
    "banner": BANNER,
    "liability": RAILS,
}
