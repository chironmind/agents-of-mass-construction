---
type: log
summary: RC-integration/codex lap2 independently resolves three blockers; one carried and three new MINOR limitations remain policy-deferred.
---

# RC integration Codex lap2 triage

Claude returned **ready** on product `bfcac2d762d6afd8187abe6e2d75c15505a0a9b2`, review source `a0ed4af3c1e0ac7ed61429fa7b3acabeaa2a3aa5`. It independently resolved original L1-1, L1-2 and L1-3 using the complete original scope, exact five-file repair delta and regression evidence. Raw resolutions remain in reply.json/review.md. L1-4 remains NOT RESOLVED; new L2-1/L2-2/L2-3 are all MINOR. Parent policy defers all four without fixing, individual owner acceptance or waiver. No further code-review lap is due; original subject usage is 2/5.

L2-1 is incomplete retained-index legacy-baseline coverage behind unverified continuity. L2-2 is the already-disclosed pre-existing qualified-from-standalone own-deletion gap. L2-3 is a NEW defensive concern introduced by the repair: malformed/hostile committed revision text can become a Git option and write a file after the clean check. The hash gate still prevents a false tombstone, but does not prevent that filesystem side effect. No normal native-generated full-commit-ID failure is demonstrated; no hostile command or new probe was run. It must not be described as an old limitation or merely cosmetic provenance.

Existing current validation is 149 common + 137 Claude + 290 Codex = **576 tests**, with the current 96-file portable package `2f0e3775509598cb1039a2cd690a6fce84945d8850654a3e156f0f2a7397fae9` passing the source-denied smoke at this candidate. This triage runs no tests/model calls and changes no product source. Current-product native qualification remains declined/unverified. Paired review dispositions can be complete while RC3 aggregate qualification/settlement remains incomplete; no installation, release or owner acceptance follows.

```amc-review-triage
{
  "policy": {
    "path": "docs/supporting/review-policy.md",
    "sha256": "39731d5f9c05dfb9f5ea885d944b0e68548858389ae0e4c788f343239deef345"
  },
  "review": {
    "path": "docs/supporting/codex-usage-feedback/reviews/rc-integration/codex-lap-2/review.md",
    "sha256": "fd5ced48e7a5e5467933f00958494373a0f325d23e3c16ea8d4188dac06910d3"
  },
  "actor": "orchestrator",
  "findings": [
    {
      "id": "L1-4",
      "original_severity": "MINOR",
      "severity": "MINOR",
      "disposition": "deferred",
      "location": "codex/scripts/amc_review_session.py:435",
      "origin": "new functionality",
      "issue": "RC integration Codex L1-4: Foreign recording can leave an interrupted Codex continuation session unrecoverable (carried at lap2)",
      "requirement": "Cross-host same-subject recovery preserves canonical foreign records and retained private attempts without treating them as fresh resend authority; linked RI/Codex L1-1 and RI/Claude L1-2.",
      "trigger": "A continuation attempt is interrupted in a nonterminal state; host transfer passes the incomplete Codex review boundary, Claude records the canonical pending lap, and Codex later tries to recover its old continuation session.",
      "impact": "Session admission remains blocked by its nonterminal index, while recover_pending tries native verify_lap on the foreign canonical lap and fails. Committed canonical records remain intact, but normal Codex continuation recovery can remain unavailable.",
      "evidence": "Lap2 independently retains this finding NOT RESOLVED: recover_pending still verifies a foreign canonical lap with the Codex native verifier, and the boundary still omits review-session state. This carried path remains code-path inference, not a new reproduction; the L1-1/2/3 fixes do not repair it.",
      "reason": "Retain original MINOR deferred classification: requires an interruption plus transfer and a foreign recording; current product continuation qualification is unverified/declined. No canonical loss or ordinary uninterrupted-path failure is shown. This is not individual owner acceptance or a claim that all existing session recovery works.",
      "recovery": "Before transfer, settle or canonically record all pending review state while its deliverable remains active and preserve every completion. If a foreign canonical lap already exists with a stalled private session, retain that lap, private attempt and index; stop automatic retries or duplicate model calls and seek scoped diagnosis. Do not hand-edit/delete the index or manufacture native provenance. Reopen when continuation use is authorized/scheduled or concrete ordinary-flow impact is demonstrated."
    },
    {
      "original_severity": "MINOR",
      "severity": "MINOR",
      "disposition": "deferred",
      "id": "L2-1",
      "origin": "incomplete earlier fix",
      "issue": "RC integration Codex L2-1: A retained session index can still break a sidecar-less legacy baseline",
      "location": "codex/scripts/amc_review_session.py:385",
      "requirement": "Legacy missing-sidecar compatibility requires a fresh baseline without invented previous checkpoint hashes; incomplete coverage of L1-3.",
      "trigger": "Behind qualified continuity, a subject retains an old Codex session index and its immediately preceding lap is genuinely sidecar-less with no native frontmatter.",
      "impact": "Replacement can retain old index hashes in previous_* fields, so canonical recording refuses the new baseline and the completion remains reply-validated. The tested no-index legacy baseline correction remains valid.",
      "evidence": "Independent lap2 code-path inference: Session.replace retains self.previous, complete fills previous hashes from it, and the new shared guard correctly refuses nonnull hashes without prior metadata. Existing regression proves only the no-index case. No new execution of this retained-index/sidecar-less combination occurred.",
      "reason": "Original MINOR retained as incomplete earlier fix. This is latent behind unverified continuity and needs a sidecar-less lap after native-indexed history; no supplied current ordinary flow is shown to produce that combination. It is not claimed fixed or included in the proven baseline acceptance.",
      "recovery": "Keep current-source continuity disabled/unqualified as recorded. Preserve the legacy lap, old index and any completed result; stop repeated recording/resend attempts on this combination. Do not invent a sidecar or hand-edit checkpoint hashes. Reopen before authorizing the affected continuity workflow or on owner scheduling; a future fix should clear previous_* hashes specifically for metadata-less replacement and add the retained-index regression."
    },
    {
      "original_severity": "MINOR",
      "severity": "MINOR",
      "disposition": "deferred",
      "id": "L2-2",
      "origin": "existing limitation",
      "issue": "RC integration Codex L2-2: Qualified baseline after standalone own-host review can reject a later deletion",
      "location": "codex/scripts/amc_review_session.py:329",
      "requirement": "Own-host replacement baseline coverage after standalone history; the already-disclosed qualified-from-standalone deletion gap.",
      "trigger": "Qualified continuity constructs a fresh baseline with no retained index after an own-host standalone lap, and the current committed fix deletes or renames one of that lap\u2019s project inputs.",
      "impact": "Own-context required-input coverage can refuse before dispatch because no retained before-image/current path covers the deletion. Current unqualified preferred and Codex fallback routes are unaffected; no record is lost.",
      "evidence": "Independent source assessment repeats the possibility disclosed in lap1 repair-validation.md. New deletion tombstones intentionally cover foreign prior metadata only; no new own-host/qualified deletion reproduction was performed. The existing rule predates this repair.",
      "reason": "Original MINOR retained as an existing fail-closed limitation, not hidden as a regression introduced by the foreign tombstone fix. Qualification remains unverified; no current ordinary route failure is established.",
      "recovery": "Do not enable or claim qualification for this affected continuity combination. Preserve the actual committed deletion and previous result; stop on missing-context refusal rather than creating a placeholder or omitting required context. Reopen when that workflow is scheduled, applying proven committed-deletion attribution to own-host inputs without retained before-images and adding its regression."
    },
    {
      "original_severity": "MINOR",
      "severity": "MINOR",
      "disposition": "deferred",
      "id": "L2-3",
      "origin": "new functionality",
      "issue": "RC integration Codex L2-3: Malformed committed foreign revision can be parsed as a Git option",
      "location": "codex/scripts/amc_review_session.py:285",
      "requirement": "Foreign deletion provenance must identify a real immutable commit without allowing revision text to become a Git option or mutate files during evidence preparation.",
      "trigger": "A malformed or hostile committed foreign sidecar supplies a revision or fallback dispatch head that is not a full hexadecimal commit ID, including a value beginning with a dash, symbolic ref or relative ref.",
      "impact": "Git show can parse a dash-prefixed value as an option, including an output-file option that writes into the checkout after the clean-tree check. A non-commit ref may also be misreported as the tombstone revision. The content hash still prevents a false tombstone or admission of omitted context, but does not prevent this filesystem side effect.",
      "evidence": "New defensive concern introduced by the L1-2 repair, identified by independent code-path review. prior_lap copies revision text and Session.packet passes it to git show without a full-commit check. No hostile command, file-write probe or new runtime reproduction was executed for triage.",
      "reason": "Original MINOR retained under parent policy: malformed/hostile committed metadata is required; ordinary native-generated full commit IDs are unaffected and no normal-workflow regression is demonstrated. The new filesystem risk is explicit; it is neither an old limitation nor negated by the later hash comparison. No individual owner acceptance is implied.",
      "recovery": "Use only valid full hexadecimal commit IDs in foreign sidecars and their dispatch heads. Inspect suspect metadata before packet preparation; preserve it and stop rather than passing it to Git, auto-editing it or running a proposed unsafe command. Reopen on owner scheduling or evidence of ordinary native metadata being affected. A future repair should validate full hex IDs and committed-object type before reading the prior blob, then retain fail-closed coverage on invalid provenance."
    }
  ]
}
```
