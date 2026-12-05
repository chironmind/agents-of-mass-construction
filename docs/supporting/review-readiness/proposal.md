---
type: plan-proposal
summary: Ship the agreed deliverable with recorded limitations; fix release blockers and regressions, defer other findings without review loops.
status: proposed
---

# Review for readiness, with recorded limitations

Source: [owner-direction.md](owner-direction.md). Applies to pre-v1 AMC maintenance and
both editions' project workflows. No new review is authorized by this proposal. The
existing RC2 review stop and signed evidence remain intact.

## Decision rule

Review asks whether the agreed deliverable can go live, not whether every conceivable
failure has been prevented. Use the deliverable's agreed acceptance criteria and operating
conditions; do not silently turn optional improvements into new release requirements.
The same principle applies to a document: it must support the next authorized stage.

| Finding | Action |
|---|---|
| Demonstrated failure that prevents the agreed use or violates an essential release constraint | BLOCKING: fix within scope before proceeding; owner may explicitly change the requirement or accept the specific risk. |
| Confirmed regression of previously working required behaviour caused by this change | BLOCKING: fix, narrow or revert the responsible change. Never automatically defer under the minor-issue policy. |
| Other functional defect, limitation or minor defensive improvement | MINOR: record in `docs/KNOWN-ISSUES.md` and defer under the adopted policy. No automatic fix, extra review or per-issue approval stop. |

"Defensive" describes a change's purpose, not its severity. A missing safeguard against a
credible serious security or data-integrity failure can block release. Conversely, a
recoverable interruption affecting a narrow administrative path need not block. Explain
the actual trigger, consequence and available recovery; do not invent probabilities,
data loss or a successful workaround. Unknowns are labelled unknown. If an essential
release constraint cannot be assessed from required evidence, identify that specific
decision/evidence gap; uncertainty alone does not make every hypothetical concern blocking.

## What every finding must say

- The affected workflow and requirement, concrete trigger, and user-visible consequence.
- Evidence: reproduced, demonstrated by the code path, or an unverified concern.
- Why it blocks the current release, or why recording/deferment is proportionate.
- Origin: confirmed regression, incomplete earlier fix, existing limitation, newly added
  functionality, or unknown. "First reported now" is not evidence of a regression.
- A proposed remedy or recovery, clearly labelled if untested; an owner-facing consequence
  of deferral, including any evidenced lost work.

Keep the existing BLOCKING/MINOR wire labels initially. Put this reasoning in the existing
`problem` text and the recommendation in `fix`; do not add another native protocol or
mandatory schema expansion merely to classify findings. The full original reply stays
unchanged. A classification correction is an attributed outcome with evidence, not a
silent rewrite or an author declaring their own work independently reviewed.

## Who decides what happens to feedback

The reviewer supplies evidence, impact and a recommended severity. The orchestrator makes
one recorded triage pass against the agreed release criteria before dispatching a fix:
fix before release, defer to known issues, or present a material risk/scope decision to the
owner. This is orchestration, not another independent review. Preserve the original label,
the final disposition and the evidence/reason for any classification difference.

The builder implements only selected fixes and provides validation; it cannot dismiss
findings or certify its own work independently reviewed. Demonstrated release failures
and regressions cannot be downgraded merely to get a ready verdict. Material uncertainty
or disagreement affecting whether shipping is acceptable goes to the owner with one
concrete decision. Clear non-blockers use the adopted standing deferral policy without a
new approval stop. The owner alone schedules deferred work or accepts a genuine blocker.

## Known issues and completion

`docs/KNOWN-ISSUES.md` is a disclosure and owner-controlled backlog. It holds non-blocking
limitations as well as explicitly accepted risks; its presence never means everything
listed was individually accepted by the owner.

Keep the existing short six-part line (date, issue, location, reason deferred, revisit
trigger, provenance link). The linked record contains the stable finding ID, trigger,
impact, evidence, recovery/uncertainty and disposition. Distinguish **deferred under the
adopted policy**, **explicitly accepted by owner**, **scheduled by owner** and **resolved**.
Policy deferral links the adopted project policy and classification; it never fabricates
an individual owner answer. A release blocker still needs its specific recorded decision.
Resolved issues leave the active list; their finding and resolution history remain.

Record every finding, including weak or disputed concerns with their uncertainty; reporting
one does not authorize fixing it. Only the owner schedules deferred work. Closeout presents
the new limitations and their consequences in a concise list, without asking the same
minor decision repeatedly. Undecided non-blocking priorities do not stop closeout or merge.
Existing owner approvals for merge/publication remain unchanged.

Readiness means no unresolved release blocker or unaddressed required-behaviour regression,
required checks passed, and other findings recorded with disposition. It does not mean
zero open defects. Use `ready` with disclosed deferred issues, not `ready with edits`
when no edits are required. Raw historical verdicts and finding IDs remain immutable;
current effective readiness and any accepted-risk decisions are reported separately.

Accepted/deferred issues do not re-open just because another reviewer notices them.
Reconsider only for changed evidence, impact, release requirements, or explicit owner
direction. Reference the existing ID and explain the change. A still-incomplete fix retains
the earlier ID; a genuinely separate defect gets a new one.

## Protect working behaviour when fixing blockers

1. Pin the before revision and identify the affected behaviour and boundaries.
2. Add or use a meaningful reproducer: it exposes the original defect before the fix and
   succeeds afterward. Use justified code-path evidence when execution is unavailable;
   disclose that limit rather than asserting a test passed.
3. Keep the fix narrow. Do not bundle deferred hardening or a redesign into it.
4. Run the relevant existing behaviour tests and real integration path for changed
   interfaces; retain any required project checks. Do not weaken tests to hide a failure.
5. If a previously passing required behaviour now fails, stop the fix, repair or revert
   it, and record the before/after evidence. No silent promotion to the known-issues list.
6. When review is authorized, review the blocker fix and affected behaviour. A deferred
   minor finding does not start another fix/review cycle. Owner review-stop instructions
   take precedence; disclose a locally tested but unreviewed fix honestly.

These controls reduce regression risk; a passing suite is not a guarantee of no defects.

## Bounded implementation

1. Maintainer adopts the [exact proposed charter changes](charter-amendment.diff), chiefly
   RULE-11, RULE-12 and RULE-36, with RULE-13 aligned. No agent edits the live charter here.
2. Shared wording: align `common/GLOSSARY.md`, the three review templates,
   `common/templates/known-issues.md`, `reference/stage-common.md` review/gate/issue paths,
   and the spec/merge/closeout instructions. Remove automatic minor-fix dispatch and
   universal zero-open-finding requirements; preserve independence and source evidence.
3. Shared checks: adapt `common/scripts/amc_check.py` issue provenance, review outcomes,
   split settlement/status and merge readiness to policy-deferred issues. Preserve the
   stable raw finding history, scope and lap counters. No quota or context changes.
4. Codex implements its checker/builder/writer and controller consumers. Claude adapts
   `claude/` from a bounded handoff on the same branch; Codex never edits that edition.
   Inventory host scripts/addenda for duplicated old semantics before changing them;
   maintainer alone changes addenda. Include the pre-v1 work-ledger/caller path so this
   rule is not limited to canonical AMC projects.
5. Existing accepted records keep their meaning. Activating the revised policy in an
   existing project requires a recorded adoption; do not silently reinterpret old reviews
   or convert blocked work to ready. New projects record the selected policy at setup.
6. Validate the focused behaviours below and all three required suites once after shared
   changes. Independent review remains stopped unless the owner later authorizes it;
   this document does not spend another review allowance or imply implementation readiness.

Proposed execution authorization, awaiting the owner: one independent review of this
policy plan, then implementation under the approved scope, then one independent review
of the implementation. Apply the proposed orchestrator triage and deferral rules to this
work under that scoped owner authorization. These are two calls for the new methodology,
not another review of the stopped RC2 sizing amendment. No automatic additional review
round, allowance reset, merge or publication. If a remaining release blocker requires a
further reviewed correction or a material plan change, present the concrete issue and
options to the owner instead of silently extending this sequence. Preserve all existing
RC2 evidence; return to its pending adoption/implementation after the policy change.

## Acceptance checks

- Minor defensive concern: recorded, release can proceed, no fixer/reviewer dispatched.
- Non-blocking functional limitation: same deferral path, owner can schedule it later.
- Serious defensive omission: evidenced release blocker, not downgraded by its label.
- Previously working required behaviour fails after a fix: regression blocks; deferred
  policy cannot bypass its failing test or remove its required coverage.
- Incomplete fix versus newly reported existing concern: correct origin, stable IDs.
- Already deferred issue: no automatic reopening; changed impact is explicitly recorded.
- Readiness/closeout with deferred issues: truthful disclosure and provenance, no invented
  owner acceptance, no forced minor fix or extra lap; blocker still prevents readiness.
- Legacy explicit acceptance, split quotas, source bindings and host behaviour remain
  compatible; arbitrary unrecorded omission is not a deferral.

No feature implementation, deployment, merge, automatic backlog execution, new review
transport or extra review cycle is part of preparing this proposal.
