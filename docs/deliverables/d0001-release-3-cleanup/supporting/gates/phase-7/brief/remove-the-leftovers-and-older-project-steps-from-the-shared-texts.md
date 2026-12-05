---
type: log
summary: Pre-review gate of phase-7/brief/remove-the-leftovers-and-older-project-steps-from-the-shared-texts: each round's checker notes, word for word (RULE-11).
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Disposition (orchestrator, 2026-11-29): no blocking note. G1-1 and G1-2 are minor, as the checker tagged them, and are fixed now, not deferred: the owner's standing answer, `docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md`. They go to a fresh writer as send-back 1. No severity is changed. Orchestrator evidence at HEAD: `tr -s '[:space:]' ' ' < common/reference/stages/intake.md | grep -c 'It takes the run lock itself and fails'` prints 1, so the phrase the `test` requires is in today's text (G1-1); the `test` line's only command on `common/schemas/review.schema.json` is `python3 -c 'import json;json.load(open(0))'` (G1-2). The gate's commands passed (`frontmatter`, `caps`; the spec's `doc_checks` is empty). The `read:` line holds every path under the task's `Must read:`.

read: ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-7/wave-2/remove-the-leftovers-and-older-project-steps-from-the-shared-texts.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-7/plan.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/spec.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-7/wave-2/split-the-claude-host-file-by-when-it-is-read.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-7/wave-1/split-the-shared-stage-procedures-by-when-they-are-read.md, ~/Projects/amc/docs/BACKLOG.md (B27 only), ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md, ~/Projects/amc/docs/GLOSSARY.md, the cited line ranges of the nine row-5 files in this checkout, common/tests/test_common_layer.py, claude/tests/test_host_layer.py

Checks 1 to 3 pass except for the two gaps in `test` noted below:
- Row match: wave, title and `files` match row 5.
- No overlap with the other wave-2 brief: that brief creates `host-claude-stops.md`, `host-claude-intake.md`, `HOST_STOPS` and `HOST_INTAKE`. This brief creates nothing and `## New names` says `none`.
- Frontmatter: `depends_on`, `model` and `effort` are valid.
- `test` shape: valid bash, the `TMPDIR` folder is outside the worktree, the folder is removed last and the exit status is kept.
- Codex count: exactly one FAIL/ERROR line matches the plan's wording for after waves 1 and 2. No Codex test pins a phrase this brief removes.
- Pinning tests: `## Tests that pin this behaviour` is complete. The host-only token list in `common/tests/test_common_layer.py` is not hit by the new wording.
- Line ranges: every path and line range I checked is correct in this checkout. After wave 1 each fact is also given by quoted text; the T21 sentence has no `stage-common.md →` qualifier, so wave 1's repointing cannot alter it.
- Plan wording: the edits follow the plan's wording, and none of the plan's edits for this row is missing.

Check 4:
- (a) T6: supported. Line 32 of `common/schemas/review.schema.json` is the `problem` property's "One or two sentences." description, and the plan gives the T6 text for that line. B27 names only the file.
- (b) T21: supported. The quoted sentence is in `stage-common.md` → "Approval" at lines 384-385 today and moves unchanged to `stage-documents.md` after wave 1.

notes:
G1-1 [minor] docs/deliverables/d0001-release-3-cleanup/phase-7/wave-2/remove-the-leftovers-and-older-project-steps-from-the-shared-texts.md:10 — The `test`'s intake check, `grep -qF 'It takes the run lock itself and fails'`, also matches today's text (after whitespace collapse). The C35 rewording is therefore unchecked: the `test` passes if the builder leaves the old "this one included ... release this session's idle lock" sentence untouched. Evidence: code path, `intake.md:26-29` read as bash. Origin: new in this work. — Check a phrase only the new text holds, for example `grep -qF 'while any run holds it. A session holding it from'`, and optionally `! grep -qF 'this one included'`.
G1-2 [minor] docs/deliverables/d0001-release-3-cleanup/phase-7/wave-2/remove-the-leftovers-and-older-project-steps-from-the-shared-texts.md:10 — T6 is checked only by `json.load` on `common/schemas/review.schema.json`, which passes with the old "One or two sentences." description. The `test` therefore passes without the schema edit. Evidence: code path, the schema step is parse-only and the S2 pattern does not cover it. Origin: new in this work. — Add a check that the new description is present, for example `grep -qF 'The requirement, trigger, impact, evidence and reason for severity, as the prompt asks.' common/schemas/review.schema.json`.

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 1 of 2, revision: draft
- Disposition (orchestrator, 2026-11-29): pass; G1-1 and G1-2 are resolved and no new note is raised. The fix writer's own report, kept here: only the `test` line changed; on today's files the new intake phrase matches 0 times, "this one included" 1 time, and the new schema description 0 times, so each new check fails before the build. The gate's commands passed (`frontmatter`, `caps`), and the orchestrator decoded the `test` value with Python's `json.loads` and ran `bash -n -c` on the result: both pass. The writers' stray check for this batch passed.

read: diff, plan.md, intake.md, review.schema.json

Both open notes are resolved by the diff.

- G1-1 [minor] resolved. The `test` now requires `while any run holds it. A session holding it from`, which is the plan's C35 wording word for word. Today's `intake.md:26-29` reads "while any run, this one included, holds it", so this check fails on the old text. The added `! ... grep -qF 'this one included'` also fails on the old text. Both checks read `intake.md` after the whitespace collapse (`tr -s`), so the line wrap does not affect them.
- G1-2 [minor] resolved. The `test` now runs `grep -qF 'The requirement, trigger, impact, evidence and reason for severity, as the prompt asks.' common/schemas/review.schema.json`. That is the plan's T6 string word for word. Today's schema line 32 reads "One or two sentences.", so the check fails on it.

Both new checks sit inside the `&&` chain, so a failure fails the `test`. The negated `! tr ... | grep` is a valid pipeline negation inside the chain. The `s=$?; rm -rf $D; exit $s` tail is unchanged, so the probe folder is still removed last with the exit status kept.

I found no new note on the changed line.

pass
