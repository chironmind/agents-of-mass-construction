---
type: log
summary: Pre-review gate of phase-3/brief/remove-deferral-from-the-agents-and-the-build-stage: each round's checker notes, word for word (RULE-11).
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Disposition (orchestrator, 2026-11-24): no blocking note. The minor note G1-1 goes to a fresh writer and is fixed now, not deferred: the owner's standing answer, `docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md`. No severity is changed. The `read:` line holds every path under the task's `Must read:`.

read: ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-3/wave-1/remove-deferral-from-the-agents-and-the-build-stage.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-3/plan.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/spec.md, ~/Projects/amc/docs/GLOSSARY.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-3/wave-1/restore-the-review-rule-in-stage-common.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-3/wave-1/remove-deferral-from-the-stage-files.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-3/wave-1/remove-deferral-from-the-templates.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-3/wave-1/remove-deferral-from-the-glossary-and-the-claude-guide.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md, ~/Projects/amc/claude/agents/amc-builder.md, ~/Projects/amc/claude/agents/amc-checker.md, ~/Projects/amc/claude/agents/amc-writer.md, ~/Projects/amc/common/reference/stages/build.md, ~/Projects/amc/claude/templates/project-agents.md, ~/Projects/amc/claude/tests/test_host_layer.py

I checked the brief against the phase-branch sources. The line numbers, the files and the text-model citations (`git show f7e6c6cb^:…`) hold. The leftover-check regex covers every hit I found in the six files.

- **Row match:** the `wave`, title and `files` match the plan's row.
- **Overlap:** there is none. No other wave-1 brief edits this brief's files. `TemplatesHoldNoDeferral` is the only new name in wave 1, and this brief creates none.
- **Cross-references:** the `stage-common.md` → "Review lap" step 8 citation is by heading only, which row 1 writes.

notes:
G1-1 [minor] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-3/wave-1/remove-deferral-from-the-agents-and-the-build-stage.md:34-39 — The writer edits (`:47-49`, `:50-53`) never name `claude/agents/amc-writer.md:47`, "The orchestrator triages it." That sentence sits in the same bullet as the `KNOWN-ISSUES.md` rule. The brief says "Do the six edits under Context and no other", but its leftover check (`triage` must return nothing) forces the sentence out. Trigger: a builder who follows the edit list literally leaves the sentence. Consequence: the leftover check fails, or the builder has to guess a replacement. Evidence: code path, `git grep -n -i triage claude/agents/amc-writer.md` returns `:47` at HEAD. Origin: new in this work. — Add to the writer bullet: "`:47`: drop 'The orchestrator triages it.'" and say what stays in its place. The model has no candidate-issue lines to copy, so the plain reading is to end the sentence at "Never act on it." with the `KNOWN-ISSUES.md` rule.

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 1 of 2, revision: draft
- Disposition (orchestrator, 2026-11-24): pass. G1-1 is reported resolved and no new note is raised; no note of this subject is open, deferred or accepted.

The diff settles G1-1. It adds a `:47` edit that drops "The orchestrator triages it." and says the sentence before it ends at "or that it is unknown." At HEAD, `claude/agents/amc-writer.md:47` still has that sentence, so the edit matches the text it targets. The `:47-49` edit now also says the bullet ends "Never act on it.", which covers the rest of the sentence. The leftover `triage` check can now pass if the builder follows the edit list. I raised no new notes.

notes:
G1-1 [minor] resolved
