#!/usr/bin/env python3
"""The release script: builds the Claude edition's package from a commit and commits it to the
local branch claude-package. Standard library only.

    python3 tools/release_package.py --from <ref>

The package (the tree of <ref>, never the working tree): every file under claude/ at the
package root, every file under common/ as common/, both tests/ folders left out, plus LICENSE.
In skills/<name>/SKILL.md only, ${CLAUDE_PLUGIN_ROOT}/../common becomes
${CLAUDE_PLUGIN_ROOT}/common; every other file is the source's blob. The commit is made by git
plumbing, so it runs in a bare clone too. It never pushes, fetches or tags: it prints the new
commit and the push command.
"""
import argparse
import os
import subprocess
import sys
import tempfile

BRANCH = 'claude-package'
REF = f'refs/heads/{BRANCH}'
OLD = b'${CLAUDE_PLUGIN_ROOT}/../common'
NEW = b'${CLAUDE_PLUGIN_ROOT}/common'


class Failed(Exception):
    pass


def git(*args, data=None, env=None, check=True):
    r = subprocess.run(['git', *args], input=data, env=env, capture_output=True)
    if check and r.returncode != 0:
        raise Failed(r.stderr.decode(errors='replace').rstrip() or f'git {args[0]} failed')
    return r


def out(*args, **kw):
    return git(*args, **kw).stdout.decode().strip()


def package_path(path):
    """The package path of a source path, or None when the package leaves it out."""
    if path.startswith('claude/') and not path.startswith('claude/tests/'):
        return path[len('claude/'):]
    if path.startswith('common/') and not path.startswith('common/tests/'):
        return path
    if path == 'LICENSE':
        return path
    return None


def is_skill_file(path):
    parts = path.split('/')
    return len(parts) == 3 and parts[0] == 'skills' and parts[2] == 'SKILL.md'


def entries(source):
    """The package's index lines (mode, sha, path) from the source commit's tree."""
    listing = git('ls-tree', '-r', '-z', source).stdout.split(b'\0')
    found_claude = False
    lines = []
    for item in filter(None, listing):
        meta, path = item.split(b'\t', 1)
        mode, _kind, sha = meta.decode().split(' ')
        path = path.decode()
        found_claude = found_claude or path.startswith('claude/')
        target = package_path(path)
        if target is None:
            continue
        if is_skill_file(target):
            text = git('cat-file', 'blob', sha).stdout
            if OLD in text:
                sha = out('hash-object', '-w', '--stdin', data=text.replace(OLD, NEW))
        lines.append((mode, sha, target))
    if not found_claude:
        raise Failed(f'{source} has no claude/ folder')
    return lines


def build(source_ref):
    resolved = git('rev-parse', '--verify', '--quiet', f'{source_ref}^{{commit}}', check=False)
    if resolved.returncode != 0:
        raise Failed(f'cannot resolve --from {source_ref} to a commit')
    source = resolved.stdout.decode().strip()
    lines = entries(source)
    git_dir = os.path.abspath(out('rev-parse', '--git-dir'))
    fd, index = tempfile.mkstemp(prefix='amc-package-index.', dir=git_dir)
    os.close(fd)
    os.unlink(index)
    try:
        env = dict(os.environ, GIT_INDEX_FILE=index)
        data = b''.join(f'{mode} {sha}\t{path}'.encode() + b'\0' for mode, sha, path in lines)
        git('update-index', '-z', '--index-info', data=data, env=env)
        tree = out('write-tree', env=env)
    finally:
        if os.path.exists(index):
            os.unlink(index)
    tip = git('rev-parse', '--verify', '--quiet', REF, check=False)
    old = tip.stdout.decode().strip() if tip.returncode == 0 else ''
    argv = ['commit-tree', tree]
    if old:
        argv += ['-p', old]
    if git('config', '--bool', 'commit.gpgsign', check=False).stdout.decode().strip() == 'true':
        argv.append('-S')
    argv += ['-m', f'package: {source_ref} {source}']
    new = out(*argv)
    git('update-ref', REF, new, old)
    return new


def main(argv=None):
    parser = argparse.ArgumentParser(description='Build the Claude edition package and commit it '
                                     f'to the local branch {BRANCH}.')
    parser.add_argument('--from', dest='source', required=True, help='the commit to package')
    args = parser.parse_args(argv)
    try:
        new = build(args.source)
    except Failed as e:
        print(e, file=sys.stderr)
        return 1
    print(new)
    print(f'git push origin {BRANCH}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
