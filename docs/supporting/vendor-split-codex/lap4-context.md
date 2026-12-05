---
type: log
summary: Bounded exact source excerpts for the final authority and handoff review.
---

SOURCE codex/scripts/amc_manage.py
1: #!/usr/bin/env python3
2: """Local authorization and saved-boundary host transition (RULE-13, RULE-33, RULE-35)."""
3: import argparse
4: import contextlib
5: import fcntl
6: import hashlib
7: import json
8: import os
9: import re
10: import sys
11: import time
12: import tempfile
13: from pathlib import Path
14: from amc_paths import COMMON_ROOT, common_root
15: from amc_state import (PLUGIN_ROOT, SIDECAR, approved_spec, atomic_json, common_dir,
16:                        git, grant_valid, main_spec_hash, require_transition_finished, revoke, settings, spec_hash)
17: 
18: 
19: @contextlib.contextmanager

SOURCE codex/scripts/amc_manage.py
390:     p=argparse.ArgumentParser(description=__doc__); p.add_argument('--root',default='.')
391:     sub=p.add_subparsers(dest='command',required=True)
392:     for name in ('init','guided'): sub.add_parser(name)
393:     sub.add_parser('authorize').add_argument('--phases', help='explicit comma-separated phase subset')
394:     sub.add_parser('grant-check').add_argument('--phase', type=int, required=True)
395:     t=sub.add_parser('transition');t.add_argument('target',choices=['codex','claude']);t.add_argument('--target-root',required=True);t.add_argument('--builder-model');t.add_argument('--builder-effort');t.add_argument('--source-root',help='Required Claude plugin root when taking over from Claude')
396:     args=p.parse_args();root=Path(args.root).resolve()
397:     try:
398:         if args.command=='grant-check':
399:             # Read-only: callable by a stage while its parent holds the controller lock.
400:             config=settings(root)
401:             valid=grant_valid(root,config,args.phase)
402:             print(json.dumps({'valid':valid,'phase':args.phase,
403:                               'approval_record':config['grant']['approval_record'] if valid else None}))
404:             return 0 if valid else 1
405:         with controller_lock(root):
406:             if args.command=='init': initialize(root)
407:             elif args.command=='authorize': authorize(root,[int(n) for n in args.phases.split(',')] if args.phases else None)
408:             elif args.command=='guided':
409:                 revoke(root);clean(root);config=settings(root);config.update(mode='guided',grant=None);atomic_json(root/SIDECAR,config);save_commit(root,[SIDECAR],'settings: guided mode selected by user')
410:             else: transition(root,args.target,Path(args.target_root).resolve(),args.builder_model,args.builder_effort,args.source_root)
411:         return 0
412:     except (ValueError,OSError) as error:
413:         print('FAIL '+str(error),file=sys.stderr);return 1
414: 
415: if __name__=='__main__': raise SystemExit(main())

SOURCE codex/scripts/amc_state.py
122: def spec_hash(root):
123:     path = Path(root) / 'docs/spec.md'
124:     return hashlib.sha256(path.read_bytes()).hexdigest() if path.is_file() else None
125: 
126: 
127: def approval_record(root, record):
128:     if not isinstance(record, str) or not record.startswith('docs/supporting/decisions/'):
129:         raise ValueError('Approval must be a supporting decision record')
130:     candidate = (Path(root) / record).resolve()
131:     if not candidate.is_relative_to(Path(root).resolve()) or not candidate.is_file():
132:         raise ValueError('Approval record missing or outside project')
133:     git(root, 'cat-file', '-e', 'HEAD:' + record)
134:     if git(root, 'status', '--porcelain', '--', record):
135:         raise ValueError('Approval record must be committed and unchanged')
136:     matches = re.findall(r'```amc-authorization\n(.*?)\n```', candidate.read_text(), re.S)
137:     if len(matches) != 1:
138:         raise ValueError('Approval record needs exactly one authorization block')
139:     return json.loads(matches[0])
140: 
141: 
142: def approved_spec(root):
143:     from amc_core import parse_frontmatter
144:     path = Path(root) / 'docs/spec.md'
145:     git(root, 'cat-file', '-e', 'HEAD:docs/spec.md')
146:     if git(root, 'status', '--porcelain', '--', 'docs/spec.md'):
147:         raise ValueError('Spec must be committed and unchanged')
148:     fields = parse_frontmatter(path)
149:     if fields.get('status') != 'approved' or not isinstance(fields.get('phases'), list) or not fields['phases']:
150:         raise ValueError('A committed approved spec with phases is required')
151:     return fields
152: 
153: 
154: def main_spec_hash(root):
155:     result = subprocess.run(['git','-C',str(root),'show','main:docs/spec.md'], capture_output=True)
156:     return hashlib.sha256(result.stdout).hexdigest() if result.returncode == 0 else None
157: 
158: 
159: def revoke(root):
160:     atomic_json(common_dir(root) / 'amc-authorizations.json', {})
161: 
162: 
163: def scope_complete(root, config):
164:     phases = (config.get('grant') or {}).get('phases', [])
165:     return bool(phases) and all(type(n) is int and n > 0 and subprocess.run(
166:         ['git','-C',str(root),'cat-file','-e',f'main:docs/phase-{n}/closeout.md'],capture_output=True).returncode == 0 for n in phases)
167: 
168: 
169: def require_transition_finished(root):
170:     path = common_dir(root) / 'amc-transition.json'
171:     if path.exists():
172:         record = json.loads(path.read_text())
173:         if record.get('state') in ('writing', 'failed'):
174:             raise ValueError('Incomplete host transition in ' + str(path) + '; files: ' +
175:                              ', '.join(record.get('files', [])) +
176:                              '. Resolve those edits without discarding other work, validate target settings/status, '
177:                              'commit a clean checkpoint, then explicitly mark this journal recovered and release its stage lock.')
178: 
179: 
180: def grant_valid(root, config, phase=None):
181:     grant = config.get('grant')
182:     if config['active_host'] != 'codex' or config['mode'] != 'one-shot' or not grant:
183:         return False
184:     if set(grant) != {'spec_hash', 'phases', 'merge', 'stops', 'approval_record'}:
185:         return False
186:     if grant['spec_hash'] != spec_hash(root) or grant['spec_hash'] != main_spec_hash(root) or grant['merge'] != 'local' or grant['stops'] != []:
187:         return False
188:     phases = grant['phases']
189:     if not isinstance(phases, list) or not phases or any(type(n) is not int or n < 1 for n in phases):
190:         return False
191:     try:
192:         spec = approved_spec(root)
193:         decision = approval_record(root, grant['approval_record'])
194:     except (ValueError, OSError):
195:         return False
196:     if spec.get('merge') != 'local' or phases != sorted(set(phases)) or max(phases) > len(spec['phases']):
197:         return False
198:     expected = {key: grant[key] for key in ('spec_hash', 'phases', 'merge', 'stops')}
199:     expected['choice'] = 'approve-one-shot'
200:     if decision != expected:
201:         return False
202:     receipts = common_dir(root) / 'amc-authorizations.json'
203:     if not receipts.exists():
204:         return False  # Local consent receipt, not cryptographic proof of a human.
205:     digest = hashlib.sha256((Path(root) / grant['approval_record']).read_bytes()).hexdigest()
206:     if json.loads(receipts.read_text()).get(grant['approval_record']) != digest:
207:         return False
208:     if phase is None:
209:         phase = next((n for n in range(1, len(spec['phases']) + 1)
210:                       if subprocess.run(['git','-C',str(root),'cat-file','-e',
211:                                          f'main:docs/phase-{n}/closeout.md'],capture_output=True).returncode), None)
212:     if phase is not None and phase not in phases:
213:         return False
214:     # A grant ends once all of its phases have reached main.
215:     if scope_complete(root, config):
216:         return False
217:     return True
218: 
219: 
220: def effective_settings(root, shared, phase=None):
221:     config = settings(root)
222:     result = copy.deepcopy(shared)
223:     if grant_valid(root, config, phase):
224:         result['stops'] = []
225:     return result

SOURCE codex/tests/test_shared_runtime.py
25:         self.spec(); manage.initialize(self.root); self.grant()
26:         import amc_core
27:         module=check.HOST_MODULE
28:         self.assertIs(amc_core.check, check)
29:         self.assertIs(check.set_host(PACKAGE), module)
30:         self.assertEqual(json.loads(self.cli('settings').stdout)['stops'], [])
31:         self.assertEqual(json.loads(self.cli('settings','--raw').stdout)['stops'], ['plan','merge'])
32:         self.write('docs/spec.md',SPEC+'changed\n')
33:         self.assertEqual(json.loads(self.cli('settings').stdout)['stops'], ['plan','merge'])
34: 
35:     def test_grant_check_is_read_only_inside_live_controller_and_expires(self):
36:         self.spec(); manage.initialize(self.root); self.grant()
37:         before=self.git('status','--porcelain')
38:         command=[sys.executable,'-B',str(PACKAGE/'scripts/amc_manage.py'),'--root',str(self.root),
39:                  'grant-check','--phase','1']
40:         with manage.controller_lock(self.root):
41:             result=subprocess.run(command,capture_output=True,text=True,timeout=10)
42:         self.assertEqual(result.returncode,0,result.stderr)
43:         self.assertTrue(json.loads(result.stdout)['valid'])
44:         self.assertEqual(json.loads(result.stdout)['approval_record'],state.settings(self.root)['grant']['approval_record'])
45:         self.assertEqual(self.git('status','--porcelain'),before)
46:         self.write('docs/spec.md',SPEC+'Changed scope.\n')
47:         result=subprocess.run(command,capture_output=True,text=True,timeout=10)
48:         self.assertEqual(result.returncode,1)
49:         self.assertFalse(json.loads(result.stdout)['valid'])
50:         self.assertIsNone(json.loads(result.stdout)['approval_record'])
51: 
52:     def test_archive_reads_snapshot_stray_and_approval_through_common(self):
53:         self.write('archive/old','original'); self.commit(); manage.initialize(self.root)
54:         config=state.settings(self.root); config['exclude_archives']=True
55:         self.write('amc-codex.json',json.dumps(config)); self.commit()
56:         self.write('archive/old','excluded'); self.write('archive/untracked','excluded')
57:         self.assertEqual(json.loads(self.cli('dirty').stdout)['changes'], {})
58:         snap=self.root/'.git/before.json'; self.assertEqual(self.cli('snapshot','--out',snap).returncode,0)
59:         self.write('active','visible')
60:         self.assertNotEqual(self.cli('stray','--since',snap).returncode,0)
61:         self.assertIn('active',json.loads(self.cli('dirty').stdout)['changes'])
62:         self.write('docs/spec.md',SPEC.replace('approved','draft'))
63:         r=self.cli('approve','docs/spec.md','--message','approved synthetic spec')
64:         self.assertEqual(r.returncode,0,r.stdout+r.stderr)
65:         self.assertEqual(self.git('show','HEAD:archive/old'),'original')

SOURCE common/CHARTER.md
248:   as best suited to it, as the edition's addendum names them; every subagent role's model
249:   and effort is a setting. Each review lap records the reviewer's model and effort as the
250:   host reports them.
251: - **RULE-32 Usage is measured and checked.** Token use per stage, role and model is
252:   measured from the hosts' records and shown with the project's progress. Before each batch
253:   of subagents or review laps, the orchestrator checks the usage windows of both providers
254:   against the settings; a batch that would not fit is not started. A stop saves the work: it
255:   commits the work in progress with a handoff note and gives the one-line command that
256:   resumes it.
257: - **RULE-33 One command runs a phase.** Plan, briefs, build and merge run in order from one
258:   command, pausing only where RULE-13 says and for each stage's fresh context (RULE-27). A
259:   run lock keeps two runs from working at once.
260:   An interrupted run resumes where it stopped, from the committed records and per-brief
261:   markers; uncommitted work found at resume goes to the user, never discarded.

SOURCE common/reference/stage-common.md
537: "The loop" step 8.
538: 
539: ## Stopping (RULE-32, RULE-33)
540: 
541: On a usage gate `stop:`, or when the user's answer is to stop:
542: 1. Start nothing new. Wait for running builders: each commits its own work in its worktree.
543: 2. Write `docs/supporting/handoff.md`: frontmatter `type: log` and a one-line `summary`
544:    starting `<stage>[ phase <N>]:`, then what is done, what was in flight, and what comes
545:    next.
546: 3. Commit it with all work in progress, as `wip: <stage>[ phase <N>]: <what>`.
547: 4. Check that `git status --porcelain` in the main checkout is empty.
548: 5. Update the progress page, with the activity "stopped".
549: 6. Show the user the `stop:` line after a usage stop. Print `resume: <command>`: the command
550:    that started the run, with its argument, unless a step names another. Release the lock
551:    (`session.md` → "Run lock") and end the run.
