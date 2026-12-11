---
type: plan-summary
summary: One-page summary of release 5 by hand - release what d0003 and Codex's briefs put on main, publish both package branches for the first time and close the Codex-package entry. The full plan is plan.md beside it.
backlog: B134
status: approved
---

# Release 5, by hand (B134) — summary

**What.** Release local `main`, 446 commits past the public `main`: d0003 ("Public CI and the
marketplace") and Codex's three Codex briefs. Publish both package branches for the first
time, so each edition installs from its marketplace, and close the Codex-package entry.

**Why.** In your words (2026-12-11, `docs/supporting/release-5/plan.md` → "Context"): "Plan
the next release from local main". One entry is marked as needed for it.

**Where.** Codex: `codex/README.md`, `codex/reference/offerings.md`,
`codex/tests/test_host_layer.py`, its records and, at your word, its installed copy under
`~/.codex/plugins/cache/`. Claude: `README.md` → "Codex edition"; `AGENTS.md` → "Branches and
releases"; the backlog, the roadmap and `docs/supporting/release-5/`. Outside: GitHub (`main`,
`release`, the tag, both package branches); `~/Projects/amc-release`; `~/Projects/amc-probes/release-5/`.

**Released.** 2026-12-11: PR #2, the merge commit `a7a6b30`, the tag `release-2026-12-11`;
`claude-package` at `813c3cc` and `codex-package` at `c5cecd1`, each installed from its
marketplace in a folder of its own; the two texts committed. Next: the push of `main`, at
your word; then the roadmap's first item, both editions in one plan (`plan.md` → "Released").

**Decisions you made** (2026-12-11): the packages, "Both, Claude's first (Recommended)"; the
texts, "In the release's plan (Recommended)"; Codex's README line, "Codex drops it before the
release"; versions, "Keep both (Recommended)"; the plan's review, "Both"; the tool-facts
re-check at the new tool versions, "Backlog entry, Next (Recommended)".

**Decisions this plan made without you.** You can overturn any of them:
1. Opus 5.5 reviews first, so Codex's laps read the fixed plan.
2. Codex builds its own package and, at your word, creates the repository it is built in.
3. Each trial install uses a config folder of its own, so your setup is untouched.
4. The entry stays `open` through the merge and is removed in step 7.
5. The tool-facts re-check of 2026-12-07 stands for this release; CI's version pins stay.
6. Codex's first session also drops the same condition from its offerings table.
7. PR title "Release 5: the marketplace"; tag `release-<the merge's date>`.

**Cost.** Claude's usage was not read. Codex's week went from 51% to 54% over its four laps.

**Reviewed.** Opus 5.5, lap 1: ready, 12 minor. Codex, laps 1 to 4: 4, 2 and 1 minor, then ready. All fixed.

**What I need from you.** Start Codex's first session (step 2). Later: each outward command.
