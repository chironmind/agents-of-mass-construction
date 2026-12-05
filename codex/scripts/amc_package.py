#!/usr/bin/env python3
"""Build a portable Codex bundle from one shared source."""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
from amc_paths import COMMON_ROOT, PLUGIN_ROOT

HOST_FILES = ('plugin.json', 'defaults.json', 'codex-defaults.json', 'CHARTER.md',
              'GLOSSARY.md', 'AGENTS.md', 'README.md', 'PROPOSALS.md', 'origin.json')
HOST_DIRS = ('skills', 'agents', 'reference', 'templates', 'scripts')
SHARED_FILES = ('CHARTER.md', 'GLOSSARY.md', 'PROPOSALS.md', 'defaults.json', 'demo/rough-idea.md')
SHARED_DIRS = ('reference', 'templates', 'schemas', 'scripts')
MARKER = 'amc-package.json'


def inputs(host=PLUGIN_ROOT, common=COMMON_ROOT):
    for root, prefix, files, dirs in ((host, '', HOST_FILES, HOST_DIRS),
                                      (common, 'common/', SHARED_FILES, SHARED_DIRS)):
        paths = [root / name for name in files]
        paths += [p for name in dirs for p in (root / name).rglob('*')
                  if p.is_file() and '__pycache__' not in p.parts and p.suffix != '.pyc']
        for path in sorted(paths):
            if path.is_symlink() or not path.resolve().is_relative_to(root.resolve()):
                raise ValueError('Runtime input escapes its root: ' + str(path))
            if not path.is_file():
                raise ValueError('Missing runtime input: ' + str(path))
            yield prefix + path.relative_to(root).as_posix(), path


def manifest(host=PLUGIN_ROOT, common=COMMON_ROOT):
    files = {name: hashlib.sha256(path.read_bytes()).hexdigest() for name, path in inputs(host, common)}
    return {'format': 1, 'files': files,
            'hash': hashlib.sha256(json.dumps(files, sort_keys=True).encode()).hexdigest()}


def identity():
    # Compute the actual installed bytes too: a changed cache is never a reused preflight.
    return manifest()['hash']


def build(output, host=PLUGIN_ROOT, common=COMMON_ROOT):
    output = Path(output).absolute()
    sources = list(inputs(host, common))
    if any(p.is_symlink() for p in (output, *output.parents)):
        raise ValueError('Package output cannot traverse a symlink')
    if any(path.resolve().is_relative_to(output.resolve()) for _, path in sources):
        raise ValueError('Package output contains runtime source inputs')
    if output.exists():
        marker = output / MARKER
        if not marker.is_file() or json.loads(marker.read_text()).get('format') != 1:
            raise ValueError('Refuse to replace an unmarked package destination')
        shutil.rmtree(output)
    output.mkdir(parents=True)
    for name, path in sources:
        target = output / name
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(path, target)
    record = manifest(host, common)
    (output / MARKER).write_text(json.dumps(record, indent=2, sort_keys=True) + '\n')
    return record


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--identity', action='store_true')
    p.add_argument('--out', default=str(PLUGIN_ROOT / '.package/amc'))
    args = p.parse_args()
    print(identity() if args.identity else json.dumps({'root': args.out, **build(args.out)}, indent=2))


if __name__ == '__main__':
    main()
