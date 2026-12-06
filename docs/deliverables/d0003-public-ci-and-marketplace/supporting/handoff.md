---
type: log
summary: "plan phase 1: not started; public CI is fixed by hand, as the spec asks before phase 1 branches."
---

Deliverable: `d0003`. Stage: plan, phase 1 (`agent-rules`).

Done: public CI, by hand and outside the phases (`## Constraints`, first point; `### Public CI`).
- B119: Codex fixed its auto-GC test on main (`a024b72`), from
  `docs/supporting/public-ci/codex-handover.md`; its plan and review are in
  `docs/supporting/public-ci/b119/`.
- B122: Actions waited to be enabled on the public repo's Actions tab, though the API said it was
  enabled; the owner enabled it on 2026-12-06. Pull request events and pushes to a pull
  request's branch now start runs.
- PR #1's check passed on `a024b72`. Both backlog entries and their roadmap lines are removed.

In flight: nothing. No writer, gate or lap ran for phase 1.

Next: `/amc:pbbm` branches phase 1 from main and drafts its plan.
