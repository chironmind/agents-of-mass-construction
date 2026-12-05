---
type: log
summary: Pre-review gate of phase-5/wave-2/write-codex-handoff-1: each round's checker notes, word for word (RULE-11).
---

# Gate: phase-5/wave-2/write-codex-handoff-1

## Round 1 (full)

- Checked: bc8e3c9c
- Send-backs: 0 of 2, revision: draft

I found nothing to note. I re-ran the `git grep` searches the handoff names in the worktree at bc8e3c9c (base b982c8d9) and each count and line it states is true.

- **C1 to C4, `.recover(`, "index hash":** the counts, the per-file C4 breakdown (13 files, 106 lines) and the 16 "index hash" lines by file all match.
- **Section 4 table and section 7 pins:** the `file:line` entries match the code, including the `Lifecycle`, `require_current_context`, `deliverable_boundary`, `host_boundary` and `.index_hash`/`.pin`/`.layout` rows.
- **Common-side lines in section 3:** CHK `:124, 760, 819, 835, 850-853, 1000-1001` and CTX `:167` match. The `Lifecycle` methods it lists are `locked`, `boundary`, `start`, `decision` and `resolve_boundary`, as it says.
- **Section 6 lines:** the `amc_host.py`, `amc_manage.py`, `amc_state.py` and `amc_run.py` lines match. `amc_run.py:717` does read `rough_idea_hash`. The pin `codex/tests/test_questions.py:320-329` is correct.
- **Sections against the brief:** sections 1 to 9 follow the brief. It cites P by heading rather than by line number, and its shape follows phase 4's handoff.

The builder's four reported differences are handled correctly:
- **C3's 18:** the 16 "index hash" lines plus `codex/README.md:235-236` make 18 lines in 17 files. `:234` names `context [--boundary]`, which no pattern matches, and the handoff says so.
- **Key reads of `layout` and `index_hash`:** `amc_host.py:147, 178`, `amc_run.py:113` and `amc_questions.py:142, 152` read these by key and are real. They are listed in section 4 as a row 7 item, and the last line flags them as outside C1 to C4.
- **`require_transition_finished`:** it is also called at `amc_manage.py:142, 419, 465`. Section 6 says so and leaves them to Codex's plan.
- **The start's host hook:** the start still calls `_hook('deliverable_boundary')` at `amc_check.py:850-853`. Section 3 states this and attributes its removal to row 4. That is consistent with the plan, where row 4 is wave 3. The brief's "no hook call from wave 4" reads as a slip.

read: docs/deliverables/d0001-release-3-cleanup/phase-5/wave-2/write-codex-handoff-1.md, docs/deliverables/d0001-release-3-cleanup/phase-5/codex-handoff-1.md, diff, docs/deliverables/d0001-release-3-cleanup/phase-5/plan.md, docs/deliverables/d0001-release-3-cleanup/spec.md, docs/deliverables/d0001-release-3-cleanup/phase-4/codex-handoff-1.md, docs/GLOSSARY.md

pass
