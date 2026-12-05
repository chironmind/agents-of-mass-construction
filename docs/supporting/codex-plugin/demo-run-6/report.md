---
type: log
summary: Run 6 delivered all ten briefs and passes 198 fresh tests; post-run audit finds validator/type mismatch, archive Git friction, a mid-run host upgrade and substantial orchestrator context cost.
phase: 1
status: post-run checks complete; owner browser demo accepted 2026-11-06
---

# Run 6 post-run report

The user reported the run complete and requested post-run checks. This observer stayed
in the AMC repository, used the installed **Codex edition 0.1.1** as the checker, and
did not start a model session in project-t or change the application. All 74 installed
package files still match the run-5 reviewed package manifest. This run did not use the
later source-only intake, review/approval or PBBM corrections.

Final local main: `cffa76e215b16215091c307d4ddbdee08ac8237f`. Run window from native
session metadata: **2026-11-05 20:41:25Z–2026-11-06 05:01:22Z**, about 8 h 20 min,
including user pauses and the final conversation. Delivery: one phase, six waves,
ten merged briefs, six separate stage sessions and 172 commits after setup `128d894`.

## Fresh checks

| Check | Result | Evidence |
|---|---|---|
| `python3 -m unittest discover -s tests` on final main | **198 tests pass**, 5.978 s test-runner time, exit 0 | `unittest.json`, `private/postrun/unittest.stderr` |
| `python3 -m compileall -q src tests` on final main | **Pass**, exit 0 | `compileall.json` |
| Installed checker status | **done**, next command null, ten briefs merged | `status.json`, `records.json` |
| Document caps | **Pass** across tracked active Markdown | `records.json` |
| Generic frontmatter validation | **97/100 accepted; 3 failures**, detailed below | `records.json` |
| Saved stage/controller state | Stage lock absent, controller lock free, one main worktree | `records.json` |
| Archive index flags | All **692** exactly match the saved original flags; all `H` | `merge-verification.json` |
| Local merge provenance | Second parent equals approved phase head; merge tree equals phase tree | `merge-verification.json` |
| Merge and final handoff signatures | Both verify successfully | `private/postrun/signatures.stderr` |
| Preservation | All 153 tracked active files, HEAD, Git status/index flags and AMC JSON state unchanged | `check-preservation.json`, private before/after snapshots |

The exact spec commands ran with temporary files and bytecode redirected under this
work's ignored `private/postrun/` directory. Tests use synthetic source responses and
temporary loopback listeners. No app data, live source collection, archive/reset,
cleanup, commit, push or package update was performed. The working tree is clean.
Local main remains ahead 174 / behind 1 relative to the already-present origin ref;
no remote fetch or publication was part of these checks.

## Review and decision trail

There are **22 completed Claude reviews**, plus one preflight probe, and no failed
review attempts among the 23 saved review manifests. Every native reply was parsed again
with the installed extractor and matched to its saved verdict, session and bundle hash.
All used **claude-opus-5-5 / xhigh**, including the probe's verified effort command.
The preflight is counted separately, never as a project approval. See
`review-validation.json`; raw outputs remain in the project's ignored evidence.

Completed laps: spec 2, plan 2, brief set 3, contracts 2, adapters 5, and one for each
of the other eight build briefs. None exceeded the default five-lap allowance.
Across the 13 subjects, the last historic verdict is `ready` for two and
`ready with edits` for eleven. The old installed policy then fixed minor findings
and used checker rechecks; this is not eleven unresolved blockers or eleven final
independent READY verdicts. The source-only review-loop correction will use remaining
laps to review such fixes again. The adapters subject used all five laps, so its
post-cap treatment is a separate case.

The nine intake questions retain their exact options and answers. The six root
transcripts contain 20 user-message records after excluding injected instructions:
six stage invocations, nine intake answers, three approvals, and two status/next-step
messages. Four of those invocations were PBBM (plan, briefs, build, merge), confirming
the continuity defect reported during the run. These are observed interactions, not
a count of every internal checker/reviewer decision.

The one product known issue is visible `__Contributors__` boilerplate. It was first
added without a recorded explicit deferral answer. Closeout called out that history
and disclosed the limitation before the user's session-scoped local merge approval.
Do not rewrite the earlier addition as though a contemporaneous owner decision existed.
Merge approval was recorded during the run. The owner subsequently confirmed browser/demo
acceptance on 2026-11-06; see `../run6-iteration/owner-direction.md`. This later acceptance
does not alter the chronology above.

## Usage and context

The installed ledger was copied and refreshed **in memory only**. It resolves all 177
worker registrations and measures all 183 registered Codex sessions: six orchestrators
and 177 workers. Observed model/effort bindings match their ledger registrations.
The six ordinary-chat orchestrators used **gpt-6-astra / xhigh**. Workers used
gpt-6.1-sol: 85 writers/56 checkers/2 scouts at medium; 8 design writers at high;
23 builder sessions at high and 3 at xhigh.

| Stage | Registered Codex sessions | Input tokens | Of which orchestrator |
|---|---:|---:|---:|
| Intake | 13 | 8,386,290 | 7,259,393 |
| Spec | 13 | 12,978,370 | 10,224,511 |
| Plan | 18 | 15,610,256 | 12,425,346 |
| Briefs | 45 | 28,495,054 | 18,103,664 |
| Build | 89 | 100,718,677 | 71,892,300 |
| Merge | 5 | 13,953,145 | 6,540,884 |
| **Total** | **183** | **180,141,792** | **126,446,098** |

Registered Codex output: **791,794** tokens, including 169,221 reasoning-output tokens.
Codex input already includes **174,936,960 cached-input tokens (97.1%)**; do not add
cache counts again. Orchestrators account for **70.2%** of registered input. Builders
account for 19,014,384 input tokens across initial work and fixes.

Separately, 35 host guardian sessions share the run's project/window; 34 have counters
totalling **76,099,420 input** and **64,824 output** tokens. One has no counters, which
is unknown rather than zero. Their metadata identifies `codex-auto-review / low` but
does not expose a parent binding, so their stage attribution is left unknown. They are
not silently charged to AMC builders or used to claim the ledger covers the entire host.

The 22 Claude reviews report **1,070,005 input/context tokens** (44 uncached input,
51,870 cache read, 1,018,091 cache write) and **509,976 output**. The separate preflight
adds 3,321 input/context and 160 output tokens. These are observed counters, not price
or account-quota estimates. Latest saved account windows are account-wide and include
other activity; their movement cannot be attributed to this demo alone.

`demo/audit.py` was run for the exact window and exited 0, but reports **zero requests**:
it searches Claude project transcripts and does not attribute Codex orchestration or
Claude reviews executed in isolated reviewer directories. Its zero is not zero usage.
`native-usage.json` and `context-shape.json` are the relevant evidence. No detailed
Codex input-source split, unique-context estimate or cross-provider price comparison
is claimed. Some native tool payloads are opaque; they are not decoded or interpreted.

## Findings and next work

1. **Frontmatter vocabulary mismatch — new source correction needed.** Generic
   validation rejects `AGENTS.md` (`type: agents`), `README.md` and `docs/sources.md`
   (`type: reference`). The run already noted the AGENTS template mismatch; post-run
   checking found the two reference documents as well. Align supported document types
   with the templates and actual documentation, with focused regression checks. This
   failed documentation check is separate from the passing application tests.
2. **Archive exclusion does not prevent Git refresh warnings — new correction needed.**
   The run recorded `git merge --no-ff` refreshing denied archive paths. The builder
   temporarily set skip-worktree on 692 entries and restored their exact original flags
   before completion. Cleanup is verified; the workaround should not become repeated
   model-written orchestration. Investigate a consistent archive/index strategy with
   interruption-safe restoration and preserving the active-project boundary.
3. **Long build context remains expensive — follow-up design needed.** The build parent
   has 584 distinct cumulative-counter updates, a largest observed request of **244,489
   input tokens**, and one compaction record. Its 71.9M cumulative input is 39.9% of
   registered AMC input. Fresh stage contexts worked; a single large stage still grew.
   First measure and reduce unnecessary parent reads/report payloads. If insufficient,
   design saved wave-boundary renewal explicitly. The new PBBM continuation fix does
   not itself solve within-stage growth.
4. **Host version changed during the qualification run.** 195 native sessions report
   Codex 0.166.0 and 23 report 0.167.0; the first 0.167.0 session starts at
   2026-11-06 02:48:29Z, and merge uses 0.167.0. Both risk reports name 0.166.0.
   Record this as a release-fact qualification gap under RULE-30. Recheck the host facts
   before treating the next demo as a controlled comparison; successful tests alone
   do not verify a new host's delegation/permission/transcript contracts.
5. **Known-issue provenance needs an explicit owner decision at insertion.** The
   closeout disclosure was useful, but the earlier automatic insertion lacks its own
   deferral answer. Retain this history and make the intended RULE-36 decision path
   explicit in future runs; do not silently promote an out-of-scope observation to an
   accepted limitation.
6. **Already fixed in source, not tested by this demo:** intake commits at the end of
   the stage, clearer inline spec/plan/brief approvals, minor-fix follow-up reviews
   while laps remain, and continuous PBBM with fresh stage threads. See
   `../intake-stage-commit/`, `../review-followup/` and `../pbbm-continuation/result.md`.
   Refresh the package at the demo boundary to test those changes. The PBBM synthetic
   user-reply probe is separate from this product run and is not counted here.

The source catalogue enables Anthropic Agent SDK, OpenAI Python SDK, InfoQ and GenAI
Stack Exchange. Named-product coverage partly uses recorded community substitutions.
The user's browser demo should assess whether this produces useful recent news; the
198 synthetic tests do not establish that subjective result or current live availability.
This report assesses the saved source evidence; it does not repeat live source research.

## Comparison limits and retained evidence

Run 4 delivered three phases/18 briefs with 37 Codex reviews and 230 pytest tests;
run 6 delivers one phase/10 briefs with 22 Claude reviews and 198 unittest tests.
Run 6's intake explicitly selected source-provided text with no model calls, manual
refresh and no reading history. Its stack/check choices also differ from run 4.
These are not identical application workloads or fixed host/model conditions, so
the runbook's 124.7M Claude-context figure versus this run's counters is not a controlled
vendor-efficiency benchmark. Future comparisons should pin the agreed product scope,
semantic intake answers, package bytes and host versions.

Both risk reports have been added to `../../risk-check-data.md`, naming their actual
levels and applied or retained mitigations. The report, native metadata/counters,
review validation and preservation records remain here; raw diagnostic and transcript
extracts are ignored under `private/postrun/`. `postrun.py` reproduces the checked
revision's tests/record audit and refuses a different HEAD. Review replies and full
run transcripts still need the normal archive step before any cleanup. No archive
or cleanup was requested or performed in this post-run check.
