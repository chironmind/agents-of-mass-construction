# Shared review dependency context for proposed R2-B

Unchanged dependency excerpt only; R2-A supplies its entire changed common file.
After R2-A, regenerate from its committed bytes and include every new split helper
used by R2-B, even if it lies outside these current boundaries. No changed B source
is replaced by an excerpt. Complete shared state integration is reviewed in R2-I.
Full source SHA-256: 0b1aca4164ee887324c26c824abda8913c1c5689535feaed8ffa42c9b81fb131

SOURCE common/scripts/amc_check.py at bbb715496581d531684fa56336da1a2748bb745e, lines 1-347
1: #!/usr/bin/env python3
2: """AMC's deterministic checks (RULE-21). Python standard library only.
3: 
4:   frontmatter FILE...                  required fields per document type (RULE-2, RULE-8, RULE-34)
5:   caps [DOCS_DIR]                      line caps per document type (RULE-19)
6:   diff BRIEF --base REF                a change stays within its brief's files (RULE-9)
7:   snapshot --out FILE                  the content hash of every changed or untracked file (RULE-2, RULE-11)
8:   stray --since FILE --allow PATH...   paths changed since the snapshot, outside the allowed ones (RULE-2)
9:   review REPLY --prompt F --meta F --out F ...
10:                                        validate the reviewer's JSON reply and the lap's metadata (the
11:                                        reviewer's provider, model, effort and session), write the lap
12:                                        file (RULE-12, RULE-18, RULE-31)
13:   temp --label NAME                    a new scratch folder under docs/supporting/temp/, which ignores
14:                                        itself in git (RULE-18)
15:   decision --body-file F --label NAME  save a commit body's question, options and answer as a decision
16:                                        record in docs/supporting/decisions/, and print its path (RULE-18)
17:   issues [--base main]                 each line added to docs/KNOWN-ISSUES.md since BASE is a six-part
18:                                        accepted issue linking a committed decision record that names
19:                                        its issue and place and holds the user's answer (RULE-36)
20:   status [--activity TEXT] [--compact] the project's state as JSON, for its progress page (RULE-28);
21:                                        --compact: the current work only, for the orchestrator (RULE-2)
22:   settings [--raw]                     the merged, validated settings as JSON (RULE-11, RULE-12, RULE-13, RULE-19, RULE-31);
23:                                        --raw: without the host's effective_settings hook, for writing amc.json
24:   approve DOC... --message MSG         set `status: approved` on draft specs, plans and briefs, then commit
25:                                        (RULE-13, RULE-15, RULE-21). Every DOC is validated before any is
26:                                        changed. The commit takes everything the caller has staged, not only
27:                                        the DOCs (e.g. a risk report staged first).
28:   mark PHASE SLUG STATE                record a brief's run state (building, gate, lap-K, fixing, merged)
29:                                        under the git common dir (RULE-33)
30:   stage NAME [--phase N]               print where a stage starts, so the session transcript carries the marker
31:                                        (usage reads it to attribute the orchestrator's own turns, RULE-32)
32:   lock take --what TEXT | release | show
33:                                        the one-run-at-a-time lock in the git common dir (RULE-33)
34: 
35: Run state lives in the git *common* dir, so the main checkout and every builder worktree share it.
36: 
37: `--host <plugin root>`, before the command, names the edition that runs it (RULE-21). Settings come
38: from common/defaults.json, then the host's defaults.json, then the project's amc.json, the settings
39: file (RULE-11, RULE-12, RULE-19); commands that read settings need it. The host's
40: scripts/amc_host.py, when present, adds hooks: COMMAND_PREFIX (`next`'s prefix), register(sub)
41: (its own commands, such as usage and budget), usage_status(root) (status's usage block),
42: effective_settings(root, settings) and git(repo, argv, text=...) (every Git call here).
43: A name register returns that is already a command here replaces that command's handler: the
44: host's handler wraps the common one and must call it, so a change here still applies (the
45: Codex host wraps `review` to check its reviewer's bundle, then calls cmd_review).
46: Exit 0 = pass, 1 = check failed, 2 = usage error.
47: """
48: import argparse
49: import datetime
50: import fnmatch
51: import hashlib
52: import importlib.util
53: import json
54: import os
55: import re
56: import subprocess
57: import sys
58: import tempfile
59: from pathlib import Path
60: 
61: COMMON_ROOT = Path(__file__).resolve().parent.parent
62: sys.path.insert(0, str(COMMON_ROOT / 'scripts'))
63: import amc_review_policy as review_policy
64: HOST_ROOT = None    # the edition's plugin root, from --host
65: HOST_MODULE = None  # its scripts/amc_host.py, when present
66: 
67: # RULE-8: brief fields. Q7 (docs/supporting/v1-build/plan.md): every document has type + summary.
68: REQUIRED = {
69:     "agents": [],  # a project's AGENTS.md, written from AMC's own template (E2, run 6)
70:     "reference": [],  # a project's README and source/reference documents (E2, run 6)
71:     "intake": [],
72:     "glossary": [],
73:     "spec": ["status", "phases", "checks", "merge"],
74:     "plan": ["phase", "status", "ui"],  # ui: RULE-34
75:     "brief": ["phase", "wave", "model", "effort", "depends_on", "files", "test", "status"],
76:     "closeout": ["phase"],
77:     "review": ["lap", "verdict"],
78:     "risks": ["questions_for", "checked_with", "high", "medium", "low"],  # RULE-29, RULE-30
79:     "proposals": [],  # RULE-24
80:     "known-issues": [],  # RULE-36
81:     "log": [],  # records the orchestrator writes to docs/supporting/ (handoff note, maintainer notes)
82: }
83: STATUS = {"spec": {"draft", "approved"}, "plan": {"draft", "approved"},
84:           "brief": {"draft", "approved", "merged"}}
85: LISTS = {"phases", "checks", "depends_on", "files", "doc_checks"}
86: NONEMPTY_LISTS = {"phases", "checks", "files"}
87: INTS = {"phase", "wave", "lap", "high", "medium", "low"}
88: VERDICTS = {"ready", "ready with edits", "not ready"}
89: 
90: 
91: class CheckError(Exception):
92:     pass
93: 
94: 
95: class _Core:
96:     """A live view of this module for the host module: its hooks see the current names."""
97: 
98:     def __getattr__(self, name):
99:         try:
100:             return globals()[name]
101:         except KeyError:
102:             raise AttributeError(name) from None
103: 
104: 
105: def set_host(path):
106:     """Use the edition at PATH: its defaults.json over common/defaults.json, and the hooks in its
107:     scripts/amc_host.py when present (RULE-21). Loading the same root again keeps its module."""
108:     global HOST_ROOT, HOST_MODULE
109:     root = Path(path).expanduser().resolve()
110:     if root == HOST_ROOT:
111:         return HOST_MODULE
112:     if not (root / "defaults.json").is_file():
113:         raise CheckError(f"--host {path}: no defaults.json there")
114:     module = None
115:     script = root / "scripts" / "amc_host.py"
116:     if script.is_file():
117:         spec = importlib.util.spec_from_file_location("amc_host", script)
118:         module = importlib.util.module_from_spec(spec)
119:         module.core = _Core()
120:         spec.loader.exec_module(module)
121:     HOST_ROOT, HOST_MODULE = root, module
122:     return module
123: 
124: 
125: def _hook(name):
126:     return getattr(HOST_MODULE, name, None)
127: 
128: 
129: def _git_run(repo, argv, text=True):
130:     """Every Git call of the common checks goes through the host's `git` hook when it has one."""
131:     hook = _hook("git")
132:     if hook:
133:         return hook(repo, list(argv), text=text)
134:     return subprocess.run(["git", "-C", str(repo), *argv], capture_output=True, text=text)
135: 
136: 
137: def _merge(base, override):
138:     """Recursive for dicts; lists and scalars in `override` replace."""
139:     merged = dict(base)
140:     for key, value in override.items():
141:         if isinstance(value, dict) and isinstance(merged.get(key), dict):
142:             merged[key] = _merge(merged[key], value)
143:         else:
144:             merged[key] = value
145:     return merged
146: 
147: 
148: def _is_int(v, minimum):
149:     return isinstance(v, int) and not isinstance(v, bool) and v >= minimum
150: 
151: 
152: def _is_num(v):
153:     return isinstance(v, (int, float)) and not isinstance(v, bool)
154: 
155: 
156: def _closed_dict(value, allowed, where):
157:     if not isinstance(value, dict):
158:         raise CheckError(f"amc.json: `{where}` must be an object")
159:     for key in value:
160:         if key not in allowed:
161:             raise CheckError(f"amc.json: unknown key `{where}.{key}` (allowed: {sorted(allowed)})")
162: 
163: 
164: def _name_list(value, where):
165:     if not (isinstance(value, list) and value and all(isinstance(x, str) and x for x in value)):
166:         raise CheckError(f"amc.json: `{where}` must be a non-empty list of non-empty strings")
167: 
168: 
169: def validate_settings(s):
170:     """Closed list of settings keys and their values (RULE-11, RULE-12, RULE-13, RULE-19, RULE-31)."""
171:     top = {"send_backs", "review_laps", "caps", "models", "efforts", "stops", "risk_check",
172:            "design", "usage", "roles", "progress_url", "review_fallback"}
173:     for key in s:
174:         if key not in top:
175:             raise CheckError(f"amc.json: unknown key `{key}` (allowed: {sorted(top)})")
176:     for key, minimum in (("send_backs", 0), ("review_laps", 1)):
177:         if not _is_int(s.get(key), minimum):
178:             raise CheckError(f"amc.json: `{key}` must be a whole number >= {minimum}")
179:     _closed_dict(s["caps"], {"spec", "plan", "brief", "closeout", "risks"}, "caps")
180:     for key, value in s["caps"].items():
181:         if not _is_int(value, 1):
182:             raise CheckError(f"amc.json: `caps.{key}` must be a whole number >= 1")
183:     _name_list(s["models"], "models")
184:     _name_list(s["efforts"], "efforts")
185:     stops = s["stops"]
186:     if not isinstance(stops, list) or any(x not in ("plan", "briefs", "wave", "merge") for x in stops):
187:         raise CheckError("amc.json: `stops` must be a list of plan, briefs, wave, merge")
188:     if len(set(stops)) != len(stops):
189:         raise CheckError("amc.json: `stops` has a duplicate")
190:     for key, allowed in (("risk_check", ("spec-and-plans", "spec", "off")), ("design", ("ask", "off")),
191:                          ("review_fallback", ("usage-only", "never"))):
192:         if s[key] not in allowed:
193:             raise CheckError(f"amc.json: `{key}` must be one of {list(allowed)}")
194:     usage = s["usage"]
195:     _closed_dict(usage, {"claude_five_hour_max", "claude_weekly_max", "codex_weekly_max",
196:                          "default_spawn_pct", "default_lap_pct", "save_reserve_pct"}, "usage")
197:     for key, value in usage.items():
198:         low_ok = key.endswith("_pct")
199:         if not _is_num(value) or not (0 <= value <= 100 if low_ok else 0 < value <= 100):
200:             raise CheckError(f"amc.json: `usage.{key}` must be a number in "
201:                              f"{'[0, 100]' if low_ok else '(0, 100]'}")
202:     _closed_dict(s["roles"], {"design_writer", "writer", "checker", "scout"}, "roles")
203:     for role, value in s["roles"].items():
204:         if not isinstance(value, dict) or set(value) != {"model", "effort"}:
205:             raise CheckError(f"amc.json: `roles.{role}` must have exactly `model` and `effort`")
206:         if value["model"] not in s["models"]:
207:             raise CheckError(f"amc.json: `roles.{role}.model` must be one of {s['models']}")
208:         if value["effort"] not in s["efforts"]:
209:             raise CheckError(f"amc.json: `roles.{role}.effort` must be one of {s['efforts']}")
210:     if "progress_url" in s and not (s["progress_url"] is None or isinstance(s["progress_url"], str)):
211:         raise CheckError("amc.json: `progress_url` must be text or null")
212: 
213: 
214: def load_settings(root, raw=False):
215:     """The merged, validated settings; the host's effective_settings hook applies unless `raw`."""
216:     if HOST_ROOT is None:
217:         raise CheckError("settings need the host: run with --host <plugin root> before the command")
218:     settings = _merge(json.loads((COMMON_ROOT / "defaults.json").read_text()),
219:                       json.loads((HOST_ROOT / "defaults.json").read_text()))
220:     override = Path(root) / "amc.json"
221:     if override.exists():
222:         try:
223:             data = json.loads(override.read_text())
224:         except json.JSONDecodeError as e:
225:             raise CheckError(f"{override}: not valid JSON: {e}")
226:         if not isinstance(data, dict):
227:             raise CheckError(f"{override}: must be a JSON object")
228:         settings = _merge(settings, data)
229:     validate_settings(settings)
230:     hook = None if raw else _hook("effective_settings")
231:     if hook:
232:         settings = hook(Path(root), settings)
233:         validate_settings(settings)
234:     return settings
235: 
236: 
237: def _parse_list(text, where):
238:     inner = text[1:-1].strip()
239:     items, i = [], 0
240:     while i < len(inner):
241:         if inner[i] in " ,":
242:             i += 1
243:         elif inner[i] in "\"'":
244:             end = inner.find(inner[i], i + 1)
245:             if end < 0:
246:                 raise CheckError(f"{where}: unclosed quote in list")
247:             items.append(inner[i + 1:end])
248:             i = end + 1
249:         else:
250:             end = inner.find(",", i)
251:             end = len(inner) if end < 0 else end
252:             items.append(inner[i:end].strip())
253:             i = end
254:     return items
255: 
256: 
257: def parse_frontmatter(path):
258:     """Strict subset: `key: value` and `key: [a, b]` lines between two `---` lines."""
259:     return parse_frontmatter_text(Path(path).read_text(), path)
260: 
261: 
262: def parse_frontmatter_text(text, path):
263:     lines = text.splitlines()
264:     if not lines or lines[0] != "---":
265:         raise CheckError(f"{path}: no frontmatter (first line must be ---)")
266:     try:
267:         end = lines.index("---", 1)
268:     except ValueError:
269:         raise CheckError(f"{path}: frontmatter is not closed with ---")
270:     fields = {}
271:     for n, line in enumerate(lines[1:end], start=2):
272:         if not line.strip():
273:             continue
274:         m = re.fullmatch(r"([a-z_]+):\s*(.*)", line)
275:         if not m:
276:             raise CheckError(f"{path}:{n}: not a `key: value` line: {line!r}")
277:         key, value = m.group(1), m.group(2).strip()
278:         if value.startswith("[") and value.endswith("]"):
279:             value = _parse_list(value, f"{path}:{n}")
280:         elif len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
281:             value = value[1:-1]
282:         fields[key] = value
283:     return fields
284: 
285: 
286: def check_fields(path, fields, settings):
287:     problems = []
288:     doc_type = fields.get("type")
289:     if doc_type not in REQUIRED:
290:         return [f"{path}: type must be one of {sorted(REQUIRED)}, got {doc_type!r}"]
291:     for key in ["summary"] + REQUIRED[doc_type]:
292:         if key not in fields or (fields[key] in ("", []) and key in NONEMPTY_LISTS | {"summary", "test"}):
293:             problems.append(f"{path}: missing or empty `{key}`")
294:     for key, value in fields.items():
295:         if key in LISTS and not isinstance(value, list):
296:             problems.append(f"{path}: `{key}` must be a [list]")
297:         if key in INTS and not (isinstance(value, str) and value.isdigit()):
298:             problems.append(f"{path}: `{key}` must be a whole number")
299:     if doc_type in STATUS and "status" in fields and fields["status"] not in STATUS[doc_type]:
300:         problems.append(f"{path}: status must be one of {sorted(STATUS[doc_type])}")
301:     if doc_type == "spec" and "merge" in fields and fields["merge"] not in ("local", "pr"):
302:         problems.append(f"{path}: merge must be local or pr")
303:     if doc_type == "intake" and "status" in fields and fields["status"] not in ("open", "done"):
304:         problems.append(f"{path}: status must be open or done")
305:     if doc_type == "plan":  # RULE-34
306:         if "ui" in fields and fields["ui"] not in ("yes", "no"):
307:             problems.append(f"{path}: ui must be yes or no")
308:     if doc_type == "brief":
309:         if "model" in fields and fields["model"] not in settings["models"]:
310:             problems.append(f"{path}: model must be one of {settings['models']}")
311:         if "effort" in fields and fields["effort"] not in settings["efforts"]:
312:             problems.append(f"{path}: effort must be one of {settings['efforts']}")
313:     if doc_type == "review" and "verdict" in fields and fields["verdict"] not in VERDICTS:
314:         problems.append(f"{path}: verdict must be one of {sorted(VERDICTS)}")
315:     return problems
316: 
317: 
318: def cmd_frontmatter(args):
319:     settings, problems = load_settings(args.root), []
320:     for path in args.files:
321:         try:
322:             problems += check_fields(path, parse_frontmatter(path), settings)
323:         except CheckError as e:
324:             problems.append(str(e))
325:     return problems
326: 
327: 
328: def cmd_caps(args):
329:     caps, problems = load_settings(args.root)["caps"], []
330:     for path in sorted(Path(args.docs_dir).rglob("*.md")):
331:         try:
332:             doc_type = parse_frontmatter(path).get("type")
333:         except CheckError:
334:             continue  # the frontmatter check reports this
335:         count = len(path.read_text().splitlines())
336:         if doc_type in caps and count > caps[doc_type]:
337:             problems.append(f"{path}: {count} lines, over the {doc_type} cap of {caps[doc_type]}")
338:     return problems
339: 
340: 
341: def _git(repo, *argv):
342:     result = _git_run(repo, argv)
343:     if result.returncode != 0:
344:         raise CheckError(f"git {' '.join(argv)}: {result.stderr.strip()}")
345:     return [line for line in result.stdout.splitlines() if line]
346: 
347: 

SOURCE common/scripts/amc_check.py at bbb715496581d531684fa56336da1a2748bb745e, lines 521-1320
521: def validate_reply(reply):
522:     """Mirror of schemas/review.schema.json (all keys required, no extra keys)."""
523:     def exact_keys(obj, keys, where):
524:         if not isinstance(obj, dict) or set(obj) != set(keys):
525:             raise CheckError(f"{where}: expected exactly the keys {sorted(keys)}")
526:     exact_keys(reply, ["verdict", "resolved", "findings"], "reply")
527:     if reply["verdict"] not in VERDICTS:
528:         raise CheckError(f"reply: verdict must be one of {sorted(VERDICTS)}")
529:     if not isinstance(reply["resolved"], list) or not isinstance(reply["findings"], list):
530:         raise CheckError("reply: resolved and findings must be lists")
531:     for i, item in enumerate(reply["resolved"], 1):
532:         exact_keys(item, ["finding", "status", "evidence"], f"resolved[{i}]")
533:         if type(item["finding"]) is not int or item["status"] not in ("RESOLVED", "NOT RESOLVED") \
534:                 or not isinstance(item["evidence"], str):
535:             raise CheckError(f"resolved[{i}]: bad finding number, status or evidence")
536:     for i, item in enumerate(reply["findings"], 1):
537:         exact_keys(item, ["severity", "file", "line", "problem", "fix"], f"findings[{i}]")
538:         if item["severity"] not in ("BLOCKING", "MINOR"):
539:             raise CheckError(f"findings[{i}]: severity must be BLOCKING or MINOR")
540:         if not (item["line"] is None or type(item["line"]) is int):
541:             raise CheckError(f"findings[{i}]: line must be a whole number or null")
542:         if not all(isinstance(item[k], str) and item[k] for k in ("file", "problem", "fix")):
543:             raise CheckError(f"findings[{i}]: file, problem and fix must be non-empty text")
544: 
545: 
546: OPEN_LINE = re.compile(r"(\d+)\. \*\*(L\d+-\d+)\*\* \*\*(BLOCKING|MINOR)\*\* — (.*)")
547: 
548: 
549: def immutable_review_text(path):
550:     """Read the reviewer-owned bytes; owner appendices cannot redefine a review."""
551:     path = Path(path)
552:     data = path.read_bytes()
553:     sidecar = path.with_suffix('.meta.json')
554:     meta = json.loads(sidecar.read_text()) if sidecar.exists() else {}
555:     return _immutable_review_data(data, meta)
556: 
557: 
558: def _immutable_review_data(data, meta):
559:     if 'selection' not in meta:
560:         return data.decode()
561:     length = meta.get('record_bytes')
562:     if (type(length) is not int or not 0 < length <= len(data)
563:             or meta.get('record_sha256') != hashlib.sha256(data[:length]).hexdigest()):
564:         raise CheckError('Completed review record changed after validation')
565:     appendix = data[length:].decode()
566:     allowed = ('## Outcome', '## User decision')
567:     if appendix and (not appendix.startswith(tuple('\n' + h + '\n' for h in allowed))
568:             or any(line.startswith('# ') or (line.startswith('## ') and line not in allowed)
569:                    for line in appendix.splitlines())):
570:         raise CheckError('Review appendix redefines a reviewer-owned section')
571:     return data[:length].decode()
572: 
573: 
574: def review_limit(folder, base, through=None):
575:     """Extra laps require a subject-specific receipt bound to the owner's recorded answer."""
576:     folder = Path(folder).resolve()
577:     subject = folder.as_posix().split('/docs/supporting/reviews/', 1)[-1]
578:     limit, receipts = base, []
579:     while through is None or limit < through:
580:         lap = limit + 1
581:         path = folder / f'extra-lap-{lap}.json'
582:         if not path.exists() and through is None:
583:             break
584:         try:
585:             raw = path.read_bytes(); decision = json.loads(raw)
586:             previous = (folder / f'lap-{lap - 1}.md').read_bytes()
587:             length = decision.get('decision_bytes')
588:             if (set(decision) != {'subject','lap','approved','question','answer','decision_bytes','decision_sha256'}
589:                     or decision['subject'] != subject or type(decision['lap']) is not int or decision['lap'] != lap
590:                     or decision['approved'] is not True or type(length) is not int or not 0 < length <= len(previous)
591:                     or decision['decision_sha256'] != hashlib.sha256(previous[:length]).hexdigest()
592:                     or not all(isinstance(decision[k], str) and decision[k].strip() for k in ('question','answer'))):
593:                 raise ValueError('Invalid extra-lap decision')
594:             sections = previous[:length].decode().split('\n## User decision\n')[1:]
595:             if not any(all(decision[k] in section.split('\n## ', 1)[0] for k in ('question','answer')) for section in sections):
596:                 raise ValueError('Extra lap lacks its verbatim owner decision')
597:         except (OSError, ValueError, TypeError) as error:
598:             raise CheckError('Invalid subject-specific extra-lap authority: ' + str(path)) from error
599:         receipts.append({'lap': lap, 'sha256': hashlib.sha256(raw).hexdigest()})
600:         limit = lap
601:     if type(through) is int and through < base:
602:         raise CheckError('Review limit is below its configured base')
603:     return limit, receipts
604: 
605: 
606: def validate_review_scope(meta, path, lap):
607:     scope = meta['review_scope']
608:     if (not isinstance(scope, dict) or not {'subject','lap','limit'} <= set(scope)
609:             or set(scope) - {'subject','lap','limit','authorizations','split','source_revision'}
610:             or not isinstance(scope['subject'], str)
611:             or not re.fullmatch(r'[a-zA-Z0-9_-]+(?:/[a-zA-Z0-9_-]+)*', scope['subject'])
612:             or not _is_int(scope['lap'], 1) or not _is_int(scope['limit'], 1)
613:             or scope['lap'] != lap or lap > scope['limit']):
614:         raise CheckError('Invalid shared review subject/lap budget')
615:     suffix = Path('docs/supporting/reviews') / scope['subject'] / f'lap-{lap}.md'
616:     if not Path(path).resolve().as_posix().endswith('/' + suffix.as_posix()):
617:         raise CheckError('Review output must stay in the shared subject ledger')
618:     if 'split' in scope:
619:         root = Path(path).resolve().as_posix()[:-len('/' + suffix.as_posix())]
620:         _, members = _split_declarations(Source(root))
621:         member = members.get(scope['subject'])
622:         if not member or not isinstance(scope['split'], dict):
623:             raise CheckError('Review metadata names an undeclared split child')
624:         source_revision = scope.get('source_revision')
625:         if (not isinstance(source_revision, str) or not re.fullmatch(r'[0-9a-f]{40,64}', source_revision)
626:                 or not _git_ok(root, 'cat-file', '-e', source_revision + '^{commit}')):
627:             raise CheckError('Every split review type needs its admitted source revision')
628:         declaration = SPLIT_ROOT + member['parent'] + '.json'
629:         for revision in _git(root, 'log', '--format=%H', 'HEAD', '--', declaration):
630:             old, sha = _saved_review_json(Source(root, revision), declaration)
631:             child = next((c for c in old['children'] if c['subject'] == scope['subject']), None)
632:             if (child and scope == {'subject':scope['subject'], 'lap':lap,
633:                     'limit':child['starting_lap'] + child['allocation'] - 1,
634:                     'split':{'parent':member['parent'], 'sha256':sha}, 'source_revision':source_revision}
635:                     and child['starting_lap'] <= lap <= scope['limit']):
636:                 return  # An extension preserves valid earlier reviewed scopes.
637:         raise CheckError('Review scope does not bind a committed split allocation')
638:     if 'selection' in meta:
639:         base = meta['policy_config'].get('review_laps')
640:         if not _is_int(base, 1):
641:             raise CheckError('Review policy lacks its base lap budget')
642:         limit, receipts = review_limit(Path(path).parent, base, scope['limit'])
643:         if limit != scope['limit'] or receipts != scope.get('authorizations', []):
644:             raise CheckError('Review extra-lap authority differs from its recorded scope')
645: 
646: 
647: def read_open_findings(path):
648:     """The `## Open findings` of a lap file as [(id, severity, text)] in file order."""
649:     return _open_findings_text(immutable_review_text(path), path)
650: 
651: 
652: def _open_findings_text(text, path):
653:     lines = text.splitlines()
654:     starts = [i for i, line in enumerate(lines) if line == "## Open findings"]
655:     if not starts:
656:         raise CheckError(f"{path}: no `## Open findings` section")
657:     found = []
658:     for line in lines[starts[-1] + 1:]:
659:         if line.startswith("#"):
660:             break  # a later section, such as `## User decision` (RULE-12)
661:         if not line.strip() or line == "None.":
662:             continue
663:         m = OPEN_LINE.fullmatch(line)
664:         if not m or int(m.group(1)) != len(found) + 1:
665:             raise CheckError(f"{path}: cannot read open finding line: {line}")
666:         found.append((m.group(2), m.group(3), m.group(4)))
667:     return found
668: 
669: 
670: def open_after_lap(reply, lap, carried):
671:     """Carried findings not RESOLVED (PREV order), then this reply's new findings."""
672:     resolved = {}
673:     for r in reply["resolved"]:
674:         n = r["finding"]
675:         if not 1 <= n <= len(carried):
676:             raise CheckError(f"resolved: finding {n} is not among the {len(carried)} open findings")
677:         if n in resolved:
678:             raise CheckError(f"resolved: finding {n} appears twice")
679:         resolved[n] = r["status"]
680:     still = [c for n, c in enumerate(carried, 1) if resolved.get(n) != "RESOLVED"]
681:     for i, f in enumerate(reply["findings"], 1):
682:         where = f["file"] if f["line"] is None else f"{f['file']}:{f['line']}"
683:         text = f"`{where}` — {f['problem']} **Fix:** {f['fix']}"
684:         still.append((f"L{lap}-{i}", f["severity"], " ".join(text.split())))
685:     return still
686: 
687: 
688: REVIEWERS = ("codex", "claude")
689: 
690: 
691: def validate_meta(meta):
692:     """A lap's metadata, as the host's review lap writes it: the reviewer that actually ran
693:     (RULE-3) and its model and effort as the host reports them (RULE-31)."""
694:     if not isinstance(meta, dict):
695:         raise CheckError("meta: must be a JSON object")
696:     if meta.get("provider") not in REVIEWERS:
697:         raise CheckError(f"meta: provider must be one of {list(REVIEWERS)}")
698:     for key in ("model", "effort", "session_id"):
699:         if not isinstance(meta.get(key), str) or not meta[key].strip():
700:             raise CheckError(f"meta: `{key}` must be non-empty text")
701:     revisions = meta.get("revisions")
702:     if revisions is not None and not (isinstance(revisions, dict) and set(revisions) <= {"base", "head"}):
703:         raise CheckError("meta: `revisions` must be an object with base and head")
704:     if 'selection' in meta:
705:         try:
706:             review_policy.validate_receipt(meta['selection'], meta['provider'])
707:         except (ValueError, TypeError, KeyError) as error:
708:             raise CheckError('meta: invalid review selection receipt') from error
709:         binding = meta.get('requested_binding')
710:         if binding != {'model': meta['model'], 'effort': meta['effort']}:
711:             raise CheckError('meta: actual reviewer does not match its requested binding')
712:         if not isinstance(meta.get('forbidden_sessions'), list) or meta['session_id'] in meta['forbidden_sessions']:
713:             raise CheckError('meta: reviewer independence is not established')
714:         config = meta.get('policy_config')
715:         if (not isinstance(config, dict) or meta.get('policy_config_hash') != review_policy.policy_hash(config)
716:                 or config.get('review_fallback') != meta['selection']['basis']['policy']
717:                 or config.get('reviewer' if meta['selection']['route']=='preferred' else 'reviewer_fallback') != binding
718:                 or not isinstance(meta.get('usage_snapshot'), dict)):
719:             raise CheckError('meta: review policy configuration or usage evidence is missing/inconsistent')
720: 
721: 
722: def render_lap(reply, prompt, summary, lap, phase, open_findings, meta=None, reviewed=None):
723:     """The lap file. `meta` is None only for a lap file written before lap metadata existed."""
724:     reviewer = meta["provider"] if meta else "codex"
725:     head = ["---", "type: review", f"summary: {summary}"]
726:     head += [f"phase: {phase}"] if phase else []
727:     head += [f"lap: {lap}", f"verdict: {reply['verdict']}"]
728:     if meta:
729:         head += [f"reviewer: {reviewer}", f"{reviewer}_session: {meta['session_id']}",
730:                  f"reviewer_model: {meta['model']}", f"reviewer_effort: {meta['effort']}"]
731:         head += [f"bundle_hash: {meta['bundle_hash']}"] if meta.get("bundle_hash") else []
732:         revisions = meta.get("revisions") or {}
733:         head += [f"reviewed_base: {revisions['base']}"] if revisions.get("base") else []
734:         head += [f"reviewed_head: {revisions['head']}"] if revisions.get("head") else []
735:         if meta.get('review_scope'):
736:             head += [f"review_subject: {meta['review_scope']['subject']}",
737:                      f"review_lap_limit: {meta['review_scope']['limit']}"]
738:             if meta['review_scope'].get('source_revision'):
739:                 head += [f"review_source: {meta['review_scope']['source_revision']}"]
740:         if meta.get('selection'):
741:             head += [f"preferred_reviewer: {meta['selection']['basis']['preferred']}",
742:                      f"review_route: {meta['selection']['route']}"]
743:     head += [f"reviewed: {reviewed}"] if reviewed else []
744:     head += ["---", "", f"# {reviewer.title()} lap {lap}", "", "## Prompt", "", prompt.strip(), "", "## Reply", ""]
745:     body = []
746:     if reply["resolved"]:
747:         body += ["### Earlier findings", ""]
748:         body += [f"{r['finding']}. **{r['status']}** — {r['evidence']}" for r in reply["resolved"]]
749:         body += [""]
750:     body += ["### Findings", ""]
751:     for i, f in enumerate(reply["findings"], 1):
752:         where = f["file"] if f["line"] is None else f"{f['file']}:{f['line']}"
753:         body.append(f"{i}. **{f['severity']}** — `{where}` — {f['problem']} **Fix:** {f['fix']}")
754:     if not reply["findings"]:
755:         body.append("None.")
756:     body += ["", f"**Verdict:** {reply['verdict']}", "", "## Open findings", ""]
757:     body += [f"{i}. **{fid}** **{sev}** — {text}" for i, (fid, sev, text) in enumerate(open_findings, 1)]
758:     if not open_findings:
759:         body.append("None.")
760:     return "\n".join(head + body) + "\n"
761: 
762: 
763: def cmd_review(args):
764:     split = None
765:     output = Path(args.out).resolve().as_posix()
766:     if '/docs/supporting/reviews/' in output:
767:         root, tail = output.rsplit('/docs/supporting/reviews/', 1)
768:         subject = str(Path(tail).parent)
769:         admission = review_admission(root, subject, args.lap)
770:         split = admission.get('split')
771:     try:
772:         reply = json.loads(Path(args.reply).read_text())
773:     except json.JSONDecodeError as e:
774:         return [f"{args.reply}: not valid JSON: {e}"]
775:     validate_reply(reply)
776:     if args.lap > 1 and not args.previous:
777:         return ["--previous is required when --lap is greater than 1"]
778:     if args.lap == 1 and args.previous:
779:         return ["--previous must not be given for lap 1"]
780:     try:
781:         meta = json.loads(Path(args.meta).read_text())
782:     except (OSError, json.JSONDecodeError) as e:
783:         return [f"{args.meta}: not a lap's metadata: {e}"]
784:     validate_meta(meta)
785:     if split:
786:         scope = meta.get('review_scope') or {};expected = dict(admission['review_scope'])
787:         expected['source_revision'] = scope.get('source_revision')
788:         if scope != expected:
789:             return ['Review metadata must bind its approved split admission']
790:         declaration = _split_declarations(Source(root))[0][split['parent']]
791:         _split_source_revision(Source(root), declaration, scope.get('source_revision'))
792:         if (meta.get('revisions') or {}).get('head') not in (None, scope['source_revision']):
793:             return ['Native reviewed head differs from the admitted source revision']
794:     if 'review_scope' in meta:
795:         scope = meta['review_scope']
796:         validate_review_scope(meta, args.out, args.lap)
797:         if args.previous and not split:
798:             previous = Path(args.previous)
799:             fields = parse_frontmatter(previous)
800:             if (previous.resolve().parent != Path(args.out).resolve().parent
801:                     or previous.name != f'lap-{args.lap - 1}.md'
802:                     or str(fields.get('lap')) != str(args.lap - 1)
803:                     or fields.get('review_subject', scope['subject']) != scope['subject']):
804:                 return ['Previous lap must be the immediately preceding lap of this subject']
805:     if args.reviewer and args.reviewer != meta["provider"]:
806:         return [f"--reviewer {args.reviewer} does not match the metadata's provider {meta['provider']}"]
807:     session = args.reviewer_session or args.codex_session
808:     if session and session != meta["session_id"]:
809:         return [f"the session {session} does not match the metadata's {meta['session_id']}"]
810:     if args.reviewed and (meta.get("revisions") or {}).get("head") not in (None, args.reviewed):
811:         return [f"--reviewed {args.reviewed} does not match the metadata's reviewed head"]
812:     carried = read_open_findings(args.previous) if args.previous else []
813:     if split:
814:         expected = admission['previous']
815:         if (str(Path(args.previous).resolve()) if args.previous else None) != expected:
816:             return ['Split review must carry its immediately preceding child or parent lap']
817:         if admission['completed_child_laps'] == 0:
818:             carried = [f for f in carried if f[0] in split['child']['owned_finding_ids']]
819:     still_open = open_after_lap(reply, args.lap, carried)
820:     Path(args.out).parent.mkdir(parents=True, exist_ok=True)
821:     text = render_lap(reply, Path(args.prompt).read_text(), args.summary, args.lap,
822:                       args.phase, still_open, meta, args.reviewed)
823:     if split:
824:         try:
825:             with open(args.out, 'x') as handle:
826:                 handle.write(text)
827:         except FileExistsError:
828:             return ['Split review lap already exists; do not overwrite its history']
829:     else:
830:         Path(args.out).write_text(text)
831:     count = lambda sev: sum(f[1] == sev for f in still_open)
832:     print(f"open_blocking={count('BLOCKING')} open_minor={count('MINOR')} "
833:           f"verdict={reply['verdict']} written={args.out}")
834:     return []
835: 
836: 
837: class Source:
838:     """Project files from the working tree (ref None) or from a git ref."""
839: 
840:     def __init__(self, root, ref=None):
841:         self.root, self.ref = Path(root), ref
842: 
843:     def exists(self, path):
844:         if self.ref is None:
845:             return (self.root / path).is_file()
846:         return _git_ok(self.root, "cat-file", "-e", f"{self.ref}:{path}")
847: 
848:     def read(self, path):
849:         if self.ref is None:
850:             return (self.root / path).read_text()
851:         return "\n".join(_git(self.root, "show", f"{self.ref}:{path}")) + "\n"
852: 
853:     def list(self, prefix, suffix=".md"):
854:         if self.ref is None:
855:             base = self.root / prefix
856:             return sorted(str(p.relative_to(self.root)) for p in base.rglob("*" + suffix)) if base.is_dir() else []
857:         return sorted(f for f in _git(self.root, "ls-tree", "-r", "--name-only", self.ref, "--", prefix)
858:                       if f.endswith(suffix))
859: 
860:     def frontmatter(self, path):
861:         if not self.exists(path):
862:             return None
863:         try:
864:             return parse_frontmatter_text(self.read(path), path)
865:         except CheckError:
866:             return {}
867: 
868: 
869: def _git_ok(root, *argv):
870:     return _git_run(root, argv).returncode == 0
871: 
872: 
873: REVIEW_ROOT = 'docs/supporting/reviews/'
874: SPLIT_ROOT = REVIEW_ROOT + 'splits/'
875: SUBJECT_NAME = re.compile(r'[A-Za-z0-9_-]+(?:/[A-Za-z0-9_-]+)*')
876: 
877: 
878: def _review_bytes(src, path):
879:     if not isinstance(path, str) or not path.startswith('docs/supporting/'):
880:         raise CheckError('Review evidence must be project supporting data')
881:     target = (src.root / path).resolve()
882:     if not target.is_relative_to(src.root.resolve()) or '..' in Path(path).parts:
883:         raise CheckError('Review evidence escapes its project')
884:     if src.ref is None:
885:         try:
886:             return target.read_bytes()
887:         except OSError as error:
888:             raise CheckError('Missing review evidence: ' + path) from error
889:     result = _git_run(src.root, ['show', f'{src.ref}:{path}'], text=False)
890:     if result.returncode:
891:         raise CheckError('Missing committed review evidence: ' + path)
892:     return result.stdout
893: 
894: 
895: def _saved_review_json(src, path):
896:     raw = _review_bytes(src, path)
897:     if src.ref is None and raw != _review_bytes(Source(src.root, 'HEAD'), path):
898:         raise CheckError('Review declaration/evidence must be committed and unchanged: ' + path)
899:     try:
900:         return json.loads(raw), hashlib.sha256(raw).hexdigest()
901:     except (ValueError, UnicodeError) as error:
902:         raise CheckError('Invalid review JSON: ' + path) from error
903: 
904: 
905: def _saved_review_text(src, path):
906:     sidecar = str(Path(path).with_suffix('.meta.json'))
907:     meta = json.loads(_review_bytes(src, sidecar)) if src.exists(sidecar) else {}
908:     return _immutable_review_data(_review_bytes(src, path), meta)
909: 
910: 
911: def _split_review_hash(src, path):
912:     text = _saved_review_text(src, path)
913:     start = text.rfind('\n## Open findings\n')
914:     if start < 0:
915:         raise CheckError('Split review lacks its final Open findings section')
916:     appendix = re.search(r'\n## (?:Outcome|User decision)\n', text[start:])
917:     if appendix:
918:         end = start + appendix.start();extra = text[end:]
919:         if any(line.startswith('# ') or (line.startswith('## ') and line not in ('## Outcome', '## User decision'))
920:                for line in extra.splitlines()):
921:             raise CheckError('Child review appendix redefines reviewer-owned content')
922:         text = text[:end]
923:     return hashlib.sha256(text.encode()).hexdigest()
924: 
925: 
926: def _split_child_laps(src, subject):
927:     rows = _subject_laps(src, subject);prefix = REVIEW_ROOT + subject + '/'
928:     history = {p for p in _git(src.root, 'log', '--format=', '--name-only', src.ref or 'HEAD', '--', prefix)
929:                if re.fullmatch(re.escape(prefix) + r'lap-[1-9][0-9]*\.md', p)}
930:     if history != {path for _,path in rows}:
931:         raise CheckError('Child review history is missing or uncommitted; consumed laps cannot be reset')
932:     for path in history:
933:         added = _git(src.root, 'log', '--diff-filter=A', '--format=%H', src.ref or 'HEAD', '--', path)
934:         if not added or _split_review_hash(src, path) != _split_review_hash(Source(src.root, added[-1]), path):
935:             raise CheckError('Completed child reviewer-owned content changed: ' + path)
936:     return rows
937: 
938: 
939: def _bound_review_record(src, ref):
940:     if not isinstance(ref, dict) or set(ref) != {'path', 'sha256'}:
941:         raise CheckError('Review evidence needs its path and SHA-256')
942:     raw = _review_bytes(src, ref['path'])
943:     if hashlib.sha256(raw).hexdigest() != ref['sha256']:
944:         raise CheckError('Review evidence hash changed: ' + ref['path'])
945:     if src.ref is None and raw != _review_bytes(Source(src.root, 'HEAD'), ref['path']):
946:         raise CheckError('Review evidence is not committed: ' + ref['path'])
947:     return raw.decode()
948: 
949: 
950: def _review_decision(src, decision, tag, payload):
951:     if (not isinstance(decision, dict) or set(decision) != {'record', 'question', 'answer'}
952:             or not all(isinstance(decision[k], str) and decision[k].strip() for k in ('question', 'answer'))):
953:         raise CheckError('Split/outcome needs an explicit owner decision')
954:     text = _bound_review_record(src, decision['record'])
955:     blocks = re.findall(r'```' + tag + r'\n(.*?)\n```', text, re.S)
956:     try:
957:         valid = len(blocks) == 1 and json.loads(blocks[0]) == payload
958:     except ValueError:
959:         valid = False
960:     exact = f"**Asked:** {decision['question']}\n**Answer:** {decision['answer']}\n\n```{tag}\n"
961:     if (not valid or text.count(exact) != 1
962:             or len(re.findall(r'^\*\*(?:Asked|Answer):\*\* ', text, re.M)) != 2):
963:         raise CheckError('Owner answer does not bind this exact review decision')
964: 
965: 
966: def _subject_laps(src, subject):
967:     rows = []
968:     for path in src.list(REVIEW_ROOT + subject):
969:         match = re.fullmatch(re.escape(REVIEW_ROOT + subject) + r'/lap-([1-9][0-9]*)\.md', path)
970:         if match:
971:             number = int(match[1])
972:             fields = src.frontmatter(path) or {}
973:             if str(fields.get('lap')) != str(number) or fields.get('verdict') not in VERDICTS:
974:                 raise CheckError('Review lap filename and metadata differ: ' + path)
975:             rows.append((number, path))
976:     return sorted(rows)
977: 
978: 
979: def _split_declarations(src):
980:     """Committed, owner-bound partitions; amendments may extend allocations, not reset history."""
981:     parents, members = {}, {}
982:     paths = set(src.list(SPLIT_ROOT, '.json'))
983:     if _git_ok(src.root, 'rev-parse', '--verify', src.ref or 'HEAD'):
984:         history = {p for p in _git(src.root, 'log', '--format=', '--name-only', src.ref or 'HEAD', '--', SPLIT_ROOT)
985:                    if p.startswith(SPLIT_ROOT) and p.endswith('.json')}
986:         if history - paths:
987:             raise CheckError('Missing active split declaration; deleting it cannot restore unsplit admission')
988:     for path in sorted(paths):
989:         d, sha = _saved_review_json(src, path)
990:         keys = {'version', 'parent', 'type', 'completed_parent_laps', 'parent_limit',
991:                 'history', 'children', 'decision', 'scope', 'acceptances'}
992:         if (not isinstance(d, dict) or set(d) != keys or type(d['version']) is not int or d['version'] != 1
993:                 or not isinstance(d['parent'], str) or not SUBJECT_NAME.fullmatch(d['parent'])
994:                 or d['parent'].split('/')[0] == 'splits' or path != SPLIT_ROOT + d['parent'] + '.json'
995:                 or d['type'] not in ('change', 'document', 'brief set')
996:                 or not _is_int(d['completed_parent_laps'], 0) or not _is_int(d['parent_limit'], 1)
997:                 or not isinstance(d['children'], list) or len(d['children']) < 2):
998:             raise CheckError('Invalid review split declaration: ' + path)
999:         scope = d['scope']
1000:         if (not isinstance(scope, dict) or set(scope) != {'base', 'source_ref'}
1001:                 or not isinstance(scope['base'], str) or not re.fullmatch(r'[0-9a-f]{40,64}', scope['base'])
1002:                 or (scope['source_ref'] is not None and (not isinstance(scope['source_ref'], str)
1003:                     or not re.fullmatch(r'refs/heads/[A-Za-z0-9_/-]+', scope['source_ref'])))
1004:                 or not _git_ok(src.root, 'cat-file', '-e', scope['base'] + '^{commit}')):
1005:             raise CheckError('Split needs its authoritative committed base and optional source branch')
1006:         payload = {k:v for k,v in d.items() if k != 'decision'}
1007:         _review_decision(src, d['decision'], 'amc-review-split', payload)
1008:         laps = _subject_laps(src, d['parent'])
1009:         if [n for n, _ in laps] != list(range(1, d['completed_parent_laps'] + 1)):
1010:             raise CheckError('Split parent history changed or a direct parent lap was added')
1011:         history = {name:hashlib.sha256(_review_bytes(src, name)).hexdigest() for _, name in laps}
1012:         if d['history'] != history:
1013:             raise CheckError('Split must preserve every parent lap and its exact history')
1014:         carried = _open_findings_text(_saved_review_text(src, laps[-1][1]), laps[-1][1]) if laps else []
1015:         if not isinstance(d['acceptances'], dict) or not set(d['acceptances']) <= {f[0] for f in carried}:
1016:             raise CheckError('Invalid carried parent acceptances')
1017:         for fid, decision in d['acceptances'].items():
1018:             _review_decision(src, decision, 'amc-review-finding', {'subject':d['parent'], 'id':fid, 'action':'accept'})
1019:         old_outcomes = REVIEW_ROOT + d['parent'] + '/settlements.json'
1020:         if src.exists(old_outcomes):
1021:             outcomes, _ = _saved_review_json(src, old_outcomes)
1022:             accepted = {f['id']:f['decision'] for f in outcomes.get('findings', []) if f.get('status') == 'accepted'}
1023:             if any(d['acceptances'].get(fid) != decision for fid,decision in accepted.items() if fid in {f[0] for f in carried}):
1024:                 raise CheckError('Split dropped an existing parent acceptance')
1025:         owned, cross, total = [], 0, 0
1026:         for c in d['children']:
1027:             if (not isinstance(c, dict) or set(c) != {'subject', 'type', 'cross_part', 'starting_lap', 'allocation', 'owned_finding_ids'}
1028:                     or not isinstance(c['subject'], str) or not SUBJECT_NAME.fullmatch(c['subject'])
1029:                     or c['subject'].split('/')[0] == 'splits' or c['subject'] == d['parent']
1030:                     or c['type'] != d['type'] or type(c['cross_part']) is not bool
1031:                     or not _is_int(c['starting_lap'], 1) or c['starting_lap'] != d['completed_parent_laps'] + 1
1032:                     or not _is_int(c['allocation'], 1) or not isinstance(c['owned_finding_ids'], list)
1033:                     or any(not isinstance(fid, str) for fid in c['owned_finding_ids'])):
1034:                 raise CheckError('Invalid split child or effective starting lap')
1035:             if c['subject'] in members:
1036:                 raise CheckError('Review child has more than one declaration/owner')
1037:             members[c['subject']] = {'parent':d['parent'], 'child':c, 'sha256':sha}
1038:             owned.extend(c['owned_finding_ids']);cross += c['cross_part'];total += c['allocation']
1039:         if (cross != 1 or sorted(owned) != sorted(f[0] for f in carried)
1040:                 or len(set(owned)) != len(owned) or total > d['parent_limit'] - len(laps)):
1041:             raise CheckError('Split needs one cross-part review, one owner per finding and bounded allocations')
1042:         # Check all earlier declarations, so an intervening commit cannot hide a reset.
1043:         versions = _git(src.root, 'log', '--format=%H', src.ref or 'HEAD', '--', path)
1044:         for revision in versions[1:]:
1045:             old, _ = _saved_review_json(Source(src.root, revision), path)
1046:             topology = lambda x: ({k:v for k,v in x.items() if k not in ('decision', 'parent_limit', 'children')},
1047:                                   [{k:v for k,v in c.items() if k != 'allocation'} for c in x['children']])
1048:             if (topology(old) != topology(d) or d['parent_limit'] < old['parent_limit']
1049:                     or any(n['allocation'] < o['allocation'] for o,n in zip(old['children'], d['children']))):
1050:                 raise CheckError('Split amendment cannot reset subjects, findings, history or allocations')
1051:         parents[d['parent']] = d
1052:     if set(parents) & set(members):
1053:         raise CheckError('Nested review splits are unsupported; preserve the existing declared partition')
1054:     return parents, members
1055: 
1056: 
1057: def _split_file_bytes(src, name):
1058:     if not isinstance(name, str) or Path(name).is_absolute() or '..' in Path(name).parts:
1059:         raise CheckError('Invalid checked scope path')
1060:     if not (src.root/name).resolve().is_relative_to(src.root.resolve()):
1061:         raise CheckError('Checked scope escapes its project')
1062:     if not src.exists(name):
1063:         return None
1064:     return (src.root/name).read_bytes() if src.ref is None else _git_run(src.root, ['show', f'{src.ref}:{name}'], text=False).stdout
1065: 
1066: 
1067: def _split_requirements(src, declaration, extra_ref=None):
1068:     """Derive checks and the entire affected scope from the original parent, not a receipt's subset."""
1069:     scope = declaration['scope'];current = Source(src.root, scope['source_ref']) if scope['source_ref'] else src
1070:     sources = [Source(src.root, scope['base']), current]
1071:     if extra_ref:sources.append(Source(src.root, extra_ref))
1072:     parent, kind = declaration['parent'], declaration['type']
1073:     phase = re.fullmatch(r'phase-([1-9][0-9]*)/(.+)', parent)
1074:     commands, paths, patterns, documents = set(), {'docs/spec.md'}, set(), set()
1075:     for source in sources:
1076:         if not source.exists('docs/spec.md'):
1077:             raise CheckError('Missing authoritative spec; required checks are unknown')
1078:         try:
1079:             spec = parse_frontmatter_text(source.read('docs/spec.md'), 'docs/spec.md')
1080:         except CheckError as error:
1081:             raise CheckError('Malformed authoritative spec: ' + str(error)) from error
1082:         if spec.get('type') != 'spec' or check_fields('docs/spec.md', spec, {}):
1083:             raise CheckError('Invalid authoritative spec fields; required checks are unknown')
1084:         checks = spec.get('checks' if kind == 'change' else 'doc_checks', [])
1085:         if (not isinstance(checks, list) or (kind == 'change' and not checks)
1086:                 or any(not isinstance(c, str) or not c.strip() for c in checks)):
1087:             raise CheckError('Invalid authoritative project checks')
1088:         commands.update(checks)
1089:         if kind == 'change':
1090:             if not phase or not re.fullmatch(r'wave-[1-9][0-9]*/[A-Za-z0-9_-]+', phase[2]):
1091:                 raise CheckError('Change split requires its canonical phase/wave/brief parent')
1092:             brief = 'docs/' + parent + '.md';fields = source.frontmatter(brief) or {}
1093:             files, test = fields.get('files'), fields.get('test')
1094:             if not isinstance(files, list) or not files or not isinstance(test, str) or not test.strip():
1095:                 raise CheckError('Change split is missing its authoritative brief/test/scope')
1096:             if any(not isinstance(n, str) or Path(n).is_absolute() or '..' in Path(n).parts for n in files):
1097:                 raise CheckError('Invalid authoritative brief scope')
1098:             patterns.update(files);paths.add(brief)
1099:             commands.update([test, f"<check> diff {brief} --base {scope['base']}"])
1100:         else:
1101:             if kind == 'brief set' and phase and phase[2] == 'briefs':
1102:                 documents.update(n for n in source.list('docs/phase-' + phase[1])
1103:                                  if re.fullmatch(r'docs/phase-' + phase[1] + r'/wave-[1-9][0-9]*/[^/]+\.md', n))
1104:             elif kind == 'document' and parent in ('spec', 'spec/risks'):
1105:                 documents.add('docs/spec.md' if parent == 'spec' else 'docs/risks.md')
1106:             elif kind == 'document' and phase and phase[2] in ('plan', 'risks', 'closeout', 'spec-change'):
1107:                 documents.add('docs/supporting/phase-' + phase[1] + '-spec-change.md'
1108:                               if phase[2] == 'spec-change' else 'docs/' + parent + '.md')
1109:             else:
1110:                 raise CheckError('Document split requires an authoritative canonical parent scope')
1111:             if parent == 'spec' and source.exists('docs/GLOSSARY.md'):
1112:                 documents.add('docs/GLOSSARY.md')
1113:             if phase and phase[2] == 'plan':
1114:                 proposal = 'docs/supporting/phase-' + phase[1] + '-spec-change.md'
1115:                 if source.exists(proposal):documents.add(proposal)
1116:             paths.update(documents)
1117:         if source.exists('docs/GLOSSARY.md'):paths.add('docs/GLOSSARY.md')
1118:     if phase:paths.add('docs/phase-' + phase[1] + '/plan.md')
1119:     if kind != 'change':
1120:         if not documents:raise CheckError('Document/brief-set split has no reviewed documents')
1121:         commands.update('<check> frontmatter ' + name for name in documents)
1122:         commands.add('<check> caps docs')
1123:     if patterns:
1124:         names = set()
1125:         for source in sources:
1126:             names.update(_git(src.root, 'ls-tree', '-r', '--name-only', source.ref or 'HEAD'))
1127:         if current.ref is None:
1128:             entries = _git_run(src.root, ['status', '--porcelain', '-z', '--untracked-files=all'], text=False).stdout.decode().split('\0')
1129:             i = 0
1130:             while i < len(entries):
1131:                 entry = entries[i];i += 1
1132:                 if not entry:continue
1133:                 names.add(entry[3:])
1134:                 if entry[0] in 'RC' and i < len(entries):names.add(entries[i]);i += 1
1135:         paths.update(n for n in names if _allowed(n, patterns))
1136:         paths.update(n for n in patterns if not n.endswith('/') and not any(c in n for c in '*?['))
1137:     # Keep explicit missing/deleted subject files; optional plan context is present when applicable.
1138:     optional = {'docs/phase-' + phase[1] + '/plan.md'} if phase else set()
1139:     if kind != 'change':optional -= documents
1140:     paths -= {n for n in optional if not any(source.exists(n) for source in sources)}
1141:     return current, paths, commands
1142: 
1143: 
1144: def _split_source_revision(src, declaration, revision=None):
1145:     if revision is not None and (not isinstance(revision, str) or not re.fullmatch(r'[0-9a-f]{40,64}', revision)
1146:             or not _git_ok(src.root, 'cat-file', '-e', revision + '^{commit}')):
1147:         raise CheckError('Invalid admitted review source revision')
1148:     current, paths, _ = _split_requirements(src, declaration, revision)
1149:     revision = revision or _git(src.root, 'rev-parse', '--verify', current.ref or 'HEAD')[0]
1150:     if any(_split_file_bytes(current, n) != _split_file_bytes(Source(src.root, revision), n) for n in paths):
1151:         raise CheckError('Review source changed or is uncommitted; prepare a new admitted snapshot')
1152:     return revision
1153: 
1154: 
1155: def _split_checked_fix(src, declaration, item):
1156:     try:
1157:         checks = json.loads(_bound_review_record(src, item['checks']))
1158:     except ValueError as error:
1159:         raise CheckError('Invalid checked-fix JSON') from error
1160:     commit = item['fix_commit']
1161:     if not isinstance(commit, str) or not re.fullmatch(r'[0-9a-f]{40,64}', commit):
1162:         raise CheckError('Invalid checked fix commit')
1163:     current, paths, required = _split_requirements(src, declaration, commit)
1164:     if (not isinstance(checks, dict)
1165:             or commit not in _git(src.root, 'log', '--format=%H', current.ref or 'HEAD')
1166:             or checks.get('checked_commit') != commit or checks.get('result') != 'pass'
1167:             or not isinstance(checks.get('commands'), list) or not checks['commands']
1168:             or any(not isinstance(c, dict) or not isinstance(c.get('command'), str) or not c['command'].strip()
1169:                    or type(c.get('exit_code')) is not int or c['exit_code'] != 0 for c in checks['commands'])
1170:             or not isinstance(checks.get('files'), dict) or set(checks['files']) != paths):
1171:         raise CheckError('Checked fix lacks passing checks and the complete authoritative affected scope')
1172:     if not required <= {c['command'] for c in checks['commands']}:
1173:         raise CheckError('Checked fix omitted required project/brief/document checks')
1174:     for name, sha in checks['files'].items():
1175:         for source in (current, Source(src.root, commit)):
1176:             raw = _split_file_bytes(source, name)
1177:             if (hashlib.sha256(raw).hexdigest() if raw is not None else None) != sha:
1178:                 raise CheckError('Checked fix evidence is stale')
1179: 
1180: 
1181: def _split_settlements(src, declaration, child, last, findings, exhausted):
1182:     subject = child['subject']
1183:     path = REVIEW_ROOT + subject + '/settlements.json'
1184:     outcomes, revisions = {}, set()
1185:     if src.exists(path):
1186:         data, _ = _saved_review_json(src, path)
1187:         if (not isinstance(data, dict) or set(data) not in ({'subject', 'findings'}, {'subject', 'findings', 'revisions'})
1188:                 or data['subject'] != subject or not isinstance(data['findings'], list)
1189:                 or not isinstance(data.get('revisions', []), list)):
1190:             raise CheckError('Invalid split finding settlements')
1191:         for item in data['findings']:
1192:             if not isinstance(item, dict) or not isinstance(item.get('id'), str) or item['id'] in outcomes:
1193:                 raise CheckError('Duplicate or invalid finding settlement')
1194:             outcomes[item['id']] = item
1195:         for item in data.get('revisions', []):
1196:             if (not isinstance(item, dict) or item.get('id') in outcomes
1197:                     or not isinstance(item.get('id'), str) or not item['id'].startswith('checker-')
1198:                     or item.get('status') != 'fixed'):
1199:                 raise CheckError('Invalid checker-note revision receipt')
1200:             hashes = {_split_review_hash(src, path) for _,path in _subject_laps(src, subject)}
1201:             if item.get('review_sha256') not in hashes:
1202:                 raise CheckError('Checker-note fix is not bound to this child review history')
1203:             if item['review_sha256'] != _split_review_hash(src, last):
1204:                 fields = src.frontmatter(last) or {};reviewed = fields.get('review_source') or fields.get('reviewed_head') or fields.get('reviewed')
1205:                 if (isinstance(reviewed, str) and re.fullmatch(r'[0-9a-f]{40,64}', reviewed)
1206:                         and item.get('fix_commit') in _git(src.root, 'log', '--format=%H', reviewed)):
1207:                     continue  # A subsequent review actually covered this revision.
1208:             outcomes[item['id']] = item;revisions.add(item['id'])
1209:             findings = [*findings, (item['id'], 'MINOR', 'Checker-note-only revision')]
1210:     pending, disclosures, accepted, due = [], [], [], False
1211:     for fid, severity, text in findings:
1212:         item = outcomes.get(fid)
1213:         if fid in child['owned_finding_ids'] and fid in declaration['acceptances']:
1214:             accepted.append(fid);continue  # Original parent decision was validated under its original subject.
1215:         if item and item.get('status') == 'accepted':
1216:             if set(item) != {'id', 'status', 'decision'}:
1217:                 raise CheckError('Invalid accepted finding receipt')
1218:             _review_decision(src, item['decision'], 'amc-review-finding',
1219:                              {'subject':subject, 'id':fid, 'action':'accept'})
1220:             accepted.append(fid);continue
1221:         if item and item.get('status') == 'fixed':
1222:             if set(item) != {'id', 'status', 'review_sha256', 'fix_commit', 'checks', 'decision'}:
1223:                 raise CheckError('Invalid checked fix receipt')
1224:             # A later NOT RESOLVED reply invalidates an older checked-fix assertion.
1225:             if item['review_sha256'] == _split_review_hash(src, last) or fid in revisions:
1226:                 _split_checked_fix(src, declaration, item);commit = item['fix_commit']
1227:                 if severity == 'BLOCKING' and exhausted:
1228:                     _review_decision(src, item['decision'], 'amc-review-finding',
1229:                                      {'subject':subject, 'id':fid, 'action':'apply-fix', 'fix_commit':commit})
1230:                 disclosures.append({'id':fid, 'fix_commit':commit, 'checks':item['checks'],
1231:                                     'coverage':'not re-reviewed: lap limit reached' if exhausted else 'not re-reviewed: follow-up due'})
1232:                 if exhausted:continue
1233:                 due = True
1234:         pending.append({'id':fid, 'severity':severity, 'text':text})
1235:     return pending, disclosures, accepted, due
1236: 
1237: 
1238: def _split_status(src, parents, members):
1239:     result = {}
1240:     for parent, d in parents.items():
1241:         rows = {c['subject']:_split_child_laps(src, c['subject']) for c in d['children']}
1242:         shared = d['parent_limit'] - d['completed_parent_laps'] - sum(map(len, rows.values()))
1243:         if shared < 0:
1244:             raise CheckError('Split parent shared budget exceeded')
1245:         children = {}
1246:         for c in d['children']:
1247:             subject = c['subject'];laps = rows[subject];remaining = c['allocation'] - len(laps)
1248:             if remaining < 0 or [n for n,_ in laps] != list(range(c['starting_lap'], c['starting_lap'] + len(laps))):
1249:                 raise CheckError('Split child exceeded its allocation or reset/skipped effective laps')
1250:             findings = _open_findings_text(_saved_review_text(src, laps[-1][1]), laps[-1][1]) if laps else []
1251:             pending, disclosed, accepted, due = _split_settlements(src, d, c, laps[-1][1], findings,
1252:                                                                  remaining == 0 or shared == 0) if laps else ([], [], [], False)
1253:             verdict = (src.frontmatter(laps[-1][1]) or {}).get('verdict') if laps else None
1254:             gate = bool(laps) and not pending and not due and (verdict == 'ready' or bool(disclosed or accepted))
1255:             children[subject] = {'laps':laps[-1][0] if laps else None, 'last_effective_lap':laps[-1][0] if laps else None,
1256:                 'completed_child_laps':len(laps), 'allocation':c['allocation'], 'child_remaining':remaining,
1257:                 'shared_parent_remaining':shared, 'verdict':verdict,
1258:                 'review_sha256':_split_review_hash(src, laps[-1][1]) if laps else None,
1259:                 'gate_complete':gate, 'follow_up_due':due, 'open_findings':pending,
1260:                 'accepted_findings':accepted, 'not_re_reviewed':disclosed, 'cross_part':c['cross_part']}
1261:         gate = all(c['gate_complete'] for c in children.values())
1262:         minor_only = all((c['gate_complete'] or c['open_findings']) and not c['follow_up_due'] and
1263:                          all(f['severity']=='MINOR' for f in c['open_findings']) for c in children.values())
1264:         old = _subject_laps(src, parent)
1265:         history = {'laps':len(old), 'verdict':(src.frontmatter(old[-1][1]) or {}).get('verdict') if old else None}
1266:         result[parent] = {**history, 'status':'split', 'history':history, 'shared_parent_remaining':shared,
1267:                           'children':children, 'gate_complete':gate,
1268:                           'aggregate_verdict':'ready' if gate else ('ready with edits' if minor_only else 'not ready'),
1269:                           'not_re_reviewed':[dict(item, subject=s) for s,c in children.items() for item in c['not_re_reviewed']]}
1270:         result.update(children)
1271:     return result
1272: 
1273: 
1274: def review_admission(root, subject, lap):
1275:     """Both hosts call this before dispatch; cmd_review calls it again before recording."""
1276:     if not isinstance(subject, str) or not SUBJECT_NAME.fullmatch(subject) or not _is_int(lap, 1):
1277:         raise CheckError('Invalid review subject/effective lap')
1278:     src = Source(root);parents, members = _split_declarations(src)
1279:     if subject in parents:
1280:         raise CheckError('Split parent cannot dispatch or record another direct review lap')
1281:     if subject not in members:
1282:         return {'subject':subject, 'lap':lap}
1283:     split = members[subject];c = split['child'];status = _split_status(src, parents, members)[subject]
1284:     if (lap != c['starting_lap'] + status['completed_child_laps']
1285:             or status['child_remaining'] <= 0 or status['shared_parent_remaining'] <= 0):
1286:         raise CheckError('Split review is outside its next effective lap or remaining allocation')
1287:     previous_subject = subject if status['completed_child_laps'] else split['parent']
1288:     previous = str((Path(root)/REVIEW_ROOT/previous_subject/f'lap-{lap-1}.md').resolve()) if lap > 1 else None
1289:     source_revision = _split_source_revision(src, parents[split['parent']])
1290:     return {**status, 'subject':subject, 'lap':lap, 'split':split, 'previous':previous,
1291:             'review_scope':{'subject':subject, 'lap':lap, 'limit':c['starting_lap']+c['allocation']-1,
1292:                             'split':{'parent':split['parent'], 'sha256':split['sha256']},
1293:                             'source_revision':source_revision}}
1294: 
1295: 
1296: def cmd_review_admit(args):
1297:     print(json.dumps(review_admission(args.root, args.subject, args.lap)))
1298:     return []
1299: 
1300: 
1301: def _reviews(src, prefix):
1302:     """Lap count and last verdict per review subject under docs/supporting/reviews/."""
1303:     subjects = {}
1304:     for path in src.list(prefix):
1305:         m = re.fullmatch(r"docs/supporting/reviews/(.+)/lap-(\d+)\.md", path)
1306:         if m:
1307:             subjects.setdefault(m.group(1), []).append((int(m.group(2)), path))
1308:     result = {}
1309:     for subject, laps in sorted(subjects.items()):
1310:         last = max(laps)[1]
1311:         result[subject] = {"laps": len(laps), "verdict": (src.frontmatter(last) or {}).get("verdict")}
1312:     parents, members = _split_declarations(src)
1313:     split_status = _split_status(src, parents, members)
1314:     for parent, declaration in parents.items():
1315:         if (REVIEW_ROOT + parent).startswith(prefix):
1316:             for subject in [parent] + [c['subject'] for c in declaration['children']]:
1317:                 result[subject] = split_status[subject]
1318:     return result
1319: 
1320: 
