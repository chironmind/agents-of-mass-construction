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

## Explicit answers to request points 2, 3 and 5

**2 — P1-1: resolved.** `admit` obtains the current context and binds a nested ordinary
review's ID into its scope before sealing dispatch. Split scopes retain the shared
admission binding. The wrapper resolves the output ledger through `review_location`;
verification compares the admitted scope and previous lap. The new
`Deliverables.test_the_same_subject_and_lap_in_two_deliverables` records through the
wrapper and shared validation, checks `d0002` metadata and lap 2's previous-lap path,
rejects the legacy output path and preserves the earlier ledger. The no-index test and
existing recording tests pass with the old paths and without an added deliverable field.

**3 — P1-2: resolved for the supported attempt states.** The classifier separates
validated results, persisted final completions and final replies requiring recovery from
withdrawable unfinished attempts. The resolve hook accepts only `review-attempt`;
recording rejects a withdrawal marker. The new completed-result test refuses withdrawal
for all three result cases, retains import/recovery and asserts that no new native call
is admitted. Existing interrupted-recording and RC2 recovery tests also pass. I found no
supported completed-result path that withdrawal makes dispatchable again. I1-2 concerns
unknown-state handling, not a failure of these completed-result tests. The already logged
`recovery-needed` settlement limitation remains open and is not re-raised as a blocker.

**5 — Qualification probes: the exception is correct.** A valid qualification attempt
is evidence for a project-wide receipt, not a subject/lap awaiting canonical recording.
Reporting it while its processes are alive, then excluding the stopped attempt from
pending laps, avoids making successful qualification permanently block a new deliverable.
The classifier implements that distinction before ordinary result classification.
`Boundary.test_clear_project_final_attempts_and_the_command` verifies that the seven
validated probe attempts do not leave the boundary pending. Receipt validation and source
binding still govern whether a subsequent real review may launch; this exception does
not qualify the modified adapter for live use.

## Verification and coverage

I reran each complete suite in its own process, with bytecode writes disabled and
temporary fixtures under `~/Projects/amc-probes/`. The fixtures were removed afterwards.

| Command | Result |
|---|---|
| `python3 -B -m unittest discover -s common/tests` | 142 passed |
| `python3 -B -m unittest discover -s claude/tests` | 134 passed |
| `python3 -B -m unittest discover -s codex/tests` | 275 passed |

No tests were skipped. Runs used checkout `84c2d9bf`; compared with the reviewed
`38371fb9`, its only change under the three product areas is the documentation entry
adding `deliverables-claude/` to `claude/AGENTS.md`. Runtime source, templates and tests
are identical. The requested diff passes whitespace checks, and the full approved
protected-wording patch passes the reverse-apply check.

The takeover tests genuinely invoke the real commands and both adapters. Their evidence
covers clear transfers in both directions, Claude pending intent as source and inactive
target, scoped Claude withdrawal, retained completed results, shared brief markers and
nested identity preservation. It does **not** prove the entire C1 matrix: besides I1-1,
the new tests do not exercise Codex-owned pending questions/revisions and their withdrawal
through both transfer directions, or missing-source cases in the nested layout. Their
fixture's `withdraw` helper always writes `host: claude`. Existing Codex unit tests cover
parts of that state handling but use mocked boundary reports for some transfer cases;
those are not substitutes for the claimed real integration matrix.

The instructions, scoped design paths, usage reader/audit changes, progress projection,
restart journal handling and approved addendum changes otherwise follow the plan.
The page's committed test remains static, as the handback discloses; this review does not
claim a live Artifact rendering or a real-user intake/clear cycle. Its native reviewer
qualification is also not rerun here.

H1, H2, package rebuild/smoke, the modified adapter's native qualification and the
separately deferred reviews remain open exactly as the handback states. This reply does
not perform or approve those actions. I1-1 adds a Codex-owned integration correction;
I1-2 is for deferral. Only this review reply is changed and committed by this request.
