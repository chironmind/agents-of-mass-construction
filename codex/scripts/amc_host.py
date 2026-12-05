"""Codex hooks for the common checker; core is injected by set_host."""
import json
import sys
from pathlib import Path

# Loading common as a CLI must also make the host's sibling helpers importable.
sys.path.insert(0, str(Path(__file__).resolve().parent))
COMMAND_PREFIX = '$amc:'


def effective_settings(root, shared):
    from amc_state import effective_settings as overlay
    try:
        return overlay(root, shared)
    except (ValueError, OSError) as error:
        raise core.CheckError(str(error)) from error


def git(root, argv, text=True):
    from amc_state import git_process, settings
    args = list(argv)
    try:
        if settings(root)['exclude_archives']:
            # Common's finite call contract. A future mutation needs an explicit review.
            command = args[0] if args else ''
            reads = {'status', 'diff', 'show', 'rev-parse', 'cat-file', 'ls-tree', 'ls-files', 'log'}
            if ((command == 'merge-base' and args[1:2] == ['--is-ancestor'] and len(args) == 4
                 and all(not ref.startswith('-') for ref in args[2:]))
                    or (command == 'for-each-ref' and args[1:2] == ['--contains'] and len(args) == 5
                        and not args[2].startswith('-') and args[3:] == ['--format=%(refname)', 'refs/heads'])):
                reads.add(command)
            if command == 'branch' and args != ['branch', '--show-current']:
                raise ValueError('Unclassified common Git branch operation under archive exclusion')
            if command not in reads | {'branch', 'add', 'commit'}:
                raise ValueError('Unclassified common Git operation under archive exclusion: ' + command)
            if command == 'add':
                if args[1:2] != ['--'] or len(args) < 3:
                    raise ValueError('Common staging requires explicit non-archive document paths')
                base = Path(root).resolve()
                for name in args[2:]:
                    path = (base / name).resolve()
                    tracked = git_process(root, ['ls-files', '--error-unmatch', '--', name]).returncode == 0
                    if not path.is_relative_to(base) or path == base or path.is_relative_to(base / 'archive') or not (path.is_file() or (not path.exists() and tracked)):
                        raise ValueError('Common staging path is outside active files: ' + name)
            if command in {'show', 'cat-file'} and any(':archive' in a for a in args[1:]):
                raise ValueError('Common cannot read excluded archive contents')
            if command == 'diff':
                if '--' not in args:
                    args += ['--', '.']
                args += [':(top,exclude)archive', ':(top,exclude)archive/**']
        return git_process(root, args, text=text)
    except (ValueError, OSError) as error:
        raise core.CheckError(str(error)) from error


def usage_status(root):
    from amc_usage import read_ledger
    return {'windows': read_ledger(root)['windows']}


def dirty(args):
    print(json.dumps({'changes':core._dirty(args.root)}, indent=2))
    return []


def review(args):
    from amc_review import record_lap
    return record_lap(args, core)


def verify_lap(args):
    from amc_review import verify_lap as verify
    verify(args.lap, core)
    print('ok')
    return []


def status(args):
    from amc_state import require_migrated_settings
    try:
        require_migrated_settings(args.root)
    except ValueError as error:
        raise core.CheckError(str(error)) from error
    return core.cmd_status(args)


def register(sub):
    p = sub.add_parser('dirty')
    p.add_argument('--root', default='.')
    p = sub.add_parser('verify-lap')
    p.add_argument('lap')
    return {'dirty': dirty, 'review': review, 'verify-lap': verify_lap, 'status': status}
