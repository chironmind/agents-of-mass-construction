---
type: log
summary: Pre-review gate of phase-2/brief/fix-the-plugin-glossaries-to-match-the-lean-charter: each round's checker notes, word for word (RULE-11).
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Disposition (orchestrator, 2026-11-23): no note, and the `read:` line names every path under `Must read:`: the gate passes. Nothing is deferred and no known-issues line is written.

I found no notes on this brief. Its `wave`, title and `files` match its row in the plan's `## Briefs` table. Its `depends_on` names exist: `wave-2/write-the-lean-charter-and-its-claude-addendum` and `wave-1/remove-the-rule-citation-tests` are both present on disk.

The second extra check also passes. The brief says "New names: none", and no other wave-3 brief touches `common/GLOSSARY.md` or `claude/GLOSSARY.md`. Briefs 6 to 10 edit `common/reference`, `common/schemas`, `common/scripts`, `common/templates`, `common/tests` and `claude/` outside the glossaries. Brief 12 edits `docs/GLOSSARY.md`, which is the project's own glossary, not these.

I checked its facts against the release-2 glossaries:
- **Id counts:** `claude/GLOSSARY.md` has 8 ids, as the brief says. `common/GLOSSARY.md` has 55 lines carrying ids, which is consistent with the plan's 79 ids.
- **Intro sentences:** both are at lines 3-5, as cited.
- **Row numbers:** the cited rows sit at the cited lines.
- **Deliverable-context section:** it sits at lines 67-73.
- **Demo project row:** line 21, as cited.

The lean `common/CHARTER.md` does not exist yet. The project's copy is still release 2's. The brief calls it "already merged", which is true only once brief 5 has merged, and its own `depends_on` already orders the two. I could not check the reworded rows against lean wording, so that is a limit of this check, not a note.

read: ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-3/fix-the-plugin-glossaries-to-match-the-lean-charter.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/plan.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/spec.md, ~/Projects/amc/docs/GLOSSARY.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-3/remove-rule-citations-from-commons-reference-texts.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-3/remove-rule-citations-from-commons-scripts-templates-and-tests.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-3/remove-rule-citations-from-the-checker-the-host-file-and-their-test.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-3/remove-rule-citations-from-claudes-other-agents-skills-and-templates.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-3/remove-rule-citations-from-claudes-scripts-and-their-tests.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-3/remove-rule-ids-from-the-backlog.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md

pass
