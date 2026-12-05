---
type: log
summary: Pre-review gate of phase-2/wave-1/remove-rule-citations-from-the-guides: each round's checker notes, word for word (RULE-11).
---

# Gate: phase-2/wave-1/remove-rule-citations-from-the-guides

## Round 1 (full, incomplete)

- Checked: `ed34f09a`
- Send-backs: 0 of 2, revision: draft
- Missing: AGENTS.md, CLAUDE.md, claude/AGENTS.md (on its `read:` line, but by its own reply read "only through the diff and `grep` over their text", not in full as `Must read:` requires)
- Before the round: the builder's commit is `7710b0f4`. The brief's `test`, as it was approved, exited 1 there and on the phase branch before the change (`unittest discover -t .` refuses `claude/tests` and `common/tests`; `supporting/issue-candidates.md`, C17). The field was corrected as a RULE-16 small correction (`4666ba71`) and rechecked in round 4 of the brief's own gate (`supporting/gates/phase-2/brief/remove-rule-citations-from-the-guides.md`). The phase branch was then merged into the worktree (`ed34f09a`, "merge phase 2 before the gate"), which brought in the corrected brief, the records and the three other wave 1 briefs' merged changes, so the gate reads the brief as it now stands and the diff holds only this brief's change.
- Commands (orchestrator, in the worktree at `ed34f09a`, all pass): the brief's `test`, as corrected (64 and 156 tests; the leftover grep finds nothing); `python3 -m unittest discover -s common/tests` (156 tests); `python3 -m unittest discover -s claude/tests` (64 tests); `python3 -m unittest discover -s tools` (32 tests); `claude plugin validate claude` (passed with warnings, exit 0); `python3 tools/backlog.py check` (61 entries, 0 errors); `amc_check.py diff <brief> --base amc/d0001/phase-2 --repo <worktree>` (ok). The suites ran with `TMPDIR` under `~/Projects/amc-probes/`, removed after.
- The paths in the reply below are relative to the change's worktree, `.git/amc-worktrees/d0001/phase-2-remove-rule-citations-from-the-guides`, as the checker's task named them.
- Disposition (orchestrator, 2026-11-23): incomplete. The reply raises no note, but says the three changed guides were not read in full, so the round does not stand. Round 2 runs as `full` with a fresh checker, without asking.

I found no defects in this change. I checked the diff against the brief and `common/CHARTER.md`, and each removed id was either deleted or replaced by words that keep its meaning. I did not read the three guides in full: I read them only through the diff and `grep` over their text.

- **Leftovers:** `git grep RULE` over the three guides now returns only the two `AGENTS.md` bullets at lines 177-178 that the brief says to keep.
- **New sentence:** "tried on" appears once, at `AGENTS.md:52`. It matches the last sentence of charter RULE-25.
- **Replacements:** the wording for RULE-3 and RULE-24 matches what those rules say. The ids for RULE-35 and the others, whose meaning the surrounding text already carries, were dropped without loss.
- **Heading lists:** the dropped `(RULE-…)` lists leave the heading text unchanged, so section keys still resolve.
- **Markers:** the `AMC:START` and `AMC:END` markers and the `AMC:DELIVERABLE` block are untouched.

read: docs/deliverables/d0001-release-3-cleanup/phase-2/wave-1/remove-rule-citations-from-the-guides.md, docs/deliverables/d0001-release-3-cleanup/spec.md, common/CHARTER.md, ~/Projects/amc/docs/GLOSSARY.md, diff, AGENTS.md, CLAUDE.md, claude/AGENTS.md

pass

## Round 2 (full)

- Checked: `ed34f09a`
- Send-backs: 0 of 2, revision: draft
- Commands: round 1's, at the same `ed34f09a`, all pass; the worktree is unchanged since.
- A fresh checker, told that round 1 was incomplete and to read every `Must read:` file whole, the three guides included. Round 1 left no open notes to settle. Its `read:` line holds every path of the task's `Must read:`, and its reply says it read the three guides in full.
- Disposition (orchestrator, 2026-11-23): no note; the gate passes.

read: docs/deliverables/d0001-release-3-cleanup/phase-2/wave-1/remove-rule-citations-from-the-guides.md, docs/deliverables/d0001-release-3-cleanup/spec.md, common/CHARTER.md, ~/Projects/amc/docs/GLOSSARY.md, diff, AGENTS.md, CLAUDE.md, claude/AGENTS.md

I read the three guides in full. My reading found nothing that needs a note.

- Ids removed: every id and every `(RULE-…)` heading list is gone from the three guides. The only `RULE` text left is the two `AGENTS.md` bullets under "Touches are section keys" (lines 177-178), which the brief says to keep unchanged.
- Words that replace an id:
  - "the charter's reviewer rule" matches RULE-3.
  - "the proposals rule" matches RULE-24.
  - "AMC's own rule that the repo says how it is built" matches RULE-35.
  - "a fix brief for a regression in `common/`" reads correctly without RULE-16.
- Citation promise and bullet: the promise is gone from `AGENTS.md` and `claude/AGENTS.md`. The `claude/AGENTS.md` bullet requiring a RULE id is deleted. "The addendum, `claude/CHARTER.md`, adds no rule." stays as its own bullet.
- Kept text:
  - "Each release is tried on other projects." appears once, at `AGENTS.md:52`.
  - Both `AMC:START` and `AMC:END` markers and the `AMC:DELIVERABLE` block are untouched.
  - The "Clear" pointer at `claude/AGENTS.md:198` is kept.
  - The numbered-run evidence notes are kept, as the spec says.
- Forbidden words: `claude/AGENTS.md` holds none of the words the `ReviewLap` test forbids.
- Contradictions: none. Nothing left in the three guides refers to a rule citation or a RULE id. The "(RULE-…) list" wording in the kept Touches bullet at `AGENTS.md:177` is the brief's deliberate exception.

pass
