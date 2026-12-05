---
type: log
summary: Maintainer-approved review-policy parity for Claude to apply after the demos; Codex implementation and review evidence linked.
status: policy agreed for both vendors; Claude implementation pending
---

# Handoff to Claude: review minor fixes while laps remain

## Maintainer decision — 2026-11-05

The maintainer's concern was that fixing a minor finding can introduce a major problem.
After narrowing the Codex change to RULE-12 and discussing charter drift, the maintainer
confirmed, verbatim:

> agreed we should have this for both vendors, want to note this down somewhere for claude

The policy is agreed for both editions. This turn records the decision for later Claude
implementation after the demos; it does not change the running plugin, install a new
package, or authorize a commit, push or merge. This is shared workflow policy, not a
vendor-specific capability. The earlier direction and its scope are in the
[reviewed plan](review-followup/plan.md).

## Agreed behavior (RULE-12)

- After a minor review finding is fixed, run the checks/checker and another independent
  review if laps remain. Include minor checker notes fixed during the review loop.
- Keep the five-lap default, existing focused review from lap three, usage gates and
  existing behavior once the lap limit is reached. Do not use all five merely because
  they are available; stop when findings are accounted for and no review is due.
- At the cap, final minor fixes retain the existing checker-only path unless the user
  requests another review. Record that coverage accurately in the outcome and any
  approval question covering those edits. Accepted findings are not fixed findings.
- Keep the existing approval-stage user-edit exception, RULE-16 change process and
  one-shot authority. The approved change is not a general expansion of review scope.
- Preserve opposite-provider review: **Claude builds, Codex reviews; Codex builds,
  Claude reviews**. In the Claude edition, the additional lap is a Codex review.

Example: minor fixes after lap 2 receive lap 3; minor fixes after lap 5 get the existing
checker-only treatment, with that limitation disclosed, unless another lap is requested.

## Explicit plan coverage — 2026-11-05

The maintainer added, verbatim:

> the plan approvval has the same issue as the spec review we should make sure the spec fix also applies to plan

Apply the shared review policy to specs, phase plans, brief sets and code changes;
it must not be a spec-only fix. The Codex spec, plan and briefs stages already call
the same shared review/Approval procedures, so both the follow-up review and the
approval brief/walkthrough cover plan. No extra source patch was needed for plan.

Exercise both spec and plan when validating the Claude port and the next Codex
package. A plan approval must give its phase goal, waves/briefs and important
dependencies or decisions, risks and any proposed spec changes through the host's
approval presentation. Preserve existing stage-specific choices and stop behavior.
See [run 6 plan observations](demo-run-6/plan-observations.md) for the repeated symptom
on the old package and verified source coverage.

## Port from the reviewed Codex source

The [implementation result](review-followup/result.md),
[exact patch](review-followup/implementation.patch), and
[final source hashes](review-followup/final-verification.json) describe the reference
change. Claude Opus 5.5 / xhigh returned
[ready](review-followup/reviews/implementation-lap-3/reply.json); 137 Codex tests passed.
Those checks validate the Codex change, not a future Claude port.

Apply the equivalent narrow amendment to root `CHARTER.md`, `GLOSSARY.md`,
`reference/stage-common.md`, and `reference/stages/build.md`, using their Codex
counterparts as references. Preserve the Claude edition's later v1.5 work, native
approval/clear-context flow, checker behavior and host capabilities; do not copy whole
Codex files over them. Have Codex review the Claude plan and implementation.

Keep these fixes together with the review-loop change:

1. Record finding resolutions and review coverage in durable outcomes. Commit those
   records before a merge, question, dispatch or another builder's stray check.
2. Use the commit that **added** the previous lap file as a document review's diff
   baseline (`git log -1 --diff-filter=A --format=%H -- <lap-file>`). Using its latest
   commit after an outcome append can hide the actual fix from the next review.
3. On resume, carry standing accept-as-is and leave-unfixed decisions from **all laps
   of that subject**, not only its last lap. Preserve accepted limitations across a
   later NOT RESOLVED reply, and reuse a saved fix before its due follow-up review.
4. Keep the original reviewer reply and historical Open findings intact. Fixed findings
   stay in review history; accepted limitations belong in `docs/KNOWN-ISSUES.md`.

The Codex patch also includes an approval brief and optional read-only walkthrough.
That presentation work is separate from the agreed RULE-12 parity amendment; use it
as a reference while preserving Claude's existing progress-page and approval flow.

Validate the Claude port with its root test suite, relevant plugin checks, and the
resume/accepted-finding cases in [validation](review-followup/validation.md). Adapt the
synthetic parser and Git-baseline probes to the Claude edition where needed. Follow
with a live demonstration; source review and unit tests are not demo acceptance.

Current delivery state: Codex changes are reviewed in source only. Run 6's installed
Codex 0.1.1 package and the original Claude edition remain unchanged by this work.

## Separate Codex PBBM defect

The maintainer reported that pbbm required another invocation after plan approval.
The [continuation defect record](demo-run-6/pbbm-continuation.md) identifies the
single-stage guided instruction and disconnected controller/one-shot setup as the
cause. This is not desired parity: pbbm must remain one user invocation through the
authorized chain, with internal fresh contexts and real decisions. The minor-review
and approval-presentation fixes did not address it. The separate
[PBBM continuation fix](pbbm-continuation/result.md) is now implemented in Codex source:
one chat relay drives fresh native stage threads, with approvals in that same invocation
and bounded one-shot authority. Claude Opus 5.5/xhigh reviewed it through READY; all
162 tests pass. The installed run-6 package and original Claude runtime remain unchanged.
The actual user-reply probe and refreshed-package demo remain pending; do not count
source review as demo acceptance or port Codex's transport into Claude's host flow.

## Codex 0.2 follow-up — 2026-11-06

The owner accepted run 6's browser demo and authorized the independent Codex iteration in
[owner direction](run6-iteration/owner-direction.md). Its [result](run6-iteration/result.md)
adds owner-linked known-issue decisions, frontmatter vocabulary correction, read-only
Codex auditing, archive-index recovery, saved wave renewal and native visual workflows.
Candidate-to-accepted limitation records and portable visual evidence may inform later
Claude work. This is a record for that review, not a Claude source patch or authorization
to extract a common base. Native image/browser availability and context transport remain
host-specific. The original Claude package is preserved byte-for-byte.
