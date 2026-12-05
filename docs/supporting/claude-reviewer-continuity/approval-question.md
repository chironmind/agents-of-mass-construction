---
type: decision
summary: Pending exact maintainer approval of the independently ready Claude RC2 adapter plan.
---

# Decision needed: Claude adapter implementation

Do you approve Claude implementing the independently ready RC2 adapter plan at 97289be9 (plan SHA256 cb678794ccc8cefe92b6cb60c42cf19f66e3f4af62426330f476fc440d97f758)? It replaces the Claude edition's review command with isolated, tool-free fresh Codex reviews, complete evidence and context checks, split-aware records, accurate usage and interruption recovery. Codex reviewer continuation and a Claude same-vendor reviewer route remain unavailable in that edition. Approval retains normal usage, the600000-byte ceiling including12000 reserve, pre-code observation/estimate/forecast gates and five RC2-code review laps; it does not authorize installation, push, merge or publication. The approved parent plan requires this separate adapter-plan approval before implementation.

Choices:

- **Approve Claude adapter plan (Recommended)**
- **Request plan changes**

Independent review is ready at3/5, with all10 findings resolved. The full source,
verbatim author corrections and reviewer exchanges are committed. This decision
concerns the exact plan, not a hypothetical implementation. The first implementation
steps observe the protocol and measure the full review packet and cycle forecast;
if their gates fail, the plan requires a concrete correction or split decision.

Additional consequences retained from Claude's plan: every required review input
must be supplied because the reviewer has no checkout tools; projects gain committed
qualification receipts and lap metadata; qualification uses seven synthetic Codex
sessions and must be repeated when its adapter, CLI, model, effort or schema binding
changes. More stringent admission can refuse an old-style review. Existing skills,
agents, progress pages, permission settings and defaults remain as scoped in the plan.

The exact question, options and digests are bound in `approval-question.json`.
No owner answer has been recorded. Parent approval is not relabeled as this decision.
