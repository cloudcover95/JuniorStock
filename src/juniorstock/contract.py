"""Public research contract.
Protocol: goldend-osai-omega/1
"""
from __future__ import annotations

from juniorstock.version import __version__

CONTRACT = {
    "sdk": __version__,
    "protocol": "goldend-osai-omega/1",
    "paper": True,
    "broker": False,
    "model_pull": False,
    "execute": False,
    "entry": "juniorstock.cycle",
    "hook": "juniorstock.hooks.robinhood_grok.hook",
}
