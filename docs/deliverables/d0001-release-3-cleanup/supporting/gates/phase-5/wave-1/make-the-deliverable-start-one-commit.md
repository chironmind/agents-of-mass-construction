---
type: log
summary: Pre-review gate of phase-5/wave-1/make-the-deliverable-start-one-commit: each round's checker notes, word for word (RULE-11).
---

# Gate: phase-5/wave-1/make-the-deliverable-start-one-commit

## Round 1 (full, incomplete)

- Checked: `0f5bfa1f`
- Send-backs: 0 of 2, revision: draft
- Missing: the worktree's `docs/GLOSSARY.md`, a `Must read:` path. The checker's own `read:` line says it was not opened: ~/Projects/amc/.git/amc-worktrees/d0001/phase-5-make-the-deliverable-start-one-commit/docs/GLOSSARY.md
- Commands (orchestrator, in the worktree at `0f5bfa1f`, all pass): the brief's `test`, exactly as written (it includes `codex/tests`); `python3 -m unittest discover -s common/tests`; `python3 -m unittest discover -s claude/tests`; `python3 -m unittest discover -s tools`; `claude plugin validate claude`; `python3 tools/backlog.py check`; `amc_check.py diff <brief> --base amc/d0001/phase-5 --repo <worktree>` (ok).
- Disposition (orchestrator, 2026-11-28): incomplete. Its note G1-1 stays open until a later round settles it. Round 2 runs as `full` with a fresh checker, given G1-1 word for word.

I found no blocking defects. The code matches the brief's steps 1-9 and the CTX/CHK deletions, with no unused imports in `common/scripts/amc_context.py`. The test file covers the brief's tests (a)-(f), the pending-intent test and the no-hook test. Expected values in the new tests are written out, not read back from the code.

**Builder's reading of the legacy test:** `common/tests/test_deliverables.py` keeps `test_inspection_never_initializes`, though the brief says to delete the legacy tests at `:190-216` apart from the "unfinished" refusal. The kept test drops its "unfinished" start. It is harmless, because it calls no removed code and passes without the task. It does differ from the brief, so I raised it as a minor note.

**Leftover search:** the brief's search over the four files returns only lines in tests (a), (c) and (d), as the brief allows. The plan assigns the builder's outside-file hits to later briefs, so they are not this brief's. They are: `AGENTS.md`, `claude/templates/progress.html`, `claude/tests/test_host_layer.py`, `codex/README.md`, `common/reference/stages/intake.md`, `docs/GLOSSARY.md` and `docs/KNOWN-ISSUES.md`. They fall in the plan's rows 3 (common texts, including `AGENTS.md` and `common/reference/stages/intake.md`), 5 (the Codex handoff, including `codex/README.md`) and 8 ("Remove the deliverables leftovers from the Claude texts and sweep the phase", including `progress.html` and `test_host_layer.py`), plus its sweep-after counts for `docs/GLOSSARY.md`. I read `docs/KNOWN-ISSUES.md` only as far as the plan's lines 66 and 100, which cover it.

read: ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-5/wave-1/make-the-deliverable-start-one-commit.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-5/plan.md, docs/GLOSSARY.md (not opened: no term in the change depends on it), diff, common/scripts/amc_check.py, common/scripts/amc_context.py, common/tests/test_deliverables.py

notes:
G1-1 [minor] common/tests/test_deliverables.py:141 — `test_inspection_never_initializes` is kept, although the brief says to delete the legacy test at `:190-216` except the "unfinished" refusal moved into (e). The test has no effect on behaviour and passes either way (code path: it calls only `context`, `project_status` and git status). Origin: new in this work. — Delete it as the brief says, or record the deviation as accepted.

## Round 2 (full, incomplete)

- Checked: `0f5bfa1f`
- Send-backs: 0 of 2, revision: draft
- Missing: the three touched files, read whole. The checker's own `read:` line says it read them only through the diff: "common/scripts/amc_check.py (via diff), common/scripts/amc_context.py (via diff), common/tests/test_deliverables.py (via diff)". It also searched the plan by grep, "not read in full". The same reading was recorded as incomplete in phase 4, wave 1 (`docs/supporting/amc-notes.md`, 2026-11-24).
- Commands: as round 1, unchanged at `0f5bfa1f`.
- Disposition (orchestrator, 2026-11-28): incomplete, the second in a row, so the owner is asked (a blocker). G1-1 stands in this round too and stays open.

I checked the whole diff against the brief and found no new notes. G1-1 still stands.

- **Code against the brief:** `start_deliverable` in `common/scripts/amc_check.py` follows brief steps 1-9 in order.
  - The `Lifecycle` class keeps `__init__`, `locked`, `boundary`, `decision`, `resolve_boundary` and `start`.
  - `cmd_deliverable_recover`, its parser and map entry, `pending_starts` and the `start_blockers` key and tuple name are gone.
  - `claude/tests/test_takeover.py` is deleted.
  - I found no unused imports in `common/scripts/amc_context.py` or `common/tests/test_deliverables.py`.
- **Tests:** tests (a) to (f) are all there. The pending-intent and no-hook tests use the specified patches, and all expected values are literal.
- **Glossary:** no term is used other than as `docs/GLOSSARY.md` defines it.
- **Leftover search:** it finds nothing in the four files except tests (a), (c) and (d) naming a removed thing. That matches the brief.
- **Hits outside the brief's `files`:** the plan assigns every one to a later brief.
  - `AGENTS.md:232-237`, `common/reference/session.md:46,48` and `common/reference/stages/intake.md:27-41` go to row 5 ("Remove the removed deliverables code from the common texts and guides", wave 3).
  - `claude/reference/host-claude.md:91`, `claude/templates/progress.html:585-606` and `claude/tests/test_host_layer.py:134` go to row 8 (wave 6).
  - `codex/README.md:235-238` goes to the Codex handoff (`plan.md` lines 115 and 190).
  - `docs/GLOSSARY.md:10,33` stay after the phase (`plan.md` line 100).
  - `docs/KNOWN-ISSUES.md` is a record the plan leaves unedited (`plan.md` line 66).
  - These are unsettled in this brief only, not defects.

G1-1 [minor] open — `common/tests/test_deliverables.py:141` still has `test_inspection_never_initializes` (renamed from `test_inspection_and_legacy_draft_resume_never_initialize`). The brief says to delete the legacy test at `:190-216` except the "unfinished" refusal moved into (e). The "unfinished" assertion was removed from the test, and (e) covers it. What remains calls only `run('context')`, `project_status` and git status, and the change never touches any of those paths (code path). The test passes with or without the task, and it still seeds a legacy `docs/spec.md`. Origin: new in this work. Fix: delete it as the brief says, or record the deviation as accepted.

read: ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-5/wave-1/make-the-deliverable-start-one-commit.md, ~/Projects/amc/.git/amc-worktrees/d0001/phase-5-make-the-deliverable-start-one-commit/docs/GLOSSARY.md, diff, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-5/plan.md (searched by grep for the leftover-hit assignments, not read in full), common/scripts/amc_check.py (via diff), common/scripts/amc_context.py (via diff), common/tests/test_deliverables.py (via diff), claude/tests/test_takeover.py (deletion in diff)

notes:
G1-1 [minor] open — `common/tests/test_deliverables.py:141` keeps `test_inspection_never_initializes`, which the brief says to delete. It has no effect on behaviour (code path: only `context`, `project_status` and git status) and passes without the task. Origin: new in this work. Delete it as the brief says, or record the deviation as accepted.

## User decision

- Date: 2026-11-28
- Decision record: `docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261128T141158Z-build-phase-5-gate-make-the-deliverable-start-one-commit.md`

Question: Wave 1's "Make the deliverable start one commit" has had two incomplete checker rounds in a row, so AMC asks you. Where it stands now: the change passes every command (the brief's test with the Codex suite, the five checks, the diff check). Both checkers found nothing blocking and the same one minor note: the builder kept a test the brief says to delete, `test_inspection_never_initializes` in `common/tests/test_deliverables.py`. Round 1's checker didn't open the project glossary. Round 2's read the three changed files only through the diff, which phase 4 also recorded as incomplete. Under your rule that minor notes get fixed, the test is deleted whichever you choose. What I recommend: a fresh builder deletes the test, then one full round whose checker reads every changed file whole. How do you want to go on?
Options: Fix, then a full round (Recommended) — A fresh builder deletes the test as the brief says. A fresh checker then reads the whole change at the fixed revision, each changed file whole, in parts. Then Codex's first review lap. Matches how phase 4 handled the same gap. | Take round 2 as complete — Round 2 counts as the full round. A fresh builder deletes the test, then a recheck reads only the note and the fix's diff. Faster, but no checker ever reads amc_check.py (1,529 lines) whole. | Stop — Save a handoff note, commit, release the run lock. /amc:pbbm picks it up from here later.
Answer: Fix, then a full round (Recommended)

Acted on: send-back 1 of 2 (revision: draft) to a fresh builder with G1-1 word for word; then round 3 runs as `full`, its checker told to read every changed file whole.

## Round 3 (full)

- Checked: `c15bfe5d`
- Send-backs: 1 of 2, revision: draft
- Commands (orchestrator, in the worktree at `c15bfe5d`, all pass): the brief's `test`, exactly as written (it includes `codex/tests`); the spec's five checks; `amc_check.py diff <brief> --base amc/d0001/phase-5 --repo <worktree>` (ok).
- Disposition (orchestrator, 2026-11-28): complete, the full round the owner chose (User decision above). G1-1 is resolved by `c15bfe5d`; no note is open. The gate passes; review lap 1 follows. One correction to the reply's table, not a note: the brief "Remove the deliverables leftovers from the Claude texts and sweep the phase" is in wave 6 (plan `## Briefs`, row 8), not wave 3.

G1-1 resolved. The fix commit c15bfe5d deletes `test_inspection_never_initializes` from `common/tests/test_deliverables.py`. The fix's own diff shows only that deletion, and `git grep` finds no other test of that name. The brief's legacy test at `:190-216` is now gone, and the "unfinished" refusal lives in (e) at `:208-213`. I found no new defect at the fixed revision.

I read everything the task listed, whole.
- Brief and glossary: the brief, `docs/GLOSSARY.md`, and the plan's `## Approach`, `### Wave 1` and `## Briefs`.
- Diffs: the whole-change diff, including the deletion of `claude/tests/test_takeover.py`, and the fix's diff.
- Files: `common/scripts/amc_check.py` (all 1529 lines, in four parts), `common/scripts/amc_context.py` (all 236 lines) and `common/tests/test_deliverables.py` (all 251 lines).
- Not read: the two plugin glossaries, which were given but not required, and `docs/supporting/`.

Findings against the brief:
- **`start_deliverable`:** it does steps 1 to 9 in order, with the right messages. The run lock is taken first. `deliverable_boundary` is called only when the host has one. The commit is `commit --only` over the four files, with no trailer.
- **`amc_context.py`:** `Lifecycle` keeps `__init__`, `locked`, `boundary`, `decision` and `resolve_boundary`, plus a `start` that delegates to `start_deliverable`. Codex's `Lifecycle.start` and hook calls therefore still work, which agrees with the Codex suite passing.
- **Removals in `amc_check.py`:** `cmd_deliverable_recover`, its parser and map entry, `pending_starts` and the `start_blockers` key and compact name are all gone.
- **Imports:** I found no unused import in any of the three files.
- **New tests (a) to (f):** they match the brief, with expected values written out. The two boundary tests use the patches the brief names. All the tests I read call `start_deliverable`, so they depend on the task.

Leftover search outside the brief's `files`: every hit is assigned by the plan to a later brief or deliberately left.

| File | Plan assignment |
|---|---|
| `AGENTS.md:232-237`, `common/reference/session.md`, `common/reference/stages/intake.md` | the wave 3 brief "Remove the removed deliverables code from the common texts and guides" |
| `claude/reference/host-claude.md`, `claude/templates/progress.html`, `claude/tests/test_host_layer.py:134` | the wave 3 brief "Remove the deliverables leftovers from the Claude texts and sweep the phase" |
| `docs/GLOSSARY.md:10` and `:33` | the plan's S1 "after" list names them as staying |
| `docs/KNOWN-ISSUES.md` | the plan says no brief changes it; those lines are historical records |
| `codex/README.md:235-238` | plan check C3, assigned to the Codex handoff |

Inside the brief's files, the only remaining hits are the new tests' lines that name a removed thing: `test_deliverables.py:183`, `:200`, `:202`, `:204` and `:206`, which are (a), (c) and (d).

read: ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-5/wave-1/make-the-deliverable-start-one-commit.md, ~/Projects/amc/.git/amc-worktrees/d0001/phase-5-make-the-deliverable-start-one-commit/docs/deliverables/d0001-release-3-cleanup/phase-5/plan.md (`## Approach`, `### Wave 1` and `## Briefs` only), ~/Projects/amc/.git/amc-worktrees/d0001/phase-5-make-the-deliverable-start-one-commit/docs/GLOSSARY.md, ~/Projects/amc/.git/amc-worktrees/d0001/phase-5-make-the-deliverable-start-one-commit/common/scripts/amc_check.py, ~/Projects/amc/.git/amc-worktrees/d0001/phase-5-make-the-deliverable-start-one-commit/common/scripts/amc_context.py, ~/Projects/amc/.git/amc-worktrees/d0001/phase-5-make-the-deliverable-start-one-commit/common/tests/test_deliverables.py, diff

pass
