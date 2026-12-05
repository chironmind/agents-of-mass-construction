---
type: log
summary: briefs-phase-5-resume-until-95: the user's answer, word for word (RULE-1, RULE-18).
---

**Asked:** (none: unsolicited)

**Options:** none

**Answer:** you can resume until you hit 95%

Orchestrator's reading (2026-11-25): the argument the owner typed with /amc:pbbm, after the run stopped on `stop: claude_weekly 92% resets 2026-11-28T07:00:00+00:00 (needs 0.328767% + reserve 3%, max 95%)`. For this run only, the usage gate's 3% save reserve is waived: a batch or lap starts while Claude's weekly window plus the batch's estimated cost stays under 95%. `amc.json` is not changed. The run still stops when that limit is reached, with its work saved.
