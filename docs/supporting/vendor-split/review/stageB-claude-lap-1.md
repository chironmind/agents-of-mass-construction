---
type: review
summary: Claude's repository-level review of Codex's stage B (3182ea85): ready with edits, 2 minor findings, no blocking finding.
lap: 1
verdict: ready with edits
reviewer: claude
reviewer_model: claude-opus-5-5 (this Claude Code session)
reviewed: 3182ea85
---

# Claude review of stage B, lap 1

Codex's own process already had Claude review stage B through its tool-free bundle reviewer
(plan laps 1-2, implementation laps 1-4, lap 4 ready; `docs/supporting/vendor-split-codex/reviews/`).
This lap is the repository-level check a bundle review cannot make: the area boundaries,
the host interface as `common/scripts/amc_check.py` calls it, the host actions the common
procedures name, and every suite.

## Checked

- Ownership (RULE-37): `git diff 1609bd06..3182ea85` touches no file under `common/` or
  `claude/`; outside `codex/` and `docs/`, only 3 lines of the root `AGENTS.md` (accurate)
  and the new project-local `.codex/config.toml` (`claude/` read-only for Codex).
- Suites at 3182ea85: common 79 OK, claude 69 OK, codex 138 OK with no skips (the two
  interchange tests run again).
- No shared copy is left in `codex/` (reference, stages, schemas, `amc_check.py`, the shared
  templates, `test_amc_check.py`); `codex/` reaches common through `amc_paths.py`
  (a sibling `common/` in the checkout, or the bundled copy `amc_package.py` builds).
- `codex/scripts/amc_host.py` provides `COMMAND_PREFIX` (`$amc:`), `effective_settings`,
  `git`, `usage_status` and `register` (`dirty`, `verify-lap`, `review`); no Codex module
  reassigns a common function.
- `codex/reference/host-codex.md` defines all 14 host actions the common procedures name.
- `codex/CHARTER.md` defines no rule and cites only rules of Draft 9.

## Findings

1. **MINOR** — `common/scripts/amc_check.py` (docstring, host hooks) — The Codex host's
   `register` returns its own `review`, which replaces the common command's handler (host
   commands are merged last). It wraps `cmd_review` correctly (`amc_review.record_lap`
   checks the bundle metadata, then calls it), but the common interface does not say a host
   may wrap a common command, so a later change to `review` could miss that Codex wraps it.
   **Fix:** document in the common docstring and the root `AGENTS.md` that `register` may
   wrap a common command and must call it.
2. **MINOR** — `codex/demo/rough-idea.md` — An identical copy of `common/demo/rough-idea.md`;
   Q8 put the demo's rough idea in `common/`, and a copy can drift. **Fix:** Codex removes it
   and its runbook names the common file.

**Verdict:** ready with edits

## Open findings

1. **SB-L1-1** **MINOR** — `common/scripts/amc_check.py` — the host's command override is not documented in common.
2. **SB-L1-2** **MINOR** — `codex/demo/rough-idea.md` — a copy of the common rough idea.

## User decision

**Asked:** My review of Codex's stage B: no blocking finding. All suites pass (common 79, Claude 69, Codex 138, nothing skipped), common/ and claude/ are untouched, every host action is defined, and the Codex addendum adds no rule. Two MINOR findings: (1) Codex's host overrides the common `review` command (it wraps it correctly), but common doesn't document that a host may do that; (2) codex/demo/rough-idea.md is an identical copy of the common one. Now: both are open. Under D1 a minor fix gets another lap while laps remain. What should happen?

**Options:** "Fix both, one quick lap each (Recommended)" — "I document the override in common (Codex reviews that line); Codex removes its copy of the rough idea (I review it). Then the branch is ready for the PR." | "Fix both, no further laps" — "Same two fixes, checked by the suites only; the record says they were not re-reviewed." | "Leave both, go to the PR" — "Record both as accepted as is (they change no behaviour) and prepare the PR to main."

**Answer:** Fix both, one quick lap each (Recommended)

## Outcome

2026-11-06. Laps used: 1.
- SB-L1-1 fixed by Claude: the common checker's docstring and the root `AGENTS.md` say a
  command `register` returns under a common command's name wraps it and must call it.
  follow-up review: due (Codex reviews this fix).
- SB-L1-2: Codex's to fix in `codex/` (`docs/supporting/vendor-split/codex-followup.md`);
  follow-up review: due (Claude reviews it).
