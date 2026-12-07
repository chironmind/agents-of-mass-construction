---
type: log
summary: plan-phase-2-charter-wording: the user's answer, word for word.
---

**Asked:** The plan proposes new wording for two entries of the Claude addendum to the charter (shown in chat): the review rule now names the Claude reviewer as Codex's fallback and as a setting, and the model rule puts the Claude reviewer on Opus. Only you change the charter. When should it be applied?

**Options:** Apply it now (Recommended) — A writer puts the plan's exact wording into the addendum and its pinning test, the Claude tests run, one commit on the phase branch, before the plan's approval. | At the merge — As phase 1 did: asked again at the merge stop; the briefs are written against the current wording. | Don't apply — Keep the current addendum; the phase's built behaviour then contradicts it.

**Answer:** Apply it now (Recommended)

The wording is the plan's `### Wording for the maintainer` (docs/deliverables/d0003-public-ci-and-marketplace/phase-2/plan.md): the RULE-2 entry and the RULE-3, RULE-12 entry of claude/CHARTER.md, with the ADDENDUM constant in claude/tests/test_host_layer.py replaced in the same commit.
