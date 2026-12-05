---
type: log
summary: Owner explicitly permits Claude reviews from Codex while keeping implementation with Codex; prior blanket prohibition on Claude sessions no longer applies to reviews.
---

# Review-only direction — 2026-11-16

Owner, verbatim:

> What do you need Claude for? You should be able to ask it for review just not for implementation

This supersedes the review prohibition in the earlier Codex-first instruction.
Codex may send the prepared committed work for independent Claude review using
its qualified route. Codex continues implementation and triage; no Claude author
session or permission to edit files is granted. Existing review subjects and lap
counts remain intact. This does not start an automatic repeat-review loop.

Start with R3's pending shared deliverable-lifecycle component review. The user's
current direction permits this review of the already-prepared component; the
remaining RC/native integration prerequisites stay visible and no release or
integration readiness is inferred from a component verdict. Reuse settled reviews
at their actual source bindings. Apply release-readiness-v1: fix demonstrated
release blockers/regressions, record nonblocking findings for later.

The dispatch is one review-only lap on the existing R3 subject (lap 1 of its five
allocated laps), with complete source and tests, a measured packet, normal usage
checks and the unchanged qualified fresh Claude route. No implementation, native
qualification campaign, installation, merge, publication or new allowance is
part of this review-only instruction.
