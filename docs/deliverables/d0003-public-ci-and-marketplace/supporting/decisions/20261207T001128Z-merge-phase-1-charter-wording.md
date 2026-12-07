---
type: log
summary: merge-phase-1-charter-wording: the user's answer, word for word.
---

**Asked:** Phase 1's plan ("### Wording for the maintainer") says only you edit the charter, and that you do it before the merge. That wording is not applied: all four passages still read as before. Phase 1 removed the status-line script and Claude's usage readings, so the Claude addendum's RULE-30 now describes something AMC no longer does.
The four changes, as the plan words them:
1. claude/CHARTER.md RULE-28: "…the three usage windows' meters." → "…Codex's weekly window's meter."
2. claude/CHARTER.md RULE-30: "It is read from the status line (Claude's 5-hour and weekly windows) and from Codex's session files (its weekly window)." → "Codex's weekly window is read from Codex's session files. Claude's 5-hour and weekly windows are not read, since AMC writes nothing to the user's Claude Code settings: the usage gate reports them as unknown."
3. common/CHARTER.md RULE-28: "the meters of the three usage windows the addendum names" loses "three".
4. common/CHARTER.md RULE-30: "checks the usage windows of both providers against the settings;" → "checks the usage windows its edition's addendum names against the settings, reporting any it cannot read as unknown;" (the plan marks this one recommended).
I recommend I apply all four now, exactly as worded, on the phase branch, at your word. How should the charter be handled?

**Options:** Apply all four now (Recommended) — At your word, a writer puts the plan's exact wording into claude/CHARTER.md and common/CHARTER.md on the phase branch, changing nothing else. I commit it with this answer, rerun the checks, then ask the merge question. | Apply 1 to 3, not 4 — The same, but common/CHARTER.md RULE-30 keeps "both providers". The plan says the addendum then contradicts it. | I'll edit it myself — Stop the run now with everything committed. You edit and commit the charter on the phase branch, then type /amc:pbbm and the merge question comes again. | Merge without it — Leave the charter as it is for this merge, and apply the wording by hand on main between phases. RULE-30 stays out of date until then.

**Answer:** Apply all four now (Recommended)
