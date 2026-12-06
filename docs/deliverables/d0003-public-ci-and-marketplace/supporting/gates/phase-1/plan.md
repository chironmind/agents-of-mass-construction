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
