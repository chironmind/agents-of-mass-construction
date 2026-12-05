---
type: log
summary: Pre-review gate of phase-5/wave-5/remove-the-index-hash-and-the-legacy-layout: each round's checker notes, word for word (RULE-11).
---

## Round 1 (full)

- Checked: 25a34504
- Send-backs: 0 of 2, revision: draft

read: docs/deliverables/d0001-release-3-cleanup/phase-5/wave-5/remove-the-index-hash-and-the-legacy-layout.md, docs/deliverables/d0001-release-3-cleanup/spec.md, docs/deliverables/d0001-release-3-cleanup/phase-5/plan.md, docs/GLOSSARY.md, diff, claude/scripts/amc_host.py, claude/tests/test_usage.py, common/scripts/amc_check.py, common/scripts/amc_context.py, common/tests/test_amc_check.py, common/tests/test_deliverables.py

No new notes; the change matches the brief.

- Last-step grep over the brief's files returns only `module.core = _Core()` at common/scripts/amc_check.py:127, the kept wave-3 test at common/tests/test_deliverables.py:176 and 182 (it asserts `Lifecycle` is gone), and two `hashlib` uses at common/scripts/amc_check.py:393 and 846. Those two hash files and the rough idea, not the index.
- Legacy-path grep returns only the legacy-shaped inputs of new test (c), at common/tests/test_deliverables.py:234, 235, 240.
- `start_deliverable` is the only caller of `amc_context.index`, and it takes the single return value. The other callers are in archived documents.
- Callers of `deliverable_context` and `Source.context` that can now get `None` are safe: `_phase` only receives a non-`None` context, and `review_location` fails before `review_root` is reached.
- The `index_hash` and `dv.indexed` leftovers in claude/reference/host-claude.md, claude/templates/progress.html and claude/tests/test_host_layer.py are outside this brief's files. The brief assigns them to wave 6 (row 8).

pass

## Round 2 (recheck)

- Checked: 1516bf71
- Send-backs: 0 of 2, revision: blocker fix of lap 1

L1-1 [minor] resolved. The diff adds `assertEqual(data["deliverable"], "d0001")` in `MarkCommand.test_writes_marker`, on the marker JSON. It also adds `assertEqual(json.loads(out)["deliverable"], "d0001")` in `LockCommand.test_take_show_release`, on the `lock show` output.

No new notes.

pass
