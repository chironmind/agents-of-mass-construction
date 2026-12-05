---
type: log
summary: d0002's candidate issues, word for word with source, place, disposition and decision.
---

# Candidate issues

## C1

- Source: writer of the spec's fix for review lap 1 (spec stage, 2026-12-01)
- Where: d0002 leak check (spec → Constraints, never-flag words)
- Disposition: fix within scope (never-flag words still flagged as a path segment)
- Decision: `supporting/decisions/20261201T233339Z-spec-candidate-c1-path-form.md`

candidate issue: an exempted ordinary-word project name hides real references to that project; trigger: a tracked file names that project by its folder name; impact: the reference stays in the public snapshot without the leak check flagging it; evidence: code path; origin: new functionality; recovery: unknown — d0002 leak check (spec → Constraints, never-flag words) — the owner's answer exempts the word entirely — before the public repo is pushed

## C2

- Source: writer of phase 1's plan draft (plan stage, phase 1, 2026-12-01)
- Where: this deliverable's records written after the phase's last brief (gate records, review laps, the closeout), and the stage procedures' hand-ins
- Disposition: open; given to the plan's gate checker with the draft. The session asks every checker and writer of this phase for paths written repo-relative or from `~/`, as the spec stage's records are, and `docs/supporting/amc-notes.md` already holds the process problem (2026-12-01 line)
- Disposition update (2026-12-02): fixed within scope in phase 1's plan, section "Records written after brief 8 (candidate C2)" (brief 8 takes `phase-1/`; records after it keep paths repo-relative or from `~/`; a hit at the merge's checks gets the merge stage's fix brief); the gate's checker confirmed it in round 2 of `supporting/gates/phase-1/plan.md` (note G1-2 resolved)
- Decision: none needed (fixed within scope)

candidate issue: trigger: any gate record or review lap written after brief 8 (its own gate, the closeout); impact: gate records list the files a checker read by absolute path, which contains the home path. 149 of d0001's gate records hold it, so the leak check, once in `checks` at the closeout, may fail the phase merge; evidence: reproduced (in d0001's records); origin: existing limitation; recovery: a fix brief running the rewrite mode on `docs/deliverables/d0002-release-4-open-source/supporting/` — AMC's gate-record writing (stage procedures) — outside this plan's briefs, since those records are written after the last brief — before phase 1 merges

## C3

- Source: writer of phase 1's plan, send-back 1 (plan stage, phase 1, 2026-12-02)
- Where: the merge stage's fix loop for records written after the phase's last brief (merge.md → `## Checks on the phase branch`), and the stage procedures' gate-record and lap-file writing
- Disposition: open; given to the plan's gate checker with send-back 1, with C2
- Disposition update (2026-12-02): fixed within scope in the same section of phase 1's plan; the gate's checker confirmed it settled in round 2 of `supporting/gates/phase-1/plan.md`
- Decision: none needed (fixed within scope)

candidate issue: trigger: the merge stage's fix brief, and the redrafted closeout, write new gate records and review laps after its own whole-repo pass; impact: in principle each fix loop can leave records the leak check flags, so the merge's checks could fail again; evidence: code path (merge.md → `## Checks on the phase branch`, rerun redrafts closeout); origin: existing limitation; recovery: the repo-relative path rule on prompts, then another fix brief — AMC stage procedures (gate-record and lap-file writing) — outside this plan's briefs; the prompts' path rule already prevents it in practice — when the leak check runs in `checks` for every deliverable after this one

## C4

- Source: scout of phase 1's risk report (plan stage, phase 1, 2026-12-02)
- Where: `claude/AGENTS.md` → "Verified tool facts" (the plugin's own guide), not this phase's files
- Disposition: open; an observation outside the work that blocks nothing: put to the owner before the merge approval
- Disposition update (2026-12-03): put to the owner at the merge stage of phase 1: phase 3 adds the sandbox probe to "Verified tool facts" in `claude/AGENTS.md`, through the `/amc:spec` change that adds phase 3
- Decision: `supporting/decisions/20261203T053645Z-merge-phase-1-candidate-c4-phase-3-adds-sandbox-probe.md`

candidate issue: Add the plan's Codex read-only sandbox probe (lists `~/Projects`, reads `~/.config`, cannot write) to the plugin's `claude/AGENTS.md` "Verified tool facts" at closeout.

## C5

- Source: scout of phase 1's risk report (plan stage, phase 1, 2026-12-02)
- Where: phase 1's plan, the tests of the cleanup briefs (3 to 7) and brief 8
- Disposition: open; within this plan's scope, the same as the report's medium answer 2's mitigation, so it goes to the risk mitigations' writer
- Disposition update (2026-12-02): fixed within scope by the risk mitigations (commit `85d939eb`: a `run-time names: not checked` summary fails the cleanup briefs' tests and the whole-repo run even at exit 0); the gate's checker confirmed it in round 3 of `supporting/gates/phase-1/plan.md`
- Decision: none needed (fixed within scope)

candidate issue: Make the cleanup briefs' and brief 8's tests fail on `run-time names: not checked`, not only on a nonzero exit.

## C6

- Source: writer of the fix for review lap 1 on phase 1's plan (plan stage, phase 1, 2026-12-02)
- Where: d0002 leak check, the never-flag rule (plan → `### The leak check`; spec → Constraints)
- Disposition: open; given to the gate's checker to say whether candidate C1's decision (`supporting/decisions/20261201T233339Z-spec-candidate-c1-path-form.md`) covers it
- Disposition update (2026-12-02): the gate's checker (round 4 of `supporting/gates/phase-1/plan.md`) found C1's decision covers the issue but not the disposition (C1's answer did not leave it open), so the owner was asked: left open, on the known issues list
- Decision: `supporting/decisions/20261202T005506Z-plan-phase-1-candidate-c6-leave-open.md`

candidate issue: once brief 9 is done, a new record naming the never-flag project in plain prose is still not flagged by the lasting leak check (CI or this machine); impact: a public commit could name a private project again; evidence: code path (never-flag rule, plan → `### The leak check`); origin: existing limitation; recovery: rerun brief 9's step by hand — d0002 leak check — the owner's never-flag decision keeps prose unflagged — worth fixing when records start being written by contributors outside the owner's session.

## C7

- Source: writer of brief `wave-3/add-the-rewrites-labels-file-and-link-check` (briefs stage, phase 1, 2026-12-02)
- Where: `tools/leak_check.py`, the rewrite's labels step (brief 3)
- Disposition: open; within the phase's own area, so it goes to that brief's gate checker to say whether it is fixed within scope in the brief, or must be put to the owner
- Disposition update (2026-12-02): the brief's gate checker (round 1 of `supporting/gates/phase-1/brief/add-the-rewrites-labels-file-and-link-check.md`) found it inside the plan: a stale `.lock` cannot block a run (the kernel releases an `flock` when its process ends) and concurrent first writes are handled by the `os.link` re-read; what remains, a read-only `~/.config` or an unopenable lock file, is that round's minor note G1-2 (exit 2 naming the labels file's `~/…` path), fixed within scope
- Decision: none needed (fixed within scope, once G1-2 is fixed)

candidate issue: concurrent first writes of the labels file with a stale `.lock` or a read-only `~/.config` — `tools/leak_check.py` labels step (brief 3) — not testable on a synthetic repo without the owner's folder — worth fixing if a wave-4 run reports exit 2 on the labels file; trigger: parallel wave-4 rewrites on a fresh machine; impact: a run exits 2; evidence: unverified; origin: new functionality; recovery: rerun after the first run has written the file.

## C8

- Source: writer of the minor fix of lap 1 on brief `wave-4/clean-the-codex-plugin-records` (briefs stage, phase 1, 2026-12-02)
- Where: the cleanup briefs' `test` (waves 4 and 5), the link comparison added for Codex's lap 1 finding L1-1
- Disposition: open; within the phase's own area, so it goes to that brief's gate checker to say whether it is fixed within scope in the brief, or must be put to the owner
- Disposition update (2026-12-02): the brief's gate checker (round 3 of `supporting/gates/phase-1/brief/clean-the-codex-plugin-records.md`) found it fixable within the brief's scope, without `git diff -M`: compare per file, pairing the renames rule 6 applies. Fixed within scope in the same minor fix of lap 1: every cleanup brief's comparison requires the row's `.md` paths at the base and now to match except the renames the plan expects in the row, each paired with its base path
- Decision: none needed (fixed within scope)

candidate issue: link comparison matches by count, not per link, across renamed files — wave-4/wave-5 cleanup briefs' `test` — pairing renamed files needs `git diff -M`, which fails on heavily rewritten small files — worth fixing if a cleanup ever shows a masked break (existing limitation; code path; recovery: review the diff of the row's links by hand).

## C9

- Source: writer of the minor fix of lap 1 on brief `wave-5/clean-this-deliverables-records-and-check-the-whole-repo` (briefs stage, phase 1, 2026-12-02)
- Where: the cleanup briefs' `test` (waves 4 and 5), the link comparison added for Codex's lap 1 finding L1-1
- Disposition: open; within the phase's own area, so it goes to that brief's gate checker to say whether it is fixed within scope in the brief, or must be put to the owner
- Disposition update (2026-12-02): the brief's gate checker (round 2 of `supporting/gates/phase-1/brief/clean-this-deliverables-records-and-check-the-whole-repo.md`) found it fixed within scope already: the comparison counts `](t)` targets with brief 3's exclusions, which is the plan's definition of a link, so nothing within the plan is missing
- Decision: none needed (fixed within scope)

candidate issue: the link comparison counts links by regex on `](t)` targets only, so reference-style links and HTML `href`s are not compared — the wave-4/wave-5 cleanup briefs' `test` — a fuller parse would diverge from brief 3's definition of a link — worth fixing if brief 3's definition ever widens (existing limitation; code path; recovery: review the diff of the row's links by hand).

## C10

- Source: builder of brief `wave-1/build-the-leak-check` (build stage, phase 1, 2026-12-02), report of commit `db7b894a`
- Where: `tools/leak_check.py`, reading the private list from an explicit `--private-list` path
- Disposition: open; within the brief's own area, so it goes to the brief's gate checker to say whether it is fixed within scope in the brief, or must be put to the owner
- Disposition update (2026-12-02): the brief's gate checker (round 1 of `supporting/gates/phase-1/wave-1/build-the-leak-check.md`) found the code follows the plan, whose `### The leak check` says an absent private list means committed patterns only with no split between the default and an explicit path; an error for a missing explicit path would need a message and exit code the plan does not give, so it is not fixable within the brief's scope and is put to the owner
- Decision: fix it now (the owner's answer, 2026-12-02): an explicit `--private-list FILE` that does not exist or cannot be read is a setup error, exit 2; a missing default path stays committed patterns only. Plan and brief 1 changed (gates `phase-1/plan` round 7, `phase-1/brief/build-the-leak-check` round 4); the fix builder of lap 1 builds it. Decision record: `supporting/decisions/20261202T113423Z-build-phase-1-c10-explicit-private-list-must-exist.md`

candidate issue: an explicit --private-list path that does not exist; the run silently falls back to committed patterns only, so a mistyped path skips the names (the summary still says "not checked (no private list)"); code path; new functionality; recovery is to read the summary line

## C11

- Source: builder of brief `wave-2/add-the-leak-checks-rewrite-mode` (build stage, phase 1, 2026-12-02), report of commit `9b90513a`
- Where: `tools/leak_check.py`, `rewrite()`: collision checks run before any write, but not a check that each file to rename exists on disk
- Disposition: open; within the brief's own area, so it goes to the brief's gate checker to say whether it is fixed within scope in the brief, or must be put to the owner
- Disposition update (2026-12-02): the brief's gate checker (round 1 of `supporting/gates/phase-1/wave-2/add-the-leak-checks-rewrite-mode.md`) found it needs a requirement the brief and plan do not give: brief 2 allows writing per file and gives only the rename collision as a refusal before writing, and the plan's brief-3 sentence ("it computes every new text and rename first") sets "nothing is written" only for a broken link, so it does not cover a source missing from disk; the owner chooses between exit 2 before any write and skipping the file, so it is put to the owner
- Decision: leave it open (the owner's answer, 2026-12-02): no code; no planned run can hit it, as the cleanup briefs run the rewrite in fresh worktrees and delete no file; a line in `docs/KNOWN-ISSUES.md` links the decision. Decision record: `supporting/decisions/20261202T120935Z-build-phase-1-c11-missing-file-left-open.md`

candidate issue: a tracked file that is missing from the working tree but whose path holds a name; git mv fails partway through the writes, so the run stops with exit 2 after some files are already rewritten; code path (rewrite() checks for rename collisions before writing, but not for a source missing from disk); new functionality; recovery is git checkout of the touched files — worth fixing when brief 3 moves to computing every change before writing anything

## C12

- Source: fix builder of lap 1 on brief `wave-2/add-the-leak-checks-rewrite-mode` (build stage, phase 1, 2026-12-02), report of commit `b1d22933`
- Where: `tools/leak_check.py`, `rewrite()`, the `rel` list (L1-1's fix)
- Disposition: open; within the brief's own area, so it goes to the brief's gate checker to say whether it is fixed within scope in the brief, or must be put to the owner. Reach, checked by the session: every `--rewrite` in the wave 3, 4 and 5 briefs passes repo-relative PATHs, and no folder on the repo's own path is a symlink
- Disposition update (2026-12-02): the brief's gate checker (round 2 of `supporting/gates/phase-1/wave-2/add-the-leak-checks-rewrite-mode.md`) found it a separate case, not L1-1 left unfixed: L1-1's trigger (the home prefix turned into a literal `~`) is gone, and a symlinked folder is a different trigger, as `abspath` does not resolve symlinks; the consequence is unverified (git may instead refuse a path outside the repo); so it is put to the owner
- Decision: leave it open (the owner's answer, 2026-12-02): no code; no planned run can hit it; a line in `docs/KNOWN-ISSUES.md` links the decision. Decision record: `supporting/decisions/20261202T121722Z-build-phase-1-c12-symlinked-path-left-open.md`

candidate issue: an absolute PATH that reaches the repo through a symlinked folder, unlike the repo root's own absolute path; L1-1's os.path.relpath then gives a `../` path, the rescan may select nothing and exit 0 while hits remain; unverified; new functionality; pass the repo-relative PATH instead, or resolve both sides with os.path.realpath — tools/leak_check.py rewrite(), the `rel` list — the findings asked for a narrow fix and no run here uses a symlinked absolute PATH — worth fixing when wave 4 or brief 9 passes absolute PATHs

## C13

- Source: fix builder of lap 2 on brief `wave-2/add-the-leak-checks-rewrite-mode` (build stage, phase 1, 2026-12-02), report of commit `7d6e414d`
- Where: `tools/leak_check.py`, `Rewriter.text` and `Rewriter.names`
- Disposition: open; within the brief's own area, so it goes to the brief's gate checker to say whether it is fixed within scope in the brief, or must be put to the owner. Reach, checked by the session: no top-level tracked file or folder of the repo is named after a `~/Projects` folder or a private-list word, so no run on this repo has such a link
- Disposition update (2026-12-02): the brief's gate checker (round 3 of `supporting/gates/phase-1/wave-2/add-the-leak-checks-rewrite-mode.md`) found it a separate case, not L2-1 left unfixed: L2-1 was the first run breaking a link, now fixed; the brief's "second run changes no file and exits 0" follows a first run that ended at exit 0, while here the first run exits 1 with a reported hit; rule 5 relabelling a hand-written relative link was already how the code behaved before the fix; the brief does not say what such a link should become, so it is put to the owner
- Decision: leave it open (the owner's answer, 2026-12-02): no code; no run on this repo can hit it; a line in `docs/KNOWN-ISSUES.md` links the decision. Decision record: `supporting/decisions/20261202T122357Z-build-phase-1-c13-second-run-top-level-link-left-open.md`

candidate issue: trigger: a second --rewrite run on a file whose link to a top-level never-flag file the first run made relative (`../Lantern.md`); impact: the link is no longer absolute, so rule 1 does not match and rule 5 relabels it to `../project-c.md`, breaking the link the first run kept, so the second run is not idempotent here; evidence: code path (Rewriter.text: self.link finds no match, so self.names covers the whole text and the scanner's segment pattern `(?<=/)lantern` matches); origin: new functionality; recovery: unknown (rule 6 does not rename a top-level file, so no relabelled target exists), owner to decide — tools/leak_check.py Rewriter.text / Rewriter.names — outside L2-1's narrow fix, which only asked to keep the targets rule 1 makes — before any wave-4 run repeats --rewrite on a tree that has links to top-level never-flag files

## C14

- Source: builder of brief `wave-3/add-the-rewrites-labels-file-and-link-check` (build stage, phase 1, 2026-12-02), report of commit `ae66217b`
- Where: `tools/leak_check.py`, `link_targets`
- Disposition: open; within the brief's own area, so it goes to the brief's gate checker to say whether it is fixed within scope in the brief, or must be put to the owner. Reach, checked by the session: `git grep` finds no tracked `.md` link whose target has percent-encoding (`](…%XX…)`) or a title (`](t "title")`); the 20 `](…)` matches with a space are code fragments in review records and one placeholder in the phase plan, not links
- Disposition update (2026-12-02): the brief's gate checker (round 1 of `supporting/gates/phase-1/wave-3/add-the-rewrites-labels-file-and-link-check.md`) found it outside the brief's scope: the brief defines a target only as `](t)`; a titled link `](a.md "t")` is cut at the space to `a.md` and still resolves, so only a percent-encoded target such as `](a%20b.md)` would be miscounted; handling either form here would invent behaviour; so it is put to the owner
- Decision: leave it open (the owner's answer, 2026-12-02): no code; no planned run can hit it; a line in `docs/KNOWN-ISSUES.md` links the decision. Decision record: `supporting/decisions/20261202T124734Z-build-phase-1-c14-percent-encoded-link-left-open-scoped.md` (the same answer with its `Scope:` line; the first record, `supporting/decisions/20261202T124700Z-build-phase-1-c14-percent-encoded-link-left-open.md`, lacks it)

candidate issue: link targets with percent-encoding or a title (`](a%20b.md)`, `](a.md "t")`) are read as raw text and cut at whitespace; impact: such a link could be counted as not resolving, so a break goes unseen; evidence: code path; origin: new functionality; recovery: fix the file by hand after the rescan — tools/leak_check.py link_targets — the brief defines targets only as `](t)` — worth fixing when the cleanup briefs meet such links

## C15

- Source: the session, build stage, phase 1, wave 4 gates (2026-12-02)
- Where: `supporting/gates/phase-1/wave-4/clean-the-d0001-records.md`, rounds 1 and 2 (3 lines)
- Disposition: open. The checkers quoted swaps from the session's first swap list, which cut each swap to its changed characters, so the record holds cut-off pieces of the user name and of a project's name. Gate records stay word for word; wave 5's brief rewrites this deliverable's records but matches whole words only, so it will not see a cut-off piece. The swap list now widens each swap to whole words (regenerated before any later round or lap). To be put to the owner with the change to wave 5's brief that the decision `supporting/decisions/20261202T180652Z-build-phase-1-two-word-name-leftovers-scripted-fix-per-brief.md` foresees.
- Disposition update (2026-12-03): fixed within scope. The owner approved the change to wave 5's brief that added class (d), cut-off pieces, naming this candidate (commit `5715bd44`); wave 5's rewrite ran it, passed its gate and review lap 2, merged (`d1ea7afa`), and the whole repo then passed the leak check
- Decision: `supporting/decisions/20261202T183405Z-build-phase-1-wave-5-brief-name-leftover-step.md`

candidate issue: gate records of wave 4 quote cut-off pieces of the user name and of a project's name, which neither the leak check nor wave 5's whole-word rewrite can see — supporting/gates/phase-1/wave-4/clean-the-d0001-records.md — records are kept word for word — before wave 5's brief runs

## C16

- Source: fix builder of brief `wave-4/clean-the-codex-plugin-records` (build stage, phase 1, 2026-12-02), report of commit `59bc25c7`
- Where: `tools/leak_check.py`
- Disposition: decided before it was reported: the owner's answer in `supporting/decisions/20261202T180652Z-build-phase-1-two-word-name-leftovers-scripted-fix-per-brief.md` fixes the leftovers by a script per brief and puts the tool's two-word gap on the backlog; the backlog entry is added once wave 4's backlog brief has merged.

candidate issue: the leak check's rewrite takes one-word names only (the labels file also holds hyphenated names) — tools/leak_check.py — the owner already decided to put it on the backlog (the decision record) — worth fixing before wave 5 or any later rewrite of new records

## C17

- Source: builder of brief `wave-5/clean-this-deliverables-records-and-check-the-whole-repo` (build stage, phase 1, 2026-12-02), report of commit `06f977eb`
- Where: `tools/leak_check.py`, and four lines of d0002's wave-2 records (the gate record of `add-the-leak-checks-rewrite-mode`, line 28; its review laps 1 (lines 52, 60) and 2 (line 47))
- Disposition: open, for the owner. The session's check: L1-3 and G1-1 were fixed in wave 2 (`b1d22933`, resolved at lap 2); the rewrite's home pattern at `tools/leak_check.py:431` now turns `<home>.` into `~.`. The four hits left are not the owner's home path: they are made-up example paths quoted in review text (a synthetic user's home followed by `.`, and the placeholder `user` followed by `.`), which rule 2 does not rewrite and the brief's line 81 forbids hand-editing.
- Disposition update (2026-12-03): fixed within scope. The defect the line describes was fixed in wave 2 (`b1d22933`); the session's probe on 2026-12-03 of the home pattern at `tools/leak_check.py:431` rewrites a home followed by `.`, `-` or `_` at a word's end to `~.`, `~-`, `~_`, and leaves only a longer folder name (another home) as it is. The four hits were made-up example paths, hand-edited by the owner's decision below (`efb379d1`), and the whole repo then passed the leak check
- Decision: none needed for the defect (fixed within scope); the four hand edits: `supporting/decisions/20261202T200815Z-build-phase-1-four-example-path-hand-edits.md`

candidate issue: rewrite mode leaves a home path followed directly by `.`, `-` or `_` unchanged, and the home-path pattern then still flags it — tools/leak_check.py:240-250 — it is already recorded in the review notes (G1-1 and L1-3) — worth fixing before the next phase that runs the rewrite on prose.

## C18

- Source: closeout writer (merge stage, phase 1, 2026-12-03), final message
- Where: AMC's stage procedures (the hand-in, `common/reference/stage-common.md` → "Hand-in"), and every record written after a rewrite
- Disposition: open. The same problem as the hand-in fix the owner's merge decision (`supporting/decisions/20261203T051146Z-merge-phase-1-new-phase-3-for-phase-1-code-quality.md`) left unplaced: its suggested option put it on the backlog; the owner's answer made phase 3 without naming it. To be put to the owner before the merge approval
- Disposition update (2026-12-03): put to the owner at the merge stage of phase 1: phase 3 fixes it (the hand-in gives repo-relative paths and tells subagents to keep paths out of records), through the `/amc:spec` change that adds phase 3
- Decision: `supporting/decisions/20261203T054653Z-merge-phase-1-candidate-c18-phase-3-fixes-hand-in-paths.md`

candidate issue: AMC's hand-in prompts do not yet ask writers for repo-relative paths, so gate records still quote home paths; trigger: any gate, lap or closeout written after a rewrite; impact: the leak check can fail the merge's checks; evidence: code path (candidate C2 and C3 records, and the merge decision's suggested backlog entry); origin: existing limitation; recovery: rerun the rewrite on the new records — AMC stage procedures — a backlog entry is suggested but not yet recorded — worth fixing before the leak check joins `checks` for later deliverables.

## C19

- Source: writer of phase 2's plan draft (plan stage, phase 2, 2026-12-03), final message
- Where: `tools/leak_check.py`, `tracked_files`
- Disposition: open. Phase 2's plan works around it (each brief's test asserts the file count in the leak check's output); the leak check itself is replaced in phase leak-check-rework. To be put to the owner before phase 2's merge approval at the latest
- Disposition update (2026-12-03): put to the owner at the merge stage of phase 2 (the session reproduced it that day: an untracked path gives `0 files, 0 hits`, exit 0): phase 3 covers it. The spec's `## Constraints` → phase leak-check-rework → the grep script's design gains "it never passes silently on a path git does not track: it fails or says so in its output" (gate round 8 of `supporting/gates/spec.md`); no known issue line — decision: `supporting/decisions/20261203T122223Z-merge-phase-2-candidate-c19-phase-3-covers-untracked-paths.md`

candidate issue: trigger: `python3 tools/leak_check.py <path>` on a file git does not track; impact: it prints `0 files, 0 hits` and exits 0, so a brief's test can pass without checking anything; evidence: reproduced; origin: existing limitation; recovery: assert the file count in the output, as phase 2's plan does — tools/leak_check.py, tracked_files — the grep script replaces it in phase leak-check-rework — worth covering there, by the script failing or saying so when a path given is not tracked

## C20

- Source: writer of phase 2's plan draft (plan stage, phase 2, 2026-12-03), final message
- Where: the public repo's GitHub settings (private vulnerability reporting), which phase 2's `SECURITY.md` and code of conduct point to
- Disposition: open. A by-hand GitHub step (spec → Non-goals, Decisions: the GitHub steps are the release's by-hand plan). To be put to the owner before phase 2's merge approval at the latest
- Disposition update (2026-12-03): put to the owner at the merge stage of phase 2: left open until the release's by-hand step turns private vulnerability reporting on for the public repo, before the first push; the session re-checked it that day (`gh api` reports `enabled:false`). Known issue line added to `docs/KNOWN-ISSUES.md` — decision: `supporting/decisions/20261203T122223Z-merge-phase-2-candidate-c20-vulnerability-reporting-open-until-by-hand-step.md`
- Settled (2026-12-05): the release's by-hand step 5 (`docs/supporting/release-4-github-steps.md`) turned private vulnerability reporting on for the new public repo before its first push (`gh api` reports `{"enabled":true}`); its known issues line is removed, by the owner's go-ahead for that step

candidate issue: trigger: someone follows SECURITY.md or the code of conduct on the public repo before private vulnerability reporting is turned on; impact: no private channel to report through; evidence: reproduced (`gh api` reports `enabled:false` on today's repo); origin: new functionality; recovery: turn it on in the repo's Settings → Security — the public repo's GitHub settings — it is a by-hand GitHub step (spec → Non-goals) — worth fixing in the release's by-hand plan, before the first push

## C21

- Source: writer of phase 3's plan draft (plan stage, phase 3, 2026-12-03), final message
- Where: `common/reference/stage-common.md` → `## Hand-in` (the path form for a plugin file outside the home folder)
- Disposition: open. In phase 3's own area (C18's hand-in change): given to the plan's gate checker, to be settled in the plan or put to the owner, before phase 3's merge approval at the latest
- Disposition update (2026-12-03): fixed within scope: the plan's `### C18: the hand-in's path form` gives a file outside both the project and the home folder as the path its task gives it (it holds no home path, so the leak check passes it); gate 2 on phase-3/plan passed (`a2012df0`)

candidate issue: trigger: the plugin is loaded from a folder outside the home folder; impact: the hand-in has no path form for its charter and glossaries, so a subagent may quote an absolute path; evidence: unverified; origin: new functionality; recovery: unknown — `common/reference/stage-common.md` → `## Hand-in` — no planned run loads the plugin from outside the home folder — when the README's clone-anywhere install is used by someone else.

## C22

- Source: writer of phase 3's plan draft (plan stage, phase 3, 2026-12-03), final message
- Where: Claude Code's Bash tool shell (its `grep` and `find`), against `tools/leak-check.sh` under GNU tools
- Disposition: open. Outside AMC's code; given to the plan's gate checker, to be settled in the plan or put to the owner, before phase 3's merge approval at the latest
- Disposition update (2026-12-03): fixed within scope: the plan's `### Each brief's test` has a builder or checker try a pattern by hand under `bash -c` or `/usr/bin/grep`, so the result matches the script's; gate 2 on phase-3/plan passed (`a2012df0`)

candidate issue: trigger: a builder or checker tries a grep or find pattern by hand in the Claude Code Bash tool; impact: there grep runs ugrep and find runs bfs, while the script runs under GNU tools, so hand results can differ; evidence: reproduced (`type grep find`); origin: existing limitation; recovery: run the pattern under `bash -c` or `/usr/bin/grep` — Claude Code's Bash tool shell — it is outside AMC — when a brief's test or a checker's note depends on a pattern checked by hand.

## C23

- Source: writer of phase 3's plan approval brief (plan stage, phase 3, 2026-12-03), final message
- Where: `docs/deliverables/d0002-release-4-open-source/phase-3/plan.md` → `### Facts looked up (2026-12-03)`, F6, and `### C18: the hand-in's path form`
- Disposition: covered within scope, no change: the plan's `### C18: the hand-in's path form` already gives the fallback the candidate names (a file tool that asks for an absolute path gets `pwd`'s output joined in that call only), and F6 was measured on Claude Code 2.1.334, the version this machine's build runs on. Told to the owner in the plan's approval question

candidate issue: the script's hand-in path form rests on F6 (Read accepting a repo-relative path), measured once on Claude Code 2.1.334 — plan.md:42-46 — no brief tests it — worth re-probing at the next Claude Code release; trigger: a later Claude Code refuses relative paths in Read; impact: subagents fall back to joining `pwd` per the plan, a minor change; evidence: unverified beyond one probe; origin: new functionality; recovery: the plan's `pwd` fallback.

## C24

- Source: writers of phase 3's briefs `wave-3/add-the-agents-line-and-the-sandbox-fact` and `wave-1/add-the-grep-leak-check` (briefs stage, phase 3, 2026-12-03), final messages; the same issue, both lines below
- Where: `tools/leak_check.py`, run on a record before its commit during phase 3
- Disposition: fixed within scope: brief 1 (`wave-1/add-the-grep-leak-check`) gives `tools/leak-check.sh` C19's exit 2 for an untracked PATH, and brief 2 (`wave-2/remove-the-python-leak-check`) removes `tools/leak_check.py`. Until brief 1 merges, the session stages each new record before its leak check, so `git ls-files` lists it; the gate of phase 3's six brief drafts did so and the check read 6 files, 0 hits (2026-12-03)

candidate issue: tools/leak_check.py run on an untracked file reports "0 files, 0 hits" and exits 0 — tools/leak_check.py (the check that runs on a new record before its commit) — phase 3 replaces the script, and brief 1's C19 exit 2 for an untracked PATH covers it — worth fixing when the plan's "leak-checked before commit" step is run on uncommitted records with the old script; unverified as to exit code; origin: existing limitation; evidence: reproduced; recovery: stage the file first or grep by hand.

candidate issue: `tools/leak_check.py` run on an untracked path reports "0 files, 0 hits" and exits 0 — `tools/leak_check.py:182-186` — brief 2 removes the file and the new script covers it with exit 2 (C19), so not now — worth fixing only if the Python check stays.

## C25

- Source: writer of phase 3's brief `wave-2/remove-the-python-leak-check` (briefs stage, phase 3, 2026-12-03), final message
- Where: brief 1's new files, `tools/leak-check.sh` and `tools/test_leak_grep.py`, against brief 2's leftover search
- Disposition: open. Given to the gate checker of brief 1 (`phase-3/brief/add-the-grep-leak-check`), to be settled within scope in brief 1: the plan's `### Leftovers and Codex files that stay` lets the leftover search list only `docs/GLOSSARY.md` and records under `docs/deliverables/`, which binds brief 1's new files too
- Disposition update (2026-12-03): fixed within scope: brief 1's Context tells the builder to keep the four removed names out of both new files, and its `test` greps `tools/leak-check.sh` and `tools/test_leak_grep.py` for them; gate 1 on phase-3/brief/add-the-grep-leak-check (`81d872ee`) confirmed it under its check 10

candidate issue: the brief's leftover check fails if brief 1's `tools/leak-check.sh` or `tools/test_leak_grep.py` mention `leak_check.py`, `test_leak_check` or `test_leak_rewrite` in a comment or docstring — tools/leak-check.sh, tools/test_leak_grep.py — not known until brief 1 builds — worth fixing when brief 1 is reviewed; evidence: unverified; origin: new functionality; recovery: reword that comment in brief 1's files (they are not in this brief's `files`).

## C26

- Source: builder of phase 3's brief `wave-1/add-the-grep-leak-check` (build stage, phase 3, 2026-12-03), final report (its `unsettled:` line names the same reading)
- Where: `tools/leak-check.sh` in the brief's worktree, commit `32f21e17`, the joined form (plan `### The grep script (brief 1)`, rule 5: "the name's first letter uppercase as written")
- Disposition: open; put to the user when found (2026-12-03). Facts: 18 of the 41 `~/Projects` folder names not starting with `.` start with an uppercase letter; the whole repo gives 0 hits with the builder's reading
- Disposition update (2026-12-03): fix within scope, by the user's decision (`supporting/decisions/20261203T143654Z-build-phase-3-candidate-c26-joined-name-case.md`): a fresh builder of brief 1 makes the text's own case decide a join on each side, so only a real case change in the text counts

candidate issue: a folder name written with an uppercase first letter and matching the tail of a lowercase word (`Foo` in "barfoo") gives a false hit; the check fails where there is no leak; evidence: code path (tools/leak-check.sh, the `gen` awk's L and R lookarounds); origin: new functionality; recovery: also require the matched text's letter to be uppercase — worth fixing when a real folder name gives a false hit, or when phase 3's review takes it up.

## C27

- Source: fix builder of phase 3's brief `wave-1/add-the-grep-leak-check`, for Codex lap 2's findings (build stage, phase 3, 2026-12-03), final report
- Where: `tools/leak-check.sh` in the brief's worktree, commit `46b91f8d` (the path list: `tr '\0' '\n'` and the `cut` of the `git grep` output)
- Disposition: open; to be put to the user (2026-12-03). Facts: 0 of the repo's 3480 tracked paths hold a newline; the script is at its 80-line cap; such a path now gives "the scan failed" (exit 2), not a silent pass
- Disposition update (2026-12-03): left open by the user's decision (`docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261203T151102Z-build-phase-3-candidate-c27-newline-path.md`; scoped record `docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261203T151136Z-build-phase-3-candidate-c27-newline-path-scoped.md`); known issues line added to `docs/KNOWN-ISSUES.md`

candidate issue: a tracked path holding a newline; it breaks the one-path-per-line list and now gives "the scan failed" rather than hits; code path (tr '\0' '\n' and cut of the git grep output); existing limitation; recovery: rename the path — worth fixing when a tracked path with a newline appears

## C28

- Source: writer of phase 3's closeout (merge stage, phase 3, 2026-12-05), final message
- Where: `docs/GLOSSARY.md`, entries `leak check`, `rewrite mode` and `labels file`
- Disposition: open; an observation outside the work that blocks nothing: to be put to the user before phase 3's merge approval

candidate issue: `docs/GLOSSARY.md` entries `leak check`, `rewrite mode` and `labels file` still describe the Python check and rewrite mode as live until phase 3 merges — `docs/GLOSSARY.md` — the wording is correct until the merge, so not now — worth fixing at the phase 3 merge, when `tools/leak_check.py` is gone. Evidence: code path; origin: new functionality; trigger: reading the glossary after the merge; impact: stale definitions; recovery: reword the entries.
- Disposition update (2026-12-05): fix within scope, by the user's decision (`docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261205T114724Z-merge-phase-3-candidate-c28-glossary-wording.md`): a fresh writer rewords the `leak check` and `hand-in` entries of `docs/GLOSSARY.md` to describe the merged state, as a small correction; `rewrite mode` and `labels file` already read correctly after the merge
- Fixed (2026-12-05): small correction `f9f1c0fa` (`merge phase 3: small correction: glossary hand-in and leak check describe the merged state`), gate round 9 on `spec` passed with no notes (`f1ea81e7`)
