---
type: brief
summary: Write phase 3's first Codex handoff (codex-handoff-1.md): what Codex removes in codex/ before row 8 deletes the readiness code from common, with the checkable end and the kept lines.
phase: 3
wave: 2
model: sonnet
effort: medium
depends_on: [wave-1/restore-the-review-rule-in-stage-common, wave-1/remove-deferral-from-the-stage-files, wave-1/remove-deferral-from-the-agents-and-the-build-stage, wave-1/remove-deferral-from-the-templates, wave-1/remove-deferral-from-the-glossary-and-the-claude-guide]
files: [docs/deliverables/d0001-release-3-cleanup/phase-3/codex-handoff-1.md]
test: "cd \"$(git rev-parse --show-toplevel)\" && f=docs/deliverables/d0001-release-3-cleanup/phase-3/codex-handoff-1.md && head -6 $f | grep -q '^type: log$' && head -6 $f | grep -q '^summary: .' && n=$(git grep -n -E 'check[.](readiness_adoption|review_readiness|POLICY_PATH|_review_hash)' -- codex | wc -l) && grep -q \"S3: $n lines\" $f && m=$(git grep -n -E 'review-policy[.]md|[.]adopt[(][)]|def adopt[(]self[)]|release-readiness-v1|amc-review-policy' -- codex | wc -l) && grep -q \"S4: $m lines\" $f && for t in amc_policy_adoption.py test_review_readiness.py amc_run.py amc_review_session.py host-codex.md amc-builder.md amc-checker.md amc-writer.md 'No review policy' 'git status' 'Codex writes only in' 'review-admit' 'unsettled'; do grep -q -F -e \"$t\" $f || { echo missing $t; exit 1; }; done"
status: merged
---

# Write Codex handoff 1

## Task

Write `docs/deliverables/d0001-release-3-cleanup/phase-3/codex-handoff-1.md` (`type: log`, a
one-line `summary`): the file Codex works from to make its first change in `codex/` on
`amc/d0001/phase-3`. Self-contained: Codex reads it, not the plan. Facts by path and line, terse.
Write no other file. Never write in `codex/`.

## Context

Plan: `docs/deliverables/d0001-release-3-cleanup/phase-3/plan.md` → `## Approach` ("Codex in step",
"Leftover check" S1 to S4) and `## Waves` → "Wave 2" item 7, "Wave 3" items 8, 9. Spec:
`docs/deliverables/d0001-release-3-cleanup/spec.md` → `## Constraints` (the sequential-handoff rule).
Glossary: `docs/GLOSSARY.md` → "Codex handoff", "deferral machinery", "Codex-only review code".
Wave 1 has merged; wave 2's row 6 builds in parallel with this brief and shares no file.

Re-measure every count and line below at your base (`git grep -n`, `sed -n`); write the current
numbers in the handoff, and name any that moved. Values below were measured at `ddf51a43`.

The handoff holds, in this order:

1. **Start condition.** Codex starts only when every Claude brief of waves 1 and 2 has merged to
   `amc/d0001/phase-3`, no Claude brief is building and `git status` is clean. Claude's wave 3
   starts only when Codex's change is committed on that branch, meets the end below and `git status`
   is clean. Codex writes only in `codex/` and its own `docs/supporting/<work>/` folders.
2. **One checkable end.** Codex's change is complete when S3 returns nothing, S4 returns only the
   kept fixtures below and the Codex suite (`python3 -m unittest discover -s codex/tests`) passes at
   Codex's commit, before row 8 lands. Its tests then pin none of row 8's removed behaviours, so they
   pass once it lands. Give S3 and S4 as exact commands, each with the line `S3: <n> lines in <m>
   files now` / `S4: <n> lines in <m> files now` (now: S3 8 lines in 5 files, S4 39 lines in 11 files)
   and the expected after (S3 0; S4 16 lines in 8 files, handoff 2 takes these to 0):
   - S3 `git grep -n -E "check\.(readiness_adoption|review_readiness|POLICY_PATH|_review_hash)\b" -- codex`;
   - S4 `git grep -n -E "review-policy\.md|\.adopt\(\)|def adopt\(self\)|release-readiness-v1|amc-review-policy" -- codex`.
3. **What row 8 removes from common** (by name and behaviour), so Codex stops calling it:
   `review-admit` admits with no adoption record (the refusal "No review policy" goes); `status` keeps
   per subject only `laps` and `verdict` (no `effective_verdict`, no stage held for open findings);
   compact status has no `unsettled`; no `readiness` command; `issues` takes no triage record as a
   line's provenance; names gone from `common/scripts/amc_check.py`: `POLICY_PATH POLICY ROW NEEDS
   ORIGINS _UNBOUND readiness_adoption readiness_triage readiness_known_issue readiness_effective
   review_readiness cmd_readiness _review_hash _bound_review_record _saved_review_text gate_complete
   effective_verdict deferred_findings accepted_findings resolved_findings not_re_reviewed
   POLICY_RECORD LapNeedsThePolicy`, the prefix `_readiness_`. Codex reaches the script through
   `codex/scripts/amc_core.py` (`check`, `__getattr__`). Calls to stop (S3's 8 lines):
   `check.readiness_adoption` at `amc_policy_adoption.py:38, 136`, `amc_run.py:814, 824`,
   `test_review_sessions.py:174`; `check.POLICY_PATH` at `amc_policy_adoption.py:15`;
   `check.review_readiness` at `amc_review_session.py:547`; `check._review_hash` at
   `test_review_readiness.py:38`. Pins to stop: `review-admit`'s refusal "No review policy" in
   `test_iteration.py:607` (both hosts) and `test_review_sessions.py:203`. `amc_sites.py:115, 159`
   read `effective_verdict` of `check._reviews`, which row 8 stops returning.
4. **Codex's own deferral machinery**, for Codex's plan to judge and remove in step (paths under `codex/`):
   - `scripts/amc_policy_adoption.py` and `tests/test_review_readiness.py`, whole;
   - `scripts/amc_run.py` adoption check and prompt: `:38-40, 84, 218-228, 285-304, 357, 378-382, 392,
     403-409, 668-669, 675-678, 680, 789, 813-824, 855, 857, 872, 887-890, 894-898`;
     `scripts/amc_host.py:106`; `scripts/amc_review_session.py:542-551`; `scripts/amc_sites.py:115, 159`;
     `tests/test_runtime.py:280-282`; `tests/test_review_sessions.py:172, 174-176, 203`;
     `tests/test_iteration.py:597, 607-608`;
   - `reference/host-codex.md` → "Review readiness" (`:150-173`) and `:289`;
   - agents as Claude's row 3 does (no policy, triage or selected fix; reply formats kept):
     `agents/amc-builder.md:8-9, 12, 49, 51`, `agents/amc-checker.md:7-9, 48-51, 55-58, 66, 73-74`,
     `agents/amc-writer.md:9-11, 26-27, 37`. Wording: every finding fixed; only the user's recorded
     decision leaves one open (`common/CHARTER.md` → `## Review`).
5. **What stays**: `docs/supporting/review-policy.md` (release 2 reads it); `review_policy`'s
   `select`, `receipt`, `policy_hash`, `_Core`, `Lifecycle` (phase `reviewer-and-deliverables`); until
   handoff 2, the fixture adoption records `review-admit` needs until row 8 lands (S4's 16 lines in 8
   files outside the files and lines item 4 removes). Not deferral: routing, usage, host, plugin and
   evidence policy; question, decision, evidence `provenance`; asset, hook, deliverable adoption;
   proposals; the chain's deferred mode (`amc_run.py:595, 647, 656`, `test_pbbm.py:203`); the user's
   own deferrals (`README.md:215`, `test_iteration.py:242-262`).
6. **Searches over `codex/`** (`git grep -n -E`, lines and files now, re-measured; expected after: 0
   but the stays above or a line Codex's plan names with why): `release-readiness-v1` (14, 5; 4 stay);
   `readiness\.md` (3, 3); `amc-review-policy|amc-review-triage|amc-issue-triage` (6, 4; 2 stay);
   `No review policy` (2, 2); `policy-deferred|policy deferral|[Dd]eferred under` (2, 2); `triage`
   (13, 6); `gate_complete|effective_verdict|deferred_findings` (10, 4).

Format of each list: one line per site, `path:lines — what`. No rule ids. Quote no secret.

## Tests that pin this behaviour

none (a log file; no test under `common/tests`, `claude/tests`, `tools` or `codex/tests` reads
`codex-handoff-1.md`: `git grep -n "codex-handoff"` finds none).

## New names

- `docs/deliverables/d0001-release-3-cleanup/phase-3/codex-handoff-1.md`: the handoff file.
