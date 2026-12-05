---
type: supporting
summary: Complete unchanged helper bodies needed by RC-code, attributed to the settled P2 source.
---


SOURCE codex/scripts/amc_state.py
revision 6a38c2fc97406484efbdfb29d0235b3f18168fea; full-file SHA256 a0e9807859bae71b3fabb2db288570d16173ecb1dbe46e629d3bce7f0a32141b; lines 1-15; excerpt SHA256 5621c6ce9534fe886f1505e782528c4627fe2e4cd0623c31e0be1db4fb761a2b

"""Codex-only settings and bounded one-shot authorization (RULE-13, RULE-21, RULE-33)."""
import copy
import hashlib
import json
import os
import re
import subprocess
import tempfile
import sys
from pathlib import Path

from amc_paths import PLUGIN_ROOT
SIDECAR = 'amc-codex.json'




SOURCE codex/scripts/amc_state.py
revision 6a38c2fc97406484efbdfb29d0235b3f18168fea; full-file SHA256 a0e9807859bae71b3fabb2db288570d16173ecb1dbe46e629d3bce7f0a32141b; lines 16-20; excerpt SHA256 1f7c19d20e07b989f4f5414f69534f68e7d9bfdc3f994de3d89f81d3e2a1855b

def git(root, *args, check=True):
    result = git_process(root, args, text=True)
    if check and result.returncode:
        raise ValueError(result.stderr.strip() or f'git {args[0]} failed')
    return result.stdout.strip()


SOURCE codex/scripts/amc_state.py
revision 6a38c2fc97406484efbdfb29d0235b3f18168fea; full-file SHA256 a0e9807859bae71b3fabb2db288570d16173ecb1dbe46e629d3bce7f0a32141b; lines 23-64; excerpt SHA256 5b9b36090bff7f503fb4e9790aa83393adf2d6eb390d95a78b0140d2919ea5e9

def git_process(root, args, text=False):
    """Explicit historical archive scope, shared by all Codex status checks (run 5 section 5)."""
    args = list(args)
    if args[:2] == ['worktree','remove'] and settings(root)['exclude_archives']:
        from amc_git import remove_worktree
        return remove_worktree(root,args,text=text)
    if args and args[0] in ('merge','switch','commit') and settings(root)['exclude_archives']:
        from amc_git import protected
        return protected(root, args, text=text)
    prefix = ['git', '-C', str(root)]
    untracked_args = None
    if args and args[0] == 'status':
        prefix += ['-c', 'core.preloadIndex=false']
        if settings(root)['exclude_archives']:
            # Git status traverses excluded paths while finding untracked files, even
            # with positive pathspecs. ls-files supports an explicit traversal exclusion.
            split = args.index('--') if '--' in args else len(args)
            options, paths = args[:split], args[split+1:] or ['.']
            paths += [':(top,exclude)archive', ':(top,exclude)archive/**']
            if not any(a in ('-uno','--untracked-files=no') for a in options):
                untracked_args = ['ls-files','--others','--exclude-standard','--exclude=/archive/']
                if '-z' in options:
                    untracked_args.append('-z')
                untracked_args += ['--', *paths]
            args = options + ['--untracked-files=no','--',*paths]
            print('AMC status scope: active project; historical archive/ excluded explicitly.', file=sys.stderr)
    result = subprocess.run(prefix + args, text=text, capture_output=True,
                            env={**os.environ, 'GIT_OPTIONAL_LOCKS':'0'})
    if untracked_args and not result.returncode:
        untracked = subprocess.run(['git','-C',str(root),*untracked_args], text=text, capture_output=True,
                                   env={**os.environ,'GIT_OPTIONAL_LOCKS':'0'})
        separator = '\0' if '-z' in untracked_args else '\n'
        marker = '?? '
        if not text:
            separator, marker = separator.encode(), marker.encode()
        result.stdout += separator[:0].join(marker + p + separator for p in untracked.stdout.split(separator) if p)
        result.stderr += untracked.stderr
        result.returncode = untracked.returncode
    error = result.stderr if text else result.stderr.decode(errors='replace')
    if args and args[0] == 'status' and ('Permission denied' in error or 'could not open directory' in error):
        raise ValueError('Git status could not inspect its declared scope: ' + error.strip())
    return result


SOURCE codex/scripts/amc_state.py
revision 6a38c2fc97406484efbdfb29d0235b3f18168fea; full-file SHA256 a0e9807859bae71b3fabb2db288570d16173ecb1dbe46e629d3bce7f0a32141b; lines 67-69; excerpt SHA256 862760cc6dd778668ac29aea7e19974df957aee7b2b83577a69db522ef55ecde

def common_dir(root):
    path = Path(git(root, 'rev-parse', '--git-common-dir'))
    return (Path(root) / path).resolve() if not path.is_absolute() else path.resolve()


SOURCE codex/scripts/amc_state.py
revision 6a38c2fc97406484efbdfb29d0235b3f18168fea; full-file SHA256 a0e9807859bae71b3fabb2db288570d16173ecb1dbe46e629d3bce7f0a32141b; lines 72-88; excerpt SHA256 6622e38dab9ca1a37d67b4baf23c3862cb906298d6a467ab5ae4778d6634dbaa

def atomic_json(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, temporary = tempfile.mkstemp(prefix='.' + path.name + '-', dir=path.parent)
    try:
        with os.fdopen(fd, 'w') as handle:
            json.dump(value, handle, indent=2)
            handle.write('\n')
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(temporary, path)
        directory=os.open(path.parent,os.O_RDONLY)
        try:os.fsync(directory)
        finally:os.close(directory)
    finally:
        if os.path.exists(temporary):
            os.unlink(temporary)


SOURCE codex/scripts/amc_state.py
revision 6a38c2fc97406484efbdfb29d0235b3f18168fea; full-file SHA256 a0e9807859bae71b3fabb2db288570d16173ecb1dbe46e629d3bce7f0a32141b; lines 91-121; excerpt SHA256 d23cc52bed360e9086fea93201aa53855f1bacebc6239c159e1c103db8bd754e

def settings(root):
    defaults = json.loads((PLUGIN_ROOT / 'codex-defaults.json').read_text())
    path = Path(root) / SIDECAR
    if not path.exists() and (Path(root) / 'amc.json').exists():
        defaults['active_host'] = 'claude'
    if path.exists():
        supplied = json.loads(path.read_text())
        if not isinstance(supplied, dict) or set(supplied) - set(defaults):
            raise ValueError('amc-codex.json: unknown setting or non-object')
        defaults.update(supplied)
    if defaults['active_host'] not in ('codex', 'claude'):
        raise ValueError('active_host must be codex or claude')
    if defaults['mode'] not in ('guided', 'one-shot'):
        raise ValueError('mode must be guided or one-shot')
    for role in ('orchestrator', 'reviewer', 'reviewer_fallback'):
        value = defaults[role]
        if not isinstance(value, dict) or set(value) != {'model', 'effort'}:
            raise ValueError(f'{role} needs model and effort')
        if not isinstance(value['model'], str) or not value['model']:
            raise ValueError(f'{role}.model must be nonempty')
        if value['effort'] not in ('low', 'medium', 'high', 'xhigh', 'max'):
            raise ValueError(f'{role}.effort is unsupported')
    if defaults['grant'] is not None and not isinstance(defaults['grant'], dict):
        raise ValueError('grant must be an object or null')
    if not isinstance(defaults['bindings'], dict):
        raise ValueError('bindings must be an object')
    if type(defaults['exclude_archives']) is not bool:
        raise ValueError('exclude_archives must be an explicit boolean; only historical archive/ may be excluded')
    from amc_review_budget import validate as validate_review_budget
    validate_review_budget(defaults['review_budget'])
    return defaults


SOURCE claude/scripts/amc_host.py
revision 6a38c2fc97406484efbdfb29d0235b3f18168fea; full-file SHA256 2d4c0455661b5158c1be5f8378015cecd830738824e25f1ceaa8916985cbe6c6; lines 523-545; excerpt SHA256 54a32316bcab47af735cbd17092c7ac8c2bbd3761aab70c9c55e25ff09798b67

def codex_lap_meta(sessions, session_id):
    """The model and effort a Codex lap actually ran with, from its session file: the first
    `turn_context` records them (checked 2026-11-06, Codex CLI 0.166.0). Never guessed."""
    if not re.fullmatch(r"[0-9a-f-]{8,}", session_id or ""):
        raise CheckError(f"--session must be a Codex thread id, got {session_id!r}")
    files = sorted(Path(sessions).rglob(f"rollout-*-{session_id}.jsonl"))
    if not files:
        raise CheckError(f"no Codex session file for {session_id} under {sessions}")
    meta = {"provider": "codex", "session_id": session_id}
    for d in _json_lines(files[-1]):
        payload = d.get("payload") if isinstance(d.get("payload"), dict) else {}
        if d.get("type") == "session_meta" and isinstance(payload.get("cli_version"), str):
            meta.setdefault("cli_version", payload["cli_version"])
        if d.get("type") == "turn_context":
            for key in ("model", "effort"):
                if isinstance(payload.get(key), str) and payload[key]:
                    meta.setdefault(key, payload[key])
        if "model" in meta and "effort" in meta and "cli_version" in meta:
            break
    missing = [k for k in ("model", "effort") if k not in meta]
    if missing:
        raise CheckError(f"{files[-1]}: the session file records no {' or '.join(missing)}")
    return meta
