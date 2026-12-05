---
type: log
summary: Pre-review gate of phase-2/wave-3/remove-rule-citations-from-commons-reference-texts: each round's checker notes, word for word (RULE-11).
---

# Gate: phase-2/wave-3/remove-rule-citations-from-commons-reference-texts

## Round 1 (full, incomplete)

- Checked: `ca45034c`
- Send-backs: 0 of 2, revision: draft
- Missing: W/docs/deliverables/d0001-release-3-cleanup/phase-2/plan.md, W/docs/deliverables/d0001-release-3-cleanup/spec.md, W/common/CHARTER.md, W/AGENTS.md, W/docs/GLOSSARY.md, W/common/PROPOSALS.md, W/common/reference/readiness.md, W/common/reference/risk-questions.md, W/common/reference/session.md, W/common/reference/settings.md, W/common/reference/stage-common.md, W/common/reference/stages/briefs.md, W/common/reference/stages/build.md, W/common/reference/stages/intake.md, W/common/reference/stages/merge.md, W/common/reference/stages/plan.md, W/common/reference/stages/spec.md
- Commands (orchestrator, in the worktree at `ca45034c`, all pass): the brief's `test`, exactly as written (156, 64, 299 and 32 tests, OK; the grep finds nothing); `python3 -m unittest discover -s common/tests` (156 tests, OK); `python3 -m unittest discover -s claude/tests` (64 tests, OK); `python3 -m unittest discover -s tools` (32 tests, OK); `claude plugin validate claude` (passed with warnings, exit 0); `python3 tools/backlog.py check` (61 entries, 0 errors); `amc_check.py diff <brief> --base amc/d0001/phase-2` (ok).
- `W/` is the change's worktree, `.git/amc-worktrees/d0001/phase-2-remove-rule-citations-from-commons-reference-texts`, as the checker's task named it.
- Disposition (orchestrator, 2026-11-24): incomplete. Its three notes, G1-1 to G1-3 (all minor), stay open until a later round settles them. Round 2 runs as `full` with a fresh checker, which settles them first.

I read only the brief and the diff in full. The other files on `Must read:` were not read whole, so the gate may reject this round's `read:` line. I also ran `git grep` over `common/reference` and `common/PROPOSALS.md`, and over the rest of the repo for the changed commit formats.

What I found:
- The only `RULE-<n>` hits in the 12 files were removed. The grep is now empty.
- The three commit-format changes and the dropped "Each step names the charter rule it serves" sentence match the brief's intent (delete trailing lists, say inline mentions in words, drop justifications).
- No code outside the brief's files matches the old `RULE-16 …:` commit formats. The remaining hits for the new formats are only the stage texts. The `codex/scripts/amc_manage.py` hit is an unrelated "Small correction" string.
- Headings only lost their `(RULE-…)` list, so no `` `file` → "section" `` reference breaks. The `readiness.md` "That legacy\nfield name" line is not in the diff.

read: W/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-3/remove-rule-citations-from-commons-reference-texts.md, diff

notes:
G1-1 [minor] common/reference/session.md:~52 — The indexed tree in `## Setup` had its line `d0002-next-feature/` followed by `      ...` joined into `d0002-next-feature/...`. This is not an id removal. The brief says "Change nothing else" and "leave its content". Trigger: reading the tree. Consequence: a small unrequested content and format change, with no functional effect I can see. Evidence: code path, the diff hunk at `@@ -52,10 +52,9 @@`. Origin: new in this work. — Restore the two-line form `d0002-next-feature/` then `      ...`.
G1-2 [minor] common/PROPOSALS.md:10 — The reworded sentence now begins with a lowercase "the charter's sentence naming this file changes at the …" straight after "during a run on a project." Trigger: reading line 10. Consequence: the sentence starts with a lowercase word. The meaning is kept. Evidence: code path, the diff. Origin: new in this work. — Capitalise "The" or join the sentences.
G1-3 [minor] common/reference/stage-common.md:~"Known issues" bullet — The text now reads "through a spec, plan or a change to an approved document change." The word "change" is doubled. The sentence is ungrammatical but the meaning is still clear. Evidence: code path, the diff. Origin: new in this work. — Drop the trailing "change".

## Round 2 (full)

- Checked: `ca45034c`
- Send-backs: 0 of 2, revision: draft
- Commands: as round 1, unchanged at `ca45034c`.
- Its `read:` line holds every path of the task's `Must read:`, each read whole, as the task required: the round is complete. It settles round 1's three notes as still open and raises no new note; G1-3 now also names `common/reference/stages/briefs.md:43-44`.
- Disposition (orchestrator, 2026-11-24): G1-1, G1-2 and G1-3 are minor and are fixed now, by the owner's standing word that every minor finding on this deliverable's own changes is fixed (`docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md`). They go to a fresh builder in the same worktree, word for word as this round states them, then round 3 as a recheck.

All three round-1 notes are still open at ca45034c. I found no new note. I read every file on `Must read:` whole, and the diff in two parts.

Evidence for the three open notes: `git grep` finds no `RULE-<n>` left in `common/reference` or `common/PROPOSALS.md`. Nothing outside `docs/` uses the old commit-message forms (`RULE-16 correction:` and `RULE-16 change approved by user:`), so the new wording (`small correction:`, `change approved by user:`) breaks no script or test. The "That legacy / field name" line break in `readiness.md` is intact. The `(RULE-…)` heading lists were removed only, with no other heading renamed.

read: W/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-3/remove-rule-citations-from-commons-reference-texts.md, W/docs/deliverables/d0001-release-3-cleanup/phase-2/plan.md, W/docs/deliverables/d0001-release-3-cleanup/spec.md, W/common/CHARTER.md, W/AGENTS.md, W/docs/GLOSSARY.md, diff, W/common/PROPOSALS.md, W/common/reference/readiness.md, W/common/reference/risk-questions.md, W/common/reference/session.md, W/common/reference/settings.md, W/common/reference/stage-common.md, W/common/reference/stages/briefs.md, W/common/reference/stages/build.md, W/common/reference/stages/intake.md, W/common/reference/stages/merge.md, W/common/reference/stages/plan.md, W/common/reference/stages/spec.md
(W = ~/Projects/amc/.git/amc-worktrees/d0001/phase-2-remove-rule-citations-from-commons-reference-texts)

notes:
G1-1 [minor] open — `common/reference/session.md:56` still reads `d0002-next-feature/...` on one line. The base text had `d0002-next-feature/` and `      ...` on two lines (diff hunk `@@ -53,7 +53,6 @@`). The brief says "Change nothing else" and "leave its content". Evidence: code path, the diff. Origin: new in this work. Restore the two-line form.
G1-2 [minor] open — `common/PROPOSALS.md:10` still reads "during a run on a project. the charter's sentence naming this file changes at the" with a lowercase "the" after a full stop. Meaning is kept. Evidence: code path. Origin: new in this work. Capitalise "The".
G1-3 [minor] open — `common/reference/stage-common.md:515` (Known issues) still reads "through a spec, plan or a change to an approved document change." with "change" doubled. Same class of defect: `common/reference/stages/briefs.md:43-44` reads "Ask the user a question about changing an approved document\n  question". Evidence: code path. Origin: new in this work. Drop the trailing "change" in `stage-common.md`, and the trailing "question" in `briefs.md`.

## Round 3 (recheck)

- Checked: `13a8a90d`
- Send-backs: 1 of 2, revision: draft
- Commands (orchestrator, in the worktree at `13a8a90d`, all pass): the brief's `test`, exactly as written (156, 64, 299 and 32 tests, OK; the grep finds nothing); `python3 -m unittest discover -s common/tests` (156 tests, OK); `python3 -m unittest discover -s claude/tests` (64 tests, OK); `python3 -m unittest discover -s tools` (32 tests, OK); `claude plugin validate claude` (passed with warnings, exit 0); `python3 tools/backlog.py check` (61 entries, 0 errors); `amc_check.py diff <brief> --base amc/d0001/phase-2` (ok).
- The fix (`13a8a90d`, a fresh builder, after `b3697021` merged the phase branch into the worktree) changes four files (`common/PROPOSALS.md`, `common/reference/session.md`, `common/reference/stage-common.md`, `common/reference/stages/briefs.md`); the recheck's diff was `git diff ca45034c..HEAD -- common/reference common/PROPOSALS.md`. The fix's builder first handed back only "placeholder" and gave its report when continued once.
- Disposition (orchestrator, 2026-11-24): G1-1, G1-2 and G1-3 resolved; no new note. The gate passes.

notes:
G1-1 [minor] resolved
G1-2 [minor] resolved
G1-3 [minor] resolved
Checked the diff `ca45034c..HEAD` on common/reference and common/PROPOSALS.md. session.md:56-57 is back to the two-line `d0002-next-feature/` and `      ...`, as in the base text. PROPOSALS.md:10 now reads "The charter's". stage-common.md:515 ends "an approved document." briefs.md:43-44 now reads "an approved document" and then a new line starting `(stage-common.md ...`. I found nothing new in the diff.
