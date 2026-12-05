---
type: log
summary: Pre-review gate of phase-4/brief/write-codex-handoff-1: each round's checker notes, word for word (RULE-11).
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Disposition (orchestrator, 2026-11-24): pass; no note is raised. The `read:` line holds every path under the task's `Must read:`.

I found no notes, so this is a pass. The extra checks hold, and every count and line I re-measured matches.

- **Row match:** wave 2, title "Write Codex handoff 1" and `files` are exactly row 3 in the plan's `## Briefs` table at line 298.
- **Overlap:** the brief creates only `codex-handoff-1.md`. It is the only brief in wave 2, so nothing can collide with another brief of its wave.
- **Dependencies:** `depends_on` names the two real wave-1 briefs, and both files exist in `phase-4/wave-1/`.
- **Format:** the other frontmatter fields are in order and `status` is `draft`. The brief is 126 lines, under the cap of 150, and `## Tests that pin this behaviour` and `## New names` are present.
- **Brief against the plan:** every plan item for row 3 (start condition, wave-3 condition, checkable end, what rows 4 and 5 remove, calls and pins, what row 1 removed, what stays, the `unsettled` close) is in the brief. The handoff's shape matches phase 3's handoff, which has the same `## 1. Start condition` and `## 2. The one checkable end` sections.
- **Counts:** at base `0409a3fe` I measured S3 at 16 lines, S4 at 9 and S5 at 10, as the brief says.
- **Sample lines:** I checked these against the code and they match.
  - `amc_core.py:22-23` is the `__getattr__` that forwards to `check`.
  - `amc_manage.py:22-28` is `controller_lock`, and `amc_run.py:890` holds it.
  - `amc_run.py:65` has `'placeholder'` and `amc_run.py:709` has `controller=True`.
  - `amc_host.py:105` reads `controller_pid`.
  - `test_review_policy.py:191-195` is the forged-metadata test and `:229` is the only 'redefines' hit.
  - `amc_check.py:718-737` is the `validate_meta` block.
  - `amc_context.py:227-316` has the `controller` and `locked` parameters.
  - `codex-defaults.json:12` and `host-codex.md:196-201` hold the Codex fallback setting and text.
- **Test command:** it covers the file's existence, `type: log` and the suites, with `TMPDIR` outside the worktree.

I did not independently confirm the plan's claim that only `amc_check.py:718-737` refuses the `provider='claude'` case. The brief repeats the plan there, and the code I read is consistent with it.

read: ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-4/wave-2/write-codex-handoff-1.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-4/plan.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/spec.md, ~/Projects/amc/docs/GLOSSARY.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md, ~/Projects/amc-release/common/templates/brief.md, ~/Projects/amc/codex/scripts/amc_core.py, ~/Projects/amc/codex/scripts/amc_manage.py, ~/Projects/amc/codex/scripts/amc_run.py, ~/Projects/amc/codex/scripts/amc_review.py, ~/Projects/amc/codex/scripts/amc_host.py, ~/Projects/amc/codex/tests/test_review_policy.py, ~/Projects/amc/codex/codex-defaults.json, ~/Projects/amc/codex/reference/host-codex.md, ~/Projects/amc/common/scripts/amc_check.py, ~/Projects/amc/common/scripts/amc_context.py, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-3/codex-handoff-1.md, the two wave-1 brief files of phase 4 (frontmatter only)

pass

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: blocker fix of lap 1
- Disposition (orchestrator, 2026-11-24): pass. Review finding L1-1 (BLOCKING) is reported resolved and no new note is raised; no note of this subject is open. The checker's closing remark on lines 120-121 is not tagged as a note and it says it blocks nothing. Orchestrator evidence: `bash -n -c` on the full `test` value at this commit exits 0.

pass

L1-1 is resolved. I probed only the content-assertion part of `test`, with the suites cut off and `D` pointed at a probe copy under `~/Projects/amc-probes/phase-4-handoff-recheck/`. I removed the probe afterwards.

- **Syntax:** `bash -n` on the assertion part returns 0.
- **Frontmatter-only handoff:** the assertions fail. The `Base:` extraction gives an empty value, so the `test -n "$b"` check stops it, and the return code was 1.
- **Handoff written as the brief's `## Task` requires:** the assertions pass (return code 0). This handoff had a real base hash, the six fixed headings, `S3: 16 lines`, `S4: 9 lines` and `S5: 10 lines`. It also had every named string the test greps for.
- **Strings the test asserts:** each one is something the brief's `## Task` and `## Context` require the builder to write. The fixed wording the test greps is now spelled out in the `## Task` paragraph the fix added. The other strings are the files, commands and names the Context lists.
- **S3, S4 and S5 patterns:** the three patterns match the plan's Leftover check. `\x27` is only the PCRE spelling of `'` in `-P`. Re-measured at HEAD they give 16, 9 and 10 lines, equal to the plan's counts and the brief's.

No new note comes from the diff.

Only the "Tests that pin this behaviour" section (about lines 120–121), which says no suite reads a handoff, is now loosely out of date. It is true of the suites, and it is not a defect that blocks anything.
