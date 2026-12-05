---
type: plan-summary
summary: One-page summary of release 3 by hand - close the one entry needed for the release (Codex's charter addendum), then the gate, the PR text, the release commands each at the owner's word, Codex's package and the release record. The full plan is plan.md beside it.
backlog: B62
status: approved
---

# Release 3, by hand (B62) — summary

**What.** Release what the release 3 cleanup merged on `main`, 1,315 commits past release 2,
after closing the one backlog entry you marked as needed for this release.

**Why.** In your words (2026-11-30, `docs/supporting/release-3/plan.md` → "The interview,
word for word"): "Ok we're all done with that deliverable, can we release it?" The release
waits only for Codex's charter addendum, which still describes the removed takeover.

**Where.** `codex/CHARTER.md` (Codex deletes the entry); `docs/BACKLOG.md`; GitHub
(`main`, `release`, the tag); `~/Projects/amc-release`; Codex's installed package; the
records in `docs/supporting/release-3/`.

**The steps,** one per session: (0) save the plan; (1) Codex: the charter entry, and its
answer on its own branch; (2) I check Codex's change and close the entry; (3) the gate, and
the PR text listing what release 3 removed, by path; (4) push, PR, merge, tag and the
release checkout, each at your word; (5) Codex: its package; (6) the release record.

**Decisions you made** (2026-11-30): the charter entry, "Delete it, Codex applies"; Codex's
branch, "Ask Codex", then "Out, add an entry"; "No Codex review" of the plan; "Get Opus 5.5
to review please"; Codex's deletion, "My check only"; its addendum, "Every kept line"; "Yes, review the fixes";
2026-12-01, each release command; Codex's package, "Hold until they finish".

**Decisions this plan made without you.** You can overturn any of them:
1. The `approved` orchestrator-context entry does not block: none of its work is on `main`.
2. The run's notes go into the backlog after the release (no project loads it); at the gate I
   show you any that describe lost work, a wrong approval or a run that cannot continue.
3. A stale line in Codex's addendum: Codex asks you and applies your answer. It is your text.
4. Every commit carries `Backlog: B62`: the guide asks for the line, and this is the plan's entry.
5. The tag is `release-<the merge's date>`, the guide's form.

**Cost** (status-file readings; estimates labelled). Claude week 75%, Codex week 91% (resets
2026-12-06). Estimate: my step sessions about 7 points of Claude's week (release 2's reading,
a build included); each Opus review about 1. Codex's two sessions: no reading to go by.

**Reviewed.** Opus 5.5: laps 1 and 2 not ready (13 findings, then 6; 1 blocking each), laps
3 to 5 ready (3, 2, 1 minor). All true and fixed; lap 5's fix is not re-reviewed (`review/`).

**What I need from you.** Release 3 is out (PR #236, tag `release-2026-12-01`). Once project-af,
project-ag, project-ah and project-v finish with release 2, start step 5 from `codex-session-2.md`.
