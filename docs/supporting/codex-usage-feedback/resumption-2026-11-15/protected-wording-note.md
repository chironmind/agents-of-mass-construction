---
type: supporting
summary: Exact proposed lifecycle and Sites charter wording, pending maintainer authorization; no protected files changed.
status: proposed
---

# Protected wording proposal

[The patch](proposed-protected-wording.diff) translates the approved lifecycle/Sites
contracts into the protected charter and addenda. It creates no new rule IDs, product
features or review rounds. Its SHA256 is
`dd4b209fd331beb8b4174ae70e4bcca77d274fd179aa96883e3dc71bd1cfe3d4`.

| Wording | Approved basis |
|---|---|
| One active deliverable, fresh intake/spec after completion, independent approvals | `../plan.md` D1/D3; `../contracts.md` C1; `../charter-proposal.md` RULE-5/6/10/16/33 |
| Stable indexed roots, legacy preservation, shared project context, scoped records and handoffs | Plan D2/D3/D7; C1; charter proposal RULE-15/18/22/27/36 |
| Active/history progress and portable scoped designs | C1/C4; charter proposal RULE-28/34 and both addenda |
| Optional private Sites, explicit opt-in, native fallback, separate hosted qualification | Plan D6/P6; C4; `../approval-brief.md` qualification limits |

Common RULE-3/11/12/13/25/32/36/37 and both addenda's reviewer-continuity wording
remain byte-for-byte unchanged. Scoped issue paths and provenance are clarified in
RULE-22, preserving RULE-36's distinction between policy deferral and an owner's
specific acceptance. The existing project policy record stays project-wide. Selectable
questions and review admission (D4/D5) are unchanged.

## Authority and application order

`../approval.md` approves implementation but reserves protected amendments to the
maintainer. `../approval-brief.md` states: "This plan does not authorize Codex to edit
maintainer-only files." No answer or permission is created by this proposal.

The remaining concrete decision is whether the maintainer authorizes this exact patch,
with Codex applying only its common/Codex portions and Claude applying its own portion
at the affected gates. This is separate from the already approved feature scope.
It does not authorize hosting, installation, live-project trials, publication or merge.

1. RC2 first applies its already-authorized
   `../reviewer-continuity/claude-protected-wording.diff`, through Claude.
2. RC2/RC3 settle before P3 implementation. Once specifically authorized, apply the
   common portion before P3's affected behavior; apply the Codex portion before P4/P6's
   affected behavior. The combined proposal may be selected by file for these gates.
3. Claude's lifecycle portion is based on the result of its RC2 patch, not the current
   live addendum. Claude applies it before P5's affected behavior, alongside its separately
   reviewed and maintainer-approved adapter plan. It leaves artifact/approval/clear
   behavior intact. Do not apply its hunks to live Claude source from Codex.

## Local applicability evidence

Prepared against `d10bf7bd79ff368f124f06242e336012120a8f74`.
[The applicability receipt](protected-wording-applicability.json) binds all live,
intermediate and proposed hashes, including the pending RC2 patch. `git apply --check`
and application succeeded in an isolated ignored scratch copy in this order: pending
Claude RC2 patch, then this proposal. The resulting files matched the proposed hashes;
live charters remained unchanged. This is an applicability check, not an independent
review or an implementation test. No tests, reviews or commits were performed.

The separate [readiness inventory correction](readiness-inventory-correction.md) records
the integration needed because readiness code was added after the original P3 inventory.
