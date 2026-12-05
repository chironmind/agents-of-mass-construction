---
type: log
summary: Run 6 spec review outcome, owner feedback, and proposed approval presentation improvements.
status: observed
---

# Spec review and approval observations

Observed 2026-11-05 from AMC's checkout, without writing to the running demo or
changing its installed Codex 0.1.1 package. RULE-12, RULE-13, RULE-18, RULE-36.

## Owner feedback, verbatim

> two observations from the spec stage. 1) the spec stopped at ready with edits, why? did we exhaust the 5 review laps? Are we saving the suggested edits in the known-issues.md? or do we not use claude review for that status? 2) The tool asks for the spec.md to be reviewed, does it expect the user to open it in another terminal? If so, isthere a more user frindly way to do this?

## Verified sequence

The project is `~/Projects/project-t`; paths below are relative to it.
Its `amc.json` sets `review_laps` to 5. Two reviews completed, both recorded as
`claude-opus-5-5`, effort `xhigh`:

| Record | Outcome |
|---|---|
| `ec5766b`, `docs/supporting/reviews/spec/lap-1.md` | Not ready: one blocker and nine minor findings. |
| `6be1ca5`, spec gate round 3 | Fixes passed the checker. |
| `58ddc51`, `docs/supporting/reviews/spec/lap-2.md` | Claude confirmed all ten earlier findings resolved; ready with edits, with two new minor findings. |
| `a6da3a1`, spec gate round 4 | Ranking precedence/score and unavailable-network handling changes passed the checker. This commit includes the spec/glossary edits. |
| `666864e` | Milestone records completion of lap 2's minor fixes. |
| `c1feb93` | Reviewed draft checkpoint awaiting owner approval. |
| `d9facdd` | Owner approval recorded while this observation was being investigated. |

The pause observed by the owner was the mandatory spec approval, not exhaustion of
the review allowance. Under installed `reference/stage-common.md` (Claude lap,
steps 4–8), only blocking findings trigger another Claude lap. Minor findings are
fixed by a fresh writer and rechecked without another Claude lap. Thus the final
edits have checker validation, not a new Claude verdict of `ready`.

The original findings and suggested fixes remain in the two review Markdown files.
The pending approval record and checkpoint handoff explicitly say the final two
findings were fixed and gate 4 passed. `docs/KNOWN-ISSUES.md` was empty apart from
its template: it is for accepted limitations, including findings the owner explicitly
leaves unfixed, not findings already fixed during review (RULE-36).

## Presentation observed

The spec orchestrator's native transcript is session
`01a1ad97-7f1d-7340-83a3-ab523460b9bb`, with verified project cwd. Its approval
message linked `docs/spec.md`, summarized the single phase, stated Claude's last
verdict and both completed fixes, summarized two risk mitigations, and offered
approval or changes. It did not display the full specification. The saved question
is `docs/supporting/decisions/spec-approval-20261105.md`.

Installed `reference/host-codex.md` requires summaries and approval terms; a file
path alone is insufficient. This run supplied a summary, but the owner's feedback
shows the distinction between the historic review verdict and current readiness,
and the route to fuller document inspection, still need clearer presentation.

## Proposed improvements, not implemented

- Lead with current state: "Ready for your approval: 2/5 Claude laps used; all
  findings addressed; final checker passed." Separately preserve the historical
  verdict and explain that the final minor fixes were not re-reviewed by Claude.
- Present an inline approval brief covering goals, exclusions, phases, important
  choices, checks, risk mitigations, remaining limitations and what approval permits.
- Offer "Approve spec", "Walk through the spec", and "Request changes". A walkthrough
  displays the full specification in chat or explains its sections before asking for
  approval again. Retain the file link for readers who prefer an editor; do not assume
  the host can open it automatically. A walkthrough is not approval.
- Add a durable resolution section or companion record mapping each final finding
  ID to its fix and checker evidence. Keep Claude's original reply unchanged, so
  its historical "Open findings" list cannot be mistaken for current unresolved work.

These are presentation/audit recommendations, not changes to the review policy or
the running demo. No source, installed package, charter, or demo file was changed
for this investigation.
