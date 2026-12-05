---
type: handoff
summary: H3/H1/H2 and offline RC3 checks are complete; Codex recording now honours the shared lock. All 557 tests and eight offline probes pass, with one reporting criterion explicitly deferred. Native qualification and independent reviews remain pending.
status: local-validated-integration-pending
---

# Current handoff — 2026-11-16

Claude's P5 adapter is implemented and reviewed once. Its confirmed takeover blocker
H3 was fixed at `bad2b294`; H1 (HEAD in status), H2 (deliverable-scoped spec-change
proposals) and the package smoke were completed at `40d18221`.

The subsequent offline RC3 work found and fixed a pre-existing Codex recording-lock
gap. All three suites now pass: common 143, Claude 137, Codex 277. Eight offline
probes cover real host recording, cross-process locks, replacement baselines,
legacy records and isolated packaged recovery. The rebuilt package smoke passes.
See [offline-validation.json](../reviewer-continuity/rc3/offline-validation.json)
and [offline-triage.md](../reviewer-continuity/rc3/offline-triage.md).

The B1 audit reconciles all 33 retained Codex review laps; no activity was observed,
with historical server-request coverage explicitly unknown. RC3-LOCAL-2 records
that Codex's report omits foreign-host usage; this is policy-deferred, not a passed
mixed-usage criterion. No additional model session or review round was launched.

The remaining work is current-source native requalification, RC3/RI integration,
the applicable R3/R4/R6 reviews, and owner acceptance before any separately
authorized installation or release. [claude-handover.md](claude-handover.md) now lists
the actual remaining work and supersedes its old request to implement P5. Minor
known issues stay deferred; no live qualification or independent approval of the
new lock correction is claimed.

The earlier checkpoint below is retained as history. Its outstanding P5/H3 and
local test/package status have been superseded by the current handoff above.

## Historical implementation checkpoint — 2026-11-15

Latest source checkpoint: **ea4325b6** (good GPG signature). Repeated deliverables,
Codex scope binding, foreign/legacy reviewer compatibility and the native/local
presentation release path are implemented. `local-implementation.md` explains what
changed; `local-validation.json` binds the evidence. Four actual takeover tests
still fail until Claude adopts the boundary hooks. No implementation review or
live integration is claimed. Give `claude-handover.md` to the later Claude session.

The owner asked: "Ok, are we able to proceed with the rest of the changes?"
Continue the local implementation approval in `../approval.md`. Do not restart the
stopped sizing-review loop or request permission for unchanged authorized scope.

## Previous reusable checkpoint — RC2

Completed and reusable: P1 selectable questions, P2 review admission, RF1 reviewer
fallback, RC1 common/Codex continuity, the adopted release-readiness policy, and now
RC2's Claude reviewer adapter. Reuse their reviews with their exact provenance;
current native qualification still requires an exact matching binding.

RC2's Claude-authored closeout and RC3 handoff are:
- `../../claude-reviewer-continuity/rc2-review-validation.json`
- `../../claude-reviewer-continuity/rc2-review-closeout.md`
- `../../claude-reviewer-continuity/rc3-handoff.md`

Root verified all 24 cited path/hash pairs and all ten product bindings in
`../../claude-reviewer-continuity/resumption-2026-11-15/closeout/root-verification.json`.
Signing these records completes the original step-10 local closeout. The author's
"awaits root signing" language describes its handoff boundary, not unfinished code.
No author or review process remains running at this checkpoint.

Product trees are `claude 4607151d03cd2e78f0bb956cbb4b7c8c598de587`,
`common 97dcadb6be736916a12dc248611f4272b3b5ccb4`, and
`codex 0da4ea15652c9e6c50c1fe1fd82bc1aab886d26b`.

## Verified evidence and limitations

- The three selected transport fixes are signed at `f08d6db7`: interrupted artifact
  recovery, exact CRLF bytes, and final shutdown protocol validation.
- All 488 tests pass (common 128, Claude 105, Codex 255) at those exact code bytes.
  Only two AGENTS fact lines changed later; final documentation/inventory checks
  passed. Evidence reuse is explicit, not a claim that suites ran again.
- The repaired source passed all N1-N7 with exactly 12 native threads, no retries:
  4 accepted laps plus 8 qualification/interrupted threads, each counted once.
  Canonical receipt SHA256:
  `23764b07019abed955e98bbd1f5cc7479f58d03e82b6154b654ac966232c3f7b`.
  Earlier failed/incomplete and superseded qualification records remain unchanged.
- The existing controller reports all three RC2-code children settled at the same
  product trees. Exact proof: `rc2-effective-review-readiness.json` in the RC2
  resumption folder, committed at `297df062`.
- Transport T2: raw **not ready**, effective ready after attributed policy triage.
  All three selected fixes are independently RESOLVED, no new findings. The sole
  remaining raw item L1-3 is the already-deferred extreme MCP initialization-envelope
  limitation; model review turns still stop before send. Preserve both verdicts.
- Host H1: raw ready, no findings. Docs D1: raw ready, one MINOR timing-description
  finding deferred. Four of five allocated calls were used; the spare host lap is
  unused and does not transfer to another subject.
- Known issues retain L1-3, the docs timing wording, root's first-turn wording
  observation RC2-DOC-1 and RC2-A1-A6. No individual owner acceptance is inferred.
  Minor findings do not create an automatic fix or review loop.
- The native route offers ten declared tools. Its guarantee concerns accepted
  records after activity checks, not containment or a tool-free thread. Codex
  continuation remains unavailable in both editions.

## Codex-first implementation and remaining handover

The controlling owner instruction is recorded verbatim in `codex-first-decision.md`.
**Do not launch or resume Claude from this conversation.** Prepare the remaining
approved Codex/shared work first; accumulate Claude work in `claude-handover.md`
for the owner's later session. This replaces the previous Claude-coordinated
execution order, not the final integration/release requirements.

The following authorized local preparation is implemented; its final validation record
distinguishes passing checks from pending cross-edition integration:

1. Necessary Codex RC3 corrections and offline compatibility checks, within the
   approved inventory. Retain Claude/live cross-edition cases and reviews as
   pending in the handover; do not call Claude to unblock local preparation.
2. P3 common deliverable context/lifecycle, including the existing readiness path
   integration in `readiness-inventory-correction.md`.
3. P4 Codex entry paths, controllers, grants, transitions, package and tests using
   that context. Prove repeated intake/spec cycles without changing old records.
4. P6 Codex optional Sites projection, export and native/local fallback. Actual
   hosted settings stay disabled without the separately authorized qualification.
5. P7 Codex documentation, checks and a concrete hand-in for Claude's later work.

P3/P4 and the P6 native/local/export release path are now implemented as local
preparation. See `local-validation.json`, `local-implementation.md` and the updated
`claude-handover.md` for source bindings, outcomes and remaining gates. RC3 remains
incomplete: Codex offline compatibility is improved, but live integration is deferred. Keep
local work and evidence honest about those states; do not represent preparation
as an integrated or released implementation. Preserve the approved review scopes,
remaining allowances and required review evidence. Claude-dependent review and
qualification belong in the handover rather than another call from here.

Next, the owner's Claude session handles its P5 adapter, remaining
RC3/RI work and applicable reviews using the handover. All integration and release
gates still apply before a combined change lands. Offline Python tests for all
three suites remain permitted; no Claude model session is needed to run them.

## Existing owner authority and boundaries

The exact protected lifecycle/Sites patch is owner-approved, recorded at `908eb811`
in `protected-wording-decision.md` and `protected-wording-approval.json`. The patch
was prepared at `a5ee65f6`: `proposed-protected-wording.diff`, SHA256
`dd4b209fd331beb8b4174ae70e4bcca77d274fd179aa96883e3dc71bd1cfe3d4`.
Apply the common/Codex portions with their relevant implementation; leave the
Claude portion to the later handover under the owner's revised order. The Claude portion follows the RC2 addendum at `632c9c9f`.
No new charter decision is pending. No hosting or publishing is authorized.

Codex never edits `claude/`; the owner's later Claude session authors its changes.
Root owns signed AMC commits. Any required Claude review is deferred and recorded,
not silently treated as passed.
No installation, merge, push, publication, live-project or hosted trial is authorized.
The unrelated untracked `docs/supporting/claude-usage-feedback/` belongs to another
session; do not read, edit or stage it. Private scratch stays under the existing
ignored usage-feedback `dump/`.
