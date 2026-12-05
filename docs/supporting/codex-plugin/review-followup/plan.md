---
type: plan
summary: Re-review fixes of minor findings within the lap budget and make document approval readable in chat.
status: implemented in source; Claude review ready; not installed during run 6
---

# Review follow-up and approval presentation

## Authority and observed cause

The maintainer responded to the run 6 spec observations, verbatim:

> 1. My concern is that by fixing minor issues we introduce major problems, so if we still have laps available we should probably use them, unless there is something that concerns you. 2. Sounds good

Item 2 accepts the proposed inline approval brief, a walkthrough option, and explicit
finding-resolution evidence. No further questions or options were presented. The earlier
observations and proposal are in `../demo-run-6/spec-observations.md`.

The maintainer then asked, verbatim:

> does this drift from the claude charter too much?

The first draft also changed review of unrelated user-requested edits. That was broader
than necessary and is withdrawn. Keep the amendment to review-loop fixes, with the
minimum resume guidance needed to make that loop work. Existing exhaustion policy stays. The original two
RULE-12 texts match except for the reviewer name; this is a deliberate shared-policy
candidate to evaluate for both editions after the demos, not a Codex-only capability.

This direction authorizes the Codex edition's RULE-12 amendment: minor fixes also receive
Claude review while laps remain. The existing direction that Codex changes receive Claude
Opus 5.5 / xhigh review remains in force. The original Claude edition is untouched. Run 6's
installed 0.1.1 package stays frozen; this work is for the next package update, without a
version bump, installation, commit, push, or rewriting the completed demo spec.

## Implementation

1. Amend Codex RULE-12 and the glossary definition only to require follow-up Claude
   review for minor fixes while laps remain. Preserve the five-lap default, narrower
   reviews from lap three, severity definitions, usage gates and the existing post-cap
   policy. Do not consume unused laps when review is ready and no fix is pending.
   Approval-stage user edits keep their existing gate-only path unless the owner
   requests another lap. RULE-16 corrections and changes never start a lap. This is
   not a general new review requirement.
2. In the shared procedure and build stage, send all open findings, blocking first,
   plus applicable gate notes to a fresh fixer. Gate the result, then run another lap
   while budget remains, even when the only fixes were minor. Minor checker notes alone
   also take the existing final-fix path, now followed by review while budget remains.
   Keep the last-lap behavior: unresolved blockers go to the user under the existing
   choices; final minor fixes get a gate but no automatic extra lap, and unfixed minors
   need the owner's recorded leave-unfixed decision. No new stop or early-acceptance
   pathway. Existing acceptances exclude named findings from fix tasks and lap triggers,
   while later prompts carry their decisions alongside the unchanged historical list;
   do not call an accepted finding fixed. A new regression remains a new finding.
3. Append `## Outcome` after each saved fix and at review completion, below the latest
   lap's existing sections, preserving the original reply and
   Open findings. Map finding IDs to later review evidence, final checker/fix evidence,
   or explicit acceptance. Record the gate, fix/review commits, laps used and remaining,
   and whether final edits have Claude coverage. No new hashes or state schema. Resume
   uses these records: a saved fix whose follow-up review is due runs that review next,
   without redoing the fix. At the cap, a gate-verified minor fix remains identified as
   not re-reviewed by Claude. KNOWN-ISSUES continues to hold accepted limitations only.
   Resolve the previous lap's document diff baseline from the commit that added its
   file, not the latest commit touching it: appended outcomes must not hide the fixes
   from the next review. Code reviews retain their explicit reviewed worktree HEAD.
   Both ordinary setup and the build fixing marker carry standing accepted-as-is and
   leave-unfixed decisions from every lap of that subject, not just its last lap.
   Later NOT RESOLVED replies do not revoke them; only a later user decision can.
   Append and commit the outcome immediately in the main checkout before any merge,
   question, dispatch or builder stray check, so the audit record cannot block a merge
   or appear as stray work from another builder.
4. Only when an approval question is about to be asked (spec, configured stop, or the
   existing spec-change approval question), obtain a concise approval brief from a usage-gated, fresh
   read-only writer, with before/after stray checks, bound to the exact current document
   revision and source line references. It covers goals/non-goals, phases or work being
   approved, important decisions, exact checks, risk mitigations, accepted limitations,
   lap count/review coverage, and what approval permits. The orchestrator supplies the
   review/gate/mitigation facts it already collects for Approval by explicit path and
   line range; the writer does not infer them or scan supporting records. The orchestrator sees this
   bounded report, not the whole document (RULE-1). Include it verbatim in the recorded
   approval question. Refresh it after a document edit. Label current readiness and
   Claude's historical verdict separately, including checker-only final fixes. No brief
   writer is dispatched for a no-stop `approved after review` approval.
   Both readers are expressly forbidden from writing any file, including normal writer
   side-note files; observations go in their report for the existing recording procedure.
5. Add Walk through the document to normal document approval options, keeping Approve
   first and retaining Request changes and any stage-specific choices. Do not replace
   unrelated continuation or scope-decision questions; keep at most four options. If
   a particular decision already needs four options, offer the walkthrough in the
   accompanying text as a free-text request rather than dropping an existing choice.
   A walkthrough is read-only: a fresh reader explains requested sections with source
   links under the same usage/stray checks, returning a bounded report; without named
   questions, explain each section briefly in document order. In chat, show it
   before asking for approval again; in controller mode include it in the relayed
   question text so the user actually sees it. It never means approval, never changes
   the spec, and does not itself rerun gates or reviews. A request for changes follows
   the existing Approval procedure. The walkthrough's decision record is staged for
   the eventual approval commit, included with an edit's gate commit if edits follow,
   or saved in the existing stopping checkpoint if the user stops. No new per-answer
   commit convention and no changed intake behavior.
6. Update host Ask guidance to reference this presentation, and use the spec's existing
   reference to shared Approval. Leave runtime scripts, schemas, review prompts, model
   settings, RULE-11, RULE-13, RULE-16 and the original Claude edition unchanged.

## Validation

Review the plan first, implement the approved direction, then have Claude review the
exact patch and final files until ready. Retain prompt, reply, model/effort evidence and
input hashes under this directory, with private scratch under `private/`.

Walk through these cases against the written procedure: minor fixes on lap 2; ready
with no changes; a checker-only minor fix; existing owner-edit and RULE-16 paths;
remaining findings and minor fixes at lap 5; an owner-requested extra lap carrying an
accepted finding; resume after a saved fix but before its review; and a walkthrough
without an approval answer in both chat and controller. Run the existing Codex suite
and reference/rule checks. Exercise the existing review CLI with `--previous` on a lap
that carries both `## Outcome` and `## User decision`, checking that finding IDs carry
and resolve correctly without parsing those later sections as findings. A synthetic
Git history must also prove that a later outcome append cannot hide the document fix
from the next lap's diff. No new tests
that only assert prose. Verify the installed
package and original Claude baseline hashes remain unchanged. The live demo is not
restarted or used as a test fixture.
