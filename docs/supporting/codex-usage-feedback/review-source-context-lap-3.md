---
type: supporting
summary: Narrow original-source excerpts needed for the four lap-2 plan findings.
---

# Focused source context

## common/scripts/amc_check.py
SHA256: `fee28ba16bd12116e429fb2a9e8888c7c2c5501df156d62ac466ed4a08479726`.

Original lines 704-716:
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
```

## codex/scripts/amc_run.py
SHA256: `dab0db745a8411c12005eabd34ec72443cef0d05c21dda3807cb5978bffdffba`.

Original lines 449-486:
```text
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
SHA256: `93afe740b9ed2e58a732779ffdf71a179f7801cd20832e609edcb687442aaf5e`.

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
