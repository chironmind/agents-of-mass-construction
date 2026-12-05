---
type: log
summary: Pre-review gate of phase-3/brief/write-codex-handoff-2: each round's checker notes, word for word (RULE-11).
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Disposition (orchestrator, 2026-11-24): one blocking note, G1-1 (reproduced by the checker): send-back 1 of 2 to a fresh writer. No severity is changed. The `read:` line holds every path under the task's `Must read:`.

I found one blocking note: the brief's `test` field can't pass for a correct handoff. Two further checks came out clean. Wave, title and `files` match the plan's row, and the brief creates no name that the other wave-3 brief also creates. That brief creates only `MachineryGone` and the two briefs' files don't overlap.

I checked the brief's claims against `codex/` at the phase branch's HEAD, which is before Codex's first change.
- S4 gives 39 lines in 11 files, matching the plan.
- Applying the brief's own exclusions (the files and lines handoff 1 removes) leaves 16 lines in 8 files, as the brief says: `amc_review_session.py` 3, `test_runtime.py` 7, `test_deliverables.py`, `test_iteration.py`, `test_review_budget.py`, `test_review_policy.py`, `test_review_sessions.py` and `test_shared_runtime.py` 1 each.
- `test_runtime.py:45-50` is `def adopt` with its `self.commit()`, and its calls are at :52, :312 and :395.
- `test_deliverables.py:20` is in `spec_for`.
- `amc_review_session.py:584-587` is the fixture's `review-policy.md`, written before `value.txt`.
- The count of 9 calls in 7 files holds.
- `amc_review_policy.py` has no hit for `review-policy`, `policy_config` or `adopt`, so the kept `select` and `receipt` don't read the adoption record.
- No test in `common/tests`, `claude/tests` or `tools` reads a handoff, so "Tests that pin this behaviour: none" holds.
- The brief names no rule ids, and it cites plan and spec sections by heading.
- I found no glossary or charter conflict.

read: ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-3/wave-3/write-codex-handoff-2.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-3/plan.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/spec.md, ~/Projects/amc/docs/GLOSSARY.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-3/wave-3/remove-the-readiness-code-from-the-check-script.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md, codex/tests/test_runtime.py (lines 43-53), codex/tests/test_deliverables.py (lines 14-24), codex/scripts/amc_review_session.py (lines 580-590), codex/tests/test_review_policy.py (lines 150-165), common/scripts/amc_review_policy.py (grep only)

notes:
G1-1 [blocking] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-3/wave-3/write-codex-handoff-2.md:10 — The `test` field sets `P='review-policy\.md|\.adopt\(\)|def adopt\(self\)|…'`, and the pattern contains a space ("def adopt"). The test then uses `$P` unquoted in `git grep -l -E $P -- codex` and `git grep -n -E $P -- codex`, so the shell splits it. I reproduced this with the same `P` and `git grep -l -E $P -- codex`, which printed `fatal: unable to resolve revision: adopt\(self\)|release-readiness-v1|amc-review-policy`. Both greps then fail. The basename loop checks nothing, and `n` and `m` both come out as 0, so `grep -q -F -e ${n}\ lines\ in\ ${m}\ files` needs the handoff to say "0 lines in 0 files". A correct handoff states "16 lines in 8 files" and fails the test, so the builder can't pass its own `test` and the gate can't proceed (evidence: reproduced). Origin: new in this work. Change the test to quote the variable, `-E "$P"`, in all three `git grep` calls, or write the pattern with `[[:space:]]` or `def.adopt` instead of a literal space. Keep the rest of the test as it is.

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 1 of 2, revision: draft
- Disposition (orchestrator, 2026-11-24): pass. G1-1 is reported resolved and no new note is raised; no note of this subject is open, deferred or accepted. The writer's rewrite of the field's other escapes, so the frontmatter parses as YAML, was in the diff this round checked.

G1-1 [blocking] resolved. The corrected `test` now passes for a correct handoff and fails for one that lacks the counts or file names.

- **YAML:** the frontmatter parses with `yaml.safe_load`. The `test` value comes out as intended, with the `"${n} lines in ${m} files"` quotes intact.
- **Pattern:** `P` no longer contains a space. `def.adopt[(]self[)]` and the `[.]` and `[(]` classes replace the escapes and the space. Unquoted `$P` therefore stays one word and no glob can match it.
- **Greps:** I ran the `git grep` calls alone from the project root.
  - `-l` lists 11 files: amc-checker.md, amc_policy_adoption.py, amc_review_session.py, test_deliverables.py, test_iteration.py, test_review_budget.py, test_review_policy.py, test_review_readiness.py, test_review_sessions.py, test_runtime.py and test_shared_runtime.py.
  - `-n | wc -l` gives 39 lines. `-l | wc -l` gives 11. Both match the plan's S4.
- **Pass and fail:** a handoff that names those 11 files and says "39 lines in 11 files" will pass the basename loop and the count check. One that lacks the files or the counts fails, because the `-F` greps need those strings. I did not run the whole `test`, since the handoff file doesn't exist yet.

No new notes on the changed lines.

pass
