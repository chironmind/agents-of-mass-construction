---
type: log
summary: Pre-review gate of phase-1/brief/clean-the-codex-plugin-records: each round's checker notes, word for word.
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Commands before the checker: `frontmatter` ok, `caps` ok; the spec has no `doc_checks`; the orchestrator also decoded the `test` value with `json.loads` and parsed it with `bash -n -c` (both ok).

read: ~/Projects/amc/docs/deliverables/d0002-release-4-open-source/phase-1/wave-4/clean-the-codex-plugin-records.md, ~/Projects/amc/docs/deliverables/d0002-release-4-open-source/phase-1/plan.md, ~/Projects/amc/docs/deliverables/d0002-release-4-open-source/spec.md, ~/Projects/amc/docs/deliverables/d0002-release-4-open-source/phase-1/wave-4/clean-the-d0001-records.md, ~/Projects/amc/docs/deliverables/d0002-release-4-open-source/phase-1/wave-4/clean-the-codex-review-and-feedback-records.md, ~/Projects/amc/docs/deliverables/d0002-release-4-open-source/phase-1/wave-4/clean-the-other-supporting-records-and-the-backlog.md, ~/Projects/amc/docs/deliverables/d0002-release-4-open-source/phase-1/wave-4/clean-the-four-claude-edition-lines.md, ~/Projects/amc/docs/deliverables/d0002-release-4-open-source/phase-1/wave-1/build-the-leak-check.md, ~/Projects/amc/docs/deliverables/d0002-release-4-open-source/phase-1/wave-2/add-the-leak-checks-rewrite-mode.md, ~/Projects/amc/docs/deliverables/d0002-release-4-open-source/phase-1/wave-3/add-the-rewrites-labels-file-and-link-check.md, ~/Projects/amc/docs/GLOSSARY.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc/AGENTS.md (lines 125-143)

Checks 1-5 and 7-9 show no note. Check 6 fails. A `git ls-files` count confirms the brief's 336 tracked files in the folder.

- Check 1: the wave, title and files match the plan's row.
- Check 2: the brief creates no names, and no other wave-4 brief touches `docs/supporting/codex-plugin/`.
- Check 3: the scan step fails at the base because the folder holds hits. The rewrite step needs brief 3's `links:` line. The expected values come from the plan.
- Checks 4-5: the test runs only the plan's three checks, and the brief's text states each of them.
- Check 7: nothing collides with the parallel briefs; the labels file is locked and no folder is shared. The one exception is the `TMPDIR` folder in the note below.
- Check 8: the brief holds no personal data.
- Check 9: the commands, output lines, exit codes and paths match the plan and the three tool briefs.

The writer's readings stand (sonnet/medium, the `depends_on` list, the scan-then-rewrite test order, and the suites plus backlog check plus plugin validation), except `TMPDIR`, which is the note below. The private list for wave 2's build was not checked; it is outside this brief's text.

notes:
G1-1 [blocking] docs/deliverables/d0002-release-4-open-source/phase-1/wave-4/clean-the-codex-plugin-records.md:10 — The `test` sets `TMPDIR` to `$PWD/docs/supporting/temp/wave-4-codex-plugin`, which is inside this repo. `AGENTS.md` → `## Commands` says `TMPDIR` must be outside `/tmp` and outside this repo (`~/Projects/amc-probes/<dir>`), and that a test needing a folder outside any repository fails when `TMPDIR` is inside this one. Trigger: the builder runs the test. Consequence: a suite can fail for that reason. The folder is also an untracked change outside `docs/supporting/codex-plugin/`, which breaks the brief's own line 53 ("`git status` shows only files under this folder changed") and line 42. The same folder sits in `docs/supporting/`, which brief 9 scans. Evidence: code path (AGENTS.md lines 138-140 against the `export TMPDIR` in `test`). Origin: new in this work; the writer did not read `## Commands`. The context lines 49-50 repeat the in-repo folder, and "If AGENTS.md sets TMPDIR differently, adjust the test" is a hedge. Change: in `test`, replace the `mkdir -p "$PWD/docs/supporting/temp/…"` and `export TMPDIR=…` with a folder under `$HOME/Projects/amc-probes/`, with a name no other wave-4 brief uses (for example `wave-4-codex-plugin`). Do not remove it inside `test`. Change lines 49-50 of the brief to name that folder, and drop the hedge.

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 1 of 2, revision: draft
- Commands before the checker: `frontmatter` ok, `caps` ok; the spec has no `doc_checks`; the orchestrator also decoded the `test` value with `json.loads`, parsed it with `bash -n -c` and found no `rm` in it (all ok).
- Disposition (orchestrator, 2026-12-02): the reply ends without its `pass` line; it resolves G1-1 and raises no new note, so no note is open and the gate passes.

The diff settles G1-1: the `test` now creates and exports `TMPDIR` under `~/Projects/amc-probes/wave-4-codex-plugin`, which is outside this repo and `/tmp`, as `AGENTS.md` → `## Commands` requires. The test holds no `rm`, and the context lines now name that folder and say to remove it by hand after the last run. The in-repo `docs/supporting/temp/` folder is gone from the brief. The diff shows no new problem on any changed line.

G1-1 [blocking] resolved

## Round 3 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: minor fix of lap 1
- Commands before the checker: `frontmatter` ok, `caps` ok; the spec has no `doc_checks`; the orchestrator decoded the `test` value with `json.loads`, parsed it with `bash -n -c`, found no `rm`, and ran its link comparison on a throwaway repo (unchanged, `~/` form and wrong relative target: exit 1; correct relative target: exit 0).
- Candidate C8 given to this checker; its answer is in the reply.

I read the diff and brief 3's link rule. I did not read the plan's cleanup section, so my C8 call below rests on the diff and brief 3 only.

L1-1 is resolved. The new check, run after the scan and rewrite, compares local-link resolution in the base tree (`git merge-base main HEAD`, read with `git ls-tree` and `git show`) against the working tree. This is the comparison Codex asked for.

- **The link rule matches brief 3.** The scheme and `#`, `/`, `~`, `<` skips, the `#…` drop and resolving against the file's folder all agree with brief 3. A `:<line>` target is not skipped explicitly. It resolves in neither tree, so it is not counted either way, which has the same effect.
- **Codex's case fails.** An absolute home-path link at the base counts when its path is in the base tree. Changed to `~/…`, it is skipped now, so the counts differ and the test fails. The orchestrator reproduced this. An unchanged absolute link fails the same way, because a leading `/` is skipped now.
- **Renames inside the folder are handled.** The folder-wide count is equal across a rename. The per-file `>=` guard covers files that keep their path.
- **No new problems on the changed lines.** The gate already confirmed the test string parses and holds no `rm`.

C8: it can be fixed within the brief's scope, and it does not need the owner. The per-file guard already covers every file that keeps its path. What remains is renamed files, where only the folder-wide count applies. The brief could pair old and new names from the rule-6 renames it applies, then compare per file. `git diff -M` is not needed for that pairing. It is an existing limitation that no finding requires fixing now. I suggest keeping it as a candidate issue for the owner to take or leave.

read: diff, ~/Projects/amc/docs/deliverables/d0002-release-4-open-source/phase-1/wave-3/add-the-rewrites-labels-file-and-link-check.md

pass

## Round 4 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: minor fix of lap 1
- Commands before the checker: `frontmatter` ok, `caps` ok; the spec has no `doc_checks`; the orchestrator decoded the `test` value with `json.loads`, parsed it with `bash -n -c`, found no `rm`, parsed its inline Python, and ran its link comparison on throwaway git repos (results given to the checker in the task).

C8 is settled: the added `set(x)==set(y)` makes any rename, addition or deletion of a tracked `.md` path fail, so the per-file check `all(y[f]>=x[f] for f in x)` now covers every file. The old `if f in y` guard is gone, so a deleted file can no longer be skipped. The prose in the brief's row 3 matches the code ("this row expects no rename, so any path change fails"). No new note on the changed lines.

pass
