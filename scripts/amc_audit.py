#!/usr/bin/env python3
"""Read-only native AMC usage audit; no model calls or ledger writes."""
import argparse
import collections
import datetime
import json
from pathlib import Path

from amc_usage import report, session_home


def aggregate(rows):
    groups = {}
    for row in rows:
        key = '/'.join(str(row.get(k, 'unknown')) for k in ('provider', 'stage', 'role'))
        group = groups.setdefault(key, {'sessions':0, 'without_counters':0, 'tokens':{}})
        group['sessions'] += 1
        group['without_counters'] += 'tokens' not in row
        for name, value in row.get('tokens', {}).items():
            group['tokens'][name] = group['tokens'].get(name, 0) + value
    return groups


def stamp(value):
    result = datetime.datetime.fromisoformat(value.replace('Z', '+00:00'))
    if result.tzinfo is None:
        raise ValueError('Audit timestamps need a timezone')
    return result


def nearby(root, registered, start, end, sessions=None):
    """Opt-in, exact cwd/time candidates only; proximity never establishes attribution."""
    low, high = stamp(start), stamp(end)
    if low > high: raise ValueError('Audit start is later than end')
    result, skipped = [], []
    for path in session_home(sessions).rglob('rollout-*.jsonl'):
        try:
            with path.open() as handle:
                event = json.loads(handle.readline())
                if event.get('type') != 'session_meta': continue
                meta = event['payload']
                if (meta['id'] in registered or meta.get('cwd') != str(Path(root).resolve())
                        or not low <= stamp(meta['timestamp']) <= high): continue
                source = meta.get('source', {})
                row = {'session':meta['id'], 'provider':'codex', 'stage':'unattributed',
                       'role':'host guardian' if source == {'subagent':{'other':'guardian'}} else 'unregistered',
                       'source':source, 'version':meta.get('cli_version'), 'path':str(path)}
                for number,line in enumerate(handle,2):
                    try: e = json.loads(line)
                    except ValueError:
                        skipped.append({'path':str(path),'line':number,'reason':'invalid event JSON'});continue
                    try:
                        if 'timestamp' not in e or not low <= stamp(e['timestamp']) <= high:
                            if 'timestamp' not in e:skipped.append({'path':str(path),'line':number,'reason':'missing event timestamp'})
                            continue
                    except (ValueError,TypeError,AttributeError):
                        skipped.append({'path':str(path),'line':number,'reason':'invalid event timestamp'});continue
                    p = e.get('payload', {})
                    total = (p.get('info') or {}).get('total_token_usage')
                    if e.get('type') == 'event_msg' and p.get('type') == 'token_count' and total:
                        row['tokens'] = {camel:total.get(snake,0) for camel,snake in (
                            ('inputTokens','input_tokens'), ('cachedInputTokens','cached_input_tokens'),
                            ('outputTokens','output_tokens'), ('reasoningOutputTokens','reasoning_output_tokens'))}
                result.append(row)
        except (OSError, ValueError, KeyError,TypeError,AttributeError) as error:
            skipped.append({'path':str(path),'reason':'unreadable or invalid session metadata: '+type(error).__name__})
    return result, skipped


def audit(root, sessions=None, start=None, end=None):
    if bool(start) != bool(end): raise ValueError('Both --from and --to are required for unregistered session discovery')
    native = report(root, read_only=True, sessions=sessions)
    entries = [{'session':sid, **v} for sid,v in native['sessions'].items()]
    versions = collections.Counter(row.get('native', {}).get('version', 'unverified') for row in entries if row['provider']=='codex')
    attempts, unreadable = [], []
    for path in (Path(root)/'docs/supporting/temp/amc').glob('*/manifest.json'):
        try:
            record = json.loads(path.read_text())
            if record.get('kind') != 'review': continue
            attempts.append({k:record.get(k) for k in ('id','label','state','started_at','diagnostic','deliverable')})
        except (OSError, ValueError): unreadable.append(str(path))
    extra, skipped = nearby(root, native['sessions'], start, end, sessions) if start else ([],[])
    return {'generated_at':datetime.datetime.now(datetime.timezone.utc).isoformat(),
            'root':str(Path(root).resolve()), 'read_only':True,
            'registered':{'totals':aggregate(entries), 'sessions':entries, 'versions':dict(versions)},
            'coverage':native['coverage'], 'windows':native['windows'],
            'review_attempts':attempts, 'unreadable_attempt_manifests':unreadable,
            'completed_reviews':sum(v.get('accepted_review') is True for v in entries),
            'unregistered':{'discovery_window':[start,end] if start else None,
                            'totals':aggregate(extra), 'sessions':extra,'skipped_records':skipped},
            'limits':[
                'Registered totals cover the project ledger, not a requested time slice. Discovery window applies only to unregistered sessions.',
                'Codex input includes cached input; reasoning output is included in output. Claude input excludes cache reads and writes.',
                'Missing counters are unknown, not zero. Cumulative counters are counted once per native identity.',
                'Unregistered and host guardian candidates are separate and never added to AMC totals; cwd proximity is not attribution.',
                'Observed transcript fields are versioned implementation details; peaks and compaction records are evidence, not context-source or cost estimates.',
                'Review attempts may include failures and preflight probes. Completed reviews require accepted_review, not just a process exit.',
                'No ledger, lock, Git index, project file or account state was written by this audit.']}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--root', default='.')
    p.add_argument('--sessions', help='alternate CODEX_HOME containing sessions/ (for archived evidence)')
    p.add_argument('--from', dest='start'); p.add_argument('--to', dest='end')
    args = p.parse_args()
    print(json.dumps(audit(args.root,args.sessions,args.start,args.end),indent=2))


if __name__ == '__main__': main()
