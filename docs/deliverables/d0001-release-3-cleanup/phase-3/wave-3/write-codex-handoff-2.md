---
type: brief
summary: Write Codex handoff 2, the file that has Codex remove the fixture adoption records its tests and continuity fixture still commit, once common's review-admit needs none.
phase: 3
wave: 3
model: sonnet
effort: medium
depends_on: [wave-2/write-codex-handoff-1]
files: [docs/deliverables/d0001-release-3-cleanup/phase-3/codex-handoff-2.md]
test: "F=docs/deliverables/d0001-release-3-cleanup/phase-3/codex-handoff-2.md; P='review-policy[.]md|[.]adopt[(][)]|def.adopt[(]self[)]|release-readiness-v1|amc-review-policy'; head -1 $F | grep -qx -e '---' && sed -n 2,6p $F | grep -qx 'type: log' && grep -q '^summary: .' $F && git grep -l -E $P -- codex | xargs -n1 basename | while read b; do grep -q -F -e $b $F || exit 1; done && n=$(git grep -n -E $P -- codex | wc -l) && m=$(git grep -l -E $P -- codex | wc -l) && grep -q -F -e \"${n} lines in ${m} files\" $F && grep -q -F -e 'python3 -m unittest discover -s codex/tests' $F && grep -q -F -e 'git status' $F && grep -q -F -e 'docs/supporting/review-policy.md' $F && ! grep -n -E 'RULE-[0-9]' $F && ! git status --porcelain -- codex | grep -q ."
status: merged
---

# Write Codex handoff 2

## Task

Write `docs/deliverables/d0001-release-3-cleanup/phase-3/codex-handoff-2.md` (frontmatter `type: log`, a one-line `summary`), the second Codex handoff of phase 3. Model it on handoff 1, `docs/deliverables/d0001-release-3-cleanup/phase-3/codex-handoff-1.md` (read it for its layout and wording; do not edit it). Write only that file. Never write in `codex/`.

## Context

- D = `docs/deliverables/d0001-release-3-cleanup`. Plan: `D/phase-3/plan.md` → `## Approach` ("Codex in step", "Leftover check" S4) and `## Waves` → "Wave 3" item 9. Spec → `## Constraints` (the sequential-handoff rule).
- Why a second handoff: Codex's first change (handoff 1) keeps fixtures that commit an adoption record, because `review-admit` refused a project with none until `D/phase-3/plan.md`'s row 8 landed. Row 8 (wave 3, parallel to this brief) removes that check from `common/scripts/amc_check.py` (`review_admission`). After it, `review-admit` with no `docs/supporting/review-policy.md` returns `{"subject": "spec", "lap": 1, "limit": 5}`, so the fixtures are dead weight. Codex removes them, each test keeping its other steps.
- Re-measure at your base (after Codex's first change); the line numbers below are at the phase branch's HEAD before it and may have moved. Give the current ones in the handoff. S4 = `git grep -n -E "review-policy\.md|\.adopt\(\)|def adopt\(self\)|release-readiness-v1|amc-review-policy" -- codex`. At HEAD before Codex's first change it is 39 lines in 11 files; the plan says 16 lines in 8 files after it. State the measured count as `<n> lines in <m> files` (the test reads that sentence), and list the lines.
- What the handoff has Codex remove (the 16 lines, 8 files; line numbers at HEAD):
  - `codex/tests/test_runtime.py:45-50` (`def adopt`: writes `docs/supporting/review-policy.md`, then `self.commit()`) and its 3 calls (`:52` in `spec()`, `:312`, `:395`);
  - the other 6 calls to `.adopt()`: `codex/tests/test_deliverables.py:20` (the `review-policy.md` existence check and the call, in `spec_for`), `test_iteration.py:610`, `test_review_budget.py:31`, `test_review_policy.py:157`, `test_review_sessions.py:122`, `test_shared_runtime.py:76` (9 calls in 7 files in all);
  - `codex/scripts/amc_review_session.py:584-587` (the continuity fixture's `review-policy.md`, written before `value.txt`).
  - Each test keeps its other steps. Note `adopt` also committed: a test that relied on that commit needs its own. Codex's plan judges this.
- One checkable end, written as such: the change is complete when S4 returns nothing and `python3 -m unittest discover -s codex/tests` passes at Codex's commit, committed on `amc/d0001/phase-3` with `git status` clean. Also state that Codex's own `S3` and the S2 names over `codex/` (plan → "Leftover check") still return nothing.
- Start condition, written as such: Codex starts when every Claude brief of waves 1 to 3 (row 8 included) has merged to `amc/d0001/phase-3`, no Claude brief is building and `git status` is clean. The next wave (wave 4) starts only once Codex's change is committed there, meets this end and `git status` is clean.
- What stays, written as such: `docs/supporting/review-policy.md` (release 2 reads it while it runs); `review_policy`'s `select`, `receipt`, `policy_hash`, `_Core` and `Lifecycle` (phase `reviewer-and-deliverables`); a test that pins `review-admit`'s lap numbers, `limit` or scope keeps its assertions. Codex writes only in `codex/` and its own `docs/supporting/<work>/` folders.
- Words: no rule ids; paths as in handoff 1; cite plan sections by heading, not line numbers.
- Checks: run the spec's `checks` (`D/spec.md` front matter) with `TMPDIR=~/Projects/amc-probes/write-codex-handoff-2/`, outside the worktree (`.git/amc-worktrees/`); remove the folder after.

## Tests that pin this behaviour

none (`git grep -n "codex-handoff" -- common/tests claude/tests tools` finds no test reading a handoff).

## New names

`docs/deliverables/d0001-release-3-cleanup/phase-3/codex-handoff-2.md`: the handoff Codex reads for its second change of phase 3.
