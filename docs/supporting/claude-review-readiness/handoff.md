---
type: handoff
summary: Implement the Claude-owned portion of the approved release-readiness policy (RULE-25, RULE-37).
---

# Claude edition handoff

Implement only the Claude edition of the policy in
`docs/supporting/review-readiness/proposal.md`, approved in `approval.json` there.
Read the plan review and orchestrator disposition at
`docs/supporting/review-readiness/plan-triage.md` before editing.
This is an authoring task, not an independent review. Do not call another model or reviewer.

Read root AGENTS.md and claude/AGENTS.md. You may edit only `claude/` (except its
maintainer-owned CHARTER.md) and `docs/supporting/claude-review-readiness/`.
Codex is concurrently implementing common/ and codex/. Do not change those or
any Git/config/settings/history files. Do not read or modify the unrelated
`docs/supporting/claude-usage-feedback/` directory. Do not commit, stage, merge,
push, publish, install or change global configuration. Root will sign all scoped work.
Scratch belongs in `docs/supporting/codex-usage-feedback/dump/review-readiness/claude-author/`.

Inventory Claude agents, host procedures, scripts and tests for old review/issue semantics.
Align actual consumers with the approved policy:
- The orchestrator makes one evidence-backed triage pass; builders do not self-dismiss findings.
- Only demonstrated release blockers and unintended required-behaviour regressions require fixes.
- Minor defensive and other nonblocking defects are recorded and deferred under the adopted
  project policy, without opportunistic fixes, extra review or per-issue approval interruptions.
- Defensive alone is not minor. Preserve stable IDs, raw reviewer severity/history and evidence.
- Record policy adoption for new projects and require explicit recorded adoption in existing ones;
  preserve legacy explicit owner acceptance. Do not fabricate owner answers.
- Keep real tests/checks, source bindings, review quotas and independence requirements.
- Capture trigger, impact, evidence, origin and recovery uncertainty in candidate reports.
- Closeout discloses limitations; owner alone schedules backlog work.

Do not expand native review protocol/schema or implement the old RC2 sizing/continuity task.
Do not edit maintainer addenda; if an actual contradiction needs a change, report it precisely.
Common CLI readiness/adoption details will be supplied by the orchestrator when available;
prefer referencing shared procedures rather than duplicating machinery. Keep this adaptation narrow.

When complete write `changes.md` here listing changed files, practical behavior, tests
actually run and any remaining blockers/limitations. End your reply with a concise summary.
