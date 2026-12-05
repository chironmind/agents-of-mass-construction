---
type: log
summary: Pre-review gate of phase-4/brief/remove-the-codex-only-review-code-from-the-check-script: each round's checker notes, word for word (RULE-11).
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Disposition (orchestrator, 2026-11-24): the checker raised no note. The `read:` line holds every path under the task's `Must read:`. Orchestrator evidence, not a checker note: `bash -n -c` on the brief's `test` value fails with `syntax error near unexpected token '('` at `export TMPDIR=… (outside the worktree, .git/amc-worktrees/)`, and the value also holds prose (`(never edit or write under codex/); then rm -r the TMPDIR folder; then run the leftover searches S1 and S2 below`). It is the defect the controller-lock brief's checker raised as G1-1 [blocking]. The gate is not called passed until the owner answers how to treat it.

I found no notes on this brief.

Its `wave`, title and `files` match plan row 299. It is alone in wave 3, so it cannot create a name another brief of its wave also creates. Its four new tests (a) to (d) are unique, and `## New names` lists them.

I checked the brief's line references and claims against the source at HEAD:
- **Code ranges:** the `amc_check.py` ranges it names for removal (`:562-568`, `:577-589`, `:592-607`, `:654-705`, `validate_meta` `:718-737`, `render_lap` `:749-758`, `cmd_review` `:803-809`, `:818-819`) match the code. So do the `validate_settings` and `defaults.json:4` lines for `review_fallback`.
- **Previous-lap check:** the check can be made unconditional as described. `parse_frontmatter` raises an error naming `bare.md`, so the existing test at `test_amc_check.py:483-498` keeps passing. The other tests that pass `--previous` either hit an earlier refusal or name lap k-1 beside `--out`.
- **Test removals:** every `ReviewRecords`, `ReviewCommand` and `Settings` hit it removes or edits is in a place the brief names. `hashlib` in `test_amc_check.py` and `copy`, `hashlib`, `json`, `tempfile` and `uuid` in `test_common_layer.py` are only used in the code the brief removes.
- **Leftover searches:** S1 over the tree, excluding the brief's own files, returns only `defaults.json:4`, `amc_context.py:256` and `docs/GLOSSARY.md:14`. That matches the brief's statement that the first is its own and the second is row 5's. S2 over its own files returns only lines the brief removes or renames, or the new tests it allows.
- **Format:** the brief is 63 lines against the cap of 150, and `status: draft` is set.

read: ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-4/wave-3/remove-the-codex-only-review-code-from-the-check-script.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-4/plan.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/spec.md, ~/Projects/amc/docs/GLOSSARY.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md

pass

## User decision

- Date: 2026-11-24
- Decision record: `docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261124T182310Z-briefs-phase-4-wave-3-test-send-back.md`
- Effect: the orchestrator's evidence above becomes open note O1-1 [blocking] and goes to a fresh writer as send-back 1 of this revision; round 2 is a recheck.

Question: The checker passed the wave-3 brief (remove the Codex-only review code from the check script), but its test line won't run. It has notes in brackets inside the shell command, such as "(outside the worktree, …)" and "then run the leftover searches S1 and S2". A syntax-only parse (bash -n) stops on them, so the build would fail on that line, and a builder can't edit its own brief. The checker gave the controller-lock brief a blocking note for the same fault. Now: the procedure sends a brief back only on a checker note, so this brief would go to the Codex review lap unchanged. Suggested: send it back now on this evidence. Recommended: send it back now. How should I treat it?
Options: Send it back now (Recommended) — A fresh writer rewrites only the test line as a valid command (the notes move into the brief's text), then a recheck round. Your answer is recorded in the gate record. | Leave it to Codex — Go on to the review lap with the brief as it is. It is fixed only if Codex flags it. | Stop — Save the work and stop the run here.
Answer: Send it back now (Recommended)

O1-1 [blocking] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-4/wave-3/remove-the-codex-only-review-code-from-the-check-script.md:10 — The `test` value is not a valid shell command: `bash -n -c` on it fails with `syntax error near unexpected token '('` at `export TMPDIR=… (outside the worktree, .git/amc-worktrees/)`, and it also holds prose (`(never edit or write under codex/); then rm -r the TMPDIR folder; then run the leftover searches S1 and S2 below`). The build's gate runs `test` as a command, so it fails before any check runs. — Make `test` one valid command that keeps the exit status of the checks (capture it before removing the TMPDIR folder and exit with it), and move the notes into the brief's text.

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 1 of 2, revision: draft
- Disposition (orchestrator, 2026-11-24): pass. O1-1 is reported resolved and no new note is raised; no note of this subject is open. Orchestrator evidence: `bash -n -c` on the full `test` value at this commit exits 0. The checker's open question (which shell the build's gate uses) is answered by the evidence that every brief's `test` is run as a shell command line; `bash -n` is the parse that matters.

notes:
O1-1 [blocking] resolved

The new `test` value passes `bash -n -c` (checked with the line as written). It keeps all five spec checks plus the Codex suite with `PYTHONDONTWRITEBYTECODE=1`. The exit status `$?` is captured before `rm -r $D`, and the command exits with it. The prose moved into the new "Running `test`" paragraph in the brief's text, which also says S1 and S2 run after `test` passes. This matches the plan's Wave 3 row, which has no check that needs the prose in `test`.

I saw no new problem in the diff. One thing I could not settle: whether the parent's gate runs the value with the same shell as `bash -n`. I did not run `test`.

## Round 3 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: fix of lap 1's minor finding
- Disposition (orchestrator, 2026-11-24): pass. This brief's part of review finding L1-2 (minor, fixed now by the owner's standing answer at intake, `docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md`) is reported resolved and no new note is raised; no note of this subject is open.

The diff settles the part of L1-2 that falls to this brief. I raise no new note.

The S2 instruction at wave 3's line 54 now allows wave 1's `"continued reviewer session"` entry. It names the entry, the `gone` tuple and `common/tests/test_common_layer.py` (`TemplatesFollowReviewRules`). Wave 1's brief adds that same entry to that same tuple. The plan's "Leftover check" also keeps wave 1's `gone` entry among the S2 lines allowed for wave 1.

The added claims about the entry are correct:
- **S2:** the S2 pattern's `continued review` matches "continued reviewer session".
- **S1:** the entry contains none of the S1 words.

The rest of the line is unchanged. Wave 4's part of L1-2 is outside this brief.

L1-2 [minor] resolved

pass
