---
type: log
summary: Pre-review gate of phase-1/plan: each round's checker notes, word for word.
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft

read: docs/deliverables/d0003-public-ci-and-marketplace/phase-1/plan.md, docs/GLOSSARY.md, docs/deliverables/d0003-public-ci-and-marketplace/spec.md, docs/PROPOSALS.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md

I also read the phase-1 spec-change file and searched code and tests with `git grep` for the two extra checks.

Check 1 (rows' files hold the pinning tests): I found no uncovered test.
- Row 1: `claude/tests/test_usage.py`, the deleted `test_amc_statusline.py` and `common/tests/test_amc_check.py:82` are all listed. The `_epoch` pin at `test_usage.py:385-390` is named.
- Rows 2 and 6: `claude/tests/test_host_layer.py` is listed in both.
- Rows 3, 7 and 8: only `common/tests/test_common_layer.py` pins their texts, and it is listed.
- Row 5: the pinning tests are in `common/tests/test_amc_check.py` and `tools/test_backlog.py`, both listed.

Check 2 (no work for the session, nothing left to the user that an agent could look up): one failure, G1-1 below.

Waves are sound: no two briefs in one wave share a file, and every later-wave brief names its dependency. The plan is 232 lines against the 300-line cap, the table has the required columns, `ui: yes` is justified by the progress page change, and the spec-change file is the only route used for the glossary change.

notes:
G1-1 [blocking] docs/deliverables/d0003-public-ci-and-marketplace/phase-1/plan.md:189-191 — Trigger: the `### Open` section keeps the designer writing its Artifact files under `/tmp` (`claude/agents/amc-designer.md:52-55`, `claude/reference/host-claude.md` → "Scratch"), and it says "the spec does not settle it". The spec does settle it. `## Constraints` and `### Run boundaries` say "nothing under `/tmp`, Claude Code's scratchpad included (intake Q8, Q9)", with no designer exception, and the spec's `agent-rules` phase line covers the run boundary. The existing test `claude/tests/test_host_layer.py:288-294` allows the exception only because of the old "small-claude-items" plan. Consequence: the phase ends with a spec constraint knowingly unmet and nothing assigned to resolve it, so the briefs stage cannot act on it. Evidence: code path (the designer file, the host file's Scratch section, the test). Origin: new in this work. — Change: either add a row or extend row 3 so the designer too writes nothing under `/tmp`, or record the exception as a needed change to the spec in `docs/deliverables/d0003-public-ci-and-marketplace/supporting/phase-1-spec-change.md`. If neither is possible, say why and name who decides. Remove the "the spec does not settle it" claim in either case.

G1-2 [minor] docs/deliverables/d0003-public-ci-and-marketplace/phase-1/plan.md:49-54 and :75-78 — Row 1's notice reads `~/.claude/settings.json` (and its text names `~/.claude/amc-usage.json`), but the reads-outside-the-project list in `### Decisions the spec left to this plan` (carried into row 3's `## Run boundary` text) does not include that file. Row 3's test would assert a reads list that row 1's text then contradicts. The notice's trigger is also unplaced: "one notice per run" names no step in `host-claude.md` → "Usage" or setup. Evidence: code path (the plan's own text). Origin: new in this work. — Change: add the `~/.claude/settings.json` read (only for that notice) to the reads list, and say at which step the notice is given.

G1-3 [minor] docs/deliverables/d0003-public-ci-and-marketplace/phase-1/plan.md:79-80 — Row 1 edits `common/reference/session.md:59-60` but not `:78`. In the "Setup" step list, line 78 reads "Usage: set up what the usage gate reads, as `<host>` → "Usage" says". After row 1, the Claude "Usage" section sets up nothing. Evidence: code path (`common/reference/session.md:59,78`). Origin: new in this work. — Change: have row 1 also reword `:78`, or say why it stays (the Codex edition's "Usage" may still set something up).

G1-4 [minor] docs/deliverables/d0003-public-ci-and-marketplace/phase-1/plan.md:23-32, :63-120, :156-157, :189-191 — Several citations into other documents use line numbers with no section heading, which breaks the citation rule. Examples: `AGENTS.md:145-147`, `claude/AGENTS.md:36`, `common/reference/session.md:59-60`, `docs/KNOWN-ISSUES.md:14`, `CLAUDE.md:23`, `docs/BACKLOG.md:153, :1375, :1380`, `claude/CHARTER.md:39`, `claude/agents/amc-designer.md:52-55` and `claude/reference/host-claude.md:21-29`. Some rows pair a heading with lines, but these do not. Evidence: code path (the plan text). Origin: new in this work. — Change: cite each document section by its heading (for example `AGENTS.md` → the "Run every suite" paragraph under its commands section, or the entry's id for `docs/BACKLOG.md` and `docs/KNOWN-ISSUES.md`). Line numbers may stay only for source code.

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 1 of 2, revision: draft

All four notes are resolved and I found no new note.

- G1-1 [blocking] resolved. The plan's `### Open` no longer says the spec leaves the designer's `/tmp` writes unsettled. It now records the exception as spec-change `## Change 2` (the `## Constraints` bullet) and `## Change 3` (the `### Run boundaries` bullet), and row 3's `## Run boundary` text names it. Both changes exist in the spec-change file and match the spec's current wording at those two places. The plan also says who decides: the user, at plan approval, with a fallback row if refused. The existing pin at `test_host_layer.py:285-294` is kept ("the `/tmp` line stays").
- G1-2 [minor] resolved. The reads list now includes `~/.claude/settings.json`, its `statusLine` key only, for row 1's notice. Row 1 places the notice at `common/reference/session.md` → "Setup" step 3, once per run. That step exists and is where "Usage" is set up.
- G1-3 [minor] resolved. Row 1 now keeps "Project setup" step 2 unchanged and says why: Codex's "Usage" still sets up its sidecar. The plan's Lookups cite the Codex host file's "Usage" for this. Row 1 also drops the moved-script clause from "Setup" step 3, as it did before.
- G1-4 [minor] resolved. A grep of the plan for `.md:<line>` citations finds none left. Each one the note named is now cited by section heading or entry id. Line numbers remain only for source and test code.

The fix breaks nothing it touched.

read: diff

## Round 3 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: risk mitigations

Round 3 recheck of `phase-1/plan`. Only the diff against 2c442fe was read, plus the targeted `git grep` checks you asked for.

Question 5, the split, is applied as the report states it:
- Row 1 keeps amc_host.py, the statusline script and its test, test_usage.py, defaults.json and test_amc_check.py:82. Row 9 (wave 2) takes host-claude.md, claude/AGENTS.md, claude/GLOSSARY.md, session.md, CLAUDE.md and KNOWN-ISSUES.md.
- Row 9's test is a `python3 -c` check that fails before the change.
- The `default_spawn_pct` line in host-claude.md (line 123) is now named in row 9.

Rules for the split:
- **Wave 1 and wave 2:** no file is shared. Row 9's files do not overlap any other wave-2 row, and root `AGENTS.md` is a different file from `claude/AGENTS.md`.
- **Order:** row 9 sits after row 1, in wave 2.
- **Existing tests:** a `git grep` over claude/tests, common/tests and tools finds no test pinning row 9's lines.
  - test_host_layer.py:243 only checks `claude/GLOSSARY.md` and `claude/AGENTS.md` for the removed Codex-review names.
  - test_common_layer.py:17-23 is respected by "naming no `.claude/` path".
- **Names:** every file naming the removed items is listed across rows 1 and 9. These are `amc_statusline`, `amc-usage.json`, `AMC_CLAUDE_USAGE`, `default_spawn_pct`, "status line" and the B38 entry.
- **Cross-references:** "Lines that stay", the summary ("9 briefs"), the reads line ("row 9's notice"), the Waves section and the closing table all match the rows.
- **Length:** 279 lines, within 300.

Question 2: row 8's test now asserts the `gh issue create` line and its failure path as text only, and no test runs `gh`. The unrun probe is recorded in the lookups and the Open section, with the reason (no Artifact tool, and a probe publishes). The docs page was read, and the Open section records what it says and what it leaves out.

One new note:

G3-1 [minor] docs/deliverables/d0003-public-ci-and-marketplace/phase-1/plan.md (Open section, the designer-files paragraph) — The plan says the exception "stands on the reads until a session with the Artifact tool probes both". That leaves the probe to an unnamed later session, which is what the task says not to do. Trigger: the user is asked at approval to accept the exception while the fact stays unprobed. Consequence: the user gets an open fact with no owner. Evidence: code path, the diff's added sentence; origin: new in this revision. — Change the sentence so it says who settles the fact and when. For example, say it is settled by the first run that has the Artifact tool, or state plainly that it stays a documented, unprobed fact the user accepts at approval. Do not leave it as work for a later session.

notes:
G3-1 [minor] docs/deliverables/d0003-public-ci-and-marketplace/phase-1/plan.md (Open section, the designer-files paragraph) — "until a session with the Artifact tool probes both" assigns the probe to an unnamed session and leaves the user an open fact — name who settles it and when, or state it stays documented and unprobed for the user to accept at approval.

## Round 4 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: fix of lap 1

All open items are resolved and the fix adds no new note. I read only the diff and the evidence you named, plus merge.md's headings, the GLOSSARY lines for "leftover check", and a git grep of the tests for designer pins.

- L1-1 [blocking] resolved. The plan no longer carries Changes 2–3 or the `/tmp` exception.
  - Row 3 now says nothing under `/tmp`, the host's scratch folder included.
  - New row 10, designer-files-in-project, keeps the designer's files in a project folder (`<check> temp --label design`). It bars writing under `/tmp`, the scratchpad included.
  - A call that asks the user ends with `unavailable: …`, which intake records.
  - This agrees with the spec's goal and the GLOSSARY's run-boundary definition.
  - The Artifact behaviour is still unprobed, but `### Lookups` says why: no session or agent of this run has the tool.
  - `### Open` hands the open fact to the user at approval.
  - Intake's stray check already skips the git-ignored `<check> temp` folder (`_dirty`, common/scripts/amc_check.py:374-389).
- L1-2 [blocking] resolved. test-temp-folder-in-project is now alone in wave 1. claude-usage-windows-unknown moves to wave 2, so the two briefs that touch `test_amc_check.py` are in different waves.
- L1-3 [blocking] resolved. The outside-read list now allows the leak check's private list and project folder names, read only by that check, citing the GLOSSARY entries "leak check" and "private list".
- L1-4 [blocking] resolved. The issue route now sits between "Closeout" and "Checks on the phase branch", both of which exist in merge.md. "Checks on the phase branch" gains a rerun line: a commit after every check passed runs them all again before "Approval". The brief's test asserts the heading order and the rerun line. The work after "Merge" only files issues and makes one commit on main, so it is not the approved tree.
- L1-5 [minor] resolved. The leftover check now covers `common claude codex tools docs AGENTS.md CLAUDE.md`. `### Lines that stay` lists the intended surviving codex/ lines (`codex/defaults.json:22-25`, `codex/scripts/amc_usage.py:334-340`).
- G3-1 [minor] resolved. `### Open` now says the behaviour stays documented and unprobed for the user to accept at approval, and that nobody in this run can probe it first.

Touched-boundary checks, all clean:
- **Shared files:** no brief shares a file with another brief in its wave (waves 2, 3 and 4 checked file by file).
- **Ordering:** every brief that needs another file comes after the brief that changes it. designer-files-in-project is in wave 4, after agents-follow-conventions (`test_host_layer.py`) and claude-usage-windows-text (host-claude.md).
- **Pinning tests:** row 10 lists the existing designer pins (`test_host_layer.py:125-130`, `:193-204`, `:271-294`) and states the C6 docstring change. The phrase "the scratchpad directory Claude Code names" that the tests at lines 289–294 require survives in row 10's wording. My git grep found no other test that pins the designer.
- **Closing table:** it matches the rows, with 10 briefs in 4 waves, and the summary says the same.
- **Length:** the plan is exactly 300 lines, so it is within the limit.
- **Session work:** the plan assigns none to the session.

pass

## Round 5 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: minor fix of lap 2

Recheck of round 5: no new note, and no note is open. The plan is at 300 lines (`wc -l`).

**Fixes**
- **C2 / row 11, codex-brief-step:** it does what the candidate asks, and it fits the spec.
  - Row 11 adds a step to `common/reference/stages/briefs.md` → "Draft", plus "Inputs" step 2, which writes the brief when it is missing.
  - The Codex brief is `<deliverable-root>/phase-<N>/codex-brief.md`, outside the table, as the spec's `## Constraints` says.
  - Phase 1's `### Codex brief` section already exists, and row 4 now adds "Codex brief" to `common/GLOSSARY.md`. `docs/GLOSSARY.md` already has it.
  - `git grep` finds no test pinning `briefs.md`. The only hit is a prose pointer in `merge.md:61`. The tests that read stage files read `build.md` only, in `claude/tests/test_host_layer.py:171`. The pinning-test search covered the codex suite and the `tools` suite, and found nothing there either.
- **C3 / row 8, issue-route-at-merge:** it does what the candidate asks.
  - After the one commit on main, every `checks` command runs again. A failure asks the user, as a blocker.
  - The row's test asserts both rerun lines: the phase-branch rerun, and `checks` on main after that commit.
  - The failure path "that note stays" is still asserted.
  - The spec's `## Checks` lists six commands, and all of them are `checks`.

**Tightening:** I compared every removed and added line, and found only rewrapping and shorter wording. Nothing was dropped.
- Row 1: all of the line numbers, the keys, the proving test and the pins are kept.
- Rows 3, 6, 7, 9 and 10: all of the files, tests and pins are kept. "No existing test pins these lines" became "pins them", with the same meaning.
- Lookups, Decisions, "Lines that stay", `### Codex brief` and the RULE-30 wording: every fact and lookup is kept. The "scratch" and "scout runs nothing" rewordings keep the B16 date and the question 5 reference.

**Plan rules**
- **Waves and files:** `codex-brief-step` is in wave 3. Its only file, `briefs.md`, appears in no other row. It runs after `plugin-glossary-terms` in wave 2, which owns `common/GLOSSARY.md`. The Wave 3 text lists this dependency.
- **Counts:** the summary says 11 briefs in 4 waves plus a Codex brief, and the closing table has 11 rows matching the rows.
- **Session work:** no work is assigned to the session.

**The two open points**
- **The Codex brief and the gate, review and approval:** the briefs stage's gate, review laps and approval run on table briefs only, so the Codex brief is not gated or approved with the set.
  - The spec's `## Constraints` and `## Decisions` ask only that the brief be written beside the briefs, outside the table.
  - The next stage can still act. Row 11's builder has a clear step to write, and the build stage builds table briefs only.
  - This is not blocking. It is a design choice the spec leaves open.
- **A phase with no Codex half:** row 11 says "from the plan's `### Codex brief` when present", and the spec gives every phase a Codex brief. It is not blocking: the builder can act, and a phase with no Codex half yields only a brief the writer judges empty.

read: docs/deliverables/d0003-public-ci-and-marketplace/phase-1/plan.md (diff output, plus its Waves and Briefs sections), common/reference/stages/briefs.md, docs/deliverables/d0003-public-ci-and-marketplace/spec.md (grep), docs/GLOSSARY.md (grep), diff

pass

## Round 6 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: risk mitigations

Recheck of `phase-1/plan` against `5dce98c`. I read the whole diff and the plan's reads-outside list and rows 3, 5 and 6. I also read the risks Mitigation line for section 4, the spec's run-boundary text, and the glossary entries for "other project" and "run boundary". `ls` and `--version` confirm `~/Projects/amc-probes/git-2.56.1-build/install/bin/git` exists and reports 2.56.1.

1. Mitigation applied as brief work: yes.
   - Row 5's proving test, in the builder's report, runs on git 2.43.0 and then with `PATH` led by the 2.56.1 build, and must pass on both.
   - The new asserts are limited to `GIT_CEILING_DIRECTORIES` and `git check-ignore`, on a fresh repo and with no message-text asserts.
   - `### Open` adds the CI 2.1.333 against 2.1.337 gap and says the first CI run after the owner's push confirms row 5's git 2.56.1 run.
   - Nothing is left to the session or the user, and the path is given by the plan, so nothing needs looking up.
   - One difference from the risk report: it says to record the result with the phase's merge evidence. The plan records it in the builder's report, which is acceptable.

2. Run boundary on the local build: the plan's own text gives the builder an unclear answer. See G6-1.
   - The spec's reads limit is "other repos on the machine"; `amc-probes` is not an other project, so the spec is not broken.
   - Row 6 allows a builder to read "the files the task gives". The brief names the path, so the builder arguably may run it.
   - The reads-outside list in `### Lookups` and row 3's `## Run boundary` do not name a tool build in `amc-probes`.
   - Row 3's "Hand-in" names "everything outside the project the section does not allow as not to be read", so the section as written would forbid this read.
   - Writes stay in the project: `TMPDIR` is still the test temp folder.

3. Tightening dropped nothing:
   - I compared every removed and added line. The stale-text list, the Artifacts documentation lookup, the test_common_layer lookup, row 10, the RULE-28 quote, and the User interface bullet keep all their facts, citations and tests.
   - Row 8 keeps its order: after "Closeout", before "Checks on the phase branch", with the rerun rule and the `merge`-in-`stops` condition. It loses only the clause "so its commits on the phase branch precede the checks". That is a rationale and the order itself is stated.
   - "Documented, not probed" is shortened, but `### Open` still says "Only documented".

4. Plan rules:
   - The plan is exactly 300 lines.
   - The briefs table is unchanged and still matches the rows.
   - The waves are unchanged and no brief shares a file within a wave. Row 5 is alone in wave 1.

notes:
G6-1 [minor] docs/deliverables/d0003-public-ci-and-marketplace/phase-1/plan.md:59-70 and row 3 (line 97) — Problem: the reads-outside list, which becomes the `## Run boundary` reads list, does not name running a program from `~/Projects/amc-probes`. Row 3's "Hand-in" forbids unnamed outside reads, while row 6 permits "the files the task gives". The builder, the gate and the merge cannot tell whether running the 2.56.1 git is allowed. Evidence: code path (rows 3, 5, 6). Origin: new in this work. — Change: add to the reads list "a tool build the plan's proving test names, outside the project, in `~/Projects/amc-probes` (row 5's git 2.56.1)", and say the brief gives that path.

## Round 7 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: minor fix of lap 2

G6-1 [minor] resolved

- Reads list: it now names "a tool build the plan names for a proving test, run only by that test's brief from the path it gives, writing only in the test temp folder (row 5's git 2.56.1)". It carries no machine path, so the `## Run boundary` text stays free of one.
- Row run-boundary-procedures: it says the section's reads list includes the tool build as "a tool build the plan names for a proving test", with no machine path. "Hand-in" now forbids unnamed outside files "to be read or run", so the allowed run is distinguishable from a forbidden one.
- Row test-temp-folder-in-project: it gives `~/Projects/amc-probes/git-2.56.1-build/install/bin` as the path the brief supplies. It also adds "writes only in `$T`", which matches the reads-list condition.
- Row agents-follow-conventions: it now says the builder, writer and scout "read or run nothing outside the project but the files and tool build the task gives…". So the builder may run the 2.56.1 git when its task gives the path. The scout is unchanged: it runs no suite or build.
- Agreement: the reads list and rows 3, 5 and 6 agree. The builder, the gate and the merge can now tell the run is allowed.
- Dropped facts: the diff drops no fact, row, file, test or lookup.
  - The RULE-28 quote is shortened to "loses 'three'", with the same meaning.
  - The `--root <worktree>` command, the `Resembles:` line, the Test assert list and the pins are all kept.
  - Row 5's "the two gits" still resolves, because 2.43.0 and 2.56.1 are named in the same row.
- Length: the plan is exactly 300 lines, within the limit.
- Table and summary: the diff did not touch them. I did not re-read the plan's table or summary, so I did not check them against the rows.
- Glossary: there is no diff in `docs/GLOSSARY.md`.

I found no new note.

pass

## Round 8 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: fix of lap 3

Round 8 recheck: L3-1 is resolved and I raised no new note. This is from reading the diff alone; I did not open the spec, so I did not check the fix against `### Run boundaries` or `## Checks`.

**L3-1 resolved.** The fix names installed tools as permitted in each of the three places where the old wording barred them.
- **Reads list:** it now has a "Runs: installed tools as usual" clause.
- **Row test-temp-folder-in-project:** "Hand-in" now says only installed tools and what the section allows are read or run outside the project. The row still has "agents, scripts and tests write stays in the project".
- **Row agents-follow-conventions:** builder, writer and scout may read or run installed tools, the files and tool build the task gives, and the user's own instruction files. Reads of outside-project data stay restricted.

**Consistency across the three rows.**
- Rows run-boundary-procedures, agents-follow-conventions and test-temp-folder-in-project agree on the reads list.
- Row test-temp-folder-in-project now says "the reads list and what runs above", which matches the new "Runs:" clause.
- The git 2.56.1 build stays allowed only to its proving test's brief, writing only in the test temp folder. Its path appears nowhere in the diff, and no machine path was added.
- Writes stay inside the project: `TMPDIR` is still the test temp folder and `/tmp` is still barred.
- The first hunk is a pure rewrap. No fact, row, file, test or lookup was dropped, and `docs/GLOSSARY.md` has no diff.
- The plan is exactly 300 lines, which is within the limit.

read: diff

pass

## Round 9 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: small correction
- Commands before the checker: `frontmatter` ok, `caps` ok (300 lines); the spec has no `doc_checks`

I checked the plan's side of L1-2 against the diff. Row 1 pins test_usage.py and row 2 pins test_host_layer.py:142, which asserts both Claude labels gone. The new sentence in `### Lines that stay` exempts those literals from the leftover check:
- `AMC_CLAUDE_USAGE`, `amc-usage.json` and `amc_statusline.py` in row 1's claude/tests/test_usage.py;
- the Claude meter labels in row 2's claude/tests/test_host_layer.py.

That covers every required negative literal that the plan's own rows demand. The briefs' leftover-check exceptions are being fixed in parallel; I did not check them.

The reflow dropped and reworded nothing. The `### Lookups` bullets and the `### Open` paragraphs are joined with their words unchanged, apart from the line breaks. The meaning is kept, since a small correction is allowed to keep it, and the plan stays at 300 lines.

One thing to watch for row 2, with no effect on this verdict. Its brief also asserts the keys `claude_five_hour` and `claude_weekly` absent, and the plan's sentence names only the labels. Bringing the brief's test back to the row's two labels, as its fix writer is told, is what closes it. If the keys stay in the test, the brief's own exception list would need them.

L1-2 is resolved on the plan's side.

pass
