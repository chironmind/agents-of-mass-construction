"""Codex-only settings and bounded one-shot authorization."""
import copy
import hashlib
import json
import os
import re
import shlex
import subprocess
import tempfile
import sys
from pathlib import Path

import amc_codex_review_policy as routing
from amc_paths import COMMON_ROOT, PLUGIN_ROOT
SIDECAR = 'amc-codex.json'


def git(root, *args, check=True):
    result = git_process(root, args, text=True)
    if check and result.returncode:
        raise ValueError(result.stderr.strip() or f'git {args[0]} failed')
    return result.stdout.strip()


def git_process(root, args, text=False):
    """Explicit historical archive scope, shared by all Codex status checks (run 5 section 5)."""
    args = list(args)
    if args[:2] == ['worktree','remove'] and settings(root, sidecar_only=True)['exclude_archives']:
        from amc_git import remove_worktree
        return remove_worktree(root,args,text=text)
    if args and args[0] in ('merge','switch','commit') and settings(root, sidecar_only=True)['exclude_archives']:
        from amc_git import protected
        return protected(root, args, text=text)
    prefix = ['git', '-C', str(root)]
    untracked_args = None
    if args and args[0] == 'status':
        prefix += ['-c', 'core.preloadIndex=false']
        if settings(root, sidecar_only=True)['exclude_archives']:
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


def common_dir(root):
    path = Path(git(root, 'rev-parse', '--git-common-dir'))
    return (Path(root) / path).resolve() if not path.is_absolute() else path.resolve()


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


def _shared_override(root):
    path = Path(root) / 'amc.json'
    if path.exists():
        try:
            value = json.loads(path.read_text())
        except json.JSONDecodeError:
            return {}  # Common reports malformed shared settings with their path.
        if isinstance(value, dict):
            return value
    return {}


def require_migrated_settings(root):
    if (routing.SETTING in _shared_override(root)
            and routing.SETTING not in json.loads((COMMON_ROOT / 'defaults.json').read_text())):
        command = shlex.join(['python3', str(PLUGIN_ROOT / 'scripts/amc_manage.py'),
                              '--root', str(Path(root).resolve()), 'init'])
        raise ValueError(f'Move the reviewer policy into {SIDECAR} with {command}')


def settings(root, *, sidecar_only=False):
    defaults = json.loads((PLUGIN_ROOT / 'codex-defaults.json').read_text())
    path = Path(root) / SIDECAR
    if not path.exists() and (Path(root) / 'amc.json').exists():
        defaults['active_host'] = 'claude'
    supplied = {}
    if path.exists():
        supplied = json.loads(path.read_text())
        if not isinstance(supplied, dict) or set(supplied) - set(defaults):
            raise ValueError('amc-codex.json: unknown setting or non-object')
        defaults.update(supplied)
    if not sidecar_only:
        shared = _shared_override(root)
        if routing.SETTING in shared:
            legacy = shared[routing.SETTING]
            if routing.SETTING in supplied and supplied[routing.SETTING] != legacy:
                raise ValueError(f'Resolve conflicting {routing.SETTING} values in amc.json and {SIDECAR}')
            defaults[routing.SETTING] = legacy
    if defaults[routing.CHOICE] not in ('fallback', 'always'):
        raise ValueError('codex_reviewer must be fallback or always')
    if defaults[routing.SETTING] not in ('usage-only', 'never'):
        raise ValueError(f'{routing.SETTING} must be usage-only or never')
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
    from amc_sites import validate as validate_presentation
    validate_presentation(defaults)
    return defaults


def context(root, ref=None, *, required=True):
    from amc_core import check
    try:
        ctx = check.deliverable_context(root, ref)
    except check.CheckError as error:
        raise ValueError(str(error)) from error

    # Wave 2 common returns a slugless placeholder before the first start.
    if ctx is not None and ctx.slug:
        return ctx
    if required:
        raise ValueError('No deliverable yet: intake starts one')
    return None


def deliverable_id(root, ref=None):
    ctx = context(root, ref, required=False)
    return ctx.id if ctx else None


def decision_roots(root):
    from amc_core import check
    return {'docs/supporting/project-decisions/',
            *(c.paths['decisions'] + '/' for c in check.amc_context.contexts(check.Source(root)) if c.slug)}


def spec_hash(root):
    ctx = context(root, required=False)
    if ctx is None:
        return None
    path = Path(root) / ctx.paths['spec']
    return hashlib.sha256(path.read_bytes()).hexdigest() if path.is_file() else None


def approval_record(root, record):
    if not isinstance(record, str) or not any(record.startswith(prefix) for prefix in decision_roots(root)):
        raise ValueError('Approval must be a supporting decision record')
    candidate = (Path(root) / record).resolve()
    if not candidate.is_relative_to(Path(root).resolve()) or not candidate.is_file():
        raise ValueError('Approval record missing or outside project')
    git(root, 'cat-file', '-e', 'HEAD:' + record)
    if git(root, 'status', '--porcelain', '--', record):
        raise ValueError('Approval record must be committed and unchanged')
    matches = re.findall(r'```amc-authorization\n(.*?)\n```', candidate.read_text(), re.S)
    if len(matches) != 1:
        raise ValueError('Approval record needs exactly one authorization block')
    return json.loads(matches[0])


def approved_spec(root):
    from amc_core import parse_frontmatter
    name = context(root).paths['spec']
    path = Path(root) / name
    git(root, 'cat-file', '-e', 'HEAD:' + name)
    if git(root, 'status', '--porcelain', '--', name):
        raise ValueError('Spec must be committed and unchanged')
    fields = parse_frontmatter(path)
    if fields.get('status') != 'approved' or not isinstance(fields.get('phases'), list) or not fields['phases']:
        raise ValueError('A committed approved spec with phases is required')
    return fields


def main_spec_hash(root):
    ctx = context(root, 'main', required=False)
    if ctx is None:
        return None
    result = git_process(root, ['show', 'main:' + ctx.paths['spec']])
    return hashlib.sha256(result.stdout).hexdigest() if result.returncode == 0 else None


def revoke(root):
    atomic_json(common_dir(root) / 'amc-authorizations.json', {})


def scope_complete(root, config):
    phases = (config.get('grant') or {}).get('phases', [])
    ctx = context(root, 'main', required=False)
    return ctx is not None and bool(phases) and all(type(n) is int and n > 0 and subprocess.run(
        ['git','-C',str(root),'cat-file','-e',f'main:{ctx.phase(n)}/closeout.md'],capture_output=True).returncode == 0 for n in phases)


def grant_valid(root, config, phase=None):
    grant = config.get('grant')
    if config['active_host'] != 'codex' or config['mode'] != 'one-shot' or not grant:
        return False
    ctx = context(root, required=False)
    if ctx is None or ctx.id != deliverable_id(root, 'main'):
        return False
    if grant.get('deliverable') != ctx.id or grant.get('host') != 'codex':
        return False
    keys = {'spec_hash', 'phases', 'merge', 'stops', 'approval_record', 'deliverable', 'host'}
    if set(grant) != keys:
        return False
    if grant['spec_hash'] != spec_hash(root) or grant['spec_hash'] != main_spec_hash(root) or grant['merge'] != 'local' or grant['stops'] != []:
        return False
    phases = grant['phases']
    if not isinstance(phases, list) or not phases or any(type(n) is not int or n < 1 for n in phases):
        return False
    try:
        spec = approved_spec(root)
        decision = approval_record(root, grant['approval_record'])
    except (ValueError, OSError):
        return False
    if spec.get('merge') != 'local' or phases != sorted(set(phases)) or max(phases) > len(spec['phases']):
        return False
    expected = {key: grant[key] for key in ('spec_hash', 'phases', 'merge', 'stops', 'deliverable', 'host')}
    expected['choice'] = 'approve-one-shot'
    if decision != expected:
        return False
    receipts = common_dir(root) / 'amc-authorizations.json'
    if not receipts.exists():
        return False  # Local consent receipt, not cryptographic proof of a human.
    digest = hashlib.sha256((Path(root) / grant['approval_record']).read_bytes()).hexdigest()
    if json.loads(receipts.read_text()).get(grant['approval_record']) != digest:
        return False
    if phase is None:
        phase = next((n for n in range(1, len(spec['phases']) + 1)
                      if subprocess.run(['git','-C',str(root),'cat-file','-e',
                                         f'main:{ctx.phase(n)}/closeout.md'],capture_output=True).returncode), None)
    if phase is not None and phase not in phases:
        return False
    # A grant ends once all of its phases have reached main.
    if scope_complete(root, config):
        return False
    return True


def effective_settings(root, shared, phase=None):
    config = settings(root)
    result = copy.deepcopy(shared)
    if grant_valid(root, config, phase):
        result['stops'] = []
    return result
