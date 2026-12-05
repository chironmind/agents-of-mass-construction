---
type: log
summary: Codex handoff 1 for phase 3 (deferral machinery): what Codex removes in codex/ before row 8 deletes the readiness code from common, with its checkable end and the lines that stay.
---

# Codex handoff 1

Measured at `b8f07c71` (phase 3 base after wave 1). Every count and line below was re-measured at
that revision; no count moved from the planned values. Lines that moved are named in item 4.
Work from this file, not from the plan.

## 1. Start condition

- Codex starts only when every Claude brief of waves 1 and 2 has merged to `amc/d0001/phase-3`, no
  Claude brief is building and `git status` is clean.
- Claude's wave 3 starts only when Codex's change is committed on that branch, meets the end below
  and `git status` is clean.
- Codex writes only in `codex/` and its own `docs/supporting/<work>/` folders.

## 2. The one checkable end

Complete when S3 returns nothing, S4 returns only the kept fixtures of item 5, and
`python3 -m unittest discover -s codex/tests` passes at Codex's commit, before row 8 lands. Its tests
then pin none of row 8's removed behaviours, so they pass once it lands.

- S3 `git grep -n -E "check\.(readiness_adoption|review_readiness|POLICY_PATH|_review_hash)\b" -- codex`
  S3: 8 lines in 5 files now. After: 0.
- S4 `git grep -n -E "review-policy\.md|\.adopt\(\)|def adopt\(self\)|release-readiness-v1|amc-review-policy" -- codex`
  S4: 39 lines in 11 files now. After: 16 lines in 8 files (handoff 2 takes these to 0).

## 3. What row 8 removes from common (stop calling it)

- `review-admit` admits with no adoption record; the refusal "No review policy" goes.
- `status` keeps per subject only `laps` and `verdict` (no `effective_verdict`, no stage held for
  open findings); compact status has no `unsettled`; no `readiness` command; `issues` takes no
  triage record as a line's provenance.
- Names gone from `common/scripts/amc_check.py`: `POLICY_PATH POLICY ROW NEEDS ORIGINS _UNBOUND
  readiness_adoption readiness_triage readiness_known_issue readiness_effective review_readiness
  cmd_readiness _review_hash _bound_review_record _saved_review_text gate_complete effective_verdict
  deferred_findings accepted_findings resolved_findings not_re_reviewed POLICY_RECORD
  LapNeedsThePolicy`, and the prefix `_readiness_`. Codex reaches the script through
  `codex/scripts/amc_core.py` (`check`, `__getattr__`).
- Calls to stop (S3's 8 lines):
  - `codex/scripts/amc_policy_adoption.py:15` — `check.POLICY_PATH`
  - `codex/scripts/amc_policy_adoption.py:38, 136` — `check.readiness_adoption`
  - `codex/scripts/amc_run.py:814, 824` — `check.readiness_adoption`
  - `codex/tests/test_review_sessions.py:174` — `check.readiness_adoption`
  - `codex/scripts/amc_review_session.py:547` — `check.review_readiness`
  - `codex/tests/test_review_readiness.py:38` — `check._review_hash`
- Pins to stop: `review-admit`'s refusal "No review policy" at `codex/tests/test_iteration.py:607`
  (both hosts) and `codex/tests/test_review_sessions.py:203`.
- `codex/scripts/amc_sites.py:115, 159` read `effective_verdict` of `check._reviews`, which row 8
  stops returning.

## 4. Codex's own deferral machinery (Codex's plan judges and removes it in step)

- `codex/scripts/amc_policy_adoption.py` and `codex/tests/test_review_readiness.py` — whole files.
- `codex/scripts/amc_run.py` — adoption check and prompt: `:38-40, 84, 218-228, 285-304, 357,
  378-382, 392, 403-409, 668-669, 675-678, 680, 789, 813-824, 855, 857, 872, 887-890, 894-898`
  (`:676` and `:678` carry the triage and effective-readiness prompt text).
- `codex/scripts/amc_host.py:106` — `policy_pending` key.
- `codex/scripts/amc_review_session.py:542-551` — readiness in session status.
- `codex/scripts/amc_sites.py:115, 159` — `effective_verdict`.
- `codex/tests/test_runtime.py:280-282` — the adoption answer callback.
- `codex/tests/test_review_sessions.py:172, 174-176, 203` — continuity probe's policy check and the
  "No review policy" reason.
- `codex/tests/test_iteration.py:597, 607-608` — the follow-up-needs-adoption test and its refusal.
- `codex/reference/host-codex.md` — "Review readiness" (`:150-173`) and `:289` ("checks the
  committed policy").
- Agents, as Claude's row 3 does (no policy, triage or selected fix; reply formats kept):
  - `codex/agents/amc-builder.md:8-9, 12, 49, 51-52` (`:52` moved from the plan's `51`)
  - `codex/agents/amc-checker.md:7-9, 48-51, 55-58, 66, 73-74`
  - `codex/agents/amc-writer.md:9-11, 26-27, 37`
- Wording: every finding fixed; only the user's recorded decision leaves one open
  (`common/CHARTER.md` → `## Review`).

## 5. What stays

- `docs/supporting/review-policy.md` (release 2 reads it); `review_policy`'s `select`, `receipt`,
  `policy_hash`, `_Core`, `Lifecycle` (phase `reviewer-and-deliverables`).
- Until handoff 2, the fixture adoption records `review-admit` needs until row 8 lands: S4's 16
  lines in 8 files outside the files and lines item 4 removes:
  - `codex/scripts/amc_review_session.py:584-587`
  - `codex/tests/test_runtime.py:45-49, 52, 312, 395` (the `adopt` helper and its calls)
  - `codex/tests/test_deliverables.py:20`, `test_iteration.py:610`, `test_review_budget.py:31`,
    `test_review_policy.py:157`, `test_review_sessions.py:122`, `test_shared_runtime.py:76`
- Not deferral: routing, usage, host, plugin and evidence policy; question, decision, evidence
  `provenance`; asset, hook, deliverable adoption; proposals; the chain's deferred mode
  (`codex/scripts/amc_run.py:595, 647, 656`, `codex/tests/test_pbbm.py:203`); the user's own
  deferrals (`codex/README.md:215`, `codex/tests/test_iteration.py:242-262`).

## 6. Searches over `codex/`

`git grep -n -E "<pattern>" -- codex`; lines and files now; expected after: 0 but the stays above or
a line Codex's plan names with why.

- `release-readiness-v1` — 14 lines, 5 files (4 stay: `amc_review_session.py:585, 587`,
  `test_runtime.py:47, 49`)
- `readiness\.md` — 3 lines, 3 files
- `amc-review-policy|amc-review-triage|amc-issue-triage` — 6 lines, 4 files (2 stay:
  `amc_review_session.py:587`, `test_runtime.py:49`)
- `No review policy` — 2 lines, 2 files
- `policy-deferred|policy deferral|[Dd]eferred under` — 2 lines, 2 files
- `triage` — 13 lines, 6 files
- `gate_complete|effective_verdict|deferred_findings` — 10 lines, 4 files

If Codex finds a count or line that differs, or cannot finish a part, it says so in `unsettled`
when it hands back.
