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

**Where.** `codex/README.md` and `codex/reference/offerings.md` (Codex); `README.md` →
"Codex edition"; `AGENTS.md` → "Branches and releases"; `docs/BACKLOG.md`,
`docs/ROADMAP.md`; GitHub (`main`, `release`, the tag, `claude-package`, `codex-package`);
`~/Projects/amc-release`; the records in `docs/supporting/release-5/`.

**The steps,** one per session: (0) save the plan; (1) its reviews; (2) Codex: its "once
published" lines; (3) I check Codex's commits, rerun the gate and write the PR text;
(4) push, PR, merge, tag and the release checkout, each at your word; (5) Claude's package:
build, push, a trial install; (6) Codex: its package, push, a trial install; (7) the README
and guide texts, the entry removed, the release record.

**Decisions you made** (2026-12-11): the packages, "Both, Claude's first (Recommended)"; the
texts, "In the release's plan (Recommended)"; Codex's README line, "Codex drops it before the
release"; versions, "Keep both (Recommended)"; the plan's review, "Both".

**Decisions this plan made without you.** You can overturn any of them:
1. Opus 5.5 reviews first, so Codex's laps read the fixed plan.
2. Codex builds its own package: the build folder is in Codex's area.
3. Each trial install uses a config folder of its own, so your setup is untouched.
4. The entry stays open through the merge and is removed in step 7.
5. The tool-facts re-check of 2026-12-07 stands; CI's version pins stay.
6. Codex's first session also drops the same condition from its offerings table.
7. PR title "Release 5: the marketplace"; tag `release-<the merge's date>`.

**Cost.** Not measured: no usage reading here. Step 1 reads Codex's budget before its lap.

**Reviewed.** Queued: Opus 5.5, then Codex (step 1). Every finding is fixed before step 2.

**What I need from you.** Start step 1 from the prompt in `plan.md` → "Rules for every
step". Later: each outward command at your word, and Codex's two sessions.
