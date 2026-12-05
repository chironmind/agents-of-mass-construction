#!/usr/bin/env python3
"""Journalled archive index protection for run-6 Git refresh failures."""
import argparse
import fcntl
import json
import os
from pathlib import Path
import subprocess
import sys
import shlex
import time
import uuid

from amc_state import atomic_json


def raw(root, args, **kwargs):
    return subprocess.run(['git','--no-optional-locks','-c','gc.autoDetach=false',
                          '-c','maintenance.autoDetach=false','-C',str(root),*args],
                          capture_output=True, env={**os.environ,'GIT_OPTIONAL_LOCKS':'0'}, **kwargs)


def checked(root, *args, **kwargs):
    result = raw(root, args, **kwargs)
    if result.returncode: raise ValueError(result.stderr.decode(errors='replace').strip())
    return result.stdout


def archive_entries(root):
    entries = {}
    for row in checked(root, 'ls-files','-v','-s','-z','--',':(top,literal)archive').split(b'\0'):
        if not row: continue
        header, name = row.split(b'\t',1)
        flag, mode, blob, stage = header.split()
        if flag not in (b'H',b'h',b'S',b's') or stage != b'0':
            raise ValueError('Archive index has unresolved or unsupported entries; preserve and inspect it')
        entries[os.fsdecode(name)] = {'flag':flag.decode(), 'entry':b' '.join((mode,blob,stage)).decode()}
    return entries


def targets(root, args):
    """Only documented merge/switch/commit forms; unknown semantics fail before mutation."""
    command, rest = args[0], list(args[1:])
    values, paths, new_branch = [], [], False
    if command == 'merge' and rest in (['--abort'],['--continue']): return []
    takes_value = {'-m','--message','-F','--file'} if command != 'switch' else {'-c','--create'}
    flags = {'commit':{'-q','--quiet','--allow-empty','--allow-empty-message','--only','-o','-a','--all','-S','--gpg-sign'},
             'merge':{'--no-ff','--ff-only','--ff','--no-edit','--no-commit','--commit','--quiet','-q','-S','--gpg-sign'},
             'switch':{'--quiet','-q','--detach'}}[command]
    while rest:
        arg = rest.pop(0)
        if arg == '--':
            if command != 'commit': raise ValueError('Use a plain branch name for archive-protected switch/merge')
            paths = rest; break
        if arg in ('-qm','-am') and command == 'commit': arg = '-m'
        if arg in ('-qc','-cq') and command == 'switch': arg = '-c'
        if arg in takes_value:
            if not rest: raise ValueError('Git option requires a value: '+arg)
            rest.pop(0)
            if command == 'switch': new_branch = True
        elif arg in flags: continue
        elif arg.startswith('--message=') or arg.startswith('--file='):
            if command not in ('commit','merge'): raise ValueError('Unsupported Git option')
        elif arg.startswith('-'): raise ValueError('Unsupported archive-protected Git option: '+arg)
        else: values.append(arg)
    if command == 'commit':
        if values: raise ValueError('Put explicit commit paths after --')
        if paths:
            matched = checked(root, 'ls-files','-z','--',*paths).split(b'\0')
            if any(p == b'archive' or p.startswith(b'archive/') for p in matched):
                raise ValueError('Commit paths include excluded archive entries')
        return []
    if len(values) > 1 or not values and not new_branch:
        raise ValueError('Archive-protected operation needs exactly one explicit target')
    return values or ['HEAD']


def restore(root, journal, record):
    now = archive_entries(root)
    record.setdefault('observed_before_restore',now)
    record['state']='restoring'
    atomic_json(journal,record)
    expected = record['entries']
    if {k:v['entry'] for k,v in now.items()} != {k:v['entry'] for k,v in expected.items()}:
        raise ValueError('Archive index content changed; journal preserved at '+str(journal)+'; inspect before recovery')
    for skipped in (False, True):
        names = [os.fsencode(k) for k,v in expected.items()
                 if (v['flag'].upper()=='S') == skipped and now[k]['flag'] != v['flag']]
        if names:
            checked(root,'update-index','--skip-worktree' if skipped else '--no-skip-worktree',
                    '-z','--stdin',input=b'\0'.join(names)+b'\0')
    record['restored_entries'] = archive_entries(root)
    if record['restored_entries'] != expected:
        raise ValueError('Archive flags did not restore exactly; retain journal '+str(journal))
    record['state'] = 'restored'
    preserve_history(root,record)  # Durable history precedes the restored marker.
    atomic_json(journal, record)


def preserve_history(root,record):
    common = Path(os.fsdecode(checked(root,'rev-parse','--git-common-dir')).strip())
    common = (Path(root)/common).resolve() if not common.is_absolute() else common
    history = common/'amc-archive-history'; history.mkdir(exist_ok=True)
    path=history/(record['id']+'.json')
    if path.exists():
        if json.loads(path.read_text()) != record:raise ValueError('Archive history changed; preserve and inspect '+str(path))
    else:atomic_json(path,record)


def verify_closed(root,record):
    if record['state']!='restored' or archive_entries(root)!=record['entries']:
        raise ValueError('Closed archive journal no longer matches the index; inspect '+record['id'])
    preserve_history(root,record)


def protected(root, args, text=False):
    root = Path(root).resolve()
    if any(os.environ.get(k) for k in ('GIT_INDEX_FILE','GIT_DIR','GIT_WORK_TREE','GIT_COMMON_DIR')):
        raise ValueError('Archive protection requires the checkout index; remove alternate Git environment overrides')
    directory = Path(os.fsdecode(checked(root,'rev-parse','--absolute-git-dir')).strip())
    journal = directory/'amc-archive-index.json'
    with (directory/'amc-archive-index.lock').open('a') as lock:
        try: fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        except BlockingIOError: raise ValueError('Another archive-protected Git operation is live') from None
        if journal.exists():
            prior = json.loads(journal.read_text())
            if prior['state'] != 'restored': restore(root,journal,prior)
            else:verify_closed(root,prior)
            journal.unlink()
        if args == ['recover']: return subprocess.CompletedProcess(args,0,'' if text else b'','' if text else b'')
        incoming = targets(root,args)
        entries = archive_entries(root)
        # Compare object/index identities only, never read the excluded working-tree content.
        if checked(root,'diff','--cached','--no-renames','--no-ext-diff','--no-textconv','--name-only','-z','HEAD','--',':(top,literal)archive'):
            raise ValueError('Archive has staged changes; exclusion cannot hide or commit them')
        resolved={}
        for target in incoming:
            ref = os.fsdecode(checked(root,'rev-parse','--verify',target+'^{commit}')).strip()
            resolved[target]=ref
            if checked(root,'ls-tree','-z','HEAD','--','archive') != checked(root,'ls-tree','-z',ref,'--','archive'):
                raise ValueError('Target changes excluded archive content; owner must resolve archive scope first')
        # Git 2.43 fixture: staged/--only commits do not traverse the denied archive;
        # commit -a, switch and merge do. Avoid flag toggling on every ordinary commit.
        if args[0]=='commit' and not any(a in ('-a','--all','-am') for a in args[1:]):
            result = raw(root,args,pass_fds=(lock.fileno(),))
            if archive_entries(root) != entries:
                raise ValueError('Check-only commit changed archive index state; preserve it and inspect before continuing')
            if text: result.stdout=result.stdout.decode();result.stderr=result.stderr.decode()
            return result
        record = {'id':str(uuid.uuid4()), 'pid':os.getpid(), 'started_at':time.time(),
                  'head':os.fsdecode(checked(root,'rev-parse','HEAD')).strip(), 'targets':resolved,
                  'root':str(root), 'command':args, 'entries':entries, 'state':'prepared'}
        atomic_json(journal,record)  # Persist originals before setting even the first flag.
        try:
            names = [os.fsencode(k) for k,v in entries.items() if v['flag'].upper() != 'S']
            if names: checked(root,'update-index','--skip-worktree','-z','--stdin',input=b'\0'.join(names)+b'\0')
            record['state']='running';atomic_json(journal,record)
            # An orphan Git child retains this OS lock, preventing recovery while it is alive.
            result = raw(root,args,pass_fds=(lock.fileno(),))
            record.update(returncode=result.returncode,stdout=result.stdout.decode(errors='replace'),
                          stderr=result.stderr.decode(errors='replace'))
        finally:
            restore(root,journal,record)
        if text:
            result.stdout = result.stdout.decode(); result.stderr = result.stderr.decode()
        return result


def checkpoint(root, baseline=None, recover=False):
    """Detect unfinished journals/manual flag workarounds even when status looks clean."""
    from amc_state import settings
    result = {}
    paths = [os.fsdecode(line[9:]) for line in checked(root,'worktree','list','--porcelain','-z').split(b'\0')
             if line.startswith(b'worktree ')]
    for path in paths:
        if not Path(path).is_dir():
            common=Path(os.fsdecode(checked(root,'rev-parse','--git-common-dir')).strip())
            common=(Path(root)/common).resolve() if not common.is_absolute() else common
            admin=next((p.parent for p in (common/'worktrees').glob('*/gitdir')
                        if Path(p.read_text().strip()).parent==Path(path)),None)
            journal=admin/'amc-archive-index.json' if admin else None
            saved=json.loads(journal.read_text()).get('state') if journal and journal.exists() else 'no journal'
            raise ValueError(f'Registered worktree directory is missing: {path}; admin={admin}, journal={saved}. '
                             'Restore it, or obtain owner approval to preserve its Git admin evidence and prune it after verifying no worker is live. AMC will not prune it automatically.')
        directory = Path(os.fsdecode(checked(path,'rev-parse','--absolute-git-dir')).strip())
        journal = directory/'amc-archive-index.json'
        if journal.exists() and json.loads(journal.read_text())['state'] != 'restored':
            if not recover: raise ValueError('Unfinished archive journal: '+str(journal))
            protected(path,['recover'])
        if settings(root)['exclude_archives']:
            result[path] = {k:v['flag'] for k,v in archive_entries(path).items()}
            if baseline is not None and path in baseline and result[path] != baseline[path]:
                differences={p:{'baseline':baseline[path].get(p),'current':result[path].get(p)}
                             for p in set(baseline[path])|set(result[path]) if baseline[path].get(p)!=result[path].get(p)}
                commands=[]
                for name,values in sorted(differences.items()):
                    flag=values['baseline']
                    if flag is None or values['current'] is None:continue
                    for option in ('--skip-worktree' if flag.upper()=='S' else '--no-skip-worktree',
                                   '--assume-unchanged' if flag.islower() else '--no-assume-unchanged'):
                        commands.append(shlex.join(['git','-C',path,'update-index',option,'--',name]))
                raise ValueError('Archive index flags differ from the run snapshot: '+json.dumps(differences,sort_keys=True)+
                                 '\nAfter inspecting and confirming restoration, use: '+'; '.join(commands)+
                                 '\nOr obtain an explicit owner re-baseline decision as host-codex.md documents.')
    return result


def remove_worktree(root, args, text=False):
    if len(args)!=3 or args[:2]!=['worktree','remove']:
        raise ValueError('Use worktree remove <path>; force/prune is not an archive recovery operation')
    target = (Path(root)/args[2]).resolve()
    directory = Path(os.fsdecode(checked(target,'rev-parse','--absolute-git-dir')).strip())
    with (directory/'amc-archive-index.lock').open('a') as lock:
        try: fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        except BlockingIOError: raise ValueError('Worktree has a live archive operation; preserve it') from None
        journal = directory/'amc-archive-index.json'
        if journal.exists():
            record = json.loads(journal.read_text())
            if record['state']!='restored': raise ValueError('Worktree has an unfinished archive journal; recover it before removal')
            verify_closed(target,record)
        return raw(root,args,text=text)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--root',default='.')
    p.add_argument('args',nargs=argparse.REMAINDER)
    args = p.parse_args(); command = args.args[1:] if args.args[:1]==['--'] else args.args
    if not command or command[0] not in ('merge','switch','commit','recover','worktree','check'):
        p.error('use -- merge|switch|commit|recover|check|worktree remove ...')
    from amc_state import git_process
    try:
        if command==['check']:
            print(json.dumps(checkpoint(args.root),indent=2));return 0
        result = protected(args.root,command) if command[0]=='recover' else git_process(args.root,command)
    except (ValueError,OSError) as error:
        print('AMC Git stopped: '+str(error),file=sys.stderr);return 1
    sys.stdout.buffer.write(result.stdout);sys.stderr.buffer.write(result.stderr)
    return result.returncode


if __name__ == '__main__': raise SystemExit(main())
