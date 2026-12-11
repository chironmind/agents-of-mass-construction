#!/usr/bin/env python3
"""Provider-aware usage ledger and bounded account readings."""
import argparse
import contextlib
import copy
import datetime
import fcntl
import hashlib
import json
import os
import re
import time
import uuid
from pathlib import Path
from amc_state import atomic_json, common_dir, git


def _read_ledger(path):
    data = json.loads(path.read_text()) if path.exists() else {'sessions': {}, 'windows': {}, 'warnings': []}
    data.setdefault('registrations', {})
    return data


@contextlib.contextmanager
def ledger(root):
    directory = common_dir(root)
    with (directory / 'amc-codex-usage.lock').open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        path = directory / 'amc-codex-usage.json'
        data = _read_ledger(path)
        yield data
        atomic_json(path, data)


def native_id(value):
    try:
        return str(uuid.UUID(value)) if isinstance(value, str) and str(uuid.UUID(value)) == value else None
    except ValueError:
        return None


def session_home(sessions=None):
    return Path(sessions or os.environ.get('CODEX_HOME', Path.home() / '.codex')) / 'sessions'


def confirmed_thread(root, session=None, sessions=None):
    """Only host-supplied identity plus matching metadata, never newest-file/cwd inference."""
    from amc_evidence import owner
    values = {v for v in (os.environ.get('CODEX_THREAD_ID'), os.environ.get('CODEX_SESSION_ID')) if v}
    if session is None:
        session = next(iter(values)) if len(values) == 1 else None
    if not native_id(session):
        return {'session_id': None, 'reason': 'native thread identity unavailable or inconsistent'}
    matches = list(session_home(sessions).rglob('rollout-*-' + session + '.jsonl'))
    if len(matches) != 1:
        return {'session_id': None, 'reason': 'native thread metadata missing or ambiguous'}
    with matches[0].open() as handle:
        meta = json.loads(handle.readline()).get('payload', {})
    if meta.get('id') != session or meta.get('cwd') not in {str(Path(root).resolve()), str(owner(root))}:
        return {'session_id': None, 'reason': 'native thread metadata does not match this project'}
    return {'session_id': session, 'metadata': str(matches[0])}


def register(root, session, provider, role, stage, model, effort=None, parent=None, since=None):
    if provider == 'codex' and not native_id(session):
        if not isinstance(session, str) or not session.startswith('/root/'):
            raise ValueError('Codex identity must be a native UUID or a /root/ collaboration alias')
        if parent is not None and not native_id(parent):
            raise ValueError('Alias parent must be a confirmed native UUID')
        if since is not None and (not isinstance(since, (int,float)) or since < 0):
            raise ValueError('Alias start must be a Unix timestamp from before dispatch')
        key = hashlib.sha256(json.dumps([parent, session, since]).encode()).hexdigest()[:24]
        with ledger(root) as data:
            entry = data['registrations'].setdefault(key, {'alias':session, 'parent':parent,
                'since':since, 'session_id':None, 'state':'unresolved', 'cwd':str(Path(root).resolve())})
            entry.update(provider=provider, role=role, stage=stage, model=model, effort=effort)
            entry['reason'] = 'awaiting native metadata' if parent and since is not None else 'confirmed parent/start bound unavailable'
        return key
    with ledger(root) as data:
        entry = data['sessions'].setdefault(session, {})
        entry.update(provider=provider, role=role, stage=stage, model=model, effort=effort)
        entry.setdefault('cwd', str(Path(root).resolve()))
    return session


def codex_tokens(root, session, total):
    with ledger(root) as data:
        entry = data['sessions'].setdefault(session, {'provider': 'codex', 'role': 'unknown', 'stage': 'unknown', 'model': 'unknown'})
        update_tokens(entry, total)


def update_tokens(entry, total):
    keys = ('inputTokens', 'cachedInputTokens', 'cacheWriteInputTokens', 'outputTokens', 'reasoningOutputTokens')
    if any(type(total.get(k, 0)) is not int or total.get(k, 0) < 0 for k in keys):
        raise ValueError('Invalid native token counters')
    previous = entry.get('tokens', {})
    # Repeated cumulative events and late older events must not charge a session twice.
    entry['tokens'] = {k: max(previous.get(k, 0), total.get(k, 0)) for k in keys}
    entry['measured_at'] = time.time()


def windows(root, provider, readings, now=None):
    now = time.time() if now is None else now
    with ledger(root) as data:
        for duration, percent, resets in readings:
            if duration not in (300, 10080) or not isinstance(percent, (int, float)) or not 0 <= percent <= 100:
                continue
            data['windows'][f'{provider}_{duration}'] = {'used': percent, 'resets': resets, 'measured_at': now}


def codex_limits(root, result, now=None):
    readings = []
    limits = result.get('rateLimits') or {}
    for name in ('primary', 'secondary'):
        window = limits.get(name)
        if window:
            readings.append((window.get('windowDurationMins'), window.get('usedPercent'), window.get('resetsAt')))
    windows(root, 'codex', readings, now)


def claude_review(root, metadata, stage):
    session = metadata['session_id']
    register(root, session, 'claude', 'reviewer', stage, metadata['model'], metadata['effort'])
    usage = metadata.get('usage') or {}
    with ledger(root) as data:
        counts = {
            'inputTokens': usage.get('input_tokens', 0),
            'cachedInputTokens': usage.get('cache_read_input_tokens', 0),
            'cacheWriteInputTokens': usage.get('cache_creation_input_tokens', 0),
            'outputTokens': usage.get('output_tokens', 0)}
        if metadata.get('native_result_id'):
            _claude_result(data['sessions'][session], metadata['native_result_id'], counts)
        else:
            data['sessions'][session]['tokens'] = counts
        data['sessions'][session]['measured_at'] = time.time()
        data['sessions'][session]['accepted_review'] = True
    # Continuity invokes capture account windows at dispatch, never by replaying an old import.
    if not metadata.get('native_result_id'): claude_limits(root, metadata.get('rate_limits', []))


def claude_limits(root, infos):
    """Retain native windows from any attempt, including quota errors and preflight."""
    # Stream format is versioned/internal: only observed fields count.
    readings = []
    for info in infos:
        if not isinstance(info, dict): continue
        for name, window in (info.get('unifiedWindows') or {}).items():
            duration = {'five_hour': 300, 'seven_day': 10080}.get(name)
            if duration and isinstance(window, dict) and type(window.get('utilization')) in (int, float):
                readings.append((duration, window['utilization'] * 100, window.get('resetsAt')))
    windows(root, 'claude', readings)


def claude_attempt(root, session, result, stage, attempt, accepted):
    """Failed transports retain observed usage without fabricating an executed model (run 5 F2)."""
    models = result.get('modelUsage') or {}
    model = next(iter(models)) if len(models) == 1 else 'unverified'
    register(root, session, 'claude', 'probe' if stage == 'preflight' else 'reviewer', stage, model)
    with ledger(root) as data:
        item = data['sessions'][session]
        item.update(attempt=attempt, accepted_review=accepted and stage != 'preflight')
        usage = result.get('usage')
        if isinstance(usage, dict) and 'input_tokens' in usage and 'output_tokens' in usage:
            counts = {camel:usage.get(snake, 0) for camel,snake in (
                ('inputTokens','input_tokens'), ('cachedInputTokens','cache_read_input_tokens'),
                ('cacheWriteInputTokens','cache_creation_input_tokens'), ('outputTokens','output_tokens'))}
            if all(type(v) is int and v >= 0 for v in counts.values()):
                if result.get('uuid'):
                    _claude_result(item, result['uuid'], counts)
                else:
                    item['tokens'] = counts
                item['measured_at'] = time.time()


def _claude_result(item, result_id, counts):
    """Result usage is invocation-additive; modelUsage is session-cumulative and unused."""
    if not native_id(result_id) or any(type(v) is not int or v < 0 for v in counts.values()):
        raise ValueError('Invalid Claude result identity/counters')
    turns = item.setdefault('native_results', {})
    if result_id in turns and turns[result_id] != counts:
        raise ValueError('Claude result identity reused with different counters')
    turns[result_id] = counts
    item['tokens'] = {key: sum(row.get(key, 0) for row in turns.values()) for key in counts}


def read_ledger(root):
    """Atomic writer snapshots are readable without creating files or taking an index lock."""
    return _read_ledger(common_dir(root) / 'amc-codex-usage.json')


def committed_reviewers(root):
    """Read the Claude edition's Codex reviewer identities from committed laps."""
    from amc_core import check
    revision = git(root, 'rev-parse', '--verify', 'HEAD', check=False)
    result = {}
    if revision:
        source = check.Source(root, revision)
        for delivery in check.amc_context.contexts(source):
            src = check.Source(root, revision, delivery.id)
            for subject, lap, path in check._lap_paths(src, delivery.paths['reviews']):
                fields = src.frontmatter(path) or {}
                sid = native_id(fields.get('codex_session'))
                if (sid and fields.get('type') == 'review' and fields.get('reviewer') == 'codex'
                        and fields.get('verdict') in check.VERDICTS and str(fields.get('lap')) == str(lap)
                        and fields.get('reviewer_model') and fields.get('reviewer_effort')
                        and 'bundle_hash' not in fields):
                    result.setdefault(sid, dict(provider='codex', role='reviewer', stage=subject,
                        model=fields['reviewer_model'], effort=fields['reviewer_effort'], accepted_review=True))
    return result


def refresh_sessions(root, sessions=None, snapshot=None, reviewers=None):
    """Resolve exact parent/alias/time metadata, then read only identified session bodies."""
    home = session_home(sessions)
    access = ledger if snapshot is None else lambda root: contextlib.nullcontext(snapshot)
    with access(root) as data:
        for sid, item in list(data['sessions'].items()):
            if item['provider'] == 'codex' and not native_id(sid):
                data['registrations'].setdefault('legacy:' + sid, dict(item, alias=sid, parent=None,
                    since=None, session_id=None, state='unresolved', reason='legacy entry lacks confirmed parent/start bound'))
                del data['sessions'][sid]
        registrations = copy.deepcopy(data['registrations'])
        registered = {sid:copy.deepcopy(item) for sid,item in data['sessions'].items() if item['provider']=='codex'}
    # Foreign rows belong to this revision's report. Do not persist inferred registrations.
    owned = set(data['sessions']) | {reg.get('session_id') for reg in registrations.values()}
    foreign = {sid: row for sid, row in (reviewers or {}).items() if sid not in owned}
    registered.update(foreign)
    if foreign:
        worktrees = {line[9:] for line in git(root, 'worktree', 'list', '--porcelain').splitlines()
                     if line.startswith('worktree ')}
        brief_root = common_dir(root) / 'amc-worktrees'
    if not home.exists():
        return foreign
    pending = [r for r in registrations.values() if not r.get('session_id') and r.get('parent') and r.get('since') is not None]
    catalog = {}
    for path in home.rglob('rollout-*.jsonl'):
        if not pending and not any(path.name.endswith('-'+sid+'.jsonl') for sid in registered): continue
        try:
            with path.open() as handle: header=json.loads(handle.readline())
            if header.get('type') != 'session_meta': continue
            meta=header['payload']; sid=meta['id']
            if not native_id(sid): continue
            catalog.setdefault(sid, []).append((path, meta))
        except (OSError, ValueError, KeyError):
            continue
    for key, reg in registrations.items():
        if reg.get('session_id') or not reg.get('parent') or reg.get('since') is None: continue
        parents = catalog.get(reg['parent'], [])
        if len(parents) != 1 or parents[0][1].get('cwd') != reg['cwd']:
            with access(root) as data:
                data['registrations'][key].update(state='unresolved',reason='parent metadata not confirmed for this project')
            continue
        later = [r['since'] for r in registrations.values() if r.get('parent')==reg['parent']
                 and r.get('alias')==reg['alias'] and r.get('since') is not None and r['since'] > reg['since']]
        until = min(later) if later else float('inf')
        candidates=[]
        for sid, matches in catalog.items():
            for path, meta in matches:
                source=meta.get('source', {})
                spawn=source.get('subagent', {}).get('thread_spawn', {}) if isinstance(source,dict) else {}
                try: stamp=datetime.datetime.fromisoformat(meta['timestamp'].replace('Z','+00:00')).timestamp()
                except (KeyError,ValueError): continue
                if (spawn.get('parent_thread_id')==reg['parent'] and spawn.get('agent_path')==reg['alias']
                    and meta.get('cwd')==reg['cwd'] and reg['since'] <= stamp < until): candidates.append(sid)
        with access(root) as data:
            target=data['registrations'][key]
            if len(candidates)==1:
                sid=candidates[0]
                target.update(session_id=sid,state='resolved',reason=None)
                item={k:reg[k] for k in ('provider','role','stage','model','effort','cwd')}
                item.update(alias=reg['alias'], parent=reg['parent'])
                data['sessions'].setdefault(sid,{}).update(item)
                registered[sid]=item
                foreign.pop(sid, None)
            else:
                target.update(state='unresolved',reason='ambiguous native metadata' if candidates else 'native metadata not found')
    for sid, item in registered.items():
        matches=catalog.get(sid, [])
        if len(matches)!=1: continue
        path,meta=matches[0]
        cwd = meta.get('cwd')
        if sid in foreign:
            if not isinstance(cwd, str):
                continue
            # The run's canonical brief cwd still identifies a removed brief worktree.
            brief = Path(cwd)
            if cwd not in worktrees and not (brief.parent.parent == brief_root and
                    re.fullmatch(r'd[0-9]{4,}', brief.parent.name) and
                    re.fullmatch(r'phase-[1-9][0-9]*-[a-z0-9]+(?:-[a-z0-9]+)*', brief.name)):
                continue
            item['cwd'] = cwd
        elif cwd != item.get('cwd'):
            continue
        latest = None
        updates, peak, compactions = 0, 0, 0
        bindings = set()
        with path.open() as handle:
            for line in handle:
                try:
                    event = json.loads(line)
                except json.JSONDecodeError:
                    continue
                payload = event.get('payload', {})
                if event.get('type') == 'compacted' or payload.get('type') == 'context_compacted':
                    compactions += 1
                if event.get('type') == 'turn_context':
                    bindings.add((payload.get('model'), payload.get('effort')))
                info = payload.get('info') or {}
                if event.get('type') == 'event_msg' and payload.get('type') == 'token_count' and info.get('total_token_usage'):
                    if info['total_token_usage'] != latest:
                        updates += 1
                        peak = max(peak, (info.get('last_token_usage') or {}).get('input_tokens', 0))
                    latest = info['total_token_usage']
        target = contextlib.nullcontext({'sessions': foreign}) if sid in foreign else access(root)
        with target as data:
            entry = data['sessions'][sid]
            if latest:
                update_tokens(entry, {camel: latest.get(snake, 0) for camel, snake in (
                    ('inputTokens','input_tokens'), ('cachedInputTokens','cached_input_tokens'),
                    ('cacheWriteInputTokens','cache_write_input_tokens'), ('outputTokens','output_tokens'),
                    ('reasoningOutputTokens','reasoning_output_tokens'))})
            entry['native'] = {'path':str(path), 'version':meta.get('cli_version'),
                'started_at':meta.get('timestamp'), 'counter_updates':updates,
                'peak_request_input':peak if updates else None, 'compaction_records':compactions}
            if bindings:
                entry['observed_bindings'] = [{'model':m,'effort':e} for m,e in sorted(bindings,key=str)]
    return foreign


def budget(root, provider, count, usage, now=None):
    if type(count) is not int or count < 1 or provider not in ('codex', 'claude'):
        raise ValueError('Budget needs provider and positive batch size')
    now = time.time() if now is None else now
    required = [(300, usage['claude_five_hour_max']), (10080, usage['claude_weekly_max'])] if provider == 'claude' else [(10080, usage['codex_weekly_max'])]
    estimate = usage['default_lap_pct' if provider == 'claude' else 'default_spawn_pct'] * count
    unknown, stopped = [], []
    with ledger(root) as data:
        # Codex five-hour readings, when supplied, use the same configured short-window cap.
        if provider == 'codex' and 'codex_300' in data['windows']:
            required.insert(0, (300, usage['claude_five_hour_max']))
        for duration, maximum in required:
            key = f'{provider}_{duration}'
            reading = data['windows'].get(key)
            if not reading or not 0 <= now - reading['measured_at'] <= 300 or not isinstance(reading.get('resets'), (int, float)) or reading['resets'] <= now:
                unknown.append(key)
            elif reading['used'] + estimate + usage['save_reserve_pct'] > maximum:
                stopped.append(f"{key} {reading['used']}% resets {reading['resets']}")
    return ('stop: ' + '; '.join(stopped)) if stopped else ('unknown ' + ', '.join(unknown) if unknown else 'ok')


def report(root, read_only=False, sessions=None):
    data = read_ledger(root) if read_only else None
    reviewers = refresh_sessions(root, sessions=sessions, snapshot=data, reviewers=committed_reviewers(root))
    if data is None:
        data = read_ledger(root)
    for sid, row in reviewers.items():
        data['sessions'].setdefault(sid, row)
    # Omit obsolete attribution in the report's snapshot. Historical ledger rows keep their evidence.
    for table in ('sessions', 'registrations'):
        for row in data[table].values():
            row.pop('deliverable', None)
    return {'sessions': data['sessions'], 'windows': data['windows'],
            'registrations':data['registrations'], 'coverage':coverage(data),
            'refresh':data.get('refresh'),
            'limits': 'Unknown historical sessions are not attributed. Codex input includes cached input; Claude input excludes cache reads/writes. No cost or detailed context-source estimate.'}


def coverage(data):
    return {'unresolved':[{'key':k,'alias':v.get('alias'),'reason':v.get('reason')}
                          for k,v in data['registrations'].items() if not v.get('session_id')],
            'unmeasured_sessions':[sid for sid,v in data['sessions'].items() if 'tokens' not in v],
            'orchestrator_measured':any(v.get('role')=='orchestrator' and 'tokens' in v for v in data['sessions'].values())}


def refresh_from_server(root, server):
    try:
        if server is None:
            raise RuntimeError('App-server unavailable')
        codex_limits(root, server.call('account/rateLimits/read', {}, timeout=15))
        result = {'state':'ok','measured_at':time.time()}
    except (OSError, RuntimeError, TimeoutError, ValueError) as error:
        result = {'state':'unverified','measured_at':time.time(),'error':type(error).__name__,
                  'evidence':str(server.stderr_path) if getattr(server,'stderr_path',None) else None}
    with ledger(root) as data:
        data['refresh'] = result
    return result


def refresh_limits(root):
    from amc_rpc import AppServer
    server = None
    try:
        with AppServer(root) as server:
            server.initialize()
            result = refresh_from_server(root, server)
    except (OSError, RuntimeError, TimeoutError, ValueError) as error:
        result = {'state':'unverified','measured_at':time.time(),'error':type(error).__name__,
                  'evidence':str(getattr(server, 'stderr_path', None)) if server else getattr(error,'evidence_path',None)}
    with ledger(root) as data:
        data['refresh'] = result
    return result


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--root', default='.')
    sub = p.add_subparsers(dest='command', required=True)
    r = sub.add_parser('report')
    r.add_argument('--read-only', action='store_true', help='refresh in memory; never write the project ledger')
    r = sub.add_parser('register')
    for key in ('session','role','stage','model','effort'): r.add_argument('--'+key,required=True)
    r.add_argument('--parent'); r.add_argument('--since',type=float)
    me = sub.add_parser('identity')
    me.add_argument('--session')
    b = sub.add_parser('budget'); b.add_argument('--provider', choices=['codex','claude'], required=True); b.add_argument('--count', type=int, default=1)
    args = p.parse_args()
    if args.command == 'register':
        key=register(args.root,args.session,'codex',args.role,args.stage,args.model,args.effort,args.parent,args.since)
        print(json.dumps({'registration':key}))
        return 0
    if args.command == 'identity':
        print(json.dumps(confirmed_thread(args.root,args.session)));return 0
    if args.command == 'report':
        print(json.dumps(report(args.root, read_only=args.read_only), indent=2)); return 0
    from amc_core import load_settings
    refresh = refresh_limits(args.root)
    result = budget(args.root, args.provider, args.count, load_settings(args.root)['usage'])
    print(result)
    if refresh['state'] != 'ok':
        print('Account usage unverified; evidence: ' + str(refresh.get('evidence')), file=__import__('sys').stderr)
    return int(result.startswith('stop:'))

if __name__ == '__main__':
    raise SystemExit(main())
