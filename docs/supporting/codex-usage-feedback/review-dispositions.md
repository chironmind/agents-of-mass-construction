---
type: log
summary: Plan review findings and proposed fixes; reviewer confirmation is recorded separately per lap.
---

# Plan review dispositions

## Lap 1 — not ready

Actual reviewer: Claude Opus 5.5, xhigh, Claude Code 2.1.322; 11 blocking and 6 minor
findings. Exact reply and input hashes: `reviews/plan-lap-1/`. The fixes below are
proposed resolutions, not a claim that Claude has confirmed them yet.

| ID | Finding | Fix and proof required |
|---|---|---|
| 1 | Saved host state crosses deliverables | C1 adds read/resolve boundary hooks, saved-state inventory, answer/withdrawal flow and start refusal; P3/P5 and A16 cover both hosts |
| 2 | Incomplete entry-point routing | C1 routing table covers skills, terminal argument and PBBM revision in all states; completed revision refuses, new active-scope input is preserved; A17 |
| 3 | Implementation review subjects/timing undefined | `review-subjects.md` defines R0–R7 and RI, providers, complete inputs, timing and lap budgets; further partition needs an approved amendment |
| 4 | Splitting resets review limits/findings | C3 preserves parent remaining budget across children and integration, with explicit quotas/starting laps and single finding ownership; A20 |
| 5 | CLI update permanently blocks reviews | Runtime `amc_preflight.py --review-budget --root PROJECT` performs finite synthetic requalification, saves a bound receipt or actionable checkpoint; A5 |
| 6 | New budget rejects ordinary existing work | P0/P2 require baseline spec/plan/brief/code admission and in-flight compatibility; provisional cap cannot land if routine packets fail; A19 |
| 7 | ID/raw answer and provenance ambiguity | C2 adds selection_source as relay-asserted provenance and exact raw-answer mapping for authorizing kinds; all other text is non-authorizing; A2 |
| 8 | Unqualified hosted publication can ship | C4 rejects sites settings until recorded owner-authorized synthetic hosted qualification; absent/failed trial yields disabled hosted release; A22 |
| 9 | Permission/recovery data may be published | C4 allowlists verified stage/approval/wave questions after redaction; permission/recovery/unknown render generic pending text; A13 |
| 10 | Claude adapter plan lacks owner approval | P5 and Claude handoff require Codex review and recorded maintainer plan approval before implementation |
| 11 | Start journal has no recovery exit/ID rule | C1 adds status/resume command, explicit Resume/Abandon/Stop, preserved-byte recovery and reserved IDs including closed journals/committed decisions; A18 |
| 12 | Legacy-byte guarantee conflicts with pointer updates | C1 enumerates three pointer exceptions and exact prior handoff snapshot; risk/validation proof narrowed accordingly |
| 13 | Project-level decisions have no indexed home | C1 adds project-decisions root distinct from legacy/scoped decisions and updates issues path validation |
| 14 | Site bindings collide with transition bindings | C4 adds dedicated closed site_bindings key preserved by transition; A22 |
| 15 | P1 lacks deliverable identity before P3 | C2/P1 define implicit legacy or null context; indexing invalidates both v1/v2 pending scopes; A21 |
| 16 | Stage marker loses deliverable attribution | C1 defines new indexed marker and legacy compatibility for both readers; A21 |
| 17 | Charter path amendments incomplete | Proposed RULE-5 intake and RULE-36 issue-candidate paths now explicitly match C1 |

No finding has been accepted unfixed. No implementation has started.

## Lap 2 — not ready; all 17 lap-1 findings resolved

Claude explicitly marked all 17 previous findings RESOLVED. Four new findings remain
in `reviews/plan-lap-2/reply.json`; the following are proposed fixes awaiting lap 3.

| Lap-2 ID | Finding | Proposed fix |
|---|---|---|
| 1 (blocking) | Arbitrary cap rejects the already successful 361,671-byte packet | C3 derives the candidate from verified window minus reserves: 672,000 at 1M; the routine packet gate and failure/revision path remain |
| 2 (minor) | Preserved ideas may become pending state | C1 records them as non-pending project unapplied-input records and explicitly excludes them from boundary blockers; A16/A17 |
| 3 (minor) | Pending source-host intent during takeover is undefined | C1/P5/handoff require source-hook refusal before host changes, intact saved state and successful takeover after settlement; A11 |
| 4 (minor) | Brief-set split type and effective lap status omitted | C3 covers all three subject types and shared declarations/admission/status fields; P2 owns common checker/procedure/tests and runs all suites; A20 |

The next lap is limited to these findings and the fix diff under RULE-12. No new broad
plan review or implementation is requested. The approval brief summarizes the same
reviewed behavior; only final review-state records will be completed after a verdict.

## Lap 3 preparation — usage stop, no completed lap

Prepared 43,088 visible bytes for a focused check of the four lap-2 fixes. The usage
gate returned `stop: claude_10080 92.0% resets 1794639600`: 92% observed weekly use plus
1% estimated lap and 3% save reserve exceeds the configured 95% maximum. No Claude
process or effort probe was launched for this attempt; no verdict is claimed.
Only two review laps are complete. All four lap-2 fixes remain externally unconfirmed.
Preserve `reviews/plan-lap-3/` and use a new attempt name for a later third completed lap.

## Lap 3 — ready with edits; all four lap-2 findings resolved

The maintainer authorized the remaining weekly reserve in
`usage-reserve-authorization.md`. The new `reviews/plan-lap-3-attempt-2/` attempt completed
with actual Claude Opus 5.5 / xhigh, explicitly resolving all four lap-2 findings and
returning two minor findings. This is the third completed lap; the usage stop above is
historical. These fixes await focused lap 4 confirmation:

| Lap-3 ID | Finding | Proposed fix |
|---|---|---|
| 1 (minor) | Inactive-host pending state and missing source adapter lack a settlement route | C1 permits scoped inactive-host withdrawal through the common command, reuses explicit source-root options in both directions and requires actionable refusal/retry routes; P5/handoff/A11 test source/target pending and missing adapters |
| 2 (minor) | Split parent's old verdict can block completion and new parent laps can bypass quotas | C3 adds parent split status, aggregate verdict/gate completion from every child and cross-part subject, preserves historical verdicts and rejects new parent dispatch/recording; P2/A20 cover completion and refusal |

No finding is accepted unfixed. No implementation has started. Lap 4 checks only these
two findings and their fix diff, including defects introduced by the fixes.

## Lap 4 — ready with edits; both lap-3 findings resolved

`reviews/plan-lap-4/` records actual Claude Opus 5.5 / xhigh resolving both lap-3 findings.
One new minor finding remains: the parent aggregate omitted RULE-12's checked fixes
after review limits. C3/A20 now count those fixes as settled, require a recorded apply-fix
choice for blocking findings, preserve original verdicts and disclose not-re-reviewed
coverage. Required checks, review subjects and any newly authorized follow-up still block
until complete. This proposed fix awaits focused lap 5, the final standard lap.

No finding is accepted unfixed. No implementation has started.


## Lap 5 — ready; all findings resolved

`reviews/plan-lap-5/` records actual Claude Opus 5.5 / xhigh, Claude Code 2.1.322,
returning **ready**, explicitly resolving the remaining lap-4 finding and reporting
no new findings. Five review laps are complete. The earlier usage-stop attempt is not
counted as a completed lap. No finding was accepted unfixed, and no post-review fix
remains unreviewed or requires another lap.

Final reviewed planning revision: `4bbbf509` (last contract fix `aaed16f4`). Later
changes only complete review, validation and handoff records; reviewed plan behavior
is unchanged. The maintainer's scoped reserve decision covered laps 3 through 5;
normal project settings stayed unchanged. Implementation-plan approval is still pending
under RULE-25. See `approval-brief.md` and `handoff.md` for the approval subject and limits.


## Maintainer approval and P0 execution

The maintainer approved the reviewed plan on 2026-11-12: `approval.md`, commit `eced6859`.
This supersedes the earlier pending-approval checkpoint. P0 evidence and unresolved
qualification gates are in `p0/report.md`; implementation review R0 has not started.
