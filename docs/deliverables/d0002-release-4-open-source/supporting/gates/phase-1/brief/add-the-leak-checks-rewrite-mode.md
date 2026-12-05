---
type: log
summary: Pre-review gate of phase-1/brief/add-the-leak-checks-rewrite-mode: each round's checker notes, word for word.
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Commands before the checker: `frontmatter` ok, `caps` ok; the spec has no `doc_checks`; the orchestrator also decoded the `test` value with `json.loads` and parsed it with `bash -n -c` (both ok).

read: ~/Projects/amc/docs/deliverables/d0002-release-4-open-source/phase-1/wave-2/add-the-leak-checks-rewrite-mode.md, ~/Projects/amc/docs/deliverables/d0002-release-4-open-source/phase-1/plan.md, ~/Projects/amc/docs/deliverables/d0002-release-4-open-source/spec.md, ~/Projects/amc/docs/deliverables/d0002-release-4-open-source/phase-1/wave-1/build-the-leak-check.md, ~/Projects/amc/docs/GLOSSARY.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc/AGENTS.md (lines 125-143)

Extra checks 1, 2, 4, 5, 7, 8 and 9 raise no note: wave, title and files match the plan row; nothing is duplicated from brief 1; no test beyond the plan's list; the plan's check text is in the brief; no personal data; options, rules and summary lines follow the plan.

notes:
G1-1 [blocking] ~/Projects/amc/docs/deliverables/d0002-release-4-open-source/phase-1/wave-2/add-the-leak-checks-rewrite-mode.md:10 — Trigger: before the build, on brief 1's merged result, only `test -f tools/test_leak_rewrite.py` fails. `unittest discover -p 'test_leak_*.py'` finds `test_leak_check.py` and exits 0, and the `tools` scan exits 0 once the private list exists. After the build, an empty or test-free `tools/test_leak_rewrite.py` (with or without `--rewrite` code) also passes. Consequence: the test does not prove the rewrite works, and extra check 3 requires every check to fail before the build. The writer's claim that the unittest step fails before the build is wrong. Evidence: code path (`discover` only runs files that exist; `test -f` is the only discriminating step). Origin: new in this work. — Run the rewrite file's tests as their own step and gate on its exit code, for example `python3 -m unittest discover -s tools -p test_leak_rewrite.py` under the same `TMPDIR`, with its own rc in the final `&&` chain (Python 3.12 exits 5 when no tests ran). Keep `test -f` only if wanted.
G1-2 [minor] ~/Projects/amc/docs/deliverables/d0002-release-4-open-source/phase-1/wave-2/add-the-leak-checks-rewrite-mode.md:10 — The `test` string contains `rm -rf $P`. Extra check 6 says any removal is not inside `test`, because the session refuses to run a test that ends in a removal. The `rm` is mid-string, not last, so whether the session refuses it is unverified. Consequence if it does: the test cannot run as written. Origin: new in this work (brief 1 uses the same pattern). — Drop `rm -rf` from `test`. Say in the Task text that the builder removes `~/Projects/amc-probes/leak-2` by hand after the run, as `AGENTS.md` → `## Commands` says ("removed after"), and keep `mkdir -p` at the start of `test`.

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 1 of 2, revision: draft
- Commands before the checker: `frontmatter` ok, `caps` ok; the spec has no `doc_checks`; the orchestrator also decoded the `test` value with `json.loads`, parsed it with `bash -n -c` and found no `rm` in it (all ok).

G1-1 [blocking] resolved
G1-2 [minor] resolved
pass
