---
type: log
summary: Pre-review gate of phase-3/wave-3/write-codex-handoff-2: each round's checker notes, word for word (RULE-11).
---

# Gate: phase-3/wave-3/write-codex-handoff-2

## Round 1 (full)

- Checked: `bd200774`
- Send-backs: 0 of 2, revision: draft
- Commands (orchestrator, in the worktree at `bd200774`, all pass, with `TMPDIR` under `~/Projects/amc-probes/`): the brief's `test`, exactly as written; `python3 -m unittest discover -s common/tests`; `python3 -m unittest discover -s claude/tests`; `python3 -m unittest discover -s tools`; `claude plugin validate claude`; `python3 tools/backlog.py check`; `amc_check.py diff <brief> --base amc/d0001/phase-3 --repo <worktree>` (ok).
- The paths in the reply below are relative to the change's worktree. Its `read:` line holds every path of the task's `Must read:`.
- Disposition (orchestrator, 2026-11-24): G1-1 is minor, as the checker tags it, and is fixed now, not deferred, by the owner's standing answer at intake (`docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md`). The session read the lines it names: the handoff's lines 9-10 say "Work from this file, not from the plan.", and lines 30-31 say "Codex's own S3 and the S2 names over `codex/` (plan → "Leftover check") still return nothing.", with neither S3 nor the S2 names given. The brief's line 30 asks for that sentence with the plan pointer. Origin: new functionality (this change). It goes to a fresh builder in the same worktree, word for word (send-back 1 of 2), then round 2 as a recheck. It gets no known-issues line.

I found one minor note and no blocking ones. I did not re-run any commands. I checked the handoff's counts and line list against `git grep` with the brief's pattern in the worktree, and they match. S4 returns 16 lines in 8 files, and the 9 `.adopt()` calls across 7 files match. All the moved line numbers it names (`test_runtime.py` 45-49, 50, 380 and 463, `test_iteration.py:608`, `amc_review_session.py:574-577`) are correct. It contains no rule ids, names `docs/supporting/review-policy.md`, `git status` and the unittest command, and cites the plan by heading.

read: docs/deliverables/d0001-release-3-cleanup/phase-3/wave-3/write-codex-handoff-2.md, diff, docs/deliverables/d0001-release-3-cleanup/phase-3/plan.md (Approach and Wave 3 parts, by grep and sed), docs/deliverables/d0001-release-3-cleanup/spec.md (Constraints parts, by grep and sed), docs/deliverables/d0001-release-3-cleanup/phase-3/codex-handoff-1.md (grep only), docs/GLOSSARY.md (grep only), codex/tests/test_runtime.py, codex/scripts/amc_review_session.py (grep and sed on the lines named), docs/deliverables/d0001-release-3-cleanup/phase-3/codex-handoff-2.md

notes:
G1-1 [minor] docs/deliverables/d0001-release-3-cleanup/phase-3/codex-handoff-2.md:10 and :31 — The handoff tells Codex "Work from this file, not from the plan". Its end condition then requires "Codex's own S3 and the S2 names over `codex/` (plan → "Leftover check") still return nothing". It gives neither the S3 command nor the S2 names, and sends Codex to the plan for them. This is a code path in the text, not reproduced. Handoff 1 spells out S3 (its line 26). If Codex follows the instruction literally, it cannot run that half of the end check. The main end (S4 empty and the suite passing) is still actionable. The origin is new in this work: the brief asked for the plan pointer, so it is a brief gap. — Either give the S3 command and the S2 names in the handoff (as handoff 1 does), or reword the "Work from this file" sentence so Codex may read the plan's "Leftover check".

## Round 2 (recheck)

- Checked: `ce6e98eb`
- Send-backs: 1 of 2, revision: draft
- Commands (orchestrator, in the worktree at `ce6e98eb`, all pass, with `TMPDIR` under `~/Projects/amc-probes/`): the brief's `test`, exactly as written; the spec's five checks; `amc_check.py diff <brief> --base amc/d0001/phase-3 --repo <worktree>` (ok).
- Disposition (orchestrator, 2026-11-24): G1-1 is settled by the fix `ce6e98eb`; the checker passes it. No note is open.

I read the fix's diff, the plan's "Leftover check" item, and handoff 1's S2 and S3 items. I did not read anything else.

The fix adds the S3 command and the full S2 name list to the handoff, and it no longer sends Codex to the plan. The S3 command matches the plan's S3 and handoff 1 line 26 exactly. The S2 names match handoff 1 lines 37-41 and the plan's S2 form: the same 21 names plus the `_readiness_` prefix, in the `\b(check|amc_core)\.(...)\b|from amc_core import ...` pattern. I ran S3 and the S2 grep over `codex/` in the worktree, and both return nothing, as the handoff claims.

read: diff, docs/deliverables/d0001-release-3-cleanup/phase-3/plan.md, docs/deliverables/d0001-release-3-cleanup/phase-3/codex-handoff-1.md

pass

## Round 3 (recheck)

- Checked: `8eb65718`
- Send-backs: 0 of 2, revision: blocker fix of lap 1
- Commands (orchestrator, in the worktree at `8eb65718`, all pass, with `TMPDIR` under `~/Projects/amc-probes/`): the brief's `test`, exactly as written; the spec's five checks; `amc_check.py diff <brief> --base amc/d0001/phase-3 --repo <worktree>` (ok).
- The fix addresses review finding L1-1 (MINOR), fixed now by the owner's standing answer; the revision label is the procedure's for a lap's fix. The checker settles it and raises no note.

read: diff
I ran the handoff's S2 command as it now reads (all names plus the `_readiness_[[:alnum:]_]*` alternative) in the worktree over `codex/`, and it returned 0 lines. The three test strings `check._readiness_foo`, `from amc_core import _readiness_foo` and `check.cmd_readiness` all matched.
pass
