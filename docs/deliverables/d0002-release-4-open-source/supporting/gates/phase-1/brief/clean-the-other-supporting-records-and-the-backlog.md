---
type: log
summary: Pre-review gate of phase-1/brief/clean-the-other-supporting-records-and-the-backlog: each round's checker notes, word for word.
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Commands before the checker: `frontmatter` ok, `caps` ok; the spec has no `doc_checks`; the orchestrator also decoded the `test` value with `json.loads` and parsed it with `bash -n -c` (both ok).

I checked the brief against the nine extra checks. Checks 1, 2, 5, 7, 8 and 9 hold, and I raised two minor notes.

- **Check 1:** the title, wave and all 30 `files` entries match the plan's row, in the same order.
- **Check 2:** New names is `none`, and the file sets of the five wave-4 briefs are disjoint. The labels file is shared but locked, and the brief says so.
- **Check 5:** the plan's remarks for this brief are in the text: the labels-file write, hit lines only through `| head`, the `run1-<project>-proposals.md` rename, and the backlog check.
- **Check 7:** nothing the brief has the builder write collides with the parallel briefs or with brief 9.
- **Check 8:** the brief holds no personal data. I compared the folder names it quotes with `ls ~/Projects`: none match, and only `amc-probes` is named from there.
- **Check 9:** every command, option, summary line, exit code and path it uses is the one the plan and the three tool briefs fix.

On the writer's open readings:
- The `depends_on` and the sonnet/medium choice are acceptable.
- The test order (scan, rewrite again, then backlog check and suites) is acceptable, since the rewrite is idempotent.
- The hits-left rule matches the plan.

Two notes follow.

G1-1 [minor] `test` — The first step `! git diff --quiet $(git merge-base main HEAD) HEAD -- docs/BACKLOG.md` is not among the checks the plan names for cleanup briefs (rewrite exit 0 with `0 broken`, the scan exit 0 with `run-time names: read`, the spec's checks, plus the backlog check for this brief). The brief adds it as an extra test, which check 4 forbids. It compares committed HEAD only, and the Task, Context and test text never tell the builder to commit before the test runs (brief 5 does say so). If the test runs on an uncommitted worktree, step 1 fails even after a correct rewrite (code path: `git diff` between two commits). The step is also redundant, because the clean scan already fails before the build. Evidence is code path; the origin is new in this work. Change: drop that step. If you keep it, say in the text that the builder commits before the test.

G1-2 [minor] `test` — `export TMPDIR=$HOME/Projects/amc-probes` sets the shared root of the probes folder, not a folder per run. `AGENTS.md` `## Commands` says `~/Projects/amc-probes/<dir>`, and check 6 asks for a folder per run. Wave-4 briefs run in parallel, and the other wave-4 briefs use their own sub-folders (`b4-d0001`, `wave4-claude-lines` and others). The text also says "removed after", while the test makes no folder and the writer's reading says the builder removes any sub-folder it makes. So the text and the test disagree. Evidence is code path. Change: use a per-run folder, for example `mkdir -p $HOME/Projects/amc-probes/wave4-other-records && export TMPDIR=$HOME/Projects/amc-probes/wave4-other-records`, with no removal inside `test`. Then state in the text that the builder removes that folder afterwards, by hand.

read: ~/Projects/amc/docs/deliverables/d0002-release-4-open-source/phase-1/wave-4/clean-the-other-supporting-records-and-the-backlog.md, ~/Projects/amc/docs/deliverables/d0002-release-4-open-source/phase-1/plan.md, ~/Projects/amc/docs/deliverables/d0002-release-4-open-source/spec.md, ~/Projects/amc/docs/deliverables/d0002-release-4-open-source/phase-1/wave-4/clean-the-codex-plugin-records.md, ~/Projects/amc/docs/deliverables/d0002-release-4-open-source/phase-1/wave-4/clean-the-d0001-records.md, ~/Projects/amc/docs/deliverables/d0002-release-4-open-source/phase-1/wave-4/clean-the-codex-review-and-feedback-records.md, ~/Projects/amc/docs/deliverables/d0002-release-4-open-source/phase-1/wave-4/clean-the-four-claude-edition-lines.md, ~/Projects/amc/docs/deliverables/d0002-release-4-open-source/phase-1/wave-1/build-the-leak-check.md, ~/Projects/amc/docs/deliverables/d0002-release-4-open-source/phase-1/wave-2/add-the-leak-checks-rewrite-mode.md, ~/Projects/amc/docs/deliverables/d0002-release-4-open-source/phase-1/wave-3/add-the-rewrites-labels-file-and-link-check.md, ~/Projects/amc/docs/GLOSSARY.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc/AGENTS.md lines 125-143

notes:
G1-1 [minor] docs/deliverables/d0002-release-4-open-source/phase-1/wave-4/clean-the-other-supporting-records-and-the-backlog.md:10 — the `test` starts with `! git diff --quiet <merge-base> HEAD -- docs/BACKLOG.md`. The plan does not name this check, and it compares committed HEAD only, while the text never says the builder commits before the test. On an uncommitted worktree it fails after a correct rewrite. It is also redundant with the clean scan that follows. Evidence is code path. — Drop the step, or state in the text that the builder commits before the test.
G1-2 [minor] docs/deliverables/d0002-release-4-open-source/phase-1/wave-4/clean-the-other-supporting-records-and-the-backlog.md:10 — `export TMPDIR=$HOME/Projects/amc-probes` is the shared probes root, not a folder per run as `AGENTS.md` `## Commands` and check 6 say. The parallel wave-4 briefs use their own sub-folders. The text says "removed after" but the test makes no folder. Evidence is code path. — Use a per-run sub-folder (`mkdir -p` it in `test`, no removal inside `test`) and say in the text that the builder removes it by hand afterwards.

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: minor fix of lap 1
- Commands before the checker: `frontmatter` ok, `caps` ok; the spec has no `doc_checks`; the orchestrator decoded the `test` value with `json.loads`, parsed it with `bash -n -c`, found no `rm`, parsed its inline Python, and ran its link comparison on throwaway git repos (results given to the checker in the task).

C8 is settled in this brief: the diff adds a per-file link comparison against the base tree, with the one rule-6 rename under `docs/supporting/v1.2-build/` paired as a single file. I raise no new note on the changed lines.

- G1-1 and L1-2: the backlog diff step is gone from the `test`, and the text no longer states a commit-before-test requirement. Both are resolved.
- G1-2: the `test` now runs `mkdir -p ~/Projects/amc-probes/wave-4-other-supporting` and sets `TMPDIR` to it. The text says the builder removes the folder by hand afterwards, and the `test` holds no removal. Resolved.
- L1-1: the new step 3 compares links per file against the base tree. A link left in `~/` form now fails, as your reproduction shows. Resolved for this brief only. The note also names the other cleanup briefs' tests, and this diff does not touch them.

I read only the diff, not the boundary files you offered.

L1-1 [minor] resolved
L1-2 [minor] resolved
G1-1 [minor] resolved
G1-2 [minor] resolved

pass
