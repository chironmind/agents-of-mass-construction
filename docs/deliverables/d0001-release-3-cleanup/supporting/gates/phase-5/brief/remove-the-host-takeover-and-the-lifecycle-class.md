---
type: log
summary: Pre-review gate of phase-5/brief/remove-the-host-takeover-and-the-lifecycle-class: each round's checker notes, word for word (RULE-11).
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Disposition (orchestrator, 2026-11-25): no blocking note. G1-1 is minor, as the checker tagged it, and is fixed now, not deferred: the owner's standing answer, `docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md`. It goes to a fresh writer as send-back 1. No severity is changed. The writer fixes the brief's part (say `:243`'s phrase stays only until the Claude texts brief, row 8, drops it). The note's consequence for row 8 is already settled at the brief level: orchestrator evidence, the row 8 brief `phase-5/wave-6/remove-the-deliverables-leftovers-from-the-claude-texts-and-sweep-the-phase.md` lines 57-58 say "`:243`'s list in `test_host_specific_files_name_the_host_script_and_its_commands` drops `"the deliverable boundary hook"`". So the plan's row 8 bullet is not corrected: the approved plan stays as it is, and the brief that row 8's builder works from names the edit. The `read:` line holds every path under the task's `Must read:`. Orchestrator evidence: the `test` value parses as YAML and `bash -n` accepts it.

read: ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-5/wave-3/remove-the-host-takeover-and-the-lifecycle-class.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-5/plan.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/spec.md, ~/Projects/amc/docs/GLOSSARY.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-5/wave-3/remove-the-removed-deliverables-code-from-the-common-texts-and-guides.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md (also read parts of common/scripts/amc_check.py, common/scripts/amc_context.py, common/tests/test_deliverables.py, common/tests/test_amc_check.py, claude/tests/test_usage.py, claude/tests/test_host_layer.py and the fixture host, to verify the brief's claims)

The extra checks pass:
- The brief's `wave`, title and `files` match plan row 4 exactly.
- The other wave-3 brief creates nothing this one creates. This brief adds no new names except a lock helper in `start_deliverable`, and the other brief says "New names: none".
- The design check does not apply.

I raised one minor note.

notes:
G1-1 [minor] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-5/wave-3/remove-the-host-takeover-and-the-lifecycle-class.md:40 — Trigger: the brief says `claude/tests/test_host_layer.py:243` "stays: the Claude texts brief removes it". That test (`test_host_specific_files_name_the_host_script_and_its_commands`) asserts the "Host-specific files" section of `host-claude.md` contains "the deliverable boundary hook". Plan row 8 removes that phrase from `host-claude.md:374`. Row 8's list of `test_host_layer.py` edits (`:111`, `:134`, `:116-123`) does not include `:243`. Consequence: the test passes after this brief, but the row 8 writer is not told to change `:243`, so row 8's `claude/tests` check fails after its text edit. Evidence: code path, `claude/tests/test_host_layer.py:241-244` against plan Wave 6 row 8. Origin: new in this work. The gap is in the plan's row 8 as much as in this brief. — Say in the brief that `:243` stays only until row 8, which must drop `"the deliverable boundary hook"` from that test's list when it edits `host-claude.md:374`. Add the same edit to the plan's row 8 test bullet.

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 1 of 2, revision: draft
- Disposition (orchestrator, 2026-11-25): pass. G1-1 is reported resolved and no new note is raised; no note of this subject is open. The reply states the resolution without the closing `pass` line its format asks for; its content is a pass. Commands: `frontmatter` and `caps` ok.

G1-1 [minor] resolved. The brief at wave-3 `remove-the-host-takeover-and-the-lifecycle-class.md:40` now says `:243` stays only until row 8. It also says row 8 must drop "the deliverable boundary hook" from that test's list when it edits `host-claude.md:374`. The row 8 brief (lines 56-58) names the same edit: "`:243`'s list in `test_host_specific_files_name_the_host_script_and_its_commands` drops "the deliverable boundary hook"". Row 8's builder is therefore told to make the change. The diff changed no other line, so there is no new note.
