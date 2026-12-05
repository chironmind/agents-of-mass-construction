---
type: risks
summary: One medium risk (an unmerged fix branch edits the same Codex host file row 9 hands to Codex, and the plan's start condition lets its worktree stay open); three low ones (a probe folder outside the worktrees, row 1's size, newer tools than the facts were checked with).
phase: 7
questions_for: Claude Code 2.1.317, Codex 0.166.0
checked_with: Claude Code 2.1.332, Codex 0.172.0
high: 0
medium: 1
low: 3
---

# Risk report: phase 7's plan (procedures)

Read: the plan (288 lines), the questions and the template, `claude/AGENTS.md` ("Verified tool facts"), and at this
branch's HEAD `fc5ca605` (base `39f7a348`): `common/reference/stage-common.md`, `session.md`, `stages/*.md`,
`claude/reference/host-claude.md`, `claude/tests/test_host_layer.py`, `common/tests/test_common_layer.py`,
`codex/reference/host-codex.md`, `codex/tests`, `docs/BACKLOG.md`, `docs/templates/backlog-entry.md`, the spec's `checks`
and phase 6's closeout. Commands were `git grep`, `grep -n`, `sed -n`, `wc`, `git worktree list`, `git branch`,
`git diff`, `git merge-base`, `git rev-list`, `command -v`, `claude --version`, `codex --version`, `claude plugin validate --help`, `python3 tools/backlog.py check`.

## 1. Safeguards

- **Risk level:** none
- **Evidence:** the nine briefs move and reword procedure texts, write two backlog entries and one handoff. None stores
  or generates content a model safeguard would act on; the fixtures the tests use are the repository's own texts
  (`claude/tests/test_host_layer.py`, `common/tests/test_common_layer.py` read files only).
- **Mitigation:** none needed.

## 2. Live content

- **Risk level:** none
- **Evidence:** the spec's `checks` are five local commands (`unittest discover` on `common/tests`, `claude/tests`,
  `tools`; `claude plugin validate claude`; `tools/backlog.py check`), and `git grep` of the tests the plan names shows
  files read from the checkout, no URL or fetch. Row 1's Codex suite (`codex/tests`) ran offline in phase 6 (146 s,
  closeout line 104). Reviews run read-only as the process says.
- **Mitigation:** none needed.

## 3. Secrets

- **Risk level:** none
- **Evidence:** no row touches a key, token or account; the plan names none, and `git grep` of the rows' files for
  secrets finds only the process text "Secrets" in `stage-common.md`, which row 1 does not move.
- **Mitigation:** none needed.

## 4. Sandbox limits

- **Risk level:** low
- **Evidence:** every brief's `test` sets `TMPDIR` to `~/Projects/amc-probes/<title>/`, outside the worktree (plan,
  "Checks"). `~/Projects/amc-probes` exists (31 entries) and phase 6's four suites ran that way (closeout line 104). The
  folder is outside the repository, so a sandbox that allows writes only inside the worktree would block it. Row 9's
  start condition reads `git worktree list`: it shows `~/Projects/amc-review-handoff` besides the main checkout (no
  `.git/amc-worktrees/` path). The plan (line 99) names that worktree as "no brief's" and so tolerates it. Phase 6's
  closeout (line 56) does not ask for that: it records the worktree as an oddity that phase 6's start condition forbade
  (`codex-handoff-1.md:21`, "shows only the main checkout"), with no decision record or user words authorising it.
  Section 7 rates that.
- **Mitigation:** none needed for the folder; if a brief's folder is refused, that is a blocker to report, not to work
  around.

## 5. Missing tools

- **Risk level:** none
- **Evidence:** `command -v python3 git bash` gave `/usr/bin/python3`, `/usr/bin/git`, `/usr/bin/bash`; `claude` 2.1.332
  and `codex-cli` 0.172.0 run; `claude plugin validate --help` exists. The plan assumes no other tool. The open owner
  question (whether "Missing tools" keeps a CI-version check) is the owner's to answer at the plan stop, not a risk here.
- **Mitigation:** none needed.

## 6. Size and time

- **Risk level:** low
- **Evidence:** row 1 is the largest: 11 files, 135,000 characters of inputs (`wc -c`: `stage-common.md` 40,823,
  `host-claude.md` 23,690, `session.md` 12,485, the four stage files about 20,000, `test_host_layer.py` 15,355,
  `test_deliverables.py` 16,917, `test_common_layer.py` 4,463), about 110 lines moved word for word and about 25
  repoints. That fits one builder (the plan's own build-wave read is 101,970 characters with the glossaries), but a
  moved line copied inexactly fails its text-equality test and costs a send-back. The plan's repoint list is complete
  against my search: every `` `stage-common.md` → "Approval" `` and risk-check form at HEAD (`host-claude.md:146, 160,
  189, 224, 260, 265-266, 274`, `session.md:207`, `briefs.md:62`, `merge.md:78`, `plan.md:55, 69`, `spec.md:46, 55`) is
  in its list; `stage-common.md:346, 412` quote `merge.md` → "Approval", which stays. Time: no suite is long (Codex 146
  s; common, Claude and tools a fraction), and the longest chain per gate round is the four suites plus Codex's for row
  1, well under 5 minutes each. Plan: 288 of 300 lines, 12 free.
- **Mitigation:** none needed; the builder rechecks each line at its base, as the plan says.

## 7. Shared resources

- **Risk level:** medium
- **Evidence:** wave 1's rows share no file (the plan's table; row 3 alone edits `docs/BACKLOG.md`), nor wave 2's, nor
  wave 3's (row 7 alone edits `test_host_layer.py` in wave 3; rows 1 and 4 touch it in earlier waves). Each brief has its
  own `TMPDIR` folder. B63 and B64 are free: `docs/BACKLOG.md` ends at B62 on this branch and on `main`, and
  `python3 tools/backlog.py check` passes (62 entries, 0 errors). The branch `fix/codex-review-approval-handoff`
  (worktree `~/Projects/amc-review-handoff`, 2 commits ahead of `main`, 973 behind it, merge base `11c7ac85`) is the
  exception. `git diff --stat main...` lists nine files: `codex/reference/host-codex.md` (+32), four under
  `codex/scripts/`, two under `codex/tests/`, two under `docs/supporting/review-transfer-handoff/`. `host-codex.md` is
  the plan's CX file, which row 9's Codex part repoints at `:37` and whose other lines the table names (`:328, 443,
  505`; rows 4 and 8 let Codex split and cut the whole file). The fix's two hunks (merge-base lines) insert 16 lines
  after 225 ("Announce the selected provider...") and 16 after 500 ("Original events remain preserved"). Against
  `main`, the first sits where `main` itself added 6 lines (merge-base 223), two lines away; the second about 16 lines
  before `:505` and 46 before `:443`, far from `:37` and `:328`. So no named line overlaps, but the merge needs a
  rebase onto `main` in any case, and a Codex split of the same file may move or reword the fix's paragraphs. Other
  files: its `codex/scripts` and `codex/tests` (`test_pbbm.py`, `test_review_transfer.py`) hold no S1 to S5 hit and
  not `test_host_layer.py`, the Codex suite's one expected failure; `git grep -n -E 'stage-common|risk-questions'` on
  the branch finds only `host-codex.md:37` and `:331` (`:301` on `main`, a kept section), no new reference to a section
  this phase moves. The plan's start condition (line 99) requires only no `.git/amc-worktrees/` path, so it allows that
  worktree open while Codex edits the file; phase 6's stricter rule ("shows only the main checkout") was loosened, and
  no record shows the owner allowing it (section 4). Trigger: Codex edits `host-codex.md` on the phase branch while the
  fix branch stays unmerged. Consequence: a merge conflict or rework in whichever lands second.
- **Mitigation:** two parts. (1) Row 9's handoff states the overlap (the fix's two insertions above, with the
  `git diff main...fix/codex-review-approval-handoff -- codex/reference/host-codex.md` command) and tells Codex to run
  it before editing, keep those paragraphs intact when it splits or cuts the file, and report any it must move in
  `unsettled:`; about three lines in the plan's row 9. (2) The start condition is the owner's call, for the plan stop:
  may `~/Projects/amc-review-handoff` stay open while Codex works in row 9? Options: yes, with the owner's word recorded
  and the worktree named in the start condition; or no, keeping phase 6's rule (`git worktree list` shows only the main
  checkout) and merging or closing it first. No input holds that word, so none is assumed here.

## 8. Terms and licences

- **Risk level:** none
- **Evidence:** the phase fetches, stores and republishes no third-party content: texts, tests and backlog entries of
  the project's own.
- **Mitigation:** none needed.

## 9. Tool facts

- **Risk level:** low
- **Evidence:** `questions_for` (Claude Code 2.1.317, Codex 0.166.0) differs from `checked_with` (2.1.332, 0.172.0), and
  "Verified tool facts" was checked with 2.1.316 and 0.165.0 (`claude/AGENTS.md:110`). The plan relies on three of its
  facts: brief worktrees from the phase branch under `.git/amc-worktrees/` (the `isolation: worktree` fact), the
  brief branch names `amc/d0001/brief/...`, and `${CLAUDE_PLUGIN_ROOT}` in entry points (the `Host file:` lines the
  plan reads). Phase 6 built on 2.1.3xx with these and `claude plugin validate claude` exit 0 (closeout line 104), and
  `claude plugin validate --help` still exists now. None is shown stale; none is re-probed here. Row 2 trims the
  questions this report answers; the plan keeps "Verified tool facts" whole (row 8), with its re-check left to B30.
- **Mitigation:** none needed; a brief whose worktree or entry-point check fails reports it in `unsettled:`.
