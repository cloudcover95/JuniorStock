"""Root bridge to the installable package in src/juniorstock.
Protocol: goldend-osai-omega/1.
"""
import importlib.util as _ilu
import sys as _sys
from pathlib import Path as _Path

_SRC_PKG = _Path(__file__).resolve().parent.parent / "src" / "juniorstock"
__path__ = [str(_SRC_PKG), str(_Path(__file__).resolve().parent)]
_spec = _ilu.spec_from_file_location(
    __name__, _SRC_PKG / "__init__.py", submodule_search_locations=__path__
)
_mod = _ilu.module_from_spec(_spec)
_sys.modules[__name__] = _mod
_spec.loader.exec_module(_mod)
globals().update(_mod.__dict__)
