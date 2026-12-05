---
type: log
summary: Pre-review gate of phase-6/wave-1/merge-the-duplicated-readers-in-the-common-checks: each round's checker notes, word for word (RULE-11).
---

## Round 1 (full)

- Checked: 3848f7d7
- Send-backs: 0 of 2, revision: draft
- Commands (orchestrator, in the worktree at `3848f7d7`, all pass): the brief's `test`, as written (it includes `codex/tests`: 304 tests); the spec's five checks; `amc_check.py diff <brief> --base amc/d0001/phase-6 --repo <worktree>` (ok).
- The checker's task also gave it the builder's two `unsettled:` points, word for word, to settle against the brief and the plan: the run lock file's mode and trailing newline, and `_lap_parts` cutting at `splitlines()` line starts in strict mode.
- Disposition (orchestrator, 2026-11-29): complete. G1-1 (minor) is open. By the owner's standing answer (`docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md`) it is fixed now, not deferred: send-back 1 of 2 to a fresh builder with G1-1 word for word, after the phase branch is merged into the brief's branch; round 2 rechecks the fix. The builder's first point (the lock file's mode and newline) is settled by the checker as no note.
- As received: inside G1-1 the reply held a line-break character between the backticks after "`\x85` or"; it is kept below as the line break it arrived as.

I read every `Must read:` path in full, and the leftover grep in the brief returns only the lines it allows. I raise one minor note, on the builder's point 2. The builder's point 1 is not a note.

Point 1, the lock file's mode and trailing newline. This is neither a difference from the brief nor a regression, so I raise no note.
- The brief does not give a mode. It says `_take_run_lock` is "one `O_CREAT | O_EXCL` take", and the start's mode before was 0o600.
- `lock take` now makes a 0o600 file where it made a umask-default file. `lock show`, `lock release` and the `held <text>` output (`path.read_text().strip()`) read it unchanged.
- No test or text pins the old mode.
- The start's lock now ends with a newline, which `lock take`'s already did.

Point 2, `_lap_parts` cutting at `splitlines()` line starts in strict mode. This differs from the brief, so I raise G1-1. The brief says `_owner_answer` keeps today's result, and today's rule is `^` after `\n` only.

Everything else I checked agrees with the brief:
- **`_issue_parts`, `_known_issues`, `_list_items`, `_proposals`:** all as the brief says. `issue_provenance` keeps its problem texts.
- **`_lap_paths`, `LAP_FILE`, `_subject_laps`, `_reviews`:**
  - `review_root` is read once per call.
  - Subject rows are filtered, so a nested directory is not taken as a lap.
  - `_reviews` still reads only the last lap's verdict.
  - The one caller outside `common/`, `codex/scripts/amc_sites.py:113`, is guarded by `if ctx`, so the earlier `review_root` read cannot hit a missing context.
- **`_take_run_lock`:** opens outside the `try`, unlinks only under `unlink_on_error`, and `_run_lock` and `cmd_lock` use it as the brief describes.
- **`start_deliverable`:** uses `_git` and re-raises as `ContextError` with the `git <args>: <stderr>` text, as the brief says.
- **`LABEL`, `_stamp`, `DATE`, `KNOWN_ISSUES`, `_prefix`:** each used in place of its copies.
- **Tests (a) to (g):** all present with the brief's expected values.
  - Fakes: the `_git_run` spy copies the real signature, and `failing_fdopen(fd, *args, **kwargs)` accepts extra arguments.
  - Test (b) would fail without the change (3 and 4 index calls today).
  - Test (c) would fail at `33b02e1d` (keys `{"what", "pid"}`).
  - Test (g) would fail without `unlink_on_error`.
  - No existing test is weakened, skipped or removed.

read: ~/Projects/amc/.git/amc-worktrees/d0001/phase-6-merge-the-duplicated-readers-in-the-common-checks/docs/deliverables/d0001-release-3-cleanup/phase-6/wave-1/merge-the-duplicated-readers-in-the-common-checks.md, ~/Projects/amc/.git/amc-worktrees/d0001/phase-6-merge-the-duplicated-readers-in-the-common-checks/docs/deliverables/d0001-release-3-cleanup/phase-6/plan.md, ~/Projects/amc/.git/amc-worktrees/d0001/phase-6-merge-the-duplicated-readers-in-the-common-checks/docs/deliverables/d0001-release-3-cleanup/spec.md, ~/Projects/amc/.git/amc-worktrees/d0001/phase-6-merge-the-duplicated-readers-in-the-common-checks/docs/GLOSSARY.md, diff, ~/Projects/amc/.git/amc-worktrees/d0001/phase-6-merge-the-duplicated-readers-in-the-common-checks/common/scripts/amc_check.py, ~/Projects/amc/.git/amc-worktrees/d0001/phase-6-merge-the-duplicated-readers-in-the-common-checks/common/tests/test_amc_check.py, ~/Projects/amc/.git/amc-worktrees/d0001/phase-6-merge-the-duplicated-readers-in-the-common-checks/common/tests/test_deliverables.py

notes:
G1-1 [minor] common/scripts/amc_check.py:607 — In `_lap_parts` with `strict=True`, `lines` and `kept` come from `splitlines()` (lines 607-608). The first line starting `#` after the heading therefore also counts when it follows a lone `\r`, `\x0b`, `\x0c`, `\x1c`-`\x1e`, `\x85` or `
`. The appendix then starts at that line, and the `^(## .*)$` split in `_owner_answer` matches at position 0. Trigger: owner text after the findings whose first `#` line follows a non-`\n` break, such as `...\r## User decision\nbody`. Consequence: `_owner_answer` returns True where today's `^`-after-`\n` split returns False, so `review_admission` could admit a lap past the limit without a recorded answer. The brief says `_owner_answer` keeps today's result, and it names only three cases. Evidence: code path only, matching the builder's own point 2; open findings lines are whitespace-normalized by `open_after_lap`, so only owner-written text after them can trigger it. Origin: new in this work. — Cut the strict branch at `\n` only: take `lines = text.split("\n")` and `kept = text.splitlines(keepends=False)`-free equivalents (for example `re.split(r"(?<=\n)", text)`), so the first `#` line is the first line after a `\n` and the appendix text is unchanged. Keep non-strict on `splitlines()`. Add a test that `_owner_answer("x\n## Open findings\n\r## User decision\nbody\n")` is False.

## Round 2 (recheck)

- Checked: 0c564054
- Send-backs: 1 of 2, revision: draft
- Commands (orchestrator, in the worktree at `0c564054`, all pass): the brief's `test`, as written (it includes `codex/tests`: 304 tests); the spec's five checks; `amc_check.py diff <brief> --base amc/d0001/phase-6 --repo <worktree>` (ok).
- The fix: a fresh builder, after the phase branch was merged into the brief's branch (`d52dcd38`), in `0c564054`. Its report: it ran `_owner_answer` of `28756b69` on the note's example first (False, as the note says); the new test `LapReader.test_an_answer_counts_only_after_a_newline` fails at `d52dcd38` ("True is not false" on the `\r` example) and passes at `0c564054`.
- The recheck's diff: `git -C <worktree> diff 3848f7d7..HEAD -- common/scripts/amc_check.py common/tests/test_amc_check.py common/tests/test_deliverables.py` (2 files, 8 insertions, 2 deletions).
- Disposition (orchestrator, 2026-11-29): G1-1 is resolved by `0c564054`; no note is open. The gate passes; review lap 1 follows.

G1-1 is settled by the diff. The strict branch of `_lap_parts` now cuts at `\n` only (`lines, kept = text.split("\n"), re.split(r"(?<=\n)", text)`), so a `#` line after a lone `\r` is no longer taken as the start of the appendix. I traced this by reading the code, not by running it.

- The two lists stay the same length, including when the text ends in `\n` or is empty, so `lines[:end]` and `kept[end:]` still line up.
- The note's example `"\r## User decision"` is a single line starting with `\r`, not `#`. No appendix is found, so `_owner_answer` returns False, as it did before the brief's change.
- The non-strict branch still uses `splitlines()`.
- The new test `LapReader.test_an_answer_counts_only_after_a_newline` asserts False for the `\r` text and True for the same text with `\n`.

I raised no new notes on the changed lines.

G1-1 [minor] resolved

pass
