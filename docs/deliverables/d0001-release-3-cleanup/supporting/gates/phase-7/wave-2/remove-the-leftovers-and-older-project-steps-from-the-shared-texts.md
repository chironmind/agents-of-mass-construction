---
type: log
summary: Pre-review gate of phase-7/wave-2/remove-the-leftovers-and-older-project-steps-from-the-shared-texts: each round's checker notes, word for word (RULE-11).
---

## Round 1 (full)

- Checked: 9a4de2cc
- Send-backs: 0 of 2, revision: draft
- Commands (orchestrator, in the worktree at `9a4de2cc`, all pass): the brief's `test`, run without its last step (the removal of the test's own probe folder, `~/Projects/amc-probes/remove-the-leftovers-and-older-project-steps-from-the-shared-texts`); the spec's five checks; `amc_check.py diff <brief> --base amc/d0001/phase-7 --repo <worktree>` (ok). Why the last step was left out: Claude Code's built-in removal check refuses a session command that passes on a script holding a removal (wave 1's gate records say how it was found). Every check in the `test` ran and its exit status was kept, the Codex suite's count of exactly one failure included; the probe folder is left for the owner to remove. The builder ran the `test` whole, removal included, and reported pass.
- The builder's report was in shape: one commit, `9a4de2cc`, `unsettled: none`, no candidate issue. Its three remarks (two re-wrapped sentences, and the spec stage's step 4) were given to the checker to judge against the brief; the reply below covers each.
- Disposition (orchestrator, 2026-11-29): complete, pass. The reply's `read:` line names every path of the task's `Must read:` (the brief by its full path, the others relative to the worktree). No note, so nothing is fixed, deferred or accepted. Lap 1 is next.

read: ~/Projects/amc/.git/amc-worktrees/d0001/phase-7-remove-the-leftovers-and-older-project-steps-from-the-shared-texts/docs/deliverables/d0001-release-3-cleanup/phase-7/wave-2/remove-the-leftovers-and-older-project-steps-from-the-shared-texts.md, plan.md, spec.md, docs/GLOSSARY.md, diff, common/GLOSSARY.md, common/reference/session.md, common/reference/settings.md, common/reference/stage-common.md, common/reference/stage-documents.md, common/reference/stages/build.md, common/reference/stages/intake.md, common/reference/stages/spec.md, common/schemas/review.schema.json

I found no new notes. I checked the diff against the brief and the plan, including your three extra points.

- **Brief match:** every edit in the diff matches the brief's wording. This covers T5, T6, T12, T20 and T21, the removed older-project steps, and the C35 lock sentence in intake step 4. No heading changed and no lock take was added.
- **Extra check 1 (later rows):** I found no sentence that waves 3 or 4 make false.
  - Wave 3 adds sentences to `plan.md`, `briefs.md`, `spec.md` ("Draft" 2) and `build.md` ("Waves" 4). It does not touch the text this change wrote.
  - Wave 3's row 8 edits only `AGENTS.md`, `claude/AGENTS.md`, `CLAUDE.md` and the PROPOSALS files. It does not touch these texts.
  - Wave 4's handoff changes none of these files.
- **Extra check 2, the builder's remarks:**
  - **`session.md` list sentence:** the re-flowed sentence reads grammatically as "usage ledger and run lock remain project-wide". The `amc-notes.md, temp/` line keeps its column alignment.
  - **`settings.md` paragraph:** it contains the brief's words exactly. Only the line wrapping differs.
  - **Spec step 4:** `common/reference/stages/spec.md` line 29, in "Draft" step 1, creates `docs/KNOWN-ISSUES.md` from `templates/known-issues.md`, so the claim holds. Step 4 now ends "`docs/KNOWN-ISSUES.md`:" as the brief asks.
  - **Dropped `stage-common.md` bullet:** removing the "project started before the list existed" bullet leaves no stage depending on a file that might be missing, because "Draft" step 1 creates it.

pass
