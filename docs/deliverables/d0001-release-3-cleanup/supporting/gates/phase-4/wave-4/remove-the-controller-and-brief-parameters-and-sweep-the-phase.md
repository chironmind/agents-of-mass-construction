---
type: log
summary: Pre-review gate of phase-4/wave-4/remove-the-controller-and-brief-parameters-and-sweep-the-phase: each round's checker notes, word for word (RULE-11).
---

## Round 1 (full)

- Checked: 6a6246e9
- Send-backs: 0 of 2, revision: draft

read: the brief, plan.md lines 129-155 and 279-290, docs/GLOSSARY.md, diff, common/scripts/amc_context.py

I also ran read-only `git grep` for S1 to S5 in the worktree. I opened these ranges of `common/tests/test_amc_check.py`: 294-302, 434-452 and 1258-1265. I opened these ranges of `codex/scripts/amc_review_records.py`: 30-37 and 138-146.

The diff matches the brief and plan row 5:
- `Context.branch(self, number)` returns `f'{prefix}/phase-{number}'`. The brief branch and its "Invalid brief slug" refusal are gone.
- `boundary(self, context)` has no `controller` and no `controller_pid` line. The now-unused local `import os` went with it.
- `start(self, title, slug, idea)` calls `self.boundary(current)`.
- `re` is still used, and nothing else changed.
- `amc_context.py` has no remaining S1 hit. `controller_pid` was the plan's "row 5's" line, so it is now gone.

Settling the builder's open items:

**S2 hits beyond the plan's list**
- `common/tests/test_common_layer.py:67` is the `"continued reviewer session"` entry in the `gone` tuple. The brief's own S2 allowed list names it ("wave 1's, kept as it is"). The plan's line 133 also allows row 1's `assertNotIn` lines.
- `common/tests/test_deliverables.py:171, 174, 253` are the plan's `156, 159, 238` ("phase 5's"), each shifted by exactly +15. Plan lines 144-147 say "Line numbers may shift; the lines may not change". They are the same three test lines: two `continuation` test names and the `receipt` injected-interruption line.
- `common/tests/test_amc_check.py:1262-1264` is row 4's new test `test_review_fallback_is_an_unknown_setting`. It names the removed key to show it is rejected, which plan line 133 allows.
- No S2 hit is outside the plan's list, the brief's list and row 4's new tests.

**S1 hits in `common/tests/test_amc_check.py`**
- Lines 299, 440-441, 447-448 and 1263-1264 are all in row 4's new tests. Line 299 is in `test_a_lap_is_read_alone_whatever_metadata_lies_beside_it`, 440-448 are in `test_a_claude_lap_ignores_every_other_metadata_key`, and 1263-1264 are in the fallback test above.
- Each puts a removed key into the input to show it is ignored or rejected. The `assertNotIn` loop at 447-448 asserts the removed keys are absent. Plan line 133 allows these.
- The only other S1 hit is `docs/GLOSSARY.md:14`, which is allowed.

**S4 and S5 (Codex hits)**
- S4 has 5 lines: `codex/codex-defaults.json:12`, `codex/reference/host-codex.md:201, 204, 206` and `codex/scripts/amc_codex_review_policy.py:5`. All are Codex's own `review_fallback` setting in its own files: a default, its documentation and the `SETTING` constant.
- S5 has `codex/scripts/amc_review_records.py:36`, which calls `core.read_open_findings` right after Codex's own `immutable_review_text(path)`. It also has `:144`, which calls `core.validate_meta(identity)` right after Codex's own `validate_review_session(meta)` and policy checks. So each follows a Codex-owned check, as the brief requires.
- Both `read_open_findings` and `validate_meta` still exist in `common/scripts/amc_check.py` (lines 566 and 610), so the calls resolve. The Codex suite passed in the gate.
- Your facts settle them for this brief:
  - Codex has had no commit since `d7027dd5`, which comes before wave 3's build commit `8dfee04d`.
  - Wave 3 started only after Codex's handoff-1 end, which covers S4 and S5, had been checked.
  - So these Codex lines are Codex's change as checked, and not mine to alter.
- What I could not check is whether Codex's plan names each of these lines, because that plan is not among my inputs. I read this as already settled by the handoff-1 check you describe. The sweep result for the brief's `unsettled:` is "S4 and S5 hits are Codex-owned, unchanged since the handoff-1 end". It is not a defect in this change.

pass
