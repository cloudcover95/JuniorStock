"""One call for bots and CLIs.
Protocol: goldend-osai-omega/1
"""
from __future__ import annotations

from juniorstock.banner import BANNER
from juniorstock.contract import CONTRACT
from juniorstock.version import __version__


def about() -> dict:
    return {
        "sdk": __version__,
        "banner": BANNER,
        "standalone": True,
        "needs_home": False,
        "paper": True,
        "broker": False,
        "execute": False,
        "legal_shield": False,
        "contract": CONTRACT,
    }
