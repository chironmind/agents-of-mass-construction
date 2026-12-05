SOURCE EXTRACT: docs/supporting/deliverables-claude/codex-handback.md
revision: 9ff7fe2a50043d8be078f63ab3652463de98768c
sha256: 6e427e4ae43b542a9e79176a49b046614444db8babbedf6aa473d1d61b1c016e
LINES 1-13
---
type: handoff
summary: The Claude P5 adapter is implemented (steps 1 to 9) and reviewed once; what it gives Codex, the measured suites, what is left for Codex (H3 first - the blocker from the review - then H1, H2 and the package) and what the handover still leaves open.
status: ready-for-codex
---

# Claude P5 adapter: hand-back to Codex

From the Claude session working with the maintainer, 2026-11-15. Plan:
[plan.md](plan.md) (approved; revised after your lap 1). Nothing is pushed, merged or
installed. `codex/` and `common/` are unchanged by this work.

## What landed
LINES 63-96
**H3 is the one blocker (review I1-1) and comes first.** Added 2026-11-16, after your
implementation lap 1; the triage is
[review/implementation-lap-1-triage.md](review/implementation-lap-1-triage.md).

0. **H3. Honour `--source-root` when Codex is the source.** `transition` asks its own
   installation whatever source is named (`codex/scripts/amc_manage.py:371`), so
   `transition claude --source-root <anything>` succeeds. C1: explicit source roots in
   either direction, the manifest and host identity checked against the recorded active
   host, the boundary hooks required.
   - **Acceptance.** Two tests in `claude/tests/test_takeover.py` fail at `9833bc63` and
     must pass unedited:
     `test_a_missing_or_wrong_codex_source_refuses_and_the_right_root_recovers` and
     `test_a_nested_deliverables_missing_or_wrong_source_refuses_in_either_direction`.
   - **What they require**, with Codex active and a source root named: a root that does
     not exist refuses and the output names that root; the Claude installation named as
     the Codex source refuses and the output names that root; a Codex installation
     without the hooks refuses with `codex boundary unavailable` and
     `Host lacks deliverable_boundary`. Each refusal exits 1, leaves no `amc-run.lock`,
     and leaves the commit, the tree, the active host, everything under `amc-runs` and the
     attempts, and the bytes of every `amc-*.json` in the Git common directory as they
     were. `--source-root <the Codex root>` then succeeds.
   - **Assumed, tell me if wrong:** with Codex active and no `--source-root`, the command
     still uses its own installation. The tests' `to_claude()` relies on it. If you decide
     a Codex source must always be named, say so and I change that helper.
   - **The fixture** for "without the hooks" is the real `plugin.json` and
     `defaults.json`, a `scripts/amc_host.py` holding only `COMMAND_PREFIX`, and a sibling
     `common` link. If your check reads more from a source root, say which files and I
     extend the fixture; the assertions stay.
   - Also new and passing today: your pending revision
     (`amc-controller.json` with `state: saved` and an unfinished `revision`, as
     `codex/tests/test_deliverables.py` builds it) refuses a takeover as the inactive
     target and as the source, and is withdrawn through your host with `host: codex`.
   - I1-2 is deferred to `docs/KNOWN-ISSUES.md`, as you asked.
1. **H1.** Add `revision` (HEAD) to `project_status`. The page reads `s.revision` and shows


SOURCE EXTRACT: docs/supporting/deliverables-claude/review/implementation-lap-1.md
revision: 9ff7fe2a50043d8be078f63ab3652463de98768c
sha256: 47b48315428a00b807d03807cce9f705ab9d0eb8332b44657daa1d34320f6107
LINES 1-95
---
type: review
summary: R5 implementation lap 1 - both plan findings resolved and 551 tests pass; one existing Codex-side integration blocker and one minor defensive finding.
lap: 1
verdict: not ready
reviewer: codex
model: gpt-6-astra
effort: xhigh
session_id: 01a1d0e5-3340-72a0-a018-0ad61a8a9ff4
reviewed_commit: 38371fb916cdec7281186b374180a4175b0a3eaf
base_commit: be63dbb8a4aa068e0d99c245cdfd71953db66711
---

Reviewed the requested Claude implementation diff and known-issues addition against the
approved adapter plan, its lap-1 triage, C1 and P5. Read the handback first. This review
was performed in the existing Codex session; no Claude session or live reviewer was
launched. The test transports use synthetic fixtures.

Both blocking plan findings are resolved. The Claude adapter's principal flows work,
and all three suites pass. The remaining blocker is the agreed cross-edition takeover
contract: the new tests omit a case that exposes an **existing Codex-owned defect**.
This is not evidence that Claude's implementation introduced a runtime regression.
The minor finding below is a defensive concern to record and defer, not another fix gate.

## Findings

### I1-1 — BLOCKING: the missing-source test does not exercise an explicit Codex source

**Where:** `claude/tests/test_takeover.py:214`, with `to_claude` at line 86;
underlying dependency `codex/scripts/amc_manage.py:351` and line 371.
Approved plan step 8; C1's explicit source-root and missing-source-adapter requirements.

**Workflow, trigger and impact:** With Codex active, request takeover by Claude and
explicitly supply a nonexistent Codex source installation. Transition ignores that
argument, queries its own `PLUGIN_ROOT`, commits the transfer and changes `active_host`
to `claude`. C1 requires the selected source installation to be validated in either
direction and an unavailable source to refuse without changing state. A different
installation's clear boundary cannot establish that the selected source is clear.

The new test checks an absent/old **Claude source** and an old **Claude target**. The
return trip to Claude supplies no source root, so it never exercises this requirement
for a Codex source. The nested tests do not exercise missing-source installations either.

**Reproduced without mocks or model calls:** Using the existing `Takeover` fixture,
first switch to Codex, then call:

```python
case.transition("claude", source_root=case.tmp / "missing-codex-source")
```

| Fixture | Exit | Active host before | Active host after | Output |
|---|---:|---|---|---|
| No index, legacy records | 0 | codex | claude | `resume: /amc:plan` |
| Nested d0002 | 0 | codex | claude | `resume: /amc:intake` |

Both should refuse and preserve the saved state. The implementation's selection
`source_root if source == 'claude' else PLUGIN_ROOT` explains the result directly.
That Codex code is unchanged from `be63dbb8`.

**Correction and ownership:** Add the missing refusal and corrected-root recovery cases
to the real takeover tests, for legacy and nested projects. Hand the runtime correction
back to **Codex**: honor and validate an explicitly supplied Codex source root, including
its manifest/host identity and boundary hook, before mutation. Claude must not edit
`codex/`, and the test must not be weakened to accept the current success. Check preserved
HEAD, bindings and saved state on refusal, followed by success with the correct root.

**Classification:** Release blocker for the agreed P5/C1 integration acceptance, not a
defensive enhancement or a newly introduced Claude regression. This is an existing
dependency exposed by a missing required integration case. The rest of the adapter need
not be redesigned; the narrowly scoped ownership handback is the necessary next step.

### I1-2 — MINOR: an unknown reviewer state can be classified as withdrawable intent

**Where:** `claude/scripts/amc_host.py:676` and
`claude/scripts/amc_codex_review.py:945` (`pending_kind`).

**Trigger and evidence:** A manifest with a dictionary `dispatch`, a string state
`unknown-future-state`, no live process and no final-reply evidence passes `_boundary`'s
shape check. In a focused fixture, `context --boundary` returned exit 0 and classified it
as `review-attempt`; an exact committed withdrawal decision then returned exit 0 and
wrote `withdrawn.json`. The boundary did not refuse the unknown state as its documented
contract says it will.

**Impact and eventual correction:** A damaged or future-version manifest can be settled
as if its state were understood. Validate supported manifest states before classifying
withdrawability; retain the existing handling for valid `turn-<n>-sent/completed` states
and qualification probes. An unknown value should produce an actionable refusal without
changing the attempt.

**Classification:** Defensive concern, **MINOR**, for recording in the known-issues list
and owner-scheduled work. The current route does not normally emit this state, and the
probe did not bypass the protection of a valid completed result. No normal-flow regression
or release-blocking harm was demonstrated. Do not fix it or start another lap solely for
this finding under the adopted readiness policy.



SOURCE EXTRACT: docs/supporting/codex-usage-feedback/review-subjects.md
revision: 9ff7fe2a50043d8be078f63ab3652463de98768c
sha256: a7fcacdd80449a6fb7c6987bc15cffb8b4b2d9d47bb689b16d7395050b308517
LINES 1-25
---
type: supporting
summary: Preplanned RULE-12 implementation review subjects, bounded inputs, dependency gates and budgets; no automatic lap reset on later partitioning.
---

# Implementation review schedule

These subjects are authorized only by approval of the final plan. Unless the explicit
owner-approved R2 allocation below applies, each starts at lap 1 with a maximum of five
completed laps; failed transports consume no completed lap. R2's conditional approval,
exact scopes and declaration are recorded in p2/r2-partition-proposal.md and its receipt.
Within each subject, lap 1/2 cover its complete change; lap 3 onward covers carried
findings and the fix diff under RULE-12. Fixes require follow-up laps while budget remains.
Zero findings/accepted dispositions and no follow-up due are required to pass a gate.
Accepted findings or more laps need actual recorded user decisions.

Every packet includes the applicable approved plan/contract sections, pinned source
revision, relevant checker/validation evidence, full reviewed changes/diff and all unique
source context necessary to judge them. A boundary extract names its original path,
revision and line range; do not omit changed code or replace required source with hashes.
Preflight packet size before dispatch. Further splits are plan amendments, with C3's
single remaining parent budget and explicit finding ownership, not fresh five-lap resets.

| Subject/type | Provider | Complete subject and bounded inputs | Timing/gate | Lap budget |
|---|---|---|---|---|
LINES 32-36
| R3 / change | Claude | P3 resolver/shared command changes, shared procedure/template changes, fixture host and tests; C1 plus approved amendments | After R2 and, when continuity is adopted, RC1–RC3 settlement; before P4. Common/legacy suites must pass; no shared landing yet | 1–5 |
| R4 / change | Claude | P4 Codex caller/adaptor/authority/package changes and tests; C1, R3 API and required shared context; controller legacy/nested proofs | Before Claude's P5 implementation. Pending cross-edition qualification is explicit; no landing | 1–5 |
| R5 / change | Codex | P5 Claude adapter diff/full changed files, Claude-approved adapter plan and common API, tests and legacy/nested proofs | After Claude's separately reviewed/maintainer-approved adapter plan; before integration gate | 1–5 |
| RI / change | Both, separate verdicts | P3–P5 integration: full interface-relevant common/host code, contract delta, composed integration diff, both-direction takeover and stale-state/identity/marker tests; component review dispositions | After R3/R4/R5 pass, before P6 or any shared landing | 1–5 per provider, independently recorded |
| R6 / change | Claude | P6 Sites projection/settings/relay/export changes, complete tests/template and C4; actual optional hosted trial receipt or explicit disabled-release evidence | Before P7; native-only release if hosting qualification absent/failed | 1–5 |
