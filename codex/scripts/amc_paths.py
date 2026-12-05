"""Locate shared sources in a checkout or a portable installed bundle."""
from pathlib import Path

PLUGIN_ROOT = Path(__file__).resolve().parents[1]


def common_root(host):
    host = Path(host).expanduser().resolve()
    for candidate in (host / 'common', host.parent / 'common'):
        if (candidate / 'scripts/amc_check.py').is_file() and (candidate / 'CHARTER.md').is_file():
            return candidate.resolve()
    raise ValueError(f'Missing common runtime for {host}; rebuild with scripts/amc_package.py and reinstall the complete bundle')


COMMON_ROOT = common_root(PLUGIN_ROOT)
