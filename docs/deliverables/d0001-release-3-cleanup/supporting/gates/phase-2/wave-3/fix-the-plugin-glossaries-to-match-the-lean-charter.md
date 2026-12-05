---
type: log
summary: Pre-review gate of phase-2/wave-3/fix-the-plugin-glossaries-to-match-the-lean-charter: each round's checker notes, word for word (RULE-11).
---

# Gate: phase-2/wave-3/fix-the-plugin-glossaries-to-match-the-lean-charter

## Round 1 (full)

- Checked: `bb687c3c`
- Send-backs: 0 of 2, revision: draft
- Commands (orchestrator, in the worktree at `bb687c3c`, all pass): the brief's `test`, exactly as written (64 tests, OK; the grep finds nothing); `python3 -m unittest discover -s common/tests` (156 tests, OK); `python3 -m unittest discover -s claude/tests` (64 tests, OK); `python3 -m unittest discover -s tools` (32 tests, OK); `claude plugin validate claude` (passed with warnings, exit 0); `python3 tools/backlog.py check` (61 entries, 0 errors); `amc_check.py diff <brief> --base amc/d0001/phase-2` (ok).
- The paths in the reply below are absolute paths in the change's worktree. Its `read:` line holds every path of the task's `Must read:`.
- Disposition (orchestrator, 2026-11-24): G1-1 is minor and is fixed now, by the owner's standing word that every minor finding on this deliverable's own changes is fixed (`docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md`). It goes to a fresh builder in the same worktree, word for word, then round 2 as a recheck. The path wording the checker could not check (closeout, decision record, handoff note, candidate issue) was checked by the orchestrator against `common/reference/session.md` → "Setup" (lines 20-36: `<deliverable-root>` is `docs/deliverables/<id>-<slug>`; project-wide decisions use `docs/supporting/project-decisions/`; `docs/supporting/handoff.md` is the project entry pointer) and against `amc_check.py context`'s paths (`supporting/issue-candidates.md`, `supporting/handoff.md` and `supporting/decisions` under the deliverable's folder): the rows at `common/GLOSSARY.md` lines 12, 18, 20 and 27 match. The builder's `unsettled:` line on the outcome row (C18 in `supporting/issue-candidates.md`) is covered by the checker's reading of the deferral rows, outcome included, against the charter.

One minor note. The rest of the diff matches the approved charter, checked row by row. The deferral rows, reviewer, reviewer session, progress, the Claude glossary rows and Deliverable context all agree with it. No rule id or "demo project" row remains. The six forbidden review-route words are absent from `claude/GLOSSARY.md`.

I could not check the new path wording for closeout, decision record (including `docs/supporting/project-decisions/`), handoff note (including "`docs/supporting/handoff.md` points to the active one") and candidate issue (`supporting/issue-candidates.md` in the deliverable's folder) against `common/reference/session.md` → "Setup". It is outside Must read.

read: ~/Projects/amc/.git/amc-worktrees/d0001/phase-2-fix-the-plugin-glossaries-to-match-the-lean-charter/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-3/fix-the-plugin-glossaries-to-match-the-lean-charter.md, ~/Projects/amc/.git/amc-worktrees/d0001/phase-2-fix-the-plugin-glossaries-to-match-the-lean-charter/docs/deliverables/d0001-release-3-cleanup/phase-2/plan.md, ~/Projects/amc/.git/amc-worktrees/d0001/phase-2-fix-the-plugin-glossaries-to-match-the-lean-charter/docs/deliverables/d0001-release-3-cleanup/spec.md, ~/Projects/amc/.git/amc-worktrees/d0001/phase-2-fix-the-plugin-glossaries-to-match-the-lean-charter/common/CHARTER.md, ~/Projects/amc/.git/amc-worktrees/d0001/phase-2-fix-the-plugin-glossaries-to-match-the-lean-charter/claude/CHARTER.md, ~/Projects/amc/.git/amc-worktrees/d0001/phase-2-fix-the-plugin-glossaries-to-match-the-lean-charter/common/defaults.json, ~/Projects/amc/.git/amc-worktrees/d0001/phase-2-fix-the-plugin-glossaries-to-match-the-lean-charter/docs/GLOSSARY.md, diff, ~/Projects/amc/.git/amc-worktrees/d0001/phase-2-fix-the-plugin-glossaries-to-match-the-lean-charter/common/GLOSSARY.md, ~/Projects/amc/.git/amc-worktrees/d0001/phase-2-fix-the-plugin-glossaries-to-match-the-lean-charter/claude/GLOSSARY.md

notes:
G1-1 [minor] common/GLOSSARY.md:50 — The "readiness policy" row says the policy "permits no deferral: every finding, blocking or minor, is fixed unless the user's own recorded decision leaves it open", and "in `docs/supporting/review-policy.md` when present". The approved charter never mentions a readiness policy, so the row states a rule the charter does not make. The spec says `release-readiness-v1` is the recorded choice and that release 2 still reads it and requires an adoption record. The spec also fixes minors on this deliverable only by the owner's standing word, because deferral machinery remains until phase `minors-fixed`. An agent reading the row would conclude that a project's adopted policy cannot permit deferral, which differs from the recorded policy's own text. Evidence: code path (the row text against `common/CHARTER.md` RULE-12 and RULE-13, and the spec's Decisions → "This deliverable's review policy"). Origin: new in this work; the brief asked to keep the row "only as far as the charter keeps it". Change: say only what the charter supports, for example "The project's recorded review policy, in `docs/supporting/review-policy.md`. The charter's rule overrides it: every finding is fixed unless the user's own recorded decision leaves it open." Do not claim what the policy itself permits.

## Round 2 (recheck)

- Checked: `f111c306`
- Send-backs: 1 of 2, revision: draft
- Commands (orchestrator, in the worktree at `f111c306`, all pass): the brief's `test`, exactly as written (64 tests, OK; the grep finds nothing); `python3 -m unittest discover -s common/tests` (156 tests, OK); `python3 -m unittest discover -s claude/tests` (64 tests, OK); `python3 -m unittest discover -s tools` (32 tests, OK); `claude plugin validate claude` (passed with warnings, exit 0); `python3 tools/backlog.py check` (61 entries, 0 errors); `amc_check.py diff <brief> --base amc/d0001/phase-2` (ok).
- The fix (`f111c306`, a fresh builder, after `c2f24bfc` merged the phase branch into the worktree) changes one row of `common/GLOSSARY.md`; the recheck's diff was `git diff bb687c3c..HEAD -- common/GLOSSARY.md claude/GLOSSARY.md`.
- Disposition (orchestrator, 2026-11-24): G1-1 resolved; no new note. The gate passes.

G1-1 [minor] resolved
The row now reads "The project's recorded review policy, in `docs/supporting/review-policy.md`. The charter's rule overrides it: every finding is fixed unless the user's own recorded decision leaves it open." It no longer claims what the policy permits. "Every finding is fixed unless the user's own recorded decision leaves it open" fits RULE-12 and RULE-13 in common/CHARTER.md, and the path matches the spec's Decisions entry "This deliverable's review policy". Dropping "when present" is also fine. Nothing in claude/GLOSSARY.md changed. The diff touches only that one row, so I have no new notes.

pass
