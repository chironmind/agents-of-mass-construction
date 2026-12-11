#!/usr/bin/env python3
"""Local settings, execution choices and authorization."""
import argparse
import contextlib
import fcntl
import hashlib
import json
import os
import re
import subprocess
import sys
import time
import tempfile
import amc_codex_review_policy as routing
import amc_questions as questions
from pathlib import Path
from amc_core import check
from amc_paths import COMMON_ROOT
from amc_state import (PLUGIN_ROOT, SIDECAR, _shared_override, git_process, approved_spec, atomic_json, common_dir,
                       git, grant_valid, main_spec_hash, revoke, settings, spec_hash,
                       context, decision_roots)


@contextlib.contextmanager
def controller_lock(root):
    with (common_dir(root) / 'amc-controller.lock').open('a') as handle:
        try:
            fcntl.flock(handle, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            raise ValueError('Another AMC controller is running') from None
        yield


def _migration_sidecar(raw, policy):
    # A shared-only project is Claude-origin when initializing its Codex sidecar.
    return {**({'active_host': 'claude'} if raw is None else raw), routing.SETTING: policy}


def _settings_oid(root, ref, name):
    return git(root, 'rev-parse', '--verify', '--quiet', f'{ref}:{name}', check=False) or None


def _working_settings_oid(root, name):
    path = root / name
    if path.is_symlink() or (path.exists() and not path.is_file()):
        raise ValueError(f'Migration needs a regular settings file: {name}')
    # Git applies this path's clean conversion even if an index flag hides a change.
    return git(root, 'hash-object', '--', name) if path.exists() else None


def _interrupted_settings_migration(root, dirty):
    names = {'amc.json', SIDECAR}
    if any(line[3:] not in names for line in dirty.splitlines()):
        return False

    def prior_json(name):
        result = git_process(root, ['cat-file', '--filters', 'HEAD:' + name])
        if result.returncode:
            raise ValueError('Cannot read committed settings: ' + name)
        return json.loads(result.stdout)

    def migrated_oid(name, value):
        # Hash the bytes atomic_json writes, using the same path conversion as Git add.
        data = (json.dumps(value, indent=2) + '\n').encode()
        result = subprocess.run(['git', '-C', str(root), 'hash-object', '--path', name, '--stdin'],
                                input=data, capture_output=True, check=True)
        return result.stdout.decode().strip()

    try:
        before = {name: _settings_oid(root, 'HEAD', name) for name in names}
        if before['amc.json'] is None:
            return False
        shared = prior_json('amc.json')
        policy = shared.pop(routing.SETTING)
        if policy not in ('usage-only', 'never'):
            return False
        sidecar = prior_json(SIDECAR) if before[SIDECAR] is not None else None
        if sidecar is not None and sidecar.get(routing.SETTING, policy) != policy:
            return False
        migrated = {'amc.json': migrated_oid('amc.json', shared), SIDECAR: before[SIDECAR]}
        if sidecar is None or routing.SETTING not in sidecar:
            migrated[SIDECAR] = migrated_oid(SIDECAR, _migration_sidecar(sidecar, policy))
        current = {name: _working_settings_oid(root, name) for name in names}
        if current[SIDECAR] != migrated[SIDECAR] or current == before:
            return False
        return all(current[name] in (before[name], migrated[name])
                   and _settings_oid(root, '', name) in (before[name], migrated[name]) for name in names)
    except (OSError, TypeError, KeyError, ValueError, AttributeError, subprocess.CalledProcessError):
        return False


def clean(root, *, settings_migration=False):
    # Keep porcelain's leading index/worktree columns for the recovery check.
    dirty = git_process(root, ['status', '--porcelain'], text=True)
    if dirty.returncode:
        raise ValueError(dirty.stderr.strip() or 'Unable to check the working tree')
    if dirty.stdout:
        if settings_migration and _interrupted_settings_migration(root, dirty.stdout):
            raise ValueError(f'Uncommitted reviewer policy migration: remove {routing.SETTING} from amc.json '
                             f'if it remains, stage amc.json and {SIDECAR}, and commit both together before retrying')
        raise ValueError('Working tree/index must be clean; preserve and resolve existing changes first')


def save_commit(root, paths, message):
    git(root, 'add', '--', *paths)
    if git(root, 'diff', '--cached', '--name-only'):
        git(root, 'commit', '--only', '-m', message, '--', *paths)


def _migrate_review_setting(root):
    """The owner invoked init on a clean, guarded main checkout."""
    from amc_core import _merge, validate_settings
    from amc_evidence import owner
    if Path(root).resolve() != owner(root):
        raise ValueError('Migrate reviewer settings from the main checkout')
    for name in ('amc.json', SIDECAR):
        original = _settings_oid(root, 'HEAD', name)
        tag = git(root, 'ls-files', '-v', '--', name)[:1]
        if (tag not in ('', 'H') or _settings_oid(root, '', name) != original
                or _working_settings_oid(root, name) != original):
            raise ValueError(f'Migration needs a committed, unchanged settings file: {name}')
    shared = json.loads((root / 'amc.json').read_text())
    policy = settings(root)[routing.SETTING]  # Validates the sidecar and rejects conflicts.
    del shared[routing.SETTING]
    defaults = _merge(json.loads((COMMON_ROOT / 'defaults.json').read_text()),
                      json.loads((PLUGIN_ROOT / 'defaults.json').read_text()))
    validate_settings(_merge(defaults, shared))
    path = root / SIDECAR
    sidecar = json.loads(path.read_text()) if path.exists() else None
    if sidecar is None or routing.SETTING not in sidecar:
        atomic_json(path, _migration_sidecar(sidecar, policy))
    atomic_json(root / 'amc.json', shared)
    save_commit(root, [SIDECAR, 'amc.json'], 'settings: move reviewer policy into Codex settings')


def initialize(root):
    from amc_core import load_settings
    from amc_evidence import owner
    if Path(root).resolve() != owner(root):
        raise ValueError('Initialize AMC from the main checkout before starting linked-worktree work')
    clean(root, settings_migration=True)
    if routing.SETTING in _shared_override(root):
        try:
            lock = check._take_run_lock(root, 'Codex reviewer settings migration', unlink_on_error=True)
        except FileExistsError:
            raise ValueError('A stage holds the run lock; finish it before migrating settings') from None
        except check.CheckError as error:
            raise ValueError(str(error)) from error
        try:
            _check_migration_work(root)
            _migrate_review_setting(root)
        finally:
            lock.unlink()
    paths = []
    config = settings(root)  # Determine origin before creating shared settings.
    if not (root / 'amc.json').exists():
        shared = load_settings(root, raw=True)
        shared.pop(routing.SETTING, None)
        atomic_json(root / 'amc.json', shared)
        paths.append('amc.json')
    if not (root / SIDECAR).exists():
        atomic_json(root / SIDECAR, config); paths.append(SIDECAR)
    load_settings(root)
    from amc_evidence import initialize as initialize_evidence
    paths += initialize_evidence(root)
    save_commit(root, paths, 'settings: initialize Codex edition')


def decision(root, question, options, answer, authorization=None, provenance=None, record=None):
    invalidated = (provenance or {}).get('scope_valid') is False
    if invalidated and authorization is not None:
        raise ValueError('An invalidated answer cannot create authorization')
    if record is None:
        ctx = context(root, required=False)
        project = authorization is not None or (provenance or {}).get('scope', {}).get('requested_action', {}).get('kind') in ('setup', 'recovery')
        folder = 'docs/supporting/project-decisions' if ctx is None or project else ctx.paths['decisions']
        record = f'{folder}/{time.time_ns()}.md'
    path = record
    from amc_evidence import inside
    target=inside(root,path)
    allowed = (bool(re.fullmatch(r'docs/(?:deliverables/d[0-9]{4,}-[a-z0-9-]+/supporting/decisions|supporting/project-decisions)/[^/]+\.md', path))
               if invalidated else any(path.startswith(prefix) for prefix in decision_roots(root)))
    if not allowed or target.suffix!='.md':
        raise ValueError('Decision record must be project supporting Markdown')
    content = ('---\ntype: log\nsummary: Recorded user decision for AMC execution.\n---\n\n'
               f'**Asked:** {question}\n\n**Options:** {json.dumps(options, ensure_ascii=False)}\n\n'
               f'**Answer:** {answer}\n')
    if authorization is not None:
        content += '\n```amc-authorization\n' + json.dumps(authorization, indent=2) + '\n```\n'
    if provenance:
        content += '\n```amc-provenance\n' + json.dumps(provenance, indent=2) + '\n```\n'
    target.parent.mkdir(parents=True, exist_ok=True)
    if target.exists():
        if target.read_text()!=content:raise ValueError('Existing decision differs; preserve '+str(target))
        return path
    fd,temporary=tempfile.mkstemp(prefix='.'+target.name+'-',dir=target.parent)
    try:
        with os.fdopen(fd,'w') as handle:
            handle.write(content);handle.flush();os.fsync(handle.fileno())
        os.link(temporary,target)
        directory=os.open(target.parent,os.O_RDONLY)
        try:os.fsync(directory)
        finally:os.close(directory)
    finally:
        if os.path.exists(temporary):os.unlink(temporary)
    return path


def ask(question, options):
    if not sys.stdin.isatty():
        raise ValueError('Run this command in your terminal to make the recorded choice')
    print(question)
    print('Use [SECRET:<name>] placeholders; do not enter credentials or tokens.')
    for number, option in enumerate(questions.choices(options), 1):
        description = ' — ' + option['description'] if option['description'] else ''
        print(f'  {number}. {option["label"]}{description}')
    return input('Answer (number, label, or your own words): ')


def authorize(root, phases=None):
    clean(root)
    if (common_dir(root) / check.RUN_LOCK).exists() or os.environ.get('CODEX_THREAD_ID') or os.environ.get('CODEX_SESSION_ID'):
        raise ValueError('Authorize from your own terminal outside an active agent/stage session')
    fields = approved_spec(root)
    if spec_hash(root) != main_spec_hash(root):
        raise ValueError('One-shot authorization requires the same approved spec on main')
    if fields['merge'] != 'local':
        raise ValueError('This edition grants one-shot only for local merges; change/reapprove spec first')
    config = settings(root)
    if config['active_host'] != 'codex':
        raise ValueError('One-shot requires an active Codex project')
    import subprocess
    remaining = [n for n in range(1, len(fields['phases']) + 1) if subprocess.run(
        ['git','-C',str(root),'cat-file','-e',f'main:{context(root).phase(n)}/closeout.md'],capture_output=True).returncode]
    if not remaining:
        raise ValueError('Every phase is complete; no one-shot work remains')
    phases = phases or remaining
    if phases != sorted(set(phases)) or min(phases) < 1 or max(phases) > len(fields['phases']):
        raise ValueError('Choose unique ascending phase numbers from the approved spec')
    if min(phases) != remaining[0]:
        raise ValueError(f'One-shot scope must start with the first unfinished phase, {remaining[0]}')
    grant = {'spec_hash': spec_hash(root), 'phases': phases,
             'merge': 'local', 'stops': []}
    grant.update(deliverable=context(root).id, host='codex')
    question = (f"Run phases {[(n,fields['phases'][n-1]) for n in phases]} of approved spec {grant['spec_hash']} in one-shot mode, "
                'including local merges into main, with no routine plan/brief/wave/merge stops? '
                'Scope changes, blockers and host permissions still require your decisions.')
    options = questions.execution_choices(stop=False)
    pending = questions.pending(question, options, questions.scope(root, 'setup', question), 'setup', numbered=True)
    answer = ask(question, options)
    envelope = questions.answer(pending, answer)
    valid = pending['scope'] == questions.scope(root, 'setup', question)
    choice = envelope['selected_option_id'] if valid else None
    record = decision(root, question, options, answer,
                      dict(grant, choice='approve-one-shot') if choice == 'approve-one-shot' else None,
                      provenance=questions.provenance(pending, envelope, valid))
    if not valid or choice is None:
        save_commit(root, [record], 'settings: record execution answer without authorization')
        raise ValueError('Execution scope changed or answer did not select a mode; no grant created')
    if choice == 'approve-one-shot':
        config.update(mode='one-shot', grant=dict(grant, approval_record=record))
    else:
        config.update(mode='guided', grant=None)
    atomic_json(root / SIDECAR, config)
    save_commit(root, [record, SIDECAR], 'settings: execution mode chosen by user')
    if choice == 'approve-one-shot':
        receipt = common_dir(root) / 'amc-authorizations.json'
        saved = json.loads(receipt.read_text()) if receipt.exists() else {}
        saved[record] = hashlib.sha256((root / record).read_bytes()).hexdigest()
        atomic_json(receipt, saved)


def execution_choice(root, prompt):
    """Controller-only setup, before a stage, using a real host question callback.

    This supported route preserves the standalone authorize command's agent guard.
    Caller owns controller_lock; answer provenance is an audit trail, not authentication.
    """
    root = Path(root)
    clean(root)
    if (common_dir(root) / check.RUN_LOCK).exists():
        raise ValueError('Choose execution mode outside an active AMC stage')
    fields = approved_spec(root)
    before = spec_hash(root)
    if before != main_spec_hash(root):
        raise ValueError('Execution choice requires the same approved spec on main')
    config = settings(root)
    if config['active_host'] != 'codex':
        raise ValueError('PBBM requires an active Codex project')
    remaining = [n for n in range(1, len(fields['phases']) + 1)
                 if not git(root, 'ls-tree', '--name-only', 'main', '--', f'{context(root).phase(n)}/closeout.md')]
    if not remaining:
        return 'done'
    options = questions.execution_choices(local=fields['merge'] == 'local')
    question = (f'PBBM for approved spec {before}. Choose Approve one shot to run remaining phases '
                f'{[(n, fields["phases"][n-1]) for n in remaining]} including local merges with no routine '
                f'plan/brief/wave/merge stops, or Keep guided to complete phase {remaining[0]} with '
                'configured approvals in this same invocation. Scope changes, blockers and host permissions '
                'still need actual decisions. Choose stop to leave the work saved.')
    if fields['merge'] != 'local':
        question = (f'PBBM for approved spec {before}: complete phase {remaining[0]} with configured '
                    'approvals, or stop? PR merge remains subject to its actual approval; one-shot PR '
                    'execution is not supported.')
    while True:
        pending = questions.pending(question, options, questions.scope(root, 'setup', question), 'setup')
        reply = prompt(question, options)
        answer = reply['answer']
        if not isinstance(answer, str) or not answer.strip():
            raise ValueError('No execution choice supplied')
        if reply.get('id'): pending['id'] = reply['id']
        if reply.get('provenance', {}).get('numbered_menu_shown'): pending['numbered'] = True
        presentation = reply.get('provenance') or {}
        pending['question_reference'] = presentation.get('question_reference')
        pending['context'] = presentation.get('context')
        if presentation.get('legacy_question_id'):
            pending['legacy_pending'] = {'id': presentation['legacy_question_id']}
        envelope = questions.answer(pending, {k: reply[k] for k in
                    ('version', 'id', 'answer', 'selected_option_id', 'selection_source')}
                    if reply.get('version') == 2 else answer)
        valid = reply.get('scope_valid', True) and pending['scope'] == questions.scope(root, 'setup', question)
        choice = envelope['selected_option_id'] if valid else None
        provenance = dict(reply.get('provenance') or {}, **questions.provenance(pending, envelope, valid))
        # Recheck the state after the user took time to answer, before recording authority.
        try:
            clean(root)
        except ValueError:
            provenance['scope_valid'] = False
            provenance['selected_option_id'] = None
            record = decision(root, question, options, answer, provenance=provenance)
            save_commit(root, [record], 'settings: retain execution answer after working-tree change')
            raise
        if (not valid or before != spec_hash(root) or before != main_spec_hash(root)
                or settings(root)['active_host'] != 'codex'
                or (common_dir(root) / check.RUN_LOCK).exists()):
            record = decision(root, question, options, answer, provenance=provenance)
            save_commit(root, [record], 'settings: execution answer invalidated by changed state')
            raise ValueError('Execution scope changed while awaiting the answer; no grant created')
        grant = {'spec_hash': before, 'phases': remaining, 'merge': 'local', 'stops': []}
        grant.update(deliverable=context(root).id, host='codex')
        record = decision(root, question, options, answer,
                          dict(grant, choice='approve-one-shot') if choice == 'approve-one-shot' else None,
                          provenance=provenance)
        if choice not in [c['id'] for c in options]:
            save_commit(root, [record], 'settings: record unclear execution choice')
            raise ValueError('Execution setup paused: resolve the recorded change request before '
                             'asking for a mode again. Answer: ' + answer + '\nRecord: ' + record)
        if choice == 'stop':
            save_commit(root, [record], 'settings: PBBM stopped by user')
            return 'stop'
        revoke(root)
        config.update(mode='one-shot' if choice == 'approve-one-shot' else 'guided',
                      grant=dict(grant, approval_record=record) if choice == 'approve-one-shot' else None)
        atomic_json(root / SIDECAR, config)
        save_commit(root, [record, SIDECAR], 'settings: PBBM execution mode chosen by user')
        if choice == 'approve-one-shot':
            receipt = common_dir(root) / 'amc-authorizations.json'
            saved = json.loads(receipt.read_text()) if receipt.exists() else {}
            saved[record] = hashlib.sha256((root / record).read_bytes()).hexdigest()
            atomic_json(receipt, saved)
        return config['mode']


def _check_migration_work(root):
    worktrees = []
    for record in git(root, 'worktree', 'list', '--porcelain').split('\n\n'):
        fields = record.splitlines()
        if any(re.match(r'branch refs/heads/amc/d[0-9]+/brief/', field) for field in fields):
            worktrees.append(fields[0].removeprefix('worktree '))
    if worktrees:
        raise ValueError('Open brief worktrees prevent reviewer settings migration: ' + ', '.join(worktrees)
                         + '. Use the previous AMC installation to finish or recover the open briefs. '
                         'Once the build has removed their worktrees, rerun init from the main checkout.')
    directory = common_dir(root)
    checkpoint = directory / 'amc-controller.json'
    if checkpoint.exists():
        state = json.loads(checkpoint.read_text())
        if state.get('state') in ('running', 'interrupted', 'pending') or state.get('workers'):
            raise ValueError(f'Unresolved controller state in {checkpoint}. Use the previous AMC installation '
                             'to answer the pending question or recover the controller and its workers, '
                             'then rerun init from the main checkout.')
    for path in (directory / 'amc-runs').rglob('*.json'):
        if json.loads(path.read_text()).get('state') != 'merged':
            raise ValueError(f'Unfinished brief at {path}. Use the previous AMC installation to finish '
                             'or recover the brief, then rerun init from the main checkout.')


def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument('--root',default='.')
    sub=p.add_subparsers(dest='command',required=True)
    for name in ('init','guided'): sub.add_parser(name)
    sub.add_parser('authorize').add_argument('--phases', help='explicit comma-separated phase subset')
    sub.add_parser('grant-check').add_argument('--phase', type=int, required=True)
    args=p.parse_args();root=Path(args.root).resolve()
    try:
        if args.command=='grant-check':
            # Read-only: callable by a stage while its parent holds the controller lock.
            config=settings(root)
            valid=grant_valid(root,config,args.phase)
            print(json.dumps({'valid':valid,'phase':args.phase,
                              'approval_record':config['grant']['approval_record'] if valid else None}))
            return 0 if valid else 1
        with controller_lock(root):
            if args.command=='init': initialize(root)
            elif args.command=='authorize': authorize(root,[int(n) for n in args.phases.split(',')] if args.phases else None)
            elif args.command=='guided':
                revoke(root);clean(root);config=settings(root);config.update(mode='guided',grant=None);atomic_json(root/SIDECAR,config);save_commit(root,[SIDECAR],'settings: guided mode selected by user')
        return 0
    except (ValueError,OSError) as error:
        print('FAIL '+str(error),file=sys.stderr);return 1

if __name__=='__main__': raise SystemExit(main())
