---
type: log
summary: Pre-review gate of phase-7/brief/cut-the-guides-to-instruction: each round's checker notes, word for word (RULE-11).
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Disposition (orchestrator, 2026-11-29): no blocking note. G1-1 and G1-2 are minor, as the checker tagged them, and are fixed now, not deferred: the owner's standing answer, `docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md`. They go to a fresh writer as send-back 1. No severity is changed. Orchestrator evidence at HEAD: the draft's `test` line (`:10`) has no "outside the worktree" (G1-1); `claude/AGENTS.md:60-61` holds "From 2026-11-22 each change is a deliverable" and `` the root `AGENTS.md` → "How changes are made" `` today, and the `test` line's one mention of "How changes are made" is its `CLAUDE.md` check (G1-2). The orchestrator did not check G1-2's three kept passages. The checker's answers to the writer's four readings are in the reply: (a) and (d) supported by the plan, (b) and (c) left to the builder without stopping it. The gate's commands passed (`frontmatter`, `caps`; the spec's `doc_checks` is empty). The `read:` line holds every path under the task's `Must read:`.

read: ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-7/wave-3/cut-the-guides-to-instruction.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-7/plan.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/spec.md, ~/Projects/amc/docs/GLOSSARY.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-7/wave-3/write-the-barrier-sentences-into-the-stage-procedures-and-templates.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-7/wave-3/write-the-barrier-sentences-into-the-builder-and-checker-and-the-writers-glossary-rule.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md

I also read these, which the task allowed: ~/Projects/amc/AGENTS.md, ~/Projects/amc/claude/AGENTS.md (lines 1-110, plus greps and lines 280-290), ~/Projects/amc/CLAUDE.md, ~/Projects/amc/common/PROPOSALS.md, ~/Projects/amc/claude/PROPOSALS.md, `claude/tests/test_host_layer.py:210-246`, `common/tests/test_amc_check.py:208-218`, and the wave-2 split brief (by grep only).

**Extra checks 1 to 3**
- **Row match.** Wave 3, the title and `files` all match row 8.
- **New names.** All three wave-3 briefs say `## New names` is `none`, or list names in their own files only. Nothing is created twice, and the five files here overlap neither sibling's `files`.
- **Stage requirements.**
  - `depends_on` lists the wave-1 and wave-2 split briefs.
  - `model` and `effort` are valid.
  - The leftover search is S5, as the plan gives it. Today it finds 8 lines in 4 files, and each is a line the brief cuts.
  - Every line range the brief cites is right in this checkout: `AGENTS.md` `:50, 56, 99-100, 102-103, 150-151, 165-166, 217-249`; `claude/AGENTS.md` `:16-18, 22-39, 29, 35, 46-52, 60-86, 99-281, 283-288`; and `CLAUDE.md` `:13-39`. `claude/scripts/amc_statusline.py` exists.
  - The `test` is valid bash. It would not fail on a correct build: I found no pre-existing string that trips a `!` assertion. `GPG-signed` appears in `claude/AGENTS.md` only at `:86`, "unittest discover" only at `:46-49`, and "Existing ones" and `charter-review/` only at `:76`. "Checked 2026-11-17 with Codex CLI" is at `:233`.
  - Pinning tests are complete: `test_host_layer.py:216-226` and `:239-242`, and `test_amc_check.py:213`. Codex's `test_shared_runtime.py:149` is named as Codex's and kept out of `files`. No other test reads these guides.
  - Passages cut, kept and written match the plan. The brief cuts no instruction the plan leaves in place.

**Extra check 4**
- **a. Supported.** The plan keeps only "By-hand commits ... name their source." on `:85-86`, so the GPG sentence (`:86`) goes. Root `AGENTS.md:104` still says it. The `test` asserting its absence is consistent.
- **b. The gap does not stop the builder.** The plan gives only the descriptions of the four Layout rows, and the brief uses them. The `test` checks only that each row exists, which is a minor weakness, not a blocker.
- **c. Not blocking.** The plan fixes no wording for the two pointers, and the brief leaves the choice to the builder. Keeping the existing B38 sentence matches "the B38 note only".
- **d. Supported.** The wave-2 brief says wave 3 keeps the `amc_host.py` row word for word, and its test change reads `claude/AGENTS.md`'s Layout section. The wave-1 and wave-2 files are the ones the new rows name, so `depends_on` is right. The sibling builder and checker brief carries the same `depends_on`.

notes:
G1-1 [minor] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-7/wave-3/cut-the-guides-to-instruction.md:10 — The plan (Approach → "Checks") requires each brief's `test` to say the probe folder is outside the worktree. This `test` makes the folder under `~/Projects/amc-probes/` but never says so. The two sibling wave-3 briefs and the wave-2 brief all do (`: the probe folder is outside the worktree`). Trigger: reading the `test` against the plan's requirement. Consequence: a plan requirement is unmet; the build still works. Evidence: code path (the `test` string). Origin: new in this work. — Add `: the probe folder is outside the worktree` to the `test`, joined with `&&`, after `mkdir -p "$D"`.
G1-2 [minor] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-7/wave-3/cut-the-guides-to-instruction.md:10 — The `test` would pass without replacing `claude/AGENTS.md` `:60-64` by one pointer to `AGENTS.md` → "How changes are made". Nothing asserts the pointer, and the old text (`:61` already contains `the root AGENTS.md → "How changes are made"`) is not asserted gone. The `test` also does not assert that the by-hand record rule (`:71-80`) or the `:50-52` and `:55-56` Commands lines stay. Trigger: a builder leaves `:60-64` as it is or drops a kept passage. Consequence: part of the plan's row 8 is unproven by the test, so the edit is missed or an instruction is lost without a failure. Evidence: code path (the `test` string against the brief's Task). Origin: new in this work. — Add `! f claude/AGENTS.md 'From 2026-11-22 each change is a deliverable'` and `f claude/AGENTS.md 'AGENTS.md` → "How changes are made"'`. Add `f` checks for `claude plugin validate claude` and for the by-hand record rule's `<review-dir>` text.

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 1 of 2, revision: draft
- Disposition (orchestrator, 2026-11-29): pass; G1-1 and G1-2 are resolved and no new note is raised. The fix writer's own report, kept here: six `f` checks on `claude/AGENTS.md` were added, each string confirmed in today's file; it added no separate check for `:55-56`, which the checker finds covered by the "use the release on a project" check; the brief is 65 lines. The gate's commands passed (`frontmatter`, `caps`), and the orchestrator decoded the `test` value with Python's `json.loads` and ran `bash -n -c` on the result: both pass. The writers' stray check for this batch passed.

G1-1 [minor] resolved
G1-2 [minor] resolved

Both notes are settled by the diff; see the checks below. I raise no new note.

G1-1: the `test` now has `&& : the probe folder is outside the worktree` straight after `mkdir -p "$D"`. This is a valid bash no-op in the `&&` chain.

G1-2: the six new checks sit in the `&&` chain, so a failure fails the `test`. No new string contains an inner `"`, so the quoting holds once the frontmatter is decoded. The `f` helper joins lines with `tr` before `grep -F`, so the strings that wrap across lines still match. The probe folder is still removed last with the exit status kept. I checked each string against today's `claude/AGENTS.md`:
- Gone: `! f … 'From 2026-11-22 each change is a deliverable'` matches the start of the old `:60-61` text, which the plan cuts under `:60-64`. It is there today and the check fails once the builder cuts it.
- Pointer: `f … 'AGENTS.md` → "How changes are made"'` is also there today, so it cannot show the new pointer on its own. The `!` check on the old sentence does prove the old `:60-64` text is gone. Together they are enough, so I raise no note.
- Stays: `claude plugin validate claude` and `use the release on a project` are on the `:50-52` and `:55-56` Commands lines, which the plan keeps. `docs/deliverables/<id>-<slug>/` and ``replaced by `<review-dir>` `` are in the by-hand record rule, which the plan keeps (`:71-80`, minus the folder list).
- `:55-56`: the `use the release on a project` check already covers it. No further check is needed, so the writer's omission is fine and G1-2 is settled.

read: diff, claude/AGENTS.md, docs/deliverables/d0001-release-3-cleanup/phase-7/plan.md

pass
