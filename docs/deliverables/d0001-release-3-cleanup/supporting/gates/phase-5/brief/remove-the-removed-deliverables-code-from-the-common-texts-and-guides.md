---
type: log
summary: Pre-review gate of phase-5/brief/remove-the-removed-deliverables-code-from-the-common-texts-and-guides: each round's checker notes, word for word (RULE-11).
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Disposition (orchestrator, 2026-11-25): pass; no note is raised. The `read:` line holds every path under the task's `Must read:`.

I found no notes on this brief.

- **Row match:** the frontmatter `wave` (3), the title and the `files` list match the plan's `## Briefs` row for this brief.
- **Overlap with the other wave-3 brief:** `## New names` here is "none". The other brief, `remove-the-host-takeover-and-the-lifecycle-class`, creates only the run-lock helper inside `start_deliverable`. The two briefs' file sets do not overlap. Both describe `start_deliverable` taking the run lock itself, so they agree.
- **Line numbers and hits:** I checked the brief's line numbers against the current files. The `session.md`, `intake.md`, `settings.md`, `GLOSSARY.md` and `AGENTS.md` lines it names are where it says. Every line the `test` greps hit at present (S1, S2, S4, S5) is covered by an edit the brief lists. I traced S2 to `intake.md:19`, S4 to `GLOSSARY.md:68` and S5 to `settings.md:67`. No hit is left uncovered.
- **Headings:** `session.md` → "The loop", step 4 (the run lock) exists, so the new citation resolves. The brief changes no `##` heading.
- **Host-only words:** the brief writes none, so it does not trip `common/tests/test_common_layer.py`.
- **Claim about `state: recorded`:** I checked this. `codex/scripts/amc_run.py:676` does write it.
- **Pinning tests:** the brief says no test pins the five files' text word for word. I found only `common/tests/test_deliverables.py:163` (`AMC:DELIVERABLE`) and the "Deliverable boundary" heading in `claude/tests/test_host_layer.py`. Neither pins a line the brief edits.
- **Design check:** it does not apply, because there is no design folder.

read: ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-5/wave-3/remove-the-removed-deliverables-code-from-the-common-texts-and-guides.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-5/plan.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/spec.md, ~/Projects/amc/docs/GLOSSARY.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-5/wave-3/remove-the-host-takeover-and-the-lifecycle-class.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md

pass
