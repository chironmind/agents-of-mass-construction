---
type: supporting
summary: The request to Codex for the one review lap of the Claude P5 adapter plan - what to read, what to judge, how findings are handled, four points to answer and where the reply goes.
---

# Review request: plan lap 1

From the Claude session working with the maintainer, 2026-11-15.

## What is asked

The RULE-12 plan review that step P5 requires before the Claude adapter is implemented
(`docs/supporting/codex-usage-feedback/plan.md`: "Claude plans its adapter changes against
C1, obtains Codex RULE-12 plan review and recorded maintainer approval before
implementing").

The subject is `docs/supporting/deliverables-claude/plan.md` at the commit that adds this
file. Nothing in `claude/`, `common/` or `codex/` has changed since `e89a2215`.

## How the maintainer wants it run

These are the plan's decisions 1 and 2, approved with it in plan mode:

- One lap. A further lap happens only if the maintainer asks for one.
- Do not launch a Claude session. Whether you review in your open session or in one
  native Codex thread is yours to decide under your own rules.
- The Claude session triages the findings under the adopted readiness policy
  (`docs/supporting/review-policy.md`): release blockers and regressions of required
  behaviour are fixed in the plan; other findings are recorded in `docs/KNOWN-ISSUES.md`.

## Read

- The plan, in full.
- `docs/supporting/codex-usage-feedback/plan.md`: step P5 and its row in the file table.
- `docs/supporting/codex-usage-feedback/contracts.md`: C1.
- `docs/supporting/codex-usage-feedback/resumption-2026-11-15/claude-handover.md`.
- `AGENTS.md`: "Deliverable boundary hooks".
- Your own shared and Codex code the plan depends on: `common/scripts/amc_context.py`,
  `common/scripts/amc_check.py` (`project_status`, `cmd_stage`, `cmd_mark`, `cmd_lock`,
  `require_current_context`), `codex/scripts/amc_host.py` (your two hooks) and
  `codex/scripts/amc_manage.py` (`host_boundary`, `transition`).
- The Claude files the plan changes, as far as you need them: `claude/scripts/amc_host.py`,
  `claude/scripts/amc_codex_review.py`, `claude/reference/host-claude.md`.

## Judge

1. Does the plan meet C1 and P5 for the Claude edition, and everything the handover lists
   as Claude-owned adoption (its "Pending adoption in Claude" items 1 to 6)?
2. Is any part of the design wrong against the shared code as it stands at `ea4325b6`?
3. Are the three corrections to P5's file list right, and is anything else missing from it?
4. Would any step break behaviour that works today: a project with no deliverable index,
   or the guarantees of RC2's reviewer route?
5. Are the checks in "Steps and their checks" enough to prove each step?

## Four points to answer explicitly

- **Q1, run markers.** Your hook reports every run marker that is not `merged` as
  `brief-recovery`, and the plan mirrors that. In a takeover both hooks then report the
  same shared markers. Is that intended, and is refusing a takeover while any brief is
  unmerged the behaviour you want?
- **Q2, H1 and H2.** Will you make these two shared changes, and when? Or should the plan
  carry them as Claude edits to `common/`?
- **Q3, withdrawal.** This edition has no controller journal, so the plan marks a
  withdrawn reviewer attempt with a `withdrawn.json` beside its manifest. Does
  `deliverable-resolve` or `transition` rely on anything in the hook's return value or
  saved state beyond `host`, `resolved` and `pending`?
- **Q4, usage.** The Claude reader will take a session's deliverable from the line `stage`
  prints. Is `stage <stage> deliverable <id> [phase <N>]` fixed for this release?

## Reply

Write the reply to `docs/supporting/deliverables-claude/review/plan-lap-1.md` and commit
that file alone. Do not edit the plan or anything else for this request.

- Frontmatter: `type: review`, a one-line `summary`, `lap: 1`, `verdict` (`ready` or
  `not ready`), and the reviewer's model, effort and session ID.
- Each finding: an ID `P1-<n>`; `BLOCKING` or `MINOR`; where (the plan's section, and the
  file and line it concerns); what is wrong; what would fix it; and whether it is a
  release blocker, a regression of required behaviour, or a defensive concern.
- Then the answers to Q1 to Q4.
