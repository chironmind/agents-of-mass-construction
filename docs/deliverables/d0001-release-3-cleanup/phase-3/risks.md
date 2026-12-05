---
type: risks
summary: Row 8 is the largest brief and waits on a Codex change the user must start; no high risks, nothing else blocks.
phase: 3
questions_for: Claude Code 2.1.317, Codex 0.166.0
checked_with: Claude Code 2.1.330, Codex 0.167.2
high: 0
medium: 2
low: 2
---

# Risk report: phase 3's plan (minors-fixed)

One section per risk question, in the questions' order (RULE-29).

## 1. Safeguards

- **Risk level:** none
- **Evidence:** read the plan and the spec. The phase edits AMC's own texts, scripts and
  tests about review and deferral. The new tests use hand-written review and decision
  fixtures about a spec and a plan, which are not content a model safeguard acts on. No brief
  fetches, stores or generates third-party content.
- **Mitigation:** none needed.

## 2. Live content

- **Risk level:** none
- **Evidence:** the plan's checks are the spec's five commands plus the Codex suite. I ran
  all of them on the branch: common 156 tests OK (7 s), claude 64 OK (12 s), tools 32 OK,
  `backlog.py check` "61 entries, 0 errors", `claude plugin validate claude` "passed with
  warnings", `codex/tests` 299 OK (157 s). None used the network. The model wording comes
  from local history (`git show f7e6c6cb^:<path>` resolves; its parent is `714719d1`).
  Reviews run read-only as the host file says.
- **Mitigation:** none needed.

## 3. Secrets

- **Risk level:** none
- **Evidence:** the plan and spec name no key, token or account. The suites ran without any.
  The Codex reviewer's login belongs to the review lap, which is unchanged by this phase.
- **Mitigation:** none needed.

## 4. Sandbox limits

- **Risk level:** low
- **Evidence:** the plan has every brief run the checks with `TMPDIR` under
  `~/Projects/amc-probes/` (outside `/tmp` and the repo). `~/Projects/amc-probes/` exists, and
  my runs with a `TMPDIR` there left `git status` clean. A brief's sandbox may still refuse a
  write outside its worktree, which sits under `.git/amc-worktrees/`. The Codex suite takes
  157 s here, and one test output says "FAIL synthetic failure": that is a fixture line, and
  the suite ended OK. No GPU, server, browser or fixed port is needed.
- **Mitigation:** each brief names its own `TMPDIR` subfolder (for example
  `~/Projects/amc-probes/<brief-slug>/`) and states in its `test` that the folder is outside
  the worktree, so a refusal shows at the first run and not at the gate.

## 5. Missing tools

- **Risk level:** none
- **Evidence:** `command -v` found `python3` (3.12.3), `git`, `claude` (2.1.330) and `codex`
  (0.167.2). Every check uses only those. Scripts stay standard library only.
- **Mitigation:** none needed.

## 6. Size and time

- **Risk level:** medium
- **Evidence:** `wc -l`: `stage-common.md` 558 lines, `amc_check.py` 1989, `session.md` 268.
  Time is fine: the longest suite is the Codex one at 157 s, under 5 minutes, and the other
  suites take 7 to 12 s. Size is the risk in two briefs.
  - Row 1 edits about ten separate regions of `stage-common.md` and restores steps 4 to 8 and
    "Known issues" from the model (`git show f7e6c6cb^:common/reference/stage-common.md`, 679
    lines) while adapting each to the charter. Every other row's text must agree with its
    wording, and row 1's brief is the least mechanical of the eight.
  - Row 8 deletes about 350 lines of `amc_check.py` across ten ranges, deletes
    `test_readiness.py` (499 lines), edits five other files, writes four new tests and the S2
    name list. It also needs the Codex suite and the phase's S1 to S3 searches in its own
    context. The plan says its brief fits 150 lines, and its context load is the largest.
  - The plan's line numbers are from `1ed9fae8`. `git diff --stat 1ed9fae8 HEAD` shows only
    the plan and its gate record changed since, so the numbers still hold.
- **Mitigation:** split row 8 into two briefs in wave 3: the script and its tests
  (`amc_check.py`, `test_readiness.py`, `test_amc_check.py`, `test_deliverables.py`), then
  the host test and `progress.html` with the S1 to S3 sweep. The two share no file but
  `test_host_layer.py`, so the second goes after the first. For row 1, name in the brief the
  model's line ranges for each restored step, so the builder does not search the model.

## 7. Shared resources

- **Risk level:** medium
- **Evidence:** the brief table gives no two rows in a wave a common file (rows 1 to 5; rows 6
  and 7). Row 3 and row 8 both edit `claude/tests/test_host_layer.py`, row 4 and row 8 both edit
  `common/tests/test_amc_check.py`, and they sit in different waves. The shared costs are
  elsewhere.
  - Between wave 2 and wave 3 the plan needs the user to start Codex, on its own plan, and
    wait for its committed change. Row 8 cannot start until Codex's change is committed and
    `git status` is clean, so a stalled or partial Codex change stops the phase. The plan lists
    the 8 `check.*` calls in 5 files that Codex must stop (`git grep -c` today: 3, 1, 2, 1, 1),
    and Codex's `amc_policy_adoption.py` and `test_review_readiness.py` are as large as the
    work they remove.
  - S2 as written, `git grep -n -w -E "POLICY|ROW|NEEDS|ORIGINS|…" -- … codex …`, would hit
    Codex's own constant `POLICY` in `codex/scripts/amc_policy_adoption.py` (`:15` and many
    more) even once `check.POLICY_PATH` is no longer called, if Codex keeps the file. It would
    also hit `progress.html:239`'s `deferred_findings` until row 8 edits it. A false S2 hit
    in row 8 would be reported as `unsettled:` for no real reason.
  - Parallel wave 1 builders each use `TMPDIR` under `~/Projects/amc-probes/`. The plan names
    no folder per brief, so two builders can share one path and one removes it while the other
    runs its suite.
  - The project's own `docs/supporting/review-policy.md`, `docs/deliverables.md`,
    `docs/supporting/handoff.md` and `docs/KNOWN-ISSUES.md` are read by the running release 2;
    the plan lists them as unchanged. No parallel conflict.
- **Mitigation:** in row 7's handoff, state one checkable end: Codex's change is complete when
  S3 (`-- codex`) returns nothing and the Codex suite passes at Codex's commit, before row 8
  lands. Restrict S2's `codex/` part to `check\.<name>` and the
  `codex/` hits to names Codex still imports from `check`. Give each builder its own `TMPDIR`
  folder, as in question 4.

## 8. Terms and licences

- **Risk level:** none
- **Evidence:** the phase fetches, stores and republishes no outside content. The model text
  comes from this repo's own history.
- **Mitigation:** none needed.

## 9. Tool facts

- **Risk level:** low
- **Evidence:** `claude --version` gives 2.1.330 and `codex --version` gives 0.167.2, against
  2.1.317 and 0.166.0 for the questions. In the plugin's `AGENTS.md` "Verified tool facts" the
  plan relies on these: worktrees made with `git worktree add` from the phase branch under
  `.git/amc-worktrees/`; the agents named `amc:amc-<name>`; `codex/` Edit and Write denied by
  `.claude/settings.json`; background `codex exec` needs `< /dev/null`. The newest check in
  that section is 2026-11-18 on 2.1.325 and 2026-11-17 on Codex 0.167.2. Codex is the same
  as its last check, and Claude Code is five patch releases on. `claude plugin validate
  claude` passes with warnings under 2.1.330 and every suite is OK, so the surfaces the checks
  use still work. Nothing in the plan depends on a fact I found changed, and the section's
  worktree and plan-mode facts were not re-probed.
- **Mitigation:** none needed beyond the maintainer's usual re-check of "Verified tool facts"
  at the release; a worktree or deny-rule failure in a wave 1 brief would be the first sign.
