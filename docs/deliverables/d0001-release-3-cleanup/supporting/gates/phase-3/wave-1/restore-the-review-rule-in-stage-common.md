---
type: log
summary: Pre-review gate of phase-3/wave-1/restore-the-review-rule-in-stage-common: each round's checker notes, word for word (RULE-11).
---

# Gate: phase-3/wave-1/restore-the-review-rule-in-stage-common

## Round 1 (full)

- Checked: `704b2fb8`
- Send-backs: 0 of 2, revision: draft
- Commands (orchestrator, in the worktree at `704b2fb8`, all pass): the brief's `test`, exactly as written (156, 64 and 32 tests, OK; plugin validation passed with warnings; 61 backlog entries, 0 errors; the seven wording greps find their text; the leftover grep finds only the "recorded fallback policy" and "unknown-reading policy" lines); `python3 -m unittest discover -s common/tests` (156 tests, OK); `python3 -m unittest discover -s claude/tests` (64 tests, OK); `python3 -m unittest discover -s tools` (32 tests, OK); `claude plugin validate claude` (passed with warnings, exit 0); `python3 tools/backlog.py check` (61 entries, 0 errors); `amc_check.py diff <brief> --base amc/d0001/phase-3` (ok). The spec's checks ran with `TMPDIR` under `~/Projects/amc-probes/`.
- The paths in the reply below are absolute paths in the change's worktree. Its `read:` line holds every path of the task's `Must read:`. The model text it says it did not read (`git show f7e6c6cb^:common/reference/stage-common.md`) was an input of the task, not under `Must read:`.
- Disposition (orchestrator, 2026-11-24): pass, no note. The gate passes.

read: ~/Projects/amc/.git/amc-worktrees/d0001/phase-3-restore-the-review-rule-in-stage-common/docs/deliverables/d0001-release-3-cleanup/phase-3/wave-1/restore-the-review-rule-in-stage-common.md, ~/Projects/amc/.git/amc-worktrees/d0001/phase-3-restore-the-review-rule-in-stage-common/docs/deliverables/d0001-release-3-cleanup/phase-3/plan.md, ~/Projects/amc/.git/amc-worktrees/d0001/phase-3-restore-the-review-rule-in-stage-common/docs/deliverables/d0001-release-3-cleanup/spec.md, ~/Projects/amc/.git/amc-worktrees/d0001/phase-3-restore-the-review-rule-in-stage-common/common/CHARTER.md, ~/Projects/amc/.git/amc-worktrees/d0001/phase-3-restore-the-review-rule-in-stage-common/docs/GLOSSARY.md, diff, ~/Projects/amc/.git/amc-worktrees/d0001/phase-3-restore-the-review-rule-in-stage-common/common/reference/stage-common.md

I read the brief, plan, spec, charter, glossary, the diff and the whole of stage-common.md. I found no new notes. I did not read the model text (`git show f7e6c6cb^:common/reference/stage-common.md`), so I checked the restored steps against the brief and the charter, not against the model.

- Brief edits: edits 1 to 7 are in the file as the brief words them.
  - The preamble is gone. The Setup, Subagents, gate and risk-check edits match.
  - The lap-3 scope sentence, the review-admit paragraph and step 1 are as the brief asks.
  - Steps 4 to 8 are restored. Step 6 keeps its single question and drops the release-risk sentence.
  - The Approval bullets and the Known issues section match the brief.
- Untouched text: the Codex-only review code stays (the first paragraph apart from the lap-3 sentence, and the "recorded fallback policy" and "unknown-reading policy" in step 1). So do step 2, every `##` heading, the "Approval" and "Changes to approved documents" sections, and `<deliverable-root>/supporting/phase-<N>-spec-change.md`.
- Charter: the severity wording, the lap rule and the "after the limit" rule agree with common/CHARTER.md → `## Review`. Nothing contradicts it.
- Banned terms: I see no readiness, triage, deferral, adoption or rule ids. I also see no policy name and no line-number citation into another document.

pass
