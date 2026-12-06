---
type: log
summary: Pre-review gate of phase-1/brief/progress-page-codex-meter: each round's checker notes, word for word.
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Commands before the checker: `frontmatter` ok, `caps` ok; the spec has no `doc_checks`; the orchestrator also decoded the `test` value with `json.loads` and parsed it with `bash -n -c`: ok

I found one minor note and nothing blocking. Extra checks 1 to 8 hold: the wave, title and `files` match the plan's `## Briefs` row, and `depends_on` matches `## Waves`. The brief creates no new names, so it cannot clash with another brief of its wave. Its `test` includes no `rm` and fails before the change because of the new `assertNotIn` lines. The page's other uses of the meter code (`id="meters"`, `meter()`, `renderMeters`) and test_host_layer.py:135, :149 and :278 match the brief. `git grep` finds the four Claude names in progress.html only at :214 and in test_host_layer.py only at :142.

Two claims I did not run or check: that the other briefs' files really do not touch progress.html or the page test, and that a brief's `test` is the right place to confirm "fails before" (I read it, did not run it).

read: docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-2/progress-page-codex-meter.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-1/plan.md, docs/deliverables/d0003-public-ci-and-marketplace/spec.md, docs/GLOSSARY.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-2/claude-usage-windows-unknown.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-2/run-boundary-procedures.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-2/plugin-glossary-terms.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md

notes:
G1-1 [minor] docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-2/progress-page-codex-meter.md:25 — The "Leave unchanged" line cites wrong line ranges in claude/templates/progress.html. It gives `meter()` as :437-454, `renderMeters` as :459-462 and the `.meters` CSS as :131-. In the file `meter()` starts at :436 and ends at :451, `renderMeters` is :452-455, and `.meters` is :132 (:131 is the `/* Usage windows */` comment). The heading at :200-203 and the WINDOWS line at :214 are correct. Trigger: the builder follows the ranges. Consequence: they are off by one to seven lines, so the builder is pointed at the wrong lines, though the names let it find the right code. Evidence: code path, `sed` of claude/templates/progress.html at those lines. Origin: new in this work. Fix: change the ranges to `meter()` :436-451, `renderMeters` :452-455 and `.meters` :132.
