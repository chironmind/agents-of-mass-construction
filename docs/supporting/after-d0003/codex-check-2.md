---
type: supporting
summary: The check of Codex's B135 commits (fdc8454 to d404f4a) against docs/supporting/after-d0003/codex-handover-2.md, 2026-12-10 - all five handover items met, with file and line for each; the four suites and the three brief tests rerun; Codex's changed tests run against its code from before the fixes, and its two reworked tests against a drifted default; Codex's evidence and review laps read; an independent read; three small things outside the handover; the one question asked, word for word, with its answer. Holds no backlog entries; entries quote it.
---

# After d0003: the check of Codex's second follow-ups (B135)

Done on 2026-12-10 in a Claude Code session on this repo, on `main` at `d404f4a`. Nothing was
pushed and nothing under `codex/` was edited. The plan for this check was approved in plan
mode's dialog.

## The request, as given to the session

> Codex has built the follow-ups in docs/supporting/after-d0003/codex-handover-2.md on local main. Check its commits since f26c12e against that handover and run all four suites. Plan it first; nothing is pushed.

When the request came, Codex had not committed: `main` was at `f26c12e` and Codex's second
plan review was running. The check was planned meanwhile and began after Codex's closing
commit, on a clean tree.

## The commits

- `fdc8454` Codex's plan; `fcf3bdc` the fixes and their tests; `d404f4a` its record and the
  removal of B135.
- Each is GPG-signed (`git log --format='%G? %h'` gives `G`) and carries `Backlog: B135`.
- Files changed: `codex/`, `docs/supporting/codex-after-d0003-2/`, `docs/BACKLOG.md` and
  `docs/ROADMAP.md`, nothing else. `codex/CHARTER.md`, the root `README.md` and `AGENTS.md`,
  `common/`, `claude/` and `tools/` are untouched.
- B135 is gone from the backlog and the roadmap. Both files are byte for byte what they were
  at `99df76c`, before the entry was added
  (`git diff 99df76c d404f4a -- docs/BACKLOG.md docs/ROADMAP.md` is empty).
- `python3 tools/backlog.py check`: 95 entries, 0 errors. `bash tools/leak-check.sh`: 0 hits.
  `git diff --check f26c12e..d404f4a`: clean.
- Nothing is pushed: `git ls-remote origin` gives `main` at `e831518`, the local `origin/main`.

## Suites and brief tests

Each ran in its own process at `d404f4a`, with `TMPDIR` from `<check> temp` and
`PYTHONDONTWRITEBYTECODE=1`. The four suites ran side by side; the brief tests ran after
them, one at a time. Logs are in the ignored `docs/supporting/temp/b135check-*/`.

| Check | Result |
| --- | --- |
| Common | 154 tests, OK |
| Claude | 96 tests, OK |
| Codex | 373 tests, OK |
| Tools | 39 tests, OK |
| Phase 1 Codex brief's `test:` | 1 test, OK, and "text ok" |
| Phase 2 Codex brief's `test:` | 104 tests, OK |
| Phase 3 Codex brief's `test:` | 27 tests, OK |

The counts match Codex's record (`docs/supporting/codex-after-d0003-2/review.md` → "Checks
before implementation review"). Against the last check, the Codex suite and the phase 2
brief's test each gained one: the range removes `test_original_configured_lap_still_verifies`,
adds two tests of the refusal and renames one test.

## Each handover item

Line numbers are at `d404f4a`. `policy tests` is `codex/tests/test_review_policy.py`,
`host tests` is `codex/tests/test_host_layer.py`.

| Item | Result | The change | Its test |
| --- | --- | --- | --- |
| L-1, expected values in the ordinary preflight test | met | policy tests `:903`, `:905` and `:909` compare with the literals `claude-opus-5-5` / `xhigh` and `gpt-6.1-sol` / `xhigh`; `:888` no longer keeps what `configure` returns | the test itself; see "A drifted default" |
| L-2, the budget preflight test | met | renamed `test_budget_preflight_always_qualifies_codex_binding_and_honors_stop` (policy tests `:825`); the patch of `budgets.qualified` is gone; `:838` compares the `qualify` call with the literal binding | the test itself; see "A drifted default" |
| L-3, the field nothing sets or reads | met | `codex/scripts/amc_review.py:781` no longer writes `invocation_cwd`; `git grep` finds the name only in the test | policy tests `:784`, on the real preflight's private record |
| D-1, the checker's refusal | met | `codex/scripts/amc_codex_review_policy.py:25-27` raises "Direct Codex choice requires the Codex preference" under `always` for any other preferred reviewer; the compatibility comment, `codex/tests/fixtures/pre-b133-configured/` and `test_original_configured_lap_still_verifies` are gone | policy tests `:524` (a real `always` lap rewritten to name Claude, its digests kept consistent, refused by the lap checker) and `:544` (a stopped receipt, under both fallback policies) |
| D-2, the dated sentence | met | its own paragraph at `codex/reference/host-codex.md:433-434`, before the lookup paragraph (`:436-447`); gone from `codex/templates/project-agents.md`; the two lookup paragraphs are word for word the same, and both keep "from the active skill again after an update or in a fresh session" | host tests `:123` (the paragraphs equal), `:126` (the sentence before the host's paragraph), `:127-128` (absent from the whole template), `:129-130` (the instruction after an update) |

Beyond the table:

- **The whole class.** Every `config[...]`, `state.settings(...)` and `configure(...)` left in
  the policy tests was read (`:402-418`, `:652-660`, `:734-739`, `:919`, `:929-935`). Each is an
  input to the call under test, or the actual side of a comparison with a literal. No expected
  value is read from settings.
- **The refusal, called directly.** `receipt` with `always` and the preferred reviewer `claude`
  raises under both fallback policies, with Codex admitted and with Codex stopped. With
  `codex` it still gives `configured` and `stopped`. A `fallback` receipt and a receipt from
  before the choice existed are unchanged.
- **No production path meets the refusal.** `select_reviewer` passes `codex` under `always`
  (`codex/scripts/amc_review.py:831-833`). The one call with a literal `claude` (`:901`) is on
  the route where Claude was dispatched, which `always` never takes.
- **Two test changes beyond the handover**, both from Codex's plan reviewer: the contradiction
  cases under `always` now start from a valid Codex receipt, one fault each (policy tests
  `:462-471`), and the stopped-receipt test (`:544`). No earlier case was dropped.
- The owner's three decisions are respected. Codex asks for no wording in `codex/CHARTER.md`
  or the root guides (`review.md` → "Handoff").

## The tests against the code from before the fixes

In a throwaway clone outside this checkout, `codex/scripts`, `codex/reference` and
`codex/templates` were put back to `f26c12e`, the tests kept at `d404f4a`. The seven test
methods the range adds or changes were run: four fail and three pass. The log is in the
ignored `docs/supporting/temp/b135check-red-20261210T232243Z-1/`; the clone is deleted.

- Each change to the product has a test that fails there: the field (`'invocation_cwd'
  unexpectedly found`), the refusal (the lap checker raises nothing, and the stopped receipt
  is accepted under both policies) and the sentence (not found before the host's paragraph).
- The three that pass changed only as tests: the two preflight tests and the receipts test.

### A drifted default

The two preflight tests changed only in what they compare with, so the old product code
cannot fail them. In the same clone:

| State | Fault in `codex/codex-defaults.json` | Result |
| --- | --- | --- |
| everything at `d404f4a` | the reviewer's effort `xhigh` → `high` | the ordinary preflight test fails at `:903` |
| everything at `d404f4a` | the fallback's effort `xhigh` → `high` | the budget preflight test fails at `:838` |
| everything at `d404f4a` | the same, and the test's synthetic server and profile admit `high` | the ordinary preflight test fails at `:909` (without that, preflight itself fails first, at `:904`) |
| everything at `f26c12e` | the reviewer's effort `xhigh` → `high` | the old ordinary preflight test passes |
| everything at `f26c12e` | the fallback's effort `xhigh` → `high` | the old budget preflight test passes |

## Codex's record and evidence

Read in the ignored `docs/supporting/temp/b135-20261210T195205Z-1/`, against
`docs/supporting/codex-after-d0003-2/review.md`:

- `final-*.log`: the counts in the table above, run on `fcf3bdc` after the fixes and before
  its implementation review.
- `red-*.log` and `green-*.log`: its four product tests fail on `f26c12e` and pass on the fix.
- `preflight-before.log` and `preflight-after.log`: the same results as "A drifted default".
  Its "after" run was on a working copy three lines short of the committed file (it cites
  `:900`, `:906` and `:835`); the asserted lines are the committed ones, and the runs above
  repeat them on the committed file.
- `absence-fault-before.log` and `absence-fault-after.log`: with the check for absence
  evidence on a direct receipt taken out, the old receipts test passes and the new one fails.
- Three laps by a fresh Claude reviewer (`plan1.json`, `plan2.json`, `impl1.json`): "ready
  with edits" with two minor findings, both fixed in the plan and then in the tests; "ready";
  "ready" with no findings. The packet and reply hashes in `review.md` match the files.

## An independent read

A read-only subagent was given the handover and the commit range, and none of this check's
results. It found every item met. Each of its other observations was checked before use.
Those that stand are under "Beyond the table" above and in the next section. One was not
taken up: it called the expected usage windows at policy tests `:592-610` borderline. They
are the test's own inputs read back, and the windows expected are named by literal keys.

## Three small things outside the handover

None changes what the product does or what a test decides.

1. **A loop variable named like a module.** Policy tests `:462` names its loop variable
   `usage`; the file imports a module of that name (`:19`). The method (`:424-471`) never uses
   the module. The range introduced it: the variable was `preferred` at `f26c12e`.
2. **Two empty folders on this disk.** `codex/tests/fixtures/pre-b133-configured/` and its
   parent remain in this checkout's working tree, empty. Git holds no empty folder, so no
   commit has them and a clone has neither. The package script takes files only
   (`codex/scripts/amc_package.py:59-60`).
3. **An older expected value from the code under test.** Policy tests `:450` builds the
   expected receipt of a lap from before the choice existed with `policy.policy_hash`, and
   `:452` compares `policy.receipt` with it. The line came in with `c17618e`, the phase 2
   Codex brief, and the first check missed it. `:445` pins the same calculation with
   `hashlib` for another receipt.

Also read, and not counted:

- The lap test at policy tests `:541` matches the checker's general message, "invalid review
  selection receipt". The refusal's own text is pinned at `:546`, and on the old code the lap
  test fails for the new check alone.
- The dated sentence now stands alone before the paragraph it supports
  (`codex/reference/host-codex.md:433-434`), as decided: in the host file, outside the copied
  paragraph.

## The question, word for word

Asked with AskUserQuestion in the same session. Each option is given as its label, then its
description.

- Question: "Codex's second follow-ups meet all five handover items and every suite passes. Three small things the handover did not ask for remain: a loop variable in one test named like an imported module (harmless, the test passes), two empty folders left on this disk from the deleted frozen lap (git does not hold them), and one older test line that builds an expected value with the code it tests. What happens with them?"
  - Options: "Backlog entry, release on (Recommended)" — "Now: all three stay as they are. I record the check as passed, add one backlog entry at priority Later for Codex to tidy them at its next change, and commit locally. Release planning starts next."; "Third handover" — "I write a third handover file for Codex, you start Codex, I recheck, and the release waits again. This follows your rule that every finding is fixed before approval."; "Leave them" — "I record the check as passed with the three noted in the check record only, no backlog entry, and commit locally. Release planning starts next."
  - Answer: "Backlog entry, release on (Recommended)" (option you chose)

## What follows

The check is passed. The three small things are one backlog entry for Codex's area at
priority Later (B136). B135 was removed by Codex's last commit. The roadmap's first item is
"Publishing the Codex package" (B134), and the release is planned next.
