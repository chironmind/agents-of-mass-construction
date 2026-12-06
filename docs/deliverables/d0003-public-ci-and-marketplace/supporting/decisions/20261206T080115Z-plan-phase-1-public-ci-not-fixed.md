---
type: log
summary: plan-phase-1-public-ci-not-fixed: the user's answer, word for word.
---

**Asked:** The approved spec says both public CI fixes are done by hand before phase 1 branches. Neither is done. The last CI run on the public repo (5 Dec, started by hand) failed at its Codex tests step, because the Codex test that fails on GitHub's newer git isn't fixed on main. Pushes still start no CI run. I have already created the phase 1 branch, at main's commit and with nothing on it. Now: the plan stage would draft phase 1's plan on that branch. Suggested and recommended: stop until both are fixed. I'd also delete the empty branch so the next run branches from the fixed main. Note that Codex's weekly window is at 93% (resets 10 Dec), and both the Codex fix and the plan's review laps draw on it.

**Options:** Stop until CI is fixed (Recommended) — Keeps the spec's order. I write a handoff note, delete the empty phase 1 branch, release the lock and stop. Once both fixes are on main, rerun /amc:pbbm. | Plan phase 1 now — Draft, check and review the plan in parallel with the CI fixes. The spec's order is relaxed for the plan stage only, and this answer is recorded as the decision. Main is merged into the phase branch before the build. | Stop, keep the branch — Same as stop, but leave the empty phase 1 branch at main's current commit. The next run continues on it and would need main merged in after the fixes.

**Answer:** I thought we were going to go through it together, so yes stop but let's get to the bottom of this
