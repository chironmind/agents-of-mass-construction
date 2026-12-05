---
type: log
summary: Pre-review gate of phase-5/brief/remove-the-index-hash-and-the-legacy-layout: each round's checker notes, word for word (RULE-11).
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Disposition (orchestrator, 2026-11-25): pass; no note is raised. The `read:` line holds every path under the task's `Must read:`. Orchestrator evidence: the `test` value parses as YAML and `bash -n` accepts it.

I found no new notes. The brief matches its plan row and I could not fault it against the spec, the glossaries or the charter.

**Extra checks**
- Its `wave` (5), title and `files` match plan row 7. The only addition is the Tests section's list, which names no extra file.
- It creates nothing another brief creates. There is no other brief in wave 5.
- No design folder exists, so the design check does not apply.

**Brief against the code**
- The brief's description of what each `index_hash` branch, `layout`, `pin` and `as_dict`'s `indexed` do matches what I found by `git grep` in the three scripts at the current HEAD.
- Waves 1 to 4 have not landed on this branch, so I could not check the brief's post-wave premises against code. I checked them against the plan's wave rows instead, and they agree.
- The callers that would meet a `None` context are all covered. `project_status` and `compact_status` are named. `cmd_decision`, `cmd_stage` and `cmd_lock` are named. `_run_state` already handles `None`. `_phase` and `_reviews` are only reached with phases, so with no deliverable they are unreachable.
- Nothing in `common/` reads the marker or lock `deliverable` value. Changing it from the pin dict to a plain id affects no reader there.
- `test_host_layer.py` and `test_common_layer.py` do not pin `.indexed`, so the brief's statement that no test pins it holds.
- Only the three named test files import `amc_check` or `amc_context`, once `test_takeover.py` is removed in wave 1. No other test file is left exposed.

read: ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-5/wave-5/remove-the-index-hash-and-the-legacy-layout.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-5/plan.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/spec.md, ~/Projects/amc/docs/GLOSSARY.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md (plus read-only code at common/scripts/amc_context.py, common/scripts/amc_check.py, claude/scripts/amc_host.py)

pass
