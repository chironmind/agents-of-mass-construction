---
type: supporting
summary: Authorized Claude plan review laps, corrections and verified baseline pins for the Codex d0003 phase 2 companion.
---

# Codex d0003 phase 2 review and verification

## Authority and reviewer

The maintainer answered **“Approve Claude review for phase 2”** to:

> May I send the phase 2 plan and implementation review packets to the logged-in Claude Code reviewer? They’ll contain the approved brief, relevant routing/settings/receipt and test excerpts, the scoped diff, and test results. The earlier approval covered phase 1.

Authority: `docs/deliverables/d0003-public-ci-and-marketplace/phase-2/codex-brief.md`
→ `## Task`, `## Context`, `## Tests that pin this behaviour`, `## New names`;
`docs/supporting/codex-d0003-phase-2/plan.md` → `## Decisions`,
`## Implementation and evidence`. Deliverable: `d0003`.

All four plan laps used logged-in Claude Code 2.1.341, each in a fresh safe-mode/restricted
session, with no file or shell tools and empty MCP. Requested model/effort:
`claude-opus-5-5` / `xhigh`; each JSON reports `claude-opus-5-5` in `modelUsage`.
Verdicts, findings and resolutions below come from `structured_output`.
Raw packet/result root: `docs/supporting/temp/codex-reviewer-choice-20261210T105534Z-1/`;
each `planN.txt` is the input, and `planN.json` holds the result and session ID.

## Baseline and signed plan

Source baseline: `b9e17384f8cb7a4d740747508db0057641d0ce01`.
After the final plan correction returned **ready**, signed plan commit
`1ec52a40cfda5782b2ac5d68a74d848a22206bc9` added only
`docs/supporting/codex-d0003-phase-2/plan.md`; its sole parent is that baseline.
The record writer independently verified the commit, sole parent, good signature
(`git show -s --format='%H%n%P%n%G?' 1ec52a4`, signature status `G`), plan-only
changed paths and `main` at that plan commit. Both the current index file
`docs/deliverables.md` and its version in the signed plan commit have SHA-256
`dc30e826e610aa04f642061c526934168e563a8ef7a01f5d79f8d168f7631b83`.
These are record-time checks; they do not assert implementation verification.

## Plan review findings and corrections

| Lap | Verdict and findings | Correction and review scope |
| --- | --- | --- |
| 1 | **not ready**. Three **BLOCKING** findings: uncertain executable lookup could stop working Claude routes; existing fixtures could depend on installed Claude; receipt values and precedence were underspecified. Two **MINOR** findings: selected-provider preflight reuse was unclear, and the `always` history prohibition conflicted with pending-result recovery. | Added tri-state lookup preserving Claude on indeterminate results; injectable/synthetic version boundaries; exact receipt fields, reasons and precedence; selected-provider/binding reuse rules; explicit recovery and pending-result exceptions. |
| 2 | **ready with edits**. All five lap 1 findings **RESOLVED**. One **MINOR** verification gap: the full suite needed to exercise a machine without Claude, and existing version mocks had to remain effective. | Required module-qualified `amc_review_budget.cli_version`, a controlled PATH without Claude for the full suite, retained tool/PATH evidence and a scope question for outside-scope failures. This was another full proposed-plan review with supplied source/test context. |
| 3 | **ready with edits**. Lap 2’s remaining finding **RESOLVED**. Two **MINOR** findings in the correction: multi-name `command -v` was not portable, and silent missing-tool skips could hide lost coverage. | Replaced the guard with one lookup per tool; required verbose suite output, every skip/reason, and a vetted PATH repair plus rerun for missing-executable skips. This was a scoped correction review of the remaining finding, complete change since lap 2 and introduced defects; the complete corrected plan was supplied. |
| 4 | **ready**. Both lap 3 findings **RESOLVED**; no findings. | Scoped verification of the two step 8 mechanical corrections and directly introduced defects, using the corrected step, prior findings and actual tool-resolution probe. It did not rescan the whole plan or product diff. |

Final plan verdict: **ready**, reached by lap 2 resolving the original findings,
lap 3 closing its remaining verification gap, and lap 4 closing the correction’s
two mechanical evidence gaps. This is plan-review readiness; implementation review
and product verification are separate.

## Plan packet provenance

SHA-256 values were computed directly from each input file; session IDs were read
from the corresponding result JSON.

| Input | Session ID | Input SHA-256 |
| --- | --- | --- |
| `plan1.txt` | `fa335a32-85ce-41ed-a579-222112feb6e1` | `4d216651cbf281417d5ff41f535c925e0ea220aa1472116c569e31220c0c8bd8` |
| `plan2.txt` | `05bcc9f2-8569-49b1-9fd3-a97d08933490` | `309e924ee43507be45a4ae1bf8605f1c111c2b69b0b93c6082e5acbe8f8c8750` |
| `plan3.txt` | `54f85dc4-14b2-4ea4-b4b3-e80548dbeb13` | `2446a02ac26c6f4e4704531d32d7260bcfca38df90c7166b1b1ed57fc631aff1` |
| `plan4.txt` | `1fc1784f-5ef6-4f78-9394-1e5769019b29` | `27f64b67b575e4318e86ab30638ca59a03de5f62bfa2db6a315a238709b1e159` |

## Initial submitted implementation validation

Evidence root: `docs/supporting/temp/codex-reviewer-choice-20261210T105534Z-1/`;
`verification.txt` records the builder’s checks. Build-time main/worktree HEAD and
index were checked against the signed plan and index pins above. Tested product diff
SHA-256: `33624a834ff35e8206275f4d049e8161184cd59153f9de1b5178ffba7126922d`,
covering exactly the brief’s twelve Codex paths; shared/Claude trees and charters
were unchanged.

Both required test classes preceded product edits. `red.log` records 15 tests,
17 assertion failures and 26 errors, including independently reported subtests and
expected missing interfaces. Initial focused green: 15 passed. An intermediate
37-test compatibility run exposed a fixture missing its native review-step PID;
the corrected fixture distinguishes live from indeterminate pending outcomes.
The local checker also required correction of unknown invocation-cwd handling;
focused coverage now includes that case and a usable later absolute PATH candidate.
The checker then reported no remaining findings at the tested diff digest above,
including historical receipts, recovery, binding and admission paths.

All test runs used repository-local `amc_check temp` folders as `TMPDIR` and
`PYTHONDONTWRITEBYTECODE=1`. Commands started at the build worktree root; the exact
brief command’s `cd codex/tests` was local to its shell. The approved brief’s
frontmatter test was JSON-decoded and run verbatim as Bash, retained in
`exact-brief-command.txt`:

```sh
T="$(python3 common/scripts/amc_check.py temp --label brief-test)" && cd codex/tests && TMPDIR="$T" PYTHONDONTWRITEBYTECODE=1 python3 -m unittest test_review_policy.CodexReviewerChoice test_host_layer.CodexReviewerSettings test_review_policy.Policy test_review_migration test_host_layer.References test_review_policy.RoutedReview test_review_sessions
```

| Initial submitted check | Recorded result |
| --- | --- |
| Focused regressions, `final-focused.log` | 22 tests, 9.235s, OK |
| Exact brief, `exact-brief.log` | 92 tests, 39.977s, OK |
| Full Codex suite, `full-codex.log` | 341 tests, 154.768s, OK; 0 skipped |

The full run used `python3 -m unittest discover -s codex/tests -v`, `TMPDIR`
from `common/scripts/amc_check.py temp --label brief-test`, and controlled
`PATH=/bin:/usr/bin`; Python3, Git and gpg resolved individually, and Claude was
absent. Diff whitespace and stray checks passed. The literal leftover search found
only the two permitted negative assertions in `codex/tests/test_host_layer.py:204-205`
(`claude_reviewer`, `roles.reviewer`). Leak check: 0 hits, runtime names read.

Selected evidence SHA-256 values:

| Evidence file | SHA-256 |
| --- | --- |
| `red.log` | `acc42acd8253da12ccc8a5c04c308f6d2d2ca7d966181071a4f94ccb3d92cd1b` |
| `exact-brief-command.txt` | `46d83bd8e2e70fe8d529f2d9a0aae14f7493aac640c656cd7be0b90863983116` |
| `exact-brief.log` | `a0c2a6cd935f63385f617d701b295792c8b2baea5a475d51c2f2b9d9c0628fd2` |
| `full-codex.log` | `6f462d6010071b963ea086a88369f586b8542c9b569a51c17d251a71c67084ee` |
| `final-focused.log` | `ad9d850c3a2d2ca412120b6872fb0f2c118848897ac25bc8fbfe44734b8dc81d` |

Product tests used controlled or synthetic reviewer calls. No live deployment smoke
on the new provider route was performed. Actual external tool-free Claude reviews
are separate evidence; this section records no implementation-review verdict.

## Implementation, lap 1 and follow-up

On 2026-12-10, implementation lap 1 returned **ready with edits**, with five
**MINOR** findings. Result: evidence-root `impl1.json` → `structured_output`;
session `934b9f53-971d-449d-b2d6-73e0b1d2691d`. Input `impl1.txt` SHA-256:
`5409921caf31ed3a121f3380574de919d8eab3110a53a653552b4e0db7edf427`.
The same authorized fresh, logged-in, tool-free/restricted Claude reviewer route
requested `claude-opus-5-5` / `xhigh`; `modelUsage` confirms that model. The submitted
diff was `33624a834ff35e8206275f4d049e8161184cd59153f9de1b5178ffba7126922d`.
The 92/341-test results above describe this initial submission.

The local follow-up below is recorded in evidence-root `correction-audit.json`
and `impl2-verification.txt`; it is not an external reviewer’s second verdict.

| Finding | Local disposition and evidence |
| --- | --- |
| 1. Common Settings instructions could still offer Claude-edition reviewer choices/binding. | **Verified defect fixed.** Settings explicitly skips those common-page controls without forbidden key literals; its exact sentence is pinned in `CodexReviewerSettings`. The assertion failed before the text correction. |
| 2. An unrecorded validated `always` Codex result might permit another call. | **Concern disproved; regression added.** Existing `subject_scope` stops before selection under both `always` and `fallback`, with no native or Claude call and byte-identical original result files. No runtime guard was added. |
| 3. Detailed executable evidence might reach committed public records. | **Concern disproved; real-record regressions added.** Existing `Execution.update` keeps full ignored private manifests and renders fixed public fields. Tests read actual budget-preflight commits via `git show`; private PATH/candidate sentinels remain private. Canonical lap metadata contains only the bounded absence category. Storage was unchanged. |
| 4. `always` snapshots included Claude usage-window values. | **Verified defect fixed.** Snapshot selection retrieves only existing `codex_300`/`codex_10080` values. Mixed measured Claude/Codex windows are checked in private manifests and public metadata; default selection retains the complete shared snapshot. The original snapshot assertion failed before correction. |
| 5. Absence integration and combined receipts lacked real-case coverage. | **Coverage added.** Real version-subprocess ENOENT plus filesystem absence covers bare/absolute dispatch and both fallback policies; bare budget preflight covers both policies. Independent full-receipt assertions pin absence plus Codex stop and absence plus `never`, including basis/provider/route/reason/hash. Model transport remains synthetic. |

Four new regressions were exercised before runtime corrections: the corrected
before run (`correction-before-fixture-fixed.log`) ran 4 tests with exactly 2
failures, establishing the Settings and snapshot defects while pending protection
and public/private separation already worked. Retained earlier fixture failures
included a missing session mock, missing Git on restricted PATH and a nonempty
synthetic reviewer cwd; fixtures were corrected to include sessions, a Git-only
PATH and separate empty invocation cwd. These are retained in
`correction-before.log`, `correction-focused-initial.log` and
`correction-focused.log`, rather than presented as product defects.

## Corrected local re-verification

Corrected twelve-file product diff SHA-256:
`5812a282be289c869eb774851121deafa8e310b7c6d34cf89b31e2ce19ee9a73`,
on the same signed plan commit and unchanged index pin. The independent local
checker re-inspected all five dispositions and reported them closed at this digest,
including measured snapshot values and real ignore/Git boundaries. The external
correction review and subsequent local integration are recorded below.

The exact approved brief command was again JSON-decoded and run verbatim
(`correction-exact-brief-command.txt`). It passed **96 tests in 42.861s**
(`correction-exact-brief.log`). The full verbose Codex suite passed **345 tests in
159.226s, 0 skips** (`correction-full-codex.log`). Each used its own repository-local
`amc_check temp` `TMPDIR` and `PYTHONDONTWRITEBYTECODE=1`. Full-suite
`PATH=/bin:/usr/bin` was checked again: Python3/Git/gpg individually resolved;
Claude absent. No live deployed Codex reviewer was invoked.

Scope and whitespace checks passed. Corrected leftovers are only the permitted
negative assertions at `codex/tests/test_host_layer.py:205-206`; leak check again
reported 0 hits with runtime names read. Selected evidence SHA-256 values:

| Evidence file | SHA-256 |
| --- | --- |
| `correction-before-fixture-fixed.log` | `7f669a75309f2fd1af245004ba1ec93ea58ccc396d54fcdcc25eef71f71daffd` |
| `correction-exact-brief.log` | `a6ce3793ca36e66b0a677ba2e775328a005d7da0bbc4f3f3b2101c685a6f98ce` |
| `correction-full-codex.log` | `27f7500c11e035561b34ba9e4ce79214e4c034ce8c4612f34620cc348e4defaa` |

## Implementation, lap 2

**ready**. `impl2.json` → `structured_output` marks findings 1–5 **RESOLVED**
and reports no new findings, confirming the five dispositions above. This was a
correction review of the complete change since lap 1, relevant source including
the public evidence renderer and pending-result guard, previous findings and the
96/345-test results. Lap 1 reviewed the initial entire implementation; lap 2 did
not repeat that entire review.

Fresh session, same authorized tool-free/restricted logged-in Claude route;
requested model/effort `claude-opus-5-5` / `xhigh`, with that model confirmed in
`modelUsage`. Session `2bcaba7e-9f4a-4cca-a0d8-a79e848d2d21`.
Input `impl2.txt` SHA-256:
`12506e994724863bd155e68e8f5d1be53a36715e95b27c550b1e903f5f48cdb0`,
independently recomputed by the record writer.

## Local integration and remaining maintainer item

Signed product commit `c17618e4bddc6649fa36a9f8f0d2578fc653e3dc`, sole parent
signed plan `1ec52a40cfda5782b2ac5d68a74d848a22206bc9`, was fast-forwarded onto
local `main`. The record writer independently verified its good signature (`G`),
parent and local `main` ref. Committed Codex diff SHA-256, independently recomputed
against the plan commit, matches the corrected tested diff:
`5812a282be289c869eb774851121deafa8e310b7c6d34cf89b31e2ce19ee9a73`.
No push, release or installation is recorded.

Remaining maintainer item: proposed `codex/CHARTER.md` RULE-3/RULE-12 wording in
`docs/supporting/codex-d0003-phase-2/plan.md` → `### Wording for the maintainer`.
No charter edits were made; implementation review readiness does not enact that proposal.
