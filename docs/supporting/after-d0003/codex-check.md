---
type: supporting
summary: The check of Codex's B133 commits (7c4839c to 99df76c) against docs/supporting/after-d0003/codex-handover.md, 2026-12-10 - all nine handover items met, with file and line for each; the four suites and the three brief tests rerun; Codex's new tests run against its code from before the fixes; Codex's evidence logs read; an independent read; three leftovers and two choices beyond the handover; the three questions asked, word for word, with their answers. Holds no backlog entries; entries quote it.
---

# After d0003: the check of Codex's follow-ups (B133)

Done on 2026-12-10 in a Claude Code session on this repo, on `main` at `99df76c`. Nothing was
pushed and nothing under `codex/` was edited. The plan for this check was approved in plan
mode's dialog.

## The request, as pasted into the session

> Codex has built the follow-ups in docs/supporting/after-d0003/codex-handover.md on local main. Check its commits since 5bec6c3 against the handover and run all four suites. Plan it first; nothing is pushed.

## The commits

- `7c4839c` Codex's plan; `3849ac0` the fixes; `24c4fb6` the fixes from its implementation
  review; `99df76c` its record and the removal of B133.
- Each is GPG-signed (`git log --format='%G? %h'` gives `G`) and carries `Backlog: B133`.
- Files changed: `codex/`, `docs/supporting/codex-after-d0003/`, `docs/BACKLOG.md` and
  `docs/ROADMAP.md`, nothing else. The root `README.md` and `AGENTS.md`, `common/`, `claude/`
  and `tools/` are untouched.
- B133 is gone from the backlog and the roadmap; the roadmap's other items moved up one.
- `python3 tools/backlog.py check`: 95 entries, 0 errors. `bash tools/leak-check.sh`: 0 hits.
  `git diff --check 5bec6c3..99df76c`: clean.

## Suites and brief tests

Each ran in its own process at `99df76c`, with `TMPDIR` from `<check> temp` and
`PYTHONDONTWRITEBYTECODE=1`. Logs are in the ignored `docs/supporting/temp/b133check-*/`.

| Check | Result |
| --- | --- |
| Common | 154 tests, OK |
| Claude | 96 tests, OK |
| Codex | 372 tests, OK |
| Tools | 39 tests, OK |
| Phase 1 Codex brief's `test:` | 1 test, OK, and "text ok" |
| Phase 2 Codex brief's `test:` | 103 tests, OK |
| Phase 3 Codex brief's `test:` | 27 tests, OK |

The counts match Codex's record (`docs/supporting/codex-after-d0003/review.md` → "Checks before
re-review"). The first run of the Codex suite stopped without a result line; the whole suite
was run again and is the result above.

## Each handover item

Line numbers are at `99df76c`. `policy tests` is `codex/tests/test_review_policy.py`,
`host tests` is `codex/tests/test_host_layer.py`, `package tests` is
`codex/tests/test_shared_runtime.py`.

| Item | Result | The fix | Its test |
| --- | --- | --- | --- |
| P2-2, the Settings sentence | met | The sentence is gone from `codex/reference/host-codex.md` → "Settings" | host tests `:268` asserts it is absent |
| P2-3, the preferred reviewer under `always` | met | `codex/scripts/amc_review.py:831` passes `codex` | policy tests `:502` (the receipt) and `:518` (the recorded lap), both the literal `codex` |
| P2-4, continuity returns `unavailable` | met | `codex/scripts/amc_review_session.py:625` only under `always`; `:654` raises "Native continuity usage gate" again | `codex/tests/test_review_sessions.py:184` and `:196`; policy tests `:904` |
| P2-4, the saved qualification reused first | met, the change is out | `codex/scripts/amc_preflight.py:32` calls `qualify` only | policy tests `:855` |
| P2-4, model and effort in the synthetic review | met, the change is out | `codex/scripts/amc_preflight.py:94` | policy tests `:885` (see leftover 1) |
| P2-4, the start line | met | `codex/scripts/amc_review.py:919`: "fallback" on a fallback, "reviewer" only for `always`, with the reason in Codex's plan, item 5 | policy tests `:496` and `:536`, both literal lines |
| P2-5, `path` and `cwd` | met | `codex/scripts/amc_review.py:776` has neither | policy tests `:542`, a signature check |
| P2-6, the `amc.json` refusal | met | | policy tests `:420` matches ``^amc\.json: unknown key `codex_reviewer` `` |
| P2-6, a Claude stop under the default | met | | policy tests `:532`, in `CodexReviewerChoice`: only Claude is stopped; Codex takes the lap, and `never` stops |
| P2-6, the `always` binding | met | | policy tests `:501`, the literal `gpt-6.1-sol` / `xhigh` |
| P2-6, `fallback (Recommended)` | met | | host tests `:266` asserts the label as one unit |
| P3-1, the offerings line | met | `codex/reference/offerings.md:14` | host tests `:103` |
| P3-2, the roots text and the update | met, an update was observed | `codex/reference/host-codex.md:435-436` and `codex/templates/project-agents.md:17-18` | host tests `:132` |
| P3-3, Claude's icon | met | `codex/assets/amc.png` is Codex's own file (the same bytes, SHA-256 `03e906c7…`); `EXTRA_FILES` is gone (`codex/scripts/amc_package.py:11`) | package tests `:332` |
| P3-4, never `claude-package` | met | | package tests `:318`: the destination's whole ref list is `refs/heads/codex-package` |
| P3-4, no tag or extra ref | met | | package tests `:318`, `:320`, `:329`; `for-each-ref` lists tags too |
| P3-4, the two roots paragraphs match | met | | host tests `:122` compares the two copies |

The owner's two decisions are respected. The "Claude cannot run" rule is unchanged (P2-1). No
text of B134 was touched.

## The tests against the code from before the fixes

In a throwaway clone outside this checkout, `codex/scripts`, `codex/reference` and
`codex/templates` were put back to `5bec6c3` and `codex/assets/amc.png` removed, the tests kept
at `99df76c`. The 23 test methods the range adds or changes were run: 17 fail and 6 pass. The
log is in the ignored `docs/supporting/temp/b133check-red-20261210T192912Z-1/`; the clone is
deleted.

- Every fix to the product has a test that fails there: P2-2, P2-3, each part of P2-4, P2-5,
  P3-1, P3-2 and P3-3.
- The 6 that pass are tests of behaviour that was already right: the `amc.json` refusal, four
  lookups of the `claude` executable, and the lap recorded before the fix. For the tests that
  only became stricter (P2-6, P3-4), the literals were read, and Codex's own fault checks
  show each one catching the fault the handover named (`mutations-baseline.log` and
  `mutations-green.log`, in the ignored `docs/supporting/temp/b133-20261210T150207Z-1/`).

## Codex's evidence

Read in the same ignored folder, against `docs/supporting/codex-after-d0003/review.md`:

- `cache-update.log`: `codex-cli 0.175.0`; the `1.0.0` folder exists before the upgrade and is
  gone after `plugin marketplace upgrade` and `plugin list`. The test plugin had a `local`
  source inside a Git marketplace, and its version went from 1.0.0 to 2.0.0. The published
  catalog (`.agents/plugins/marketplace.json`) has a `url` source with a `ref`; that kind of
  update, and an update with no version change, were not observed.
- `final-package.log`: two builds give the same signed commit, whose only ref is
  `refs/heads/codex-package`.
- `red-final-tests.log`: Codex's own run of its new tests on the old code, 17 failures and 2
  errors in 35 tests.
- `final-*.log`: the counts in the table above.

## An independent read

A read-only subagent was given the handover and the commit range, and none of this check's
results. It found every item and both decisions met. Each of its other observations was
checked before use. One was dropped: the `executable` argument it called test-only was on
`review` before d0003 (`564652a`). The rest are below.

## Leftovers

None changes what the product does.

1. **Expected values still read from settings.** In
   `test_ordinary_preflight_records_actual_selected_binding_and_configured_reviewer`, the new
   assertion that preflight passes the reviewer's model and effort compares them with
   `config['reviewer']` (policy tests `:885`), and `config` comes from `state.settings`
   (`:401-405`), the code under test. `:887` and `:891` in the same test do the same. The
   handover asked that expected values come "from the briefs, their plans or this note, never
   from the code under test".
2. **A test of the removed shortcut.** `test_budget_preflight_always_binding_reuse_and_stop`
   (policy tests `:806-822`) still patches `budgets.qualified` (`:815`), which preflight no
   longer calls (`codex/scripts/amc_preflight.py:19`), is still named "reuse", and reads its
   expected binding from `state.settings` (`:820`).
3. **A field nothing sets or reads.** `codex/scripts/amc_review.py:781` writes
   `invocation_cwd=None` into the private lookup record. With `cwd` gone (P2-5) it is always
   `None`, and no script or test reads it.

## Two choices Codex made beyond the handover

- **Laps in the format from before the fix.** `codex/scripts/amc_codex_review_policy.py:25-28`
  accepts an `always` receipt whose preferred reviewer is `claude`, so that a lap recorded
  before the fix still verifies. A frozen lap is its test
  (`codex/tests/fixtures/pre-b133-configured/`, 226 lines; policy tests `:520`). No lap on this
  machine has that format: no recorded lap outside that fixture has the route `configured`,
  and none of the five project folders with an `amc-codex.json` sets `codex_reviewer`. The
  commits that could write it (`c17618e` to `5bec6c3`) are on no remote branch. With the
  acceptance in, the checker cannot refuse a new `always` lap that names Claude.
- **A dated sentence in every project.** "In a Codex CLI 0.175.0 test, after a marketplace
  upgrade and plugin list, the new version was active and the old version directory was gone."
  is inside the paragraph that `codex/templates/project-agents.md` tells the agent to
  "Preserve … literally", so it goes into each project's `AGENTS.md`.

## The questions, word for word

Asked with AskUserQuestion in the same session, all three at once. Each option is given as its
label, then its description.

- Question: "Codex's follow-up fixes meet all nine handover items, but my check found three small test and record leftovers (two tests read expected values from settings instead of literals, one of them still fakes a lookup preflight no longer calls; one unused field stays in a private record). What happens with them?"
  - Options: "Second handover (Recommended)" — "Now: the leftovers are in the code. I write a second handover file for Codex, you start Codex, I recheck, and the release waits. This follows your rule that every finding is fixed before approval."; "Backlog entry, release on" — "I record the check as passed with the leftovers listed, add one backlog entry for Codex to fix them after the release, and commit locally. Release planning starts next."
  - Answer: "Second handover (Recommended)" (option you chose)
- Question: "Codex kept the checker accepting an 'always' lap that names Claude as the preferred reviewer (the format from before its fix), with a 226-line frozen lap as a test. No lap on this machine has that format and the commits that wrote it were never pushed. Keep or remove that acceptance?"
  - Options: "Remove it (Recommended)" — "Codex makes the checker refuse an 'always' lap naming Claude and drops the frozen lap. No existing lap is affected; a new wrong lap can then be caught."; "Keep it" — "Stays as Codex built it. Old-format laps would still verify if one ever turned up; the checker cannot reject a new 'always' lap that names Claude."
  - Answer: "Remove it (Recommended)" (option you chose)
- Question: "Codex put the sentence 'In a Codex CLI 0.175.0 test, after a marketplace upgrade and plugin list, the new version was active and the old version directory was gone' into the paragraph its template copies word for word into every project's AGENTS.md. Where should that sentence live?"
  - Options: "Host file only (Recommended)" — "Codex moves the sentence out of the copied paragraph, so it stays in Codex's own host reference and projects get only the instruction to resolve the roots again after an update."; "Keep in both" — "Stays as Codex built it: each project's AGENTS.md carries the dated test sentence, which will age with the next Codex CLI version."
  - Answer: "Host file only (Recommended)" (option you chose)

## What follows

The three leftovers and the two decisions go to Codex in
`docs/supporting/after-d0003/codex-handover-2.md` (B135), fixed before the release. The Claude
session then checks those commits and reruns the suites before the release is planned.
