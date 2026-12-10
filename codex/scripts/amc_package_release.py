#!/usr/bin/env python3
"""Build a committed Codex bundle into an isolated local bare distribution repository.

No fetch, push, tag, source index or source object writes are performed.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

from amc_package import (EXTRA_FILES, HOST_DIRS, HOST_FILES, MARKER, SHARED_DIRS,
                         SHARED_FILES, manifest_record, package_path)

BRANCH = 'codex-package'
REF = 'refs/heads/' + BRANCH
REPOSITORY_ENV = {
    'GIT_DIR', 'GIT_WORK_TREE', 'GIT_COMMON_DIR', 'GIT_INDEX_FILE',
    'GIT_OBJECT_DIRECTORY', 'GIT_ALTERNATE_OBJECT_DIRECTORIES', 'GIT_QUARANTINE_PATH',
    'GIT_SHALLOW_FILE', 'GIT_NAMESPACE', 'GIT_PREFIX', 'GIT_CEILING_DIRECTORIES',
    'GIT_CONFIG', 'GIT_CONFIG_PARAMETERS', 'GIT_CONFIG_COUNT',
}


class Failed(Exception):
    pass


def git_environment():
    # Preserve normal identity/signing configuration, never caller repository redirects.
    return {key: value for key, value in os.environ.items()
            if key not in REPOSITORY_ENV
            and not key.startswith(('GIT_CONFIG_KEY_', 'GIT_CONFIG_VALUE_'))}


def git(root, *args, data=None, overrides=None, check=True):
    env = git_environment()
    env.update(overrides or {})
    result = subprocess.run(['git', '-C', str(root), *args], input=data,
                            capture_output=True, env=env)
    if check and result.returncode:
        raise Failed(result.stderr.decode(errors='replace').strip() or 'Git command failed')
    return result


def out(root, *args, **kwargs):
    return git(root, *args, **kwargs).stdout.decode().strip()


def validate_destination(source, destination):
    top = Path(out(source, 'rev-parse', '--show-toplevel')).resolve()
    git_dir = Path(out(source, 'rev-parse', '--absolute-git-dir')).resolve()
    common_dir = Path(out(source, 'rev-parse', '--path-format=absolute', '--git-common-dir')).resolve()
    raw = Path(destination).absolute()
    if any(path.is_symlink() for path in (raw, *raw.parents)):
        raise Failed('Package destination cannot traverse a symlink')
    target = raw.resolve()
    if target == top or any(target.is_relative_to(path) for path in (git_dir, common_dir)):
        raise Failed('Package destination must be isolated from the source Git repository')
    if not target.is_dir() or out(target, 'rev-parse', '--is-bare-repository') != 'true':
        raise Failed('Package destination must be an existing isolated bare repository')
    if (Path(out(target, 'rev-parse', '--absolute-git-dir')).resolve() != target
            or Path(out(target, 'rev-parse', '--path-format=absolute', '--git-common-dir')).resolve() != target):
        raise Failed('Package destination must name the bare repository root itself')
    if git(target, 'symbolic-ref', '-q', REF, check=False).returncode == 0:
        raise Failed('Package branch cannot be a symbolic ref')
    # Ref/object storage must also stay in the dedicated destination.
    for name in ('objects', 'objects/pack', 'objects/info', 'refs', 'refs/heads',
                 REF, 'logs', 'logs/refs', 'logs/refs/heads', 'logs/' + REF):
        if (target / name).is_symlink():
            raise Failed('Package destination storage cannot be symlinked')
    for fanout in (target / 'objects').glob('[0-9a-fA-F][0-9a-fA-F]'):
        if fanout.is_symlink():
            raise Failed('Package destination storage cannot be symlinked')
    return top, target


def payload(source, revision):
    files = {}
    listing = git(source, 'ls-tree', '-r', '-z', revision).stdout
    for entry in filter(None, listing.split(b'\0')):
        meta, raw_path = entry.split(b'\t', 1)
        mode, kind, blob = meta.decode().split()
        path = raw_path.decode('utf-8')
        target = package_path(path)
        if target is None:
            continue
        if mode not in ('100644', '100755') or kind != 'blob':
            raise Failed('Package input is a symlink, submodule or non-file: ' + path)
        if any(target == name or target.startswith(name + '/') or name.startswith(target + '/')
               for name in files):
            raise Failed('Package destination collision: ' + target)
        files[target] = (mode, git(source, 'cat-file', 'blob', blob).stdout)
    required = set(HOST_FILES) | {'common/' + name for name in SHARED_FILES} | set(EXTRA_FILES.values())
    missing = sorted(required - files.keys())
    for prefix, dirs in (('', HOST_DIRS), ('common/', SHARED_DIRS)):
        missing += [prefix + name + '/' for name in dirs
                    if not any(path.startswith(prefix + name + '/') for path in files)]
    if missing:
        raise Failed('Missing committed runtime inputs: ' + ', '.join(missing))
    record = manifest_record({name: hashlib.sha256(data).hexdigest()
                              for name, (_, data) in files.items()})
    files[MARKER] = ('100644', (json.dumps(record, indent=2, sort_keys=True) + '\n').encode())
    return files


def build(source_ref, destination):
    source, destination = validate_destination(Path.cwd(), destination)
    revision = out(source, 'rev-parse', '--verify', '--end-of-options', source_ref + '^{commit}')
    files = payload(source, revision)
    # All validation precedes object/index/ref writes, which are destination-only.
    with tempfile.TemporaryDirectory(prefix='amc-package-index.', dir=destination) as temporary:
        overrides = {'GIT_INDEX_FILE': str(Path(temporary) / 'index')}
        lines = []
        for name, (mode, data) in sorted(files.items()):
            blob = out(destination, 'hash-object', '-w', '--stdin', data=data)
            lines.append(f'{mode} {blob}\t{name}'.encode() + b'\0')
        git(destination, 'update-index', '-z', '--index-info', data=b''.join(lines), overrides=overrides)
        tree = out(destination, 'write-tree', overrides=overrides)
    previous = git(destination, 'rev-parse', '--verify', '--quiet', REF, check=False)
    old = previous.stdout.decode().strip() if previous.returncode == 0 else ''
    if old and out(destination, 'rev-parse', old + '^{tree}') == tree:
        return {'source': revision, 'tree': tree, 'commit': old}
    command = ['commit-tree', tree]
    if old:
        command += ['-p', old]
    signing = git(destination, 'config', '--bool', 'commit.gpgsign', check=False)
    if signing.returncode not in (0, 1):
        raise Failed(signing.stderr.decode(errors='replace').strip() or 'Invalid signing configuration')
    if signing.stdout.strip() == b'true':
        command.append('-S')
    command += ['-m', 'package: ' + source_ref + ' ' + revision]
    commit = out(destination, *command)
    git(destination, 'update-ref', '--no-deref', REF, commit, old or '0' * len(commit))
    return {'source': revision, 'tree': tree, 'commit': commit}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--from', dest='source', required=True, help='committed source revision')
    parser.add_argument('--destination', required=True, help='existing isolated bare repository')
    args = parser.parse_args(argv)
    try:
        result = build(args.source, args.destination)
    except (Failed, ValueError, OSError) as error:
        print(str(error), file=sys.stderr)
        return 1
    print(json.dumps(result, sort_keys=True))
    print('Owner publication from destination: git push origin ' + BRANCH)
    return 0


if __name__ == '__main__':
    sys.exit(main())
