---
type: decision
summary: Standing maintainer direction for fresh review allowances on substantive plan amendments in this AMC maintenance work.
status: approved
---

# Review allowances after a plan amendment

Maintainer instruction, verbatim:

> Let's double the allowance and keep going. Also the allowance should be reset every time we make an actual amendment to the plan as we're reviewing something fresh.

Source: the reply to `../claude-reviewer-continuity/astra-model-amendment/decision-proposal.json`, recorded with its exact scope in that folder's `allowance-decision.md` and `authorization.json`.

- The current Astra plan amendment has ten completed review laps available, starting at zero. Its first is lifetime RC2-plan lap6. The old five laps are history, not deductions from this new allowance. Stop at ready; ten is a maximum.
- Every later substantive plan amendment starts a fresh configured allowance. Record the changed scope, requirements, architecture or acceptance criteria, the before/after plan identities and its actual authority. Rewording, ordinary fixes within the existing agreed design, a new native session, a different reviewer or a failed verdict does not by itself create an amendment.
- Keep a separate cycle identity and its lap count. A work ledger may preserve monotonic lifetime numbering if the cycle's start, allowance and remaining count are explicit; it must never erase or relabel completed reviews.
- Carry all still-relevant findings and owner dispositions by their original identities. A fresh allowance neither resolves findings nor authorizes a previously unapproved change. First reviews cover the complete amendment and its required baseline; later review scope follows RULE-12 within that cycle.
- Review-count resets do not reset token quotas, enlarge packets, lower reserves, approve a plan, waive checks, or grant merge/publication authority. A split of an unchanged subject continues to share its existing allowance. The current ten-lap grant does not silently change all projects' default settings.

This instruction applies immediately to the current pre-v1 AMC maintenance campaign under RULE-25 and supersedes older work-record wording that treated every plan amendment as consuming one lifetime allowance. Preserve those records as history. The repository's product runtime and defaults are unchanged by this decision record; any future product implementation of amendment handling still follows its own reviewed plan.
