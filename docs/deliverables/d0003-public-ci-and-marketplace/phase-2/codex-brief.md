---
type: brief
summary: Codex's half of phase 2 (same-vendor-reviewer): a sidecar setting that makes the Codex reviewer take every lap (offered in Codex's settings questions, never amc.json's review_fallback), Claude unable to run as a fallback trigger (which failures count is Codex's plan to settle), and no reading or offering of claude_reviewer or roles.reviewer.
phase: 2
wave: 1
model: gpt-6.1-sol
effort: high
depends_on: []
files: [codex/codex-defaults.json, codex/reference/host-codex.md, codex/scripts/amc_codex_review_policy.py, codex/scripts/amc_state.py, codex/scripts/amc_review.py, codex/scripts/amc_preflight.py, codex/scripts/amc_review_records.py, codex/scripts/amc_review_session.py, codex/tests/test_review_policy.py, codex/tests/test_review_migration.py, codex/tests/test_review_sessions.py, codex/tests/test_host_layer.py]
test: "T=\"$(python3 common/scripts/amc_check.py temp --label brief-test)\" && cd codex/tests && TMPDIR=\"$T\" PYTHONDONTWRITEBYTECODE=1 python3 -m unittest test_review_policy.CodexReviewerChoice test_host_layer.CodexReviewerSettings test_review_policy.Policy test_review_migration test_host_layer.References test_review_policy.RoutedReview test_review_sessions"
status: approved
---

# codex-reviews-every-lap

## Task

Codex's matching change for phase 2, built by Codex itself once phase 2 has merged to main, in the
files above only. Add a choice of the Codex reviewer for every lap, and Claude unable to run as a
fallback trigger. Write the new test classes first and see them fail, then make them pass. Delete
what the edits leave without a caller. Do not edit `common/`, `claude/` or any charter, and do not
touch `codex/CHARTER.md`: wording for it goes to the maintainer (`plan.md` → `### Wording for the
maintainer`; list any you think it needs in your final message).

1. **Reviewer for every lap.** A new `amc-codex.json` key (name below) chosen between the default
   (as today: Claude is preferred, the Codex fallback reviewer takes a lap per `review_fallback`) and
   `always` (the Codex reviewer, bound by `reviewer_fallback`, takes every lap; Claude's windows are
   not read and no Claude session is started; `reviewer_fallback` is the model-and-effort binding,
   not `review_fallback`, the usage-only|never policy). It sits in `codex/codex-defaults.json`, is validated
   by `settings()`, travels in the review receipt and `policy_config` so a recorded lap proves it,
   and is asked in `codex/reference/host-codex.md` → "Settings". It is never a value of
   `review_fallback`: that key stays `usage-only|never`, and `amc.json` never holds it. Announce the
   provider and reason as "Review lap" does today, with reason `setting: always`. The route of an
   `always` lap must not be `preferred` (`amc_review_records.py:138` derives role `reviewer` from
   it), so that `policy_config` holds the Codex binding `reviewer_fallback` and the records check
   passes; the new route value is Codex's choice. Two interactions are Codex's to settle in its
   plan, which adds the test for its choice; this brief does not choose: `always` with
   `review_fallback: never`, and the Codex reviewer's own usage admission giving `stop:`. Facts:
   `select()` returns a stopped route for `never` once the preferred side is unavailable, and
   stops when the fallback's usage is `stop:` (`amc_codex_review_policy.py:25-28`).
2. **Claude unable to run as a trigger.** Today a Claude failure other than a measured usage stop or
   an explicit native quota refusal is never a trigger (`host-codex.md` → "Review lap"). Which failures
   count (a failed Claude preflight, a failed `claude` command, others) is Codex's to settle in its
   plan: this brief gives the facts and does not choose. Facts: the spec asks the same-vendor
   fallback to cover "cannot run" and a usage stop; the Claude side's triggers are a failed
   preflight, a usage stop and a non-zero exit of the lap's command, and a bad reply or bad
   metadata is a blocker, never a trigger (`plan.md` → `### Design`, "Who reviews"). The existing
   guard keeps a negative verdict, malformed reply or packet overflow out (`amc_review.py:716-727`,
   `test_review_policy.py` `test_only_explicit_native_quota_error_is_a_fallback_trigger`).
   Whatever is chosen must stay explicit evidence, never finding text, and `review_fallback: never`
   still stops. State the decision in the host text and test it.
3. **Not read, not offered.** Codex neither reads nor offers `claude_reviewer` or `roles.reviewer`
   (the Claude edition's keys); `host-codex.md` → "Settings" offers only its own key.

## Context

- Spec: `docs/deliverables/d0003-public-ci-and-marketplace/spec.md` → `## Decisions` → `### Same-vendor
  reviewer`, `## Checks` (the Codex brief covers only new features; a `common/` change that breaks
  the Codex suite is a separate Codex handoff, not this brief). Plan: `phase-2/plan.md` → `### Design`,
  `### Lookups (2026-12-07)` 4 and 5, `### Codex brief`.
- Claude side to match (shape and words, not code): `phase-2/wave-3/review-lap-fallback.md` (the
  "Who reviews" bullet; "Settings" questions "Who reviews each lap?", `fallback` marked
  ` (Recommended)`, `always`; reason strings `setting: always`, `usage stop: <stop line>`);
  `phase-2/wave-1/reviewer-settings.md` (optional key, `fallback` default, `fallback|always`).
- Already in place, kept: fresh Codex fallback reviewer on a measured Claude usage stop or native
  quota refusal; `review_fallback: usage-only|never` (`codex/codex-defaults.json:12`) and
  `reviewer_fallback` (`:13-16`, `gpt-6.1-sol`/`xhigh`) in `amc-codex.json`; the announced provider
  and reason (`host-codex.md` → "Review lap", `amc_review.py:827`).
- Where the route is decided and recorded: `codex/scripts/amc_codex_review_policy.py:12-45`
  (`select`, `receipt`, `validate_receipt`: `validate_receipt` rebuilds the receipt from `basis`, so
  a new basis field must be in it); `codex/scripts/amc_state.py:109-140` (`settings()`: unknown keys
  fail via `set(supplied) - set(defaults)`, so the key must be in `codex-defaults.json`; value
  checks); `codex/scripts/amc_review.py:764-830` (`_review_selected`: both budgets read before the
  receipt, fallback after a quota refusal); `codex/scripts/amc_preflight.py:20-32`
  (`review_budget_preflight` selects a provider the same way); `codex/scripts/amc_review_records.py:125-142`
  (a lap's `policy_config` must match its receipt; `reviewer` role for a `preferred` route, else
  `reviewer_fallback`); `codex/scripts/amc_review_session.py:640-666` (continuity qualification
  builds a route and `config` the same way, and must still work under the default).
- Shared settings: `common/scripts/amc_check.py` `validate_settings` rejects unknown `amc.json` keys,
  so the new key cannot live there; `amc.json`'s `review_fallback` is migrated into the sidecar
  (`host-codex.md` → "Review lap", `codex/scripts/amc_manage.py:70-160`; `test_review_migration.py:276-283`).
  Do not add `claude_reviewer` or `roles.reviewer` anywhere in `codex/`.
- Settings text to extend: `host-codex.md` → "Settings" (offers orchestrator, reviewer, mode; writes only
  answered changes to the sidecar). Add the question there: "Who reviews each lap?", current value
  first, ` (Recommended)` on the default. `References` (`codex/tests/test_host_layer.py:51`) needs
  every `<host>` → "<heading>" to resolve; keep "Review lap", "Usage" and "Settings".
- Usage: under `always` the Claude window is not checked (`host-codex.md` → "Usage"); say so in
  "Usage" if its wording needs it.
- Leftover check (`docs/GLOSSARY.md` → "leftover check"): removes and renames no name, so
  `git grep -n -e 'claude_reviewer' -e 'roles\.reviewer' -- codex` must return no hit in a production
  file; its only hits are the negative-assertion lines of `CodexReviewerSettings` in
  `codex/tests/test_host_layer.py` (the plan's `### Lines that stay` allows a row's own tests);
  report any other hit.
- Run `python3 -m unittest discover -s codex/tests` once, with `TMPDIR` set to a
  `python3 common/scripts/amc_check.py temp --label brief-test` folder and `PYTHONDONTWRITEBYTECODE=1`;
  nothing under `/tmp`.
- Test classes (expected values come from the spec, the plan and the Claude briefs, not from the code
  under test; each fails before the change; whitespace collapsed when reading text):
  - `CodexReviewerChoice` in `codex/tests/test_review_policy.py`: `codex-defaults.json` holds the new
    key with value `fallback`; `state.settings` returns it, accepts `always`, rejects another value
    with `ValueError`; the key in `amc.json` is refused as unknown by `check.load_settings`;
    `policy.select('claude','always','ok','ok')` still raises (`review_fallback` stays
    `usage-only|never`); under `always`, `review_selected` (patch `usage.budget` to raise for
    provider `claude`, `native.run` to fail if called, as `test_usage_stop_preserves_an_attempt…`
    patches) takes the Codex route, the lap's receipt names provider `codex`, a route
    other than `preferred` and reason `setting: always`, and its `policy_config` holds the Codex
    binding `reviewer_fallback` (role per `amc_review_records.py:138`);
    the key is in `policy_config` and the receipt `basis`, `validate_receipt` round-trips an `always`
    receipt and the lap-record check (`amc_review_records.py:125-142`) accepts that lap;
    `review_budget_preflight` under `always` does not call `budget` for `claude` and selects the
    Codex binding `reviewer_fallback`; under the default a Claude `stop:` still
    falls back and `never` still stops; and the trigger Codex's plan settles for Claude unable to run
    has a test for it and one for a negative verdict staying no trigger.
  - `CodexReviewerSettings` in `codex/tests/test_host_layer.py`: "Settings" holds `Who reviews each
    lap?`, `fallback`, `always`, ` (Recommended)` and the new key; "Settings" and "Review lap" hold
    neither `claude_reviewer` nor `roles.reviewer`; "Review lap" holds `setting: always`, the
    decision on Claude unable to run, and still `negative verdict`, `malformed reply`, `packet
    overflow` as no trigger.

## Tests that pin this behaviour

- `codex/tests/test_review_policy.py`: `Policy` (:34-44) pins `select`'s providers, `usage-only|never`
  and that `always` is invalid for `review_fallback` (:43); `RoutedReview` and
  `test_only_explicit_native_quota_error_is_a_fallback_trigger` (:362) pin the trigger and receipt.
- `codex/tests/test_review_migration.py`: pins `review_fallback`'s move to `amc-codex.json`, its
  invalid values (:135-139) and unknown `amc.json` keys (:276-283).
- `codex/tests/test_review_sessions.py`: :130-132 builds the route and `policy_config` by hand;
  fixes there if the receipt basis gains a field.
- `codex/tests/test_host_layer.py`: `References` (:51) pins `<host>` headings. No test pins the
  "Settings" questions, so the new class is the first.

## New names

- Config key in `amc-codex.json` and `codex/codex-defaults.json`: the name is Codex's to choose. A
  proposal for testability, which Codex may rename (then it renames it in the tests): `codex_reviewer`,
  values `fallback` (default, today's behaviour) | `always`.
- `CodexReviewerChoice` (class, `codex/tests/test_review_policy.py`): the setting, route and trigger tests.
- `CodexReviewerSettings` (class, `codex/tests/test_host_layer.py`): the host text tests.
- Receipt reason string `setting: always` (mirrors the Claude side).
- Any new `basis` field or helper in `amc_codex_review_policy.py`: Codex's design, none named here.
