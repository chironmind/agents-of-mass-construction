---
type: plan-summary
summary: One-page summary of release 1, top to bottom - the order, the rules that keep it uncrossed, the decisions made without the owner, the cost, and what is needed. The full plan is plan.md beside it.
backlog: B1, B2, B3, B4, B5, B6
status: approved
---

# Release 1, top to bottom — summary

**What.** Finish release 1 in one fixed order, one step at a time. Each step ends verified
and committed before the next one starts:
- Codex adapts its edition.
- Claude reviews that adaptation.
- Codex reviews the four built changes, one lap at a time, with fixes between laps.
- The release gate, then the release itself.

There is one runbook file, so there is one place to look.

**Why.** In your words (2026-11-21): "we need to keep things in a consistent order, not try
to do too much at once and get our wires crossed".

**How it stays uncrossed:**
1. **One step at a time.** A step ends with the suites green, `tools/backlog.py check`
   clean, signed commits, and its record written. Only then does the next start.
2. **One vendor in the repo at a time.** While Codex's session runs, Claude edits nothing.
   While Claude fixes, no Codex session runs.
3. **One review lap at a time.** Never two subjects in flight. Before each lap, its request
   names every fix commit since it was written.
4. **Every finding goes to one place:** a fix commit, or a named backlog entry or
   known-issues line.
5. **A fixed stop rule.** A lap at its limit, a usage stop, or anything unexpected stops
   the step, and I ask you; I never improvise around it.
6. **A fresh context for each step** (your word, 2026-11-21). When a step is finished I
   stop, you type `/clear`, and the next session starts from one fixed prompt (`plan.md`,
   rule 7). Steps 3a to 3d each count as a step.

**The order:**

| # | Who | Step |
|---|---|---|
| 0 | Claude | Baseline: the suites (with Codex's failing tests by id), `check`, `commits B1` to `B6`. Save this plan and the prompt for Codex's session. |
| 1 | Codex, a session you start | Adapt to groups 4 and 5 from the two handover notes, plus group 1's marker tests and the RC3 record. `codex/` only. It ends with its suite fully green and a handback note. |
| 2 | Claude | Check step 1: the suites, `commits B3`/`B4`, `drift`. Then a fresh Opus reviewer reviews Codex's adaptation; triage it. A blocking finding goes back to Codex (step 1 again) before anything else. |
| 3a | Claude runs Codex | Group 4's lap 4 (B3), then triage and fixes. After each fix, `drift` for B4 and B6, which build on it. |
| 3b | Claude runs Codex | Group 11's lap 1 (B5), then triage and fixes. |
| 3c | Claude runs Codex | Group 15's lap 1 (B6), then triage and fixes. |
| 3d | Claude runs Codex | The backlog build's lap 1 (B1, B2), then triage and fixes. |
| 4 | Claude | The release gate (every check in the runbook); B1 to B6 set to `done`. |
| 5 | You, Claude | The release, each step at your word: push, PR, merge commit (never squash), tag, the clone at `~/Projects/amc-release`, `dev`. |
| 6 | Codex, a session you start | Rebuild and reinstall its package from the release. |
| 7 | Claude | Check the Claude edition from the release; drop the "until the first release" text on `dev`; write the release record. |

The demo run and project-a's move come after this release, as their own next steps. They are not
part of this plan.

**Decisions this plan made without you:**
1. Group 4 is reviewed first, because B4 and B6 build on its sections.
2. Claude's review of Codex's adaptation uses a fresh Opus reviewer, like the pre-reviews.
3. The runbook, the PR text and Codex's session prompt move into one folder,
   `docs/supporting/release-1/`.
4. In step 1, Codex edits only `codex/`. Any change it finds `common/` needs goes in its
   handback note for Claude.

**Cost** (estimates unless marked):
- Codex laps: measured earlier at 0.41M to 1.29M Codex tokens and about one point of its
  week each. Four laps plus any follow-ups.
- Codex's adaptation session: unmeasured.
- Claude's review of the adaptation: about $3 to $5. Comparable reviews measured $2.55 to
  $4.97.
- My triage and fixes: about $5 to $15 at Opus list price.

**What I need from you.** Approved 2026-11-21. Step 0 is done. You start Codex's session in
`~/Projects/amc` with `docs/supporting/release-1/codex-session-1.md`.
