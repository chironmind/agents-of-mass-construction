---
type: log
summary: Pre-review gate of phase-3/brief/risk-questions-ci-pin: each round's checker notes, word for word.
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Commands before the checker: `frontmatter` ok; `caps` ok; the spec has no `doc_checks`; the orchestrator also decoded the `test` value with `json.loads` and parsed it with `bash -n -c`: ok (no `rm`). The checker was given this repo's `common/CHARTER.md` and `claude/CHARTER.md`, as at phase 2's briefs stage (the release's copies lag the merged phases; maintainer note of 2026-12-07).

Summary: the brief matches its row (wave 3, title, files). Its citations check out on this branch. The ci.yml pin is on line 26 of 47 lines. The risk-questions.md frontmatter is on lines 4-6 and its six questions on lines 15-35. The pinning test is at test_amc_check.py:182-188. The version stop condition is carried. There is no shared name with the other wave-3 brief: this one declares none, and the other declares none. Its test fails before the build, takes 2.1.337 and 0.174.0 from the plan, and has no `rm`. `RisksReport` and `test_shipped_template_and_questions_are_well_formed` are listed under the pinning tests. No `codex/tests` file reads risk-questions.md (checked with `git grep`). Two minor notes.

read: docs/deliverables/d0003-public-ci-and-marketplace/phase-3/wave-3/risk-questions-ci-pin.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-3/plan.md, docs/deliverables/d0003-public-ci-and-marketplace/spec.md, docs/GLOSSARY.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-3/wave-3/tool-facts-recheck.md, common/CHARTER.md, claude/CHARTER.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md

notes:
G1-1 [minor] docs/deliverables/d0003-public-ci-and-marketplace/phase-3/wave-3/risk-questions-ci-pin.md:10 — The test accepts `reviewed: 2026-12-(07-31)`, but the plan fixes only "the build date" (`### The release re-check` row 5). Trigger: a build run on or after 2027-01-01 writes the correct date and the test fails. Consequence: a valid build is rejected. The range also accepts dates after the day of the edit, which the plan does not fix. Evidence: code path, the `grep -Eqx 'reviewed: 2026-12-(0[7-9]|[12][0-9]|3[01])'` clause. Origin: new in this work. Change: assert the build date exactly (`grep -qx "reviewed: $(date +%F)"`, matching the brief's own `date +%F` instruction), or accept any `reviewed: 20[0-9][0-9]-[01][0-9]-[0-3][0-9]` date that is not `2026-11-03`.
G1-2 [minor] docs/deliverables/d0003-public-ci-and-marketplace/phase-3/wave-3/risk-questions-ci-pin.md:8 — `depends_on: []` does not match the plan's `## Waves` → "Wave 3": "Rows 5 and 6, the release re-check, over waves 1 and 2's content". The other wave-3 brief gives `[wave-1/plugin-manifest-readme, wave-2/install-route-texts]`. Trigger: the build stage reads `depends_on` as the order and the wave's content. Consequence: this brief states no dependency on the earlier waves, although the plan says the re-check, which includes reading the questions, runs over their final content. Evidence: plan lines 286-289 against brief line 8. Origin: new in this work. Change: set `depends_on` to the same four waves-1-and-2 briefs the other brief names, or keep `[]` and add a line to the brief saying why the files need no earlier wave (it touches no file of waves 1 and 2).

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: fix of lap 1
- Commands before the checker: `frontmatter` ok; `caps` ok; the `test` value decoded with `json.loads` and parsed with `bash -n -c`: ok (no `rm`)
- Diff: `git diff 93c66e0 -- docs/deliverables/d0003-public-ci-and-marketplace/phase-3/wave-3/risk-questions-ci-pin.md`; notes given: G1-1, G1-2

G1-1 resolved. The `reviewed:` clause now accepts 2026-12-07 to 2026-12-31 or any 2027-2099 date. A build after 2027-01-01 no longer fails, and the old date 2026-11-03 is still rejected. The fixer's reason for a range holds: the `test` also runs in later gate rounds. The pattern is loose (month `[01][0-9]`), but nothing in the plan needs it tighter.
G1-2 resolved. `depends_on` is now `[wave-1/plugin-manifest-readme, wave-2/install-route-texts]`. That is identical to `tool-facts-recheck.md` line 8, and it matches the plan's `### Wave 3` ("over waves 1 and 2's content"). Your note's "four" was a miscount, as the task said.
No new notes.
pass
