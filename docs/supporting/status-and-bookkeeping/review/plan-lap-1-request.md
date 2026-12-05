---
type: supporting
summary: The request to Codex for review lap 1 of the plan for group 8 of the map of open work (status - review step 7 only) - what to read, what to judge, how findings are classed and the shape of the reply. Written 2026-11-19 and queued, not run; it runs at the maintainer's word after Codex's reset (2026-11-21 10:22 UTC) and after group 4's implementation lap 4.
---

# Review request: plan lap 1

You are the independent reviewer (RULE-3, RULE-25) of
`docs/supporting/status-and-bookkeeping/plan.md` in this repository, as it is in the
working tree, committed or not. It is a plan: none of its changes has been made. You run
read-only. Write no file, and launch no other agent or session.

## What the plan must do

Step 7 of the order in `docs/supporting/codex-work-review/findings.md`: `status` (piece 1
F2 and F3, piece 2 F7). On a live project (project-a, `~/Projects/project-a`):

- One `status` makes 932 Git calls, of which 453 are distinct.
- The compact form is 2,366 bytes and carries the deliverable twice.
- `--compact` runs the host's usage hook (2.45 s of 3.4 s) and then drops its result.

The plan proposes three changes, all in `common/scripts/amc_check.py`:

1. A Git read cache that is on only within one `project_status` call, with one tree
   listing per ref for the symlink check, `exists` and `list`.
2. A compact form that carries each deliverable's id, title and whether it is complete.
3. Compact `status` skips the usage hook.

Decided by the maintainer and not under review: answers A1 to A5 (step 7 only; S3, the
progress-page rule and S13's part in S3 are recorded as measured and not pursued). Under
review:

- whether the plan's account is true;
- whether each change does what it says without breaking what works, on either edition;
- whether the scope claim (nothing for the Codex edition to adapt) holds.

The plan builds on group 4's `status` and readiness code (`7c60d7c8`, `03e1d119` to
`1ccce183`), which your implementation lap 4 reviews. Judge this plan against the code as
it is now, and name any part of lap 4's findings that would change it.

## Read

- The plan, in full.
- `common/scripts/amc_check.py`:
  - lines 128 to 139 (`_hook`, `_git_run`);
  - 863 to 942 (`Source`, `_git_ok`, `deliverable_context`, `require_current_context`);
  - 1050 to 1066 (`_review_bytes`);
  - 1168 to 1195 (`_reviews`);
  - 1205 to 1265 (`_common_dir`, `_run_state`, `_phase`);
  - 1377 to 1465 (`project_status`, `compact_status`, `cmd_status`).
- `common/scripts/amc_readiness.py`: lines 21 to 51 (`_saved`, `policy`), 77 to 90
  (`_listed`), 178 to 203 (`effective`, up to the triage read).
- `common/scripts/amc_context.py`: lines 135 to 160 (`index`, `contexts`, `resolve`) and
  470 to 486 (a read of `HEAD` straight after a commit).
- `codex/scripts/amc_host.py`: lines 19 to 48 (your edition's `git` hook).
- Your edition's readers of compact status: `codex/skills/status/SKILL.md` line 18,
  `codex/templates/project-agents.md` lines 15 to 17, `codex/README.md` lines 229 to 232,
  and anything else of yours that reads `status` output.
- `common/reference/session.md` lines 18 to 27 ("Setup": record paths come from
  `<check> context`).
- Tests: `common/tests/test_amc_check.py` lines 601 to 612 and 1048 to 1092;
  `common/tests/test_deliverables.py` lines 162 to 173 and 286 to 294;
  `common/tests/test_readiness.py` lines 438 to 498.
- The findings the plan answers: `docs/supporting/codex-work-review/findings.md` lines
  199 to 208 and 401 to 404.
- To check the figures, as far as you choose: run `status` on project-a read-only
  (`python3 common/scripts/amc_check.py --host claude status --root <project-a> [--compact]`),
  counting Git calls and timing it. Change nothing in project-a. Say what you could not check.

## Judge

1. **The account.** Is every statement the plan makes about the current code, records and
   figures true? Name any that the files or a run do not bear out.
2. **Design 1.**
   - Does the cache stay correct within `project_status`? Can any read inside it change
     between two identical calls?
   - Is it truly off everywhere else, including after an error and in your edition's host
     commands?
   - Does the tree listing keep today's symlink refusal and today's `exists` and `list`
     answers on committed refs?
3. **Design 2.** Does anything, in either edition, read a compact field the plan drops
   (`deliverable`'s paths, base, layout or index hash; `deliverables`' paths or `active`)?
4. **Design 3.** Does anything rely on compact `status` calling the usage hook?
5. **Your edition.**
   - Does it have anything to adapt: its `git` hook's allowed calls, its archive refusal
     (`exists` stops calling `cat-file -e`), its readers of compact status?
   - Does the plan leave your suite's failing set as it is?
   - If something needs adapting, report it as a finding.
6. **Tests and verification.** Do T1 to T4, the existing tests and the project-a probe show that
   the changes work and that nothing regressed?
7. **Choices and open items.** Are the six "Choices of this session" sound? Is the "Not
   verified, and open" list complete? Should the change wait on any item in it?

## How findings are classed

AMC's own work is under `release-readiness-v1` (`docs/supporting/review-policy.md`). A
finding is BLOCKING only when one of these holds:

- evidenced impact prevents this change from working as planned, or prevents the next
  authorized step from proceeding;
- it violates an essential release constraint;
- it is an unintended regression of previously working required behaviour.

Other defects and defensive improvements are MINOR: they are recorded for later and
require no fix or extra lap. A defensive safeguard against credible serious harm can still
block.

Report at most 10 findings, most important first. Give each one its file, its line (null
if none) and one concrete remedy in `fix`. In `problem`, state the workflow or requirement,
the trigger, the impact, the evidence and the reason for the severity. Label anything you
could not check. The orchestrator records the final disposition.

## Reply

This is lap 1, so `resolved` is an empty list. The verdict is "ready", "ready with edits"
or "not ready". Use "ready" when no blocking edit is required, even with MINOR findings.
The reply must match the JSON schema you were given.
