---
type: log
summary: "d0003 done: all three phases merged into main and approved, and Codex built its three Codex briefs on main; nothing is in flight. Next: the release, after Codex's follow-ups."
---

Deliverable: `d0003`, "Public CI and the marketplace". Done on 2026-12-10. Paths below are
under `docs/deliverables/d0003-public-ci-and-marketplace/` unless they start with `docs/`.

## Done

- Public CI, by hand before phase 1 (`spec.md` → `## Constraints`, first point): B119, Codex's
  auto-GC test fix (`a024b72`), and B122, Actions enabled on the public repo (2026-12-06).
- Phases 1 (`agent-rules`), 2 (`same-vendor-reviewer`) and 3 (`marketplace`) merged into
  `main` on the owner's approvals (`supporting/decisions/20261207T004021Z-merge-phase-1-approval.md`,
  `…/20261207T121156Z-merge-phase-2-approval.md`, `…/20261207T171648Z-merge-phase-3-approval.md`).
- Codex built each phase's Codex brief (`phase-<n>/codex-brief.md`) on `main` after its
  phase merged; its plans, reviews and test results are in
  `docs/supporting/codex-d0003-phase-<n>/`.
- Its six backlog entries are done and removed (`docs/BACKLOG.md`), with its roadmap item.

## In flight

Nothing.

## Next

The release, once Codex's follow-ups from the check of its three briefs are on `main`; the
order of work is `docs/ROADMAP.md`.
