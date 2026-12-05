"""Bind the single shared checker instance, including its CLI instance."""
import importlib.util
import sys
from pathlib import Path
from amc_paths import COMMON_ROOT, PLUGIN_ROOT

_path = COMMON_ROOT / 'scripts/amc_check.py'
_main = sys.modules.get('__main__')
if _main and Path(getattr(_main, '__file__', '')).resolve() == _path:
    check = _main
elif '_amc_common_check' in sys.modules:
    check = sys.modules['_amc_common_check']
else:
    _spec = importlib.util.spec_from_file_location('_amc_common_check', _path)
    check = importlib.util.module_from_spec(_spec)
    sys.modules[_spec.name] = check
    _spec.loader.exec_module(check)
sys.modules['_amc_common_check'] = check
check.set_host(PLUGIN_ROOT)


def load_settings(root, raw=False):
    from amc_state import require_migrated_settings
    try:
        require_migrated_settings(root)
    except ValueError as error:
        raise check.CheckError(str(error)) from error
    return check.load_settings(root, raw=raw)


def __getattr__(name):
    return getattr(check, name)
