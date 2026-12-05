---
type: supporting
summary: Bounded excerpts from already-authorized unchanged runtime inputs for plan lap 2.
---

# Current-source context for follow-up review

These are data excerpts from the original authorized packet; no runtime source changed.

## common/scripts/amc_check.py
Full-file SHA256: `fee28ba16bd12116e429fb2a9e8888c7c2c5501df156d62ac466ed4a08479726`.

Original lines 440-487:
```text
440:     whose last part links a committed, unchanged decision record in docs/supporting/ that names
441:     the issue and where it is and holds the user's answer. Mechanical only: the checker still
442:     reads the answer and confirms it defers this issue (from the Codex edition, run 6)."""
443:     root = Path(root).resolve()
444:     path = root / KNOWN_ISSUES
445:     if not path.exists():
446:         return []
447:     previous = _git_run(root, ["show", f"{base}:{KNOWN_ISSUES}"])
448:     if previous.returncode:
449:         _git(root, "rev-parse", "--verify", base + "^{commit}")  # a bad base is not an empty list
450:     prior = set(previous.stdout.splitlines()) if previous.returncode == 0 else set()
451:     template = set((COMMON_ROOT / "templates" / "known-issues.md").read_text().splitlines())
452:     normalize = lambda text: re.sub(r"\s+", " ", text.replace("`", "").casefold()).strip()
453:
454:     def mentions(value, content):
455:         return bool(value.strip()) and re.search(r"(?<!\w)" + re.escape(normalize(value)) + r"(?!\w)",
456:                                                  content) is not None
457:     lines = path.read_text().splitlines()
458:     header_end = lines.index("---", 1) if lines and lines[0] == "---" and "---" in lines[1:] else 0
459:     problems = []
460:     for n, line in enumerate(lines, 1):
461:         if not line.strip() or line in prior or line in template:
462:             continue
463:         if n <= header_end + 1 and re.fullmatch(r"summary: \S.*", line):
464:             continue
465:         if re.fullmatch(r"# .+ known issues", line):
466:             continue
467:         where = f"{KNOWN_ISSUES}:{n}"
468:         parts = line[2:].split(" — ")
469:         if (not line.startswith("- ") or len(parts) != 6 or not parts[-1].startswith("decision: ")
470:                 or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", parts[0]) or not all(x.strip() for x in parts)):
471:             problems.append(f"{where}: new content must be a six-part accepted issue with a decision path")
472:             continue
473:         issue, location = parts[1:3]
474:         record = parts[-1][len("decision: "):].strip().strip("`")
475:         target = (root / record).resolve()
476:         if not record.startswith("docs/supporting/") or not target.is_relative_to(root) or not target.is_file():
477:             problems.append(f"{where}: decision must be an existing project supporting record")
478:             continue
479:         saved = _git_run(root, ["show", f"HEAD:{record}"])
480:         text = target.read_text()
481:         if saved.returncode or saved.stdout != text:
482:             problems.append(f"{where}: the decision record must be committed and unchanged")
483:             continue
484:         content = normalize(text)
485:         if (not mentions(issue, content) or not mentions(location, content)
486:                 or not ("**answer:**" in content or "## user decision" in content)):
487:             problems.append(f"{where}: the decision must name this issue and where it is, and hold the user's answer")
```

Original lines 704-805:
```text
704:     """Lap count and last verdict per review subject under docs/supporting/reviews/."""
705:     subjects = {}
706:     for path in src.list(prefix):
707:         m = re.fullmatch(r"docs/supporting/reviews/(.+)/lap-(\d+)\.md", path)
708:         if m:
709:             subjects.setdefault(m.group(1), []).append((int(m.group(2)), path))
710:     result = {}
711:     for subject, laps in sorted(subjects.items()):
712:         last = max(laps)[1]
713:         result[subject] = {"laps": len(laps), "verdict": (src.frontmatter(last) or {}).get("verdict")}
714:     return result
715:
716:
717: def _risks(fields):
718:     if not fields:
719:         return None
720:     return {k: int(fields[k]) if str(fields.get(k, "")).isdigit() else None
721:             for k in ("high", "medium", "low")}
722:
723:
724: def _common_dir(root):
725:     """The git common dir (shared by the main checkout and its worktrees), or None."""
726:     result = _git_run(root, ["rev-parse", "--git-common-dir"])
727:     if result.returncode != 0 or not result.stdout.strip():
728:         return None
729:     path = Path(result.stdout.strip())
730:     return (path if path.is_absolute() else Path(root) / path).resolve()
731:
732:
733: def _run_state(common, n, slug):
734:     if common is None:
735:         return None
736:     try:
737:         data = json.loads((common / "amc-runs" / f"phase-{n}" / f"{slug}.json").read_text())
738:         state = data.get("state")
739:         return state if isinstance(state, str) else None
740:     except (OSError, ValueError, AttributeError):
741:         return None
742:
743:
744: def _phase(root, n, name, current):
745:     branch = f"amc/phase-{n}"
746:     complete = _git_ok(root, "cat-file", "-e", f"main:docs/phase-{n}/closeout.md")
747:     has_branch = _git_ok(root, "rev-parse", "--verify", "--quiet", f"refs/heads/{branch}")
748:     phase = {"n": n, "name": name, "complete": complete, "branch": has_branch,
749:              "plan": None, "risks": None, "closeout": False, "reviews": {}, "waves": []}
750:     if current == branch:
751:         src = Source(root)
752:     elif has_branch:
753:         src = Source(root, branch)
754:     elif complete:
755:         src = Source(root, "main")
756:     else:
757:         return phase
758:     base = f"docs/phase-{n}"
759:     plan = src.frontmatter(f"{base}/plan.md")
760:     phase["plan"] = None if plan is None else {"status": plan.get("status"), "summary": plan.get("summary")}
761:     phase["risks"] = _risks(src.frontmatter(f"{base}/risks.md"))
762:     phase["closeout"] = src.exists(f"{base}/closeout.md")
763:     reviews = _reviews(src, f"docs/supporting/reviews/phase-{n}")
764:     phase["reviews"] = {s: r for s, r in reviews.items() if "/wave-" not in s}
765:     waves = {}
766:     common = _common_dir(root)
767:     for path in src.list(base):
768:         m = re.fullmatch(rf"{base}/wave-(\d+)/(.+)\.md", path)
769:         if not m:
770:             continue
771:         fields = src.frontmatter(path) or {}
772:         heading = re.search(r"^# (.+)$", src.read(path), re.M)
773:         lap = reviews.get(f"phase-{n}/wave-{m.group(1)}/{m.group(2)}", {})
774:         waves.setdefault(int(m.group(1)), []).append({
775:             "slug": m.group(2), "title": heading.group(1) if heading else m.group(2),
776:             "status": fields.get("status"), "model": fields.get("model"),
777:             "effort": fields.get("effort"), "laps": lap.get("laps", 0),
778:             "verdict": lap.get("verdict"), "run": _run_state(common, n, m.group(2))})
779:     phase["waves"] = [{"wave": w, "briefs": waves[w]} for w in sorted(waves)]
780:     return phase
781:
782:
783: def _stage(status):
784:     """Mirror of the skills' own entry checks: which stage comes next, and its command."""
785:     prefix = getattr(HOST_MODULE, "COMMAND_PREFIX", "amc:")
786:     intake = status["intake"]
787:     if not intake["committed"] or intake.get("status") not in (None, "done"):
788:         return "intake", prefix + "intake", None
789:     spec = status["spec"]
790:     if not spec or spec.get("status") != "approved":
791:         return "spec", prefix + "spec", None
792:     for phase in status["phases"]:
793:         if phase["complete"]:
794:             continue
795:         briefs = [b for wave in phase["waves"] for b in wave["briefs"]]
796:         if not phase["plan"] or phase["plan"].get("status") != "approved":
797:             return "plan", prefix + "plan", phase["n"]
798:         if not briefs or any(b["status"] == "draft" for b in briefs):
799:             return "briefs", prefix + "briefs", phase["n"]
800:         if any(b["status"] != "merged" for b in briefs):
801:             return "build", prefix + "build", phase["n"]
802:         return "merge", prefix + "merge", phase["n"]
803:     return "done", None, None
804:
805:
```

Original lines 877-930:
```text
877: def project_status(root, activity=""):
878:     root = Path(root).resolve()
879:     work = Source(root)
880:     current = "\n".join(_git(root, "branch", "--show-current")) if _git_ok(root, "rev-parse", "--git-dir") else ""
881:     intake_path = "docs/supporting/intake.md"
882:     intake = work.read(intake_path) if work.exists(intake_path) else ""
883:     spec = work.frontmatter("docs/spec.md")
884:     committed = _git_ok(root, "cat-file", "-e", f"HEAD:{intake_path}")
885:     intake_status = (Source(root, "HEAD").frontmatter(intake_path) or {}).get("status") if committed else None
886:     names = spec.get("phases") if spec and isinstance(spec.get("phases"), list) else []
887:     status = {
888:         "project": root.name,
889:         "generated_at": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
890:         "activity": activity,
891:         "branch": current,
892:         "intake": {"started": bool(intake), "questions": len(re.findall(r"^## Q\d+", intake, re.M)),
893:                    "committed": committed, "status": intake_status},
894:         "spec": None if spec is None else {"status": spec.get("status"), "summary": spec.get("summary")},
895:         "risks": _risks(work.frontmatter("docs/risks.md")),
896:         "reviews": _reviews(work, "docs/supporting/reviews/spec"),
897:         "phases": [_phase(root, n, name, current) for n, name in enumerate(names, 1)],
898:     }
899:     status["stage"], status["next"], status["active_phase"] = _stage(status)
900:     status["awaiting"] = None
901:     status["proposals"] = _proposals(root)
902:     status["known_issues"] = _known_issues(root)
903:     hook = _hook("usage_status")
904:     try:
905:         status["usage"] = hook(root) if hook else None
906:     except Exception:  # reading usage must never break status
907:         status["usage"] = None
908:     return status
909:
910:
911: def compact_status(status, root):
912:     """A context-sized index of the current work (RULE-2, RULE-19; from the Codex edition, D20);
913:     the full status stays available for the progress page and audits."""
914:     phase = next((p for p in status["phases"] if p["n"] == status["active_phase"]), None)
915:     waves = phase["waves"] if phase else []
916:     active = next((w for w in waves if any(b["status"] != "merged" for b in w["briefs"])), None)
917:     briefs = [b for w in waves for b in w["briefs"]]
918:     out = {k: status[k] for k in ("project", "generated_at", "branch", "stage", "next", "active_phase", "spec")}
919:     out.update({k: status[k] for k in ("scope",) if k in status})
920:     out.update({"current_wave": active, "briefs_merged": sum(b["status"] == "merged" for b in briefs),
921:                 "briefs_total": len(briefs), "known_issues": "docs/KNOWN-ISSUES.md",
922:                 "awaiting": status.get("awaiting")})
923:     if (Path(root) / "docs" / "supporting" / "handoff.md").is_file():
924:         out["handoff"] = "docs/supporting/handoff.md"
925:     return out
926:
927:
928: def cmd_status(args):
929:     awaiting = _awaiting(args.root, args.question, args.awaiting)
930:     status = project_status(args.root, args.activity)
```

Original lines 1032-1046:
```text
1032: STAGE_NAMES = ("intake", "spec", "plan", "briefs", "build", "merge")
1033:
1034:
1035: def cmd_stage(args):
1036:     if args.name not in STAGE_NAMES:
1037:         raise CheckError(f"stage must be one of {list(STAGE_NAMES)}, got {args.name!r}")
1038:     needs_phase = args.name not in ("intake", "spec")
1039:     if needs_phase and args.phase is None:
1040:         raise CheckError(f"stage {args.name} needs --phase N")
1041:     if not needs_phase and args.phase is not None:
1042:         raise CheckError(f"stage {args.name} takes no --phase")
1043:     if args.phase is not None and args.phase < 1:
1044:         raise CheckError("--phase must be a whole number >= 1")
1045:     print(f"stage {args.name}" + (f" phase {args.phase}" if needs_phase else ""))
1046:     return []
```

## codex/scripts/amc_run.py
Full-file SHA256: `dab0db745a8411c12005eabd34ec72443cef0d05c21dda3807cb5978bffdffba`.

Original lines 80-154:
```text
80:     def question(self, question, options, durable=True, kind=None, context=None):
81:         pending = {'id':str(uuid.uuid4()), 'kind':kind or ('stage' if durable else 'recovery'),
82:                    'question':question,'options':options,'durable':durable, 'context':context}
83:         if pending['kind']=='wave':pending['record']=f'docs/supporting/decisions/wave-{pending["id"]}.md'
84:         self.state.update(state='pending', pending=pending)
85:         self.save()
86:         if self.input_fn is not None:
87:             answer = (self.input_fn.question(pending) if hasattr(self.input_fn, 'question')
88:                       else self.input_fn(question, options))
89:         elif sys.stdin.isatty():
90:             answer = ask(question, options)
91:         else:
92:             self.output(question + '\nOptions: ' + ' | '.join(options))
93:             raise Pending('A real user answer is required. Run amc_run.py in your terminal to continue.')
94:         if not isinstance(answer, str) or not answer.strip():
95:             raise Pending('No answer supplied; decision remains pending')
96:         provenance = {'question_id':pending['id'], 'kind':pending['kind']}
97:         if context is not None: provenance['context'] = context
98:         relay_session = getattr(self.input_fn, 'session_id', None)
99:         if relay_session: provenance['relay_session'] = relay_session
100:         if pending['kind']=='wave':
101:             self.state['wave_gate']['received']={'question':question,'options':options,'answer':answer,
102:                                                'provenance':provenance,'record':pending['record']}
103:             self.save()  # The real answer and destination survive a crash around file publication.
104:         record = decision(self.root, question, options, answer, provenance=provenance,record=pending.get('record')) if durable else None
105:         self.state.update(state='saved' if pending['kind']=='wave' else 'running', pending=None)
106:         if record:
107:             self.answers.append(record)
108:             self.state.setdefault('answers', []).append(record)
109:         if pending['kind']=='wave':
110:             self.state['wave_gate']['response'] = {'answer':answer, 'record':record,
111:                 'sha256':hashlib.sha256((self.root/record).read_bytes()).hexdigest()}
112:         self.save()
113:         return {'answer':answer,'record':record,'provenance':provenance}
114:
115:     def request(self, method, params):
116:         try:
117:             return self._request(method, params)
118:         except (ValueError, KeyError, TypeError) as error:
119:             if method != 'item/tool/call': raise
120:             return {'success':False,'contentItems':[{'type':'inputText','text':str(error)}]}
121:
122:     def _request(self, method, params):
123:         if method == 'item/tool/call' and params.get('tool') == 'amc_usage':
124:             args=params['arguments']
125:             if isinstance(args,str): args=json.loads(args)
126:             from amc_core import load_settings
127:             refresh = refresh_from_server(self.root, getattr(self, 'server', None))
128:             result=budget(self.root,args['provider'],args['count'],load_settings(self.root)['usage'])
129:             from amc_usage import summary
130:             readings = {k:v for k,v in summary(self.root)['windows'].items() if k.startswith(args['provider']+'_')}
131:             return {'success':True,'contentItems':[{'type':'inputText','text':json.dumps({'decision':result,'windows':readings,'refresh':refresh})}]}
132:         if method == 'item/tool/call' and params.get('tool') == 'amc_ask_user':
133:             args = params['arguments']
134:             if isinstance(args,str): args=json.loads(args)
135:             answer = self.question(args['question'], args['options'])
136:             return {'success':True,'contentItems':[{'type':'inputText','text':json.dumps(answer)}]}
137:         if method == 'item/tool/requestUserInput':
138:             answers = {}
139:             for q in params['questions']:
140:                 labels = [o['label'] + ' — ' + o['description'] for o in q.get('options') or []]
141:                 answers[q['id']] = {'answers':[self.question(q['question'], labels)['answer']]}
142:             return {'answers':answers}
143:         if method in ('item/commandExecution/requestApproval', 'item/fileChange/requestApproval'):
144:             # Permissions are about this exact host request, never a blanket AMC grant.
145:             answer = self.question('Host permission request: ' + json.dumps(params, ensure_ascii=False),
146:                                    ['accept','decline','cancel'], durable=False, kind='permission',
147:                                    context={'method':method, 'params':params})['answer']
148:             return {'decision':answer if answer in ('accept','decline','cancel') else 'cancel'}
149:         if method == 'item/permissions/requestApproval':
150:             answer = self.question('Host permissions: ' + json.dumps(params, ensure_ascii=False),
151:                                    ['approve requested permissions for this turn','decline'], durable=False,
152:                                    kind='permission', context={'method':method, 'params':params})['answer']
153:             return {'permissions':params['permissions'] if answer == 'approve requested permissions for this turn' else {}, 'scope':'turn'}
154:         from amc_evidence import Execution
```

Original lines 443-486:
```text
443:             raise ValueError('Existing shared settings need an explicit transition to Codex first')
444:         from amc_evidence import require_layout
445:         try:
446:             require_layout(self.root)
447:         except ValueError:
448:             initialize(self.root)  # Versioned evidence setup at a clean saved boundary.
449:         if settings(self.root)['active_host']!='codex': raise ValueError('Use the transition command before a Codex run')
450:         self.recover()
451:         if pbbm and argument:
452:             pending = self.state.get('revision')
453:             if pending and not pending.get('complete') and pending['request'] != argument:
454:                 raise ValueError('A different spec revision is pending; preserve and resolve it first')
455:             if not pending or pending.get('complete'):
456:                 from amc_manage import clean, decision, save_commit
457:                 clean(self.root)
458:                 record = decision(self.root, 'Requested spec revision before the PBBM phase chain', [], argument)
459:                 save_commit(self.root, [record], 'spec: record PBBM revision request')
460:                 self.state['revision'] = {'request':argument, 'record':record, 'complete':False,
461:                                           'before_spec_hash':spec_hash(self.root),
462:                                           'request_commit':git(self.root,'rev-parse','HEAD')}
463:                 self.state['chain'] = None
464:                 revoke(self.root)
465:                 self.save()
466:         if self.wave_gate()=='stop': return 'paused'
467:         for _ in range(max_stages):
468:             status=project_status(self.root)
469:             revision = self.state.get('revision') if pbbm else None
470:             revising = bool(revision and not revision.get('complete'))
471:             if revising:
472:                 status = dict(status, stage='spec', active_phase=None, next='$amc:spec')
473:             if status['stage']=='done':
474:                 revoke(self.root)
475:                 self.state.update(state='complete',workers={},pending=None);self.save();return 'done'
476:             if pbbm and not revising:
477:                 boundary = self.chain_boundary(status)
478:                 if boundary != 'run':
479:                     self.state['state']='saved';self.save();return boundary
480:             config=settings(self.root)
481:             continuing=grant_valid(self.root,config,status['active_phase'])
482:             if not pbbm and config['mode']=='one-shot' and not continuing:
483:                 if scope_complete(self.root,config):
484:                     revoke(self.root)
485:                     self.state.update(state='saved',workers={},pending=None);self.save()
486:                     self.output('One-shot scope complete; choose guided mode or authorize the next scope.')
```

## codex/scripts/amc_manage.py
Full-file SHA256: `93afe740b9ed2e58a732779ffdf71a179f7801cd20832e609edcb687442aaf5e`.

Original lines 303-323:
```text
303:         target_root = Path(target_root).expanduser().resolve()
304:         manifest = target_root / ('.claude-plugin/plugin.json' if target == 'claude' else 'plugin.json')
305:         if not manifest.is_file() or json.loads(manifest.read_text()).get('name') != 'amc':
306:             raise ValueError('Explicit target plugin root lacks the AMC manifest: ' + str(manifest))
307:         target_common = common_root(target_root)
308:         bindings = config.setdefault('bindings', {})
309:         briefs = list((root / 'docs').glob('phase-*/wave-*/*.md'))
310:         bindings[source] = {'roles': shared['roles'], 'briefs': {str(p.relative_to(root)): {
311:             'model': parse_frontmatter(p)['model'], 'effort': parse_frontmatter(p)['effort']}
312:             for p in briefs if parse_frontmatter(p).get('status') != 'merged'}}
313:         from amc_core import _merge
314:         target_defaults = _merge(json.loads((target_common / 'defaults.json').read_text()),
315:                                  json.loads((target_root / 'defaults.json').read_text()))
316:         saved = bindings.get(target, {})
317:         roles = saved.get('roles', target_defaults['roles'])
318:         builder = {'model': builder_model or target_defaults['roles']['writer']['model'],
319:                    'effort': builder_effort or target_defaults['roles']['writer']['effort']}
320:         shared['roles'] = roles
321:         shared['models'] = sorted(set(shared['models']) | set(target_defaults['models']) | {builder['model']} | {r['model'] for r in roles.values()})
322:         shared['efforts'] = sorted(set(shared['efforts']) | set(target_defaults['efforts']) | {builder['effort']})
323:         changes = {}
```

## codex/scripts/amc_state.py
Full-file SHA256: `8dcccbfe03ccf6e13e72f851872e36494494ed8c694d747fc1fb096b6cf0069c`.

Original lines 154-218:
```text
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
```
