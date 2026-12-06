---
type: log
summary: Pre-review gate of phase-1/risks: each round's checker notes, word for word.
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft

read: docs/deliverables/d0003-public-ci-and-marketplace/phase-1/risks.md, ~/Projects/amc-release/common/reference/risk-questions.md, ~/Projects/amc-release/common/templates/risks.md, docs/deliverables/d0003-public-ci-and-marketplace/spec.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-1/plan.md, ~/Projects/amc-release/claude/AGENTS.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md, docs/GLOSSARY.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md

I confirmed these against the project and this machine:
- `amc_host.py` is 579 lines and `test_usage.py` is 598.
- The CI file runs on ubuntu-24.04 with Node 24 and `TMPDIR=$RUNNER_TEMP`, and pins claude-code 2.1.333 and codex 0.172.0.
- This machine has python3 3.12.3, git 2.43.0, gh 2.45.0, claude 2.1.337 and codex 0.174.0.
- `gh` is logged in as chironmind over HTTPS, and the `bug` label exists.
- Brief 1's table row lists 12 files.
- The frontmatter counts match the six levels: 0 high, 2 medium, 4 low.

notes:
G1-1 [minor] docs/deliverables/d0003-public-ci-and-marketplace/phase-1/risks.md:41 — Section 5 says brief 1 has "about ten" edit places in `amc_host.py` and "four separate ranges" in `test_usage.py`. The plan's row 1 (code path) lists seven edits in `amc_host.py`: `:47`, `:57-64`, `:76-81` with the `_epoch` move, `:398-428`, `:482-485`, the `:18` docstring and the dropped `SNAPSHOT_MAX_AGE`. It lists five pinned spots in `test_usage.py`: `:39`, `:74-85`, `:112`, `:385-390` and `:393-548`. The counts that back the "largest brief" claim don't match the plan. Origin: new in this work. — Restate the counts from the plan (seven edits, five ranges), or say how ten and four were counted.
G1-2 [minor] docs/deliverables/d0003-public-ci-and-marketplace/phase-1/risks.md:47 — Section 6 says `claude/AGENTS.md` "Verified tool facts" "were last checked at 2.1.316 to 2.1.318". That file also has entries checked with Claude Code 2.1.325 (2026-11-18), 2.1.328 (2026-11-19) and Codex 0.167.2 and 0.172.0 (2026-11-17 and 2026-12-03). The staleness baseline is wrong (code path: that file's headings). The same sentence says "the plan relies on" the `Read(<path>)` deny fact and on `isolation: worktree` with `.git/amc-worktrees/`. `phase-1/plan.md` cites neither, and no row touches them. Origin: new in this work. — Give the real latest check versions, and list only the facts the plan or spec cites.
G1-3 [minor] docs/deliverables/d0003-public-ci-and-marketplace/phase-1/risks.md:35 — Section 4 says "python3 and git are not pinned" and that row 5's `GIT_CEILING_DIRECTORIES` change "fits CI". It never says the runner's git is 2.56.1 against this machine's 2.43.0. The spec's `## Constraints` states that gap, and B119 is a test that fails only on the newer git. Row 5's fix and its proving test were run only on 2.43.0 (plan `### Lookups`), so nothing here shows `GIT_CEILING_DIRECTORIES` behaves the same on 2.56.1. This is the mismatch question 4 asks about. Origin: new in this work. — Add the git version gap to section 4's evidence, and mitigate it: note that the CI run on the phase branch is the only proof of row 5 on 2.56.1, or keep the new test free of git behaviour that differs between the two versions.

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: minor fix of lap 2

G1-1 [minor] resolved. Section 5 now lists seven edits in `amc_host.py` and five pinned spots in `test_usage.py`, as in the plan's row. The file count of six matches the Briefs table.
G1-2 [minor] resolved. The section names the latest checks, Claude Code 2.1.328 and Codex 0.172.0, and the gaps (nine and two versions) are right. The listed facts are the ones the plan or spec cites, including the Artifact "Headless runs" entry. The unneeded `Read(<path>)` deny and `isolation: worktree` items are gone.
G1-3 [minor] resolved. Section 4 states the git 2.56.1 against 2.43.0 gap and cites the spec's `## Constraints` and B119. It sets the risk to medium. The mitigation makes the CI run on the phase branch the proof, and the new tests stay on `GIT_CEILING_DIRECTORIES` and `git check-ignore`. The project can carry that out.
L2-1 [minor] resolved. Section 2 now describes the project-only designer workflow (row `designer-files-in-project`) and says the spec's "nothing under `/tmp`" holds with no exception. It records that no probe can run before approval and that the plan's `### Open` proposes the user accept the unprobed behaviour. The pre-approval probe is dropped. The first real design stage becomes the probe, with its result recorded in `claude/AGENTS.md` "Verified tool facts" or as an `amc-notes` entry. The failure path (`unavailable: <the call and its message>`) matches plan row 10 and the designer file. Section 6 no longer requires a probe before approval. The spec's two citations of the report's `## 2` and `## 4` headings still resolve.

New note:
G2-1 [minor] docs/deliverables/d0003-public-ci-and-marketplace/phase-1/risks.md:35 — Section 4 says the plan's `### Lookups` ran the fix for test-temp-folder-in-project, including "the `git check-ignore` assertion for a worktree temp folder", on 2.43.0. The Lookups show only the `GIT_CEILING_DIRECTORIES` run (137 tests OK) and a `git worktree remove` probe. The `git check-ignore` assertion is a new test described in plan row 5 and has not been run on any git (code path: plan `### Lookups` and row 5). Origin: new in this fix. — Say that only the `GIT_CEILING_DIRECTORIES` run and the worktree-remove probe ran on 2.43.0, and that the `git check-ignore` assertion has not run on either git version, so the CI run on the phase branch is its first proof.

No blocking note is open.

notes:
G1-1 [minor] resolved
G1-2 [minor] resolved
G1-3 [minor] resolved
L2-1 [minor] resolved
G2-1 [minor] docs/deliverables/d0003-public-ci-and-marketplace/phase-1/risks.md:35 — the `git check-ignore` assertion is described as already run on 2.43.0, but the Lookups never ran it — say it has not run on either git version, so the CI run is its first proof
