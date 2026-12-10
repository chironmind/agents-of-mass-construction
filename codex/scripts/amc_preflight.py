#!/usr/bin/env python3
"""Check the invoking host before first-stage work; run 5 section 5."""
import argparse
import json
import os
from pathlib import Path

import amc_codex_review_policy as routing
from amc_evidence import Execution
from amc_package import identity as package_identity
from amc_review import invoke, review_selected as review, select_reviewer
from amc_state import git, require_migrated_settings, settings
from amc_usage import confirmed_thread, refresh_limits


def review_budget_preflight(root):
    from amc_core import CheckError, load_settings
    from amc_evidence import owner
    from amc_review_budget import binding_record, qualified, qualify, qualification_command
    require_migrated_settings(root)
    selected=None;run=Execution(root,'review-probe','budget-preflight')
    try:
        common=load_settings(root);config=settings(root)
        selection_evidence={}
        selected=select_reviewer(root,config,common,evidence=selection_evidence)
        run.update('prepared',selection=selected,selection_evidence=selection_evidence)
        provider=selected['provider']
        if provider is None:
            run.update('stopped',selection=selected,diagnostic=selected['reason'])
            return {'state':'stopped','selection':selected,'diagnostic':selected['reason']}
        binding=config['reviewer' if provider=='claude' else 'reviewer_fallback']
        actual=binding_record(root,provider,binding)
        receipt=qualified(root,actual) or qualify(root,provider,binding)
        resumes=[]
        from amc_review import subject_scope
        for path in (owner(root)/'docs/supporting/temp/amc').glob('review-*/manifest.json'):
            data=json.loads(path.read_text());scope=data.get('review_scope') or {}
            if data.get('diagnostic')!='Review profile unqualified' or not data.get('resume_command') or not scope.get('subject'):continue
            try:pending=subject_scope(root,scope['subject'])
            except (CheckError,ValueError,KeyError):continue
            if pending != scope: continue
            resumes.append({'attempt':data['id'],'review_scope':scope,'command':data['resume_command']})
        run.update('qualified',receipt=receipt['receipt'])
        record=str(run.record.relative_to(owner(root)))
        git(owner(root),'add','--',record)
        git(owner(root),'commit','--only','-m','amc: record review budget preflight', '--',record)
        return {'state':'qualified','selection':selected,'receipt':receipt['receipt'],
                'receipt_sha256':receipt['receipt_sha256'],'resume_reviews':resumes,
                'completed_review_laps_added':0}
    except Exception as error:
        run.update('failed',diagnostic='Review profile unqualified',exception_type=type(error).__name__)
        return {'state':'unqualified','diagnostic':'Review profile unqualified','error_type':type(error).__name__,
                'selection':selected,'attempt':getattr(error,'qualification_attempt',str(run.path)),'resume_command':qualification_command(root)}


def preflight(root, host='unspecified', route='normal host policy; route not supplied'):
    require_migrated_settings(root)
    run = Execution(root, 'preflight', 'host')
    checks = {}
    run.update('started', host=host, route=route, package_hash=package_identity(), reviewer=settings(root)['reviewer'],
               codex_reviewer=settings(root)[routing.CHOICE],
               sandbox_network_disabled=os.environ.get('CODEX_SANDBOX_NETWORK_DISABLED', 'unknown'))
    try:
        git(root, 'status', '--porcelain')
        checks['git'] = {'state':'verified', 'excluded_paths':['archive/'] if settings(root)['exclude_archives'] else []}
    except (ValueError,OSError) as error:
        checks['git'] = {'state':'unverified', 'error':type(error).__name__}
    try:
        identity = confirmed_thread(root)
    except (OSError,ValueError) as error:
        identity = {'session_id':None, 'reason':type(error).__name__}
    checks['identity'] = dict(identity, state='verified' if identity['session_id'] else 'unverified')
    checks['account'] = refresh_limits(root)
    signing = git(root, 'config', '--type=bool', '--get', 'commit.gpgsign', check=False) == 'true'
    checks['signing'] = {'state':'not-required'}
    if signing:
        try:
            # A signed, unreferenced commit object verifies the configured signing route.
            # No branch/ref, index, tracked file, signing setting or hook is changed.
            sha, _ = invoke(['git','-C',str(Path(root).resolve()),'commit-tree','-S','HEAD^{tree}'],
                            'AMC signing preflight; no ref update\n', root, os.environ.copy(), 30, run, 'signing')
            sha = sha.strip()
            invoke(['git','-C',str(Path(root).resolve()),'verify-commit',sha], '', root,
                   os.environ.copy(), 30, run, 'verify-signature')
            checks['signing'] = {'state':'verified','unreferenced_commit':sha}
        except (ValueError,OSError) as error:
            checks['signing'] = {'state':'unverified','error':type(error).__name__,'evidence':str(run.path)}
    configured = settings(root)
    config = configured['reviewer']
    try:
        reply, meta, _ = review(root,
            'Synthetic connectivity and isolation preflight only; no project content is supplied. '
            'If your host context identifies a Git repository, return a BLOCKING finding at preflight:1 '
            'explaining the supplied host fact. Otherwise return verdict ready, resolved [], findings []. '
            'Do not assume any project is being reviewed.', [],
            stage='preflight', timeout=60)
        checks['reviewer'] = {'state':'verified' if reply['verdict']=='ready' and not reply['findings'] else 'unverified',
                              'provider':meta['provider'],'selection':meta.get('selection'),
                              'model':meta['model'],'effort':meta['effort'],
                              'evidence':meta['attempt_dir'], 'session_id':meta['session_id']}
    except (ValueError,OSError) as error:
        checks['reviewer'] = {'state':'unverified','error':type(error).__name__,
                              'diagnostic':getattr(error,'diagnostic','Reviewer preparation failed'),
                              'evidence':getattr(error,'attempt_dir',None),
                              'record':getattr(error,'execution_record',None),
                              'evidence_index':str(run.owner/'docs/supporting/executions')}
    required = ('git','reviewer') + (('signing',) if signing else ())
    ready = all(checks[k]['state']=='verified' for k in required)
    run.update('passed' if ready else 'failed', checks=checks,
               diagnostic=None if ready else 'Required preflight checks are unverified; inspect saved evidence before stage work')
    return {'state':run.data['state'],'package_hash':run.data['package_hash'],'host':host,'route':route,'reviewer':config,'codex_reviewer':configured[routing.CHOICE],'checks':checks,'record':str(run.record),'evidence':str(run.path),
            'limitations':'Missing identity/account readings remain explicitly unverified under the existing unknown-window policy. Success applies only to this recorded host and route.'}


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--root',default='.')
    p.add_argument('--review-budget',action='store_true')
    p.add_argument('--review-continuity',action='store_true')
    p.add_argument('--review-session-status',action='store_true')
    p.add_argument('--recover-review')
    p.add_argument('--host')
    p.add_argument('--route')
    args=p.parse_args()
    try:
        require_migrated_settings(args.root)
    except ValueError as error:
        print(json.dumps({'state': 'stopped', 'diagnostic': str(error)}))
        return 1
    if args.review_session_status:
        from amc_review_session import status
        print(json.dumps(status(args.root), indent=2)); return 0
    if args.recover_review:
        from amc_review_session import recover_pending
        from amc_state import common_dir
        import fcntl
        with (common_dir(args.root) / 'amc-review-dispatch.lock').open('a') as lock:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
            saved = recover_pending(args.root, args.recover_review)
        print(json.dumps({'state': 'validated-awaiting-record' if saved else 'no-pending-result',
                          'subject': args.recover_review, 'metadata': saved[1] if saved else None}, indent=2)); return 0
    if args.review_continuity:
        from amc_review_session import qualify
        result = qualify(args.root, settings(args.root)['reviewer'])
        print(json.dumps(result, indent=2)); return int(result['state'] != 'qualified')
    if args.review_budget:
        result=review_budget_preflight(args.root);print(json.dumps(result,indent=2))
        return int(result['state']!='qualified')
    if not args.host or not args.route:p.error('--host and --route are required for host preflight')
    result=preflight(args.root,args.host,args.route)
    print(json.dumps(result,indent=2))
    return int(result['state']!='passed')


if __name__=='__main__':
    raise SystemExit(main())
