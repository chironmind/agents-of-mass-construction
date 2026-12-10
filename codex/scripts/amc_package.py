#!/usr/bin/env python3
"""Build a portable Codex bundle from one shared source."""
import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
import shutil
from amc_paths import COMMON_ROOT, PLUGIN_ROOT

HOST_FILES = ('plugin.json', 'defaults.json', 'codex-defaults.json', 'CHARTER.md',
              'GLOSSARY.md', 'AGENTS.md', 'README.md', 'PROPOSALS.md', 'origin.json')
HOST_DIRS = ('skills', 'agents', 'reference', 'templates', 'scripts')
SHARED_FILES = ('CHARTER.md', 'GLOSSARY.md', 'PROPOSALS.md', 'defaults.json', 'demo/rough-idea.md')
SHARED_DIRS = ('reference', 'templates', 'schemas', 'scripts')
MARKER = 'amc-package.json'
EXTRA_FILES = {'LICENSE': 'LICENSE', 'claude/.claude-plugin/icon.png': 'assets/amc.png'}


def package_path(source):
    """Map a repository-relative runtime input to its portable package path."""
    path = PurePosixPath(source)
    if (path.is_absolute() or path.as_posix() != source or '..' in path.parts
            or '\\' in source or not source):
        raise ValueError('Unsafe package input path: ' + source)
    if '__pycache__' in path.parts or path.suffix == '.pyc':
        return None
    if source in EXTRA_FILES:
        return EXTRA_FILES[source]
    for prefix, files, dirs, target_prefix in (('codex/', HOST_FILES, HOST_DIRS, ''),
                                              ('common/', SHARED_FILES, SHARED_DIRS, 'common/')):
        if source.startswith(prefix):
            relative = source.removeprefix(prefix)
            if relative in files or relative.split('/')[0] in dirs:
                return target_prefix + relative
    return None


def manifest_record(hashes):
    """The same format-1 file map and digest for local and committed-tree bundles."""
    files = dict(sorted(hashes.items()))
    return {'format': 1, 'files': files,
            'hash': hashlib.sha256(json.dumps(files, sort_keys=True).encode()).hexdigest()}


def checked_file(path, root):
    if (not path.resolve().is_relative_to(root.resolve())
            or any(parent.is_symlink() for parent in (path, *path.parents)
                   if parent == root or parent.is_relative_to(root))):
        raise ValueError('Runtime input escapes its root or is a symlink: ' + str(path))
    if not path.is_file():
        raise ValueError('Missing runtime input: ' + str(path))
    return path


def inputs(host=PLUGIN_ROOT, common=COMMON_ROOT):
    host, common = Path(host), Path(common)
    for root, prefix, files, dirs in ((host, 'codex/', HOST_FILES, HOST_DIRS),
                                      (common, 'common/', SHARED_FILES, SHARED_DIRS)):
        paths = [root / name for name in files]
        paths += [p for name in dirs for p in (root / name).rglob('*')
                  if p.is_file() or p.is_symlink()]
        for path in sorted(paths):
            target = package_path(prefix + path.relative_to(root).as_posix())
            if target is not None:
                yield target, checked_file(path, root)
    bundled = common.resolve() == (host / 'common').resolve()
    for source, target in EXTRA_FILES.items():
        root = host if bundled else host.parent
        path = root / (target if bundled else source)
        yield target, checked_file(path, root)


def manifest(host=PLUGIN_ROOT, common=COMMON_ROOT):
    return manifest_record({name: hashlib.sha256(path.read_bytes()).hexdigest()
                            for name, path in inputs(host, common)})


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
