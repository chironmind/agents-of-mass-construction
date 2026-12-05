---
type: supporting
summary: Original source context for the two focused lap-3 fixes.
---

# Focused source context

## common/CHARTER.md
SHA256: `6c7876a8b579274d4b9a2536865e528734b418e3d70aff66717a01b3604c1e05`.

Original lines 94-105:
```text
94: - **RULE-12 Reviews stop.** At most five review laps per document, brief set or change by
95:   default. From the third lap, a lap checks only the earlier findings and the fix's diff.
96:   Only a finding that would change behavior blocks. Every open minor finding is fixed
97:   before approval or merge, and the checks run again. While laps remain, a fix also gets
98:   another lap, a fix of minor findings or minor checker notes included, because fixing a
99:   minor finding can introduce a major one. Laps stop when every finding is resolved or
100:   accepted and no follow-up lap is due; unused laps are not a target. After the lap limit,
101:   minor fixes get the checks without another lap, and the record and any approval question
102:   covering them say they were not re-reviewed. A minor finding is left unfixed only by the
103:   user's recorded decision. A blocking finding still open after the last lap comes to the
104:   user as one plain question: accept it as is, apply a proposed fix, or run one more lap.
105:   This limit and RULE-11's are settings the user can change.
```

## common/scripts/amc_check.py
SHA256: `fee28ba16bd12116e429fb2a9e8888c7c2c5501df156d62ac466ed4a08479726`.

Original lines 703-716:
```text
703: def _reviews(src, prefix):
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
```

Original lines 1070-1084:
```text
1070: def main(argv=None):
1071:     pre = argparse.ArgumentParser(add_help=False)
1072:     pre.add_argument("--host")
1073:     known, _ = pre.parse_known_args(argv)
1074:     if known.host:
1075:         try:
1076:             set_host(known.host)
1077:         except CheckError as e:
1078:             print(f"FAIL {e}")
1079:             return 1
1080:     parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
1081:     parser.add_argument("--host", help="the edition's plugin root (before the command)")
1082:     sub = parser.add_subparsers(dest="command", required=True)
1083:     p = sub.add_parser("frontmatter")
1084:     p.add_argument("files", nargs="+")
```

## codex/scripts/amc_manage.py
SHA256: `93afe740b9ed2e58a732779ffdf71a179f7801cd20832e609edcb687442aaf5e`.

Original lines 285-307:
```text
285:         source = config['active_host'] if (root / SIDECAR).exists() else 'claude'
286:         if source == target:
287:             raise ValueError('Target host is already active')
288:         before = git(root, 'rev-parse', 'HEAD')
289:         from amc_core import _merge
290:         if source == 'claude':
291:             if not source_root:
292:                 raise ValueError('Claude takeover requires --source-root <Claude plugin root> to resolve its actual defaults')
293:             source_root = Path(source_root).expanduser().resolve()
294:             manifest = source_root / '.claude-plugin/plugin.json'
295:             if not manifest.is_file() or json.loads(manifest.read_text()).get('name') != 'amc':
296:                 raise ValueError('Explicit Claude source root lacks the AMC manifest: ' + str(manifest))
297:             base = _merge(json.loads((common_root(source_root) / 'defaults.json').read_text()),
298:                           json.loads((source_root / 'defaults.json').read_text()))
299:             shared = _merge(base, json.loads((root / 'amc.json').read_text()))
300:             validate_settings(shared)
301:         else:
302:             shared = load_settings(root, raw=True)
303:         target_root = Path(target_root).expanduser().resolve()
304:         manifest = target_root / ('.claude-plugin/plugin.json' if target == 'claude' else 'plugin.json')
305:         if not manifest.is_file() or json.loads(manifest.read_text()).get('name') != 'amc':
306:             raise ValueError('Explicit target plugin root lacks the AMC manifest: ' + str(manifest))
307:         target_common = common_root(target_root)
```

Original lines 389-410:
```text
389: def main():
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
```

## codex/scripts/amc_run.py
SHA256: `dab0db745a8411c12005eabd34ec72443cef0d05c21dda3807cb5978bffdffba`.

Original lines 445-451:
```text
445:         try:
446:             require_layout(self.root)
447:         except ValueError:
448:             initialize(self.root)  # Versioned evidence setup at a clean saved boundary.
449:         if settings(self.root)['active_host']!='codex': raise ValueError('Use the transition command before a Codex run')
450:         self.recover()
451:         if pbbm and argument:
```
