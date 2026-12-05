---
type: log
summary: Pre-review gate of phase-5/brief/remove-the-index-guards: each round's checker notes, word for word (RULE-11).
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Disposition (orchestrator, 2026-11-25): pass; no note is raised. The `read:` line holds every path under the task's `Must read:`.

I found no notes on the brief at ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-5/wave-4/remove-the-index-guards.md.

Extra checks:
- **Wave, title, files:** wave 4, "Remove the index guards" and the three `files` all match the plan's row 6 in `## Briefs`.
- **Other briefs in the wave:** it is the only brief in wave 4, so it can't create anything another brief also creates.
- **Design check:** I did not apply it, as instructed (no design folder exists).

What I checked against the code at the current HEAD:
- **Guards:** `_unique`, the `parse_index` checks, `render_index`'s re-parse, `contexts`' "Indexed intake is missing" loop, `require_current_context`, `validate_deliverable_history`, `cmd_review`'s inactive-deliverable guard, `Source._path`'s `ls-tree` symlink check and `deliverable_states`' refusal all exist where the brief says.
- **Callers:** `require_current_context` has four callers (`amc_check.py` lines 427, 1223, 1297 and 1339), as the brief says. None passes `pin=`.
- **`start`:** it keeps the `deliverable_complete` "unfinished" check once the history and states calls go.
- **Tests:** the three tests to remove exist by those names in `test_deliverables.py`. `test_symlink_escape_and_malformed_index_refuse` still holds after the change. A bare "broken" index still fails `parse_index`'s header check with `ContextError`, and the `safe_path` "escapes" check stays.
- **Leftover grep:** apart from `amc_check.py`, `amc_context.py` and `test_deliverables.py`, no file outside them matches the Leftover-step pattern. So no pin in `test_amc_check.py` or `test_usage.py` is hidden.
- **Plan and glossaries:** the brief agrees with the plan (row 6, "What goes", "What stays") and the spec. It uses "index guards" as `docs/GLOSSARY.md` defines it. It cites other documents by heading, not by line numbers, apart from the codex test lines inside a line-number-labelled "Pins" bullet, which is a read-only pointer.

read: ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-5/wave-4/remove-the-index-guards.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-5/plan.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/spec.md, ~/Projects/amc/docs/GLOSSARY.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md

pass
