---
type: log
summary: Codex handoff 1 for phase 1 (unused-code): what Codex changes in codex/ before wave 2, each with its search, its hits now and its allowed result after.
---

# Codex handoff 1

Source: `docs/deliverables/d0001-release-3-cleanup/phase-1/plan.md` → `### What each item removes`,
`### S22 and S35`, `### Notes for the brief writers`, `## Waves` → `### Codex handoff 1`. The hits
below were re-run at the HEAD of `amc/d0001/phase-1` when this note was written.

## 1. Purpose and order

- Make your change on `amc/d0001/phase-1` after briefs 1 and 2 have merged, with no brief building and
  `git status` clean.
- Wave 2 starts only when your change is committed, `git status` is clean and the Codex suite passes
  there (`TMPDIR` in a new folder under `~/Projects/amc-probes/`, removed after; `AGENTS.md` → `## Commands`).
  The commit message gives each search below and its result.
- One handoff is enough (plan → `### Codex handoff 1`): every name you stop calling goes only in waves 2
  to 5, and the two you call instead exist from brief 2 on and keep their names through brief 7.

## 2. What waves 2 to 5 remove

- Brief 3 (wave 2): S8 `cli_version` from `codex_lap_meta`; S9 the hidden usage path options; S15 Claude's
  `resolve_deliverable_boundary`. Codex calls none of them.
- Brief 4 (wave 2): S1 the `deliverables` subcommand (Codex's README lists it); S2 `context --deliverable`;
  S3 `review --reviewer`, `--reviewer-session`, `--codex-session` (Codex tests set the three to `None`, nothing
  reads them); S4 `cmd_review` always runs admission; S11 the keys `authorizations`, `split`, `source_revision`
  of `validate_review_scope` and `review_source` of `render_lap` (a Codex test writes a sidecar with them);
  S13 help-text rewording.
- Brief 5 (wave 3): S6 status's `review_policy` key (`codex/scripts/amc_run.py` reads it); S7 `DECISIONS`,
  `REVIEW_ROOT` (a Codex test reads it), `review_readiness`'s `ref`, `effective`'s `allowed_parent`; S10 the
  settlements reading and `_saved_review_json`; S12 `OLDER` (a Codex triage row carries older fields).
- Brief 6: S22, one committed check for four of the six sites. Codex reaches them only through calls that stay.
- Brief 7 (wave 5): S35 `amc_readiness.py` merged into `amc_check.py` and deleted; `check.readiness_policy`
  goes (Codex reads it in four lines).

## 3. What you change before wave 2

Both new names exist from brief 2: `check.POLICY_PATH` and `check.readiness_adoption(src)`.

- **S6.** Read the policy through `check.readiness_adoption`, not the status `review_policy` key
  (`codex/scripts/amc_run.py` 813, 850).
  Search: `` git grep -n "[[(][\"']review_policy[\"']" -- codex ``
  Now: `codex/scripts/amc_run.py:813`, `codex/scripts/amc_run.py:850`. After: nothing.
- **S7.** Stop reading `REVIEW_ROOT` (`codex/tests/test_iteration.py:601`).
  Search: `git grep -nw REVIEW_ROOT -- codex`
  Now: `codex/tests/test_iteration.py:601`. After: nothing.
- **S11.** The saved-sidecar part of `codex/tests/test_review_policy.py` (268-278, "An historical sidecar can
  still carry the old scope fields").
  Search: `` git grep -n "authorizations=\|split=\|source_revision=\|'authorizations'\|'split'\|'source_revision'\|old scope fields" -- codex ':!codex/scripts/amc_sites.py' ':!codex/tests/test_sites.py' ``
  (the two left out are Codex's sites, whose `'source_revision'` is its own).
  Now: `codex/tests/test_review_policy.py:268, 271, 272`.
  After: nothing but lines of a Codex test asserting such a sidecar is refused, each named in the commit message.
- **S12.** The older-field triage row at `codex/tests/test_review_readiness.py:30-34` becomes a small row (fields:
  `id`, `severity`, `disposition`, `origin`, what its disposition's table row adds, `reason` when the severity
  differs, and in issue triage `quote`; any other field is refused).
  Search 1: `` git grep -n "\(original_severity\|requirement\|trigger\|impact\|recovery\)=\|[\"']\(original_severity\|requirement\|trigger\|impact\|recovery\)[\"']:" -- codex ``
  Now: `codex/tests/test_review_readiness.py:30, 32, 33, 34`.
  Search 2: `git grep -n "evidence=\|[\"']evidence[\"']:"` over each file that
  `` git grep -l "amc-review-triage\|amc-issue-triage" -- codex `` lists (no file, no hit).
  Now: `codex/tests/test_review_readiness.py:33` (Codex's other `evidence` names are no triage row).
  After: nothing but lines of a Codex test asserting such a row is refused, each named in the commit message.
- **S35.** `check.readiness_policy.policy(check._Core(), …)` becomes `check.readiness_adoption(…)`;
  `check.readiness_policy.POLICY_PATH` becomes `check.POLICY_PATH`. `check._Core` stays.
  Search: `git grep -nw readiness_policy -- codex`
  Now: `codex/scripts/amc_policy_adoption.py:15, 38, 136`; `codex/tests/test_review_sessions.py:174`.
  After: nothing.
- **S1.** Remove the `deliverables` subcommand from `codex/README.md` → `## Repeated deliverables
  (implementation awaiting Claude integration)`.
  Search: `` git grep -nF '`deliverables`' -- codex ``
  Now: `codex/README.md:243`. After: nothing. Its result goes in the commit message (no brief runs it first).
- **S3, optional.** The three review attributes your tests set to `None` may go if you want
  (`codex/tests/test_deliverables.py:198`, `codex/tests/test_review_policy.py:167`,
  `codex/tests/test_review_sessions.py:168`).

## 4. What needs no Codex change, as checked

S1-S4 (apart from S1's README line), S7's `ref` and `allowed_parent`, S8-S10, S13, S15, S22 and the rest of
S35. Keep calling `check.review_readiness` (`codex/scripts/amc_review_session.py:547`), `check.issue_provenance`
(`codex/tests/test_iteration.py:242-262`), `check._review_hash` (`codex/tests/test_review_readiness.py:37`),
`check.project_status` (`codex/scripts/amc_run.py:12`), `Lifecycle(check._Core(), …)` and `resolve_boundary`
through `decision` (`codex/tests/test_deliverables.py:13, 124`).

## 5. Second reading

Briefs 4, 5 and 7 re-run their items' searches before changing anything, read-only on `codex/` (4: S11;
5: S6, S7, S12; 7: S35). A hit the rows above do not allow stops the brief with a blocker naming the item. So a
miss costs a stop.

## 6. Boundaries

Edit only `codex/` and your own record folders. The Codex suite passes before and after. No Claude brief is
building while you work.
