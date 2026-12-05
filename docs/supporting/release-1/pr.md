Release 1: everything built on `codex/deliverable-plan` since `main` (`f035770d`, the
vendor split, 2026-11-06). Merge with a merge commit, never a squash: the backlog
(`docs/BACKLOG.md`) names these commits.

## What is in it

**Both editions (`common/`)**
- **Deliverables:** a project holds successive deliverables, each with its own intake,
  spec, phases and records, under one path resolver and index
  (`docs/supporting/codex-usage-feedback/`, `deliverables-claude/`).
- **Review readiness:** reviews decide readiness, not defect-free completion. There is one
  adopted policy (`release-readiness-v1`), one triage pass, and minor findings deferred
  into known issues (`review-readiness/`, `docs/supporting/review-policy.md`).
- **Readiness records** (B3): split reviews and proof files are gone, and a triage row has
  four fields. `status` reports an unsettled subject and carries on. A fixed row may name
  its fix on the brief branch (`readiness-records/`).
- **One policy** (B4): no review lap without the recorded adoption, and the legacy review
  path is gone (`one-policy/`).
- **The lap past the limit:** the owner's recorded answer allows it, with no receipt
  (`lap-past-limit/`).

**The Claude edition (`claude/`)**
- **Codex reviews again on `main`'s lap:** the Codex-reviewer route that was added is
  removed (`claude-reviewer-continuity/`, `reviewer-route-removal/`).
- **Launches and usage** (B5): each launch is labelled with its role, model, effort and
  brief, and the usage gate starts the largest batch that fits (`launches-and-usage/`).
- **Away from the desk:** one chat line before plan mode's dialog (`away-from-desk/`).
- **Small items** (B6): the progress page shows each phase's summary, no agent writes under
  `/tmp`, and the project template asks for brevity (`small-claude-items/`).

**The Codex edition (`codex/`)**
- Deliverable cycles, structured questions with option ids, a review budget checked before
  a lap is sent, and optional Sites. It also adopts the shared changes above
  (`codex-usage-feedback/`).

**This repo**
- **The backlog** (B1, B2): `docs/BACKLOG.md` is the one list of open work, each entry with
  the owner's words, priority and file sections. `tools/backlog.py` checks entries, prints
  overlaps, and compares commits and drift against what entries declared. Plans come in
  two versions. `main` is the release, loaded from `~/Projects/amc-release`, and work
  happens on `dev` (`backlog/`).
- **Records only:** the consistency audit (`consistency-audit/`), and the plans of B10 and
  B11 (`status-and-bookkeeping/`, `orchestrator-context/`), which are built after this
  release.

## How it was reviewed

- Each piece has its approved plan and its review laps in `docs/supporting/<work>/`.
- Before Codex's laps, Opus pre-reviews of groups 4, 11 and 15 and the backlog build caught
  1 blocking and 18 minor findings. All of them are fixed, except two TMPDIR findings
  deferred into B16 (`*-claude-prereview.md`).
- Codex's laps (`gpt-6-astra`, effort `xhigh`) are all ready, with no blocking finding:
  - Readiness records (B3), lap 4, 2026-11-21: 2 minor. One is fixed (`cef1396e`); the
    other is the known-issues line "Readiness records L4-1".
  - One policy (B4), lap 4, 2026-11-19: 1 minor, fixed (`060c59e2`).
  - Launches and usage (B5), lap 1, 2026-11-21: no finding.
  - Small items (B6), lap 1, 2026-11-21: 2 minor, the two TMPDIR findings above, still
    deferred in B16.
  - The backlog (B1, B2), lap 1, 2026-11-21: 2 minor, both fixed (`32fdad1a`).
- Codex adapted its edition to B3 and B4 in nine commits. Fresh Opus reviewers read them in
  three laps (`release-1/review/`): 11 minor findings and no blocking one, all fixed by
  Codex. One known-issues line stays, "Codex adaptation L1-5", a difference between the
  editions.
- Suites at release: common 151, Claude 104, Codex 297 and `tools` 31 tests, all passing.
  `claude plugin validate claude` passes.

## Known gaps shipped (`docs/KNOWN-ISSUES.md`)

- **B7:** AMC is not built with AMC yet (RULE-25). Revisit when B8 is planned.
- **B37:** RC3 settlement is deferred by the owner (2026-11-20). The Codex edition's
  reviewer continuation is not re-qualified on current code.
- **B38:** the user status line follows the last checkout that ran AMC.
- The earlier policy-deferred lines stay as listed.

## After merging

Tag `release-YYYY-MM-DD`, clone `~/Projects/amc-release`, create `dev`, move project-a's two lines,
and have Codex rebuild and reinstall its package. The steps are in
`docs/supporting/release-1/plan.md`.
