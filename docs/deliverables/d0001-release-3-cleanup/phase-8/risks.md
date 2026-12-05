---
type: risks
summary: Low - no high or medium risks; the plan has 20 spare lines of 300, and the worst owner answer adds about 4; two optional plan edits are named and not applied.
phase: 8
questions_for: Claude Code 2.1.317, Codex 0.166.0
checked_with: Claude Code 2.1.332, Codex 0.172.0
high: 0
medium: 0
low: 5
---

# Risk report: phase 8's plan (backlog-and-records)

One section per risk question, in the questions' order (RULE-29).

## 1. Safeguards

- **Risk level:** none
- **Evidence:** read `plan.md`. The subject is the plugin's own scripts, guides, backlog entries,
  known-issues lines and record files. Nothing is fetched. The 82 record `.py` files are deleted,
  not read or generated; fixtures are the existing suites' own.
- **Mitigation:** none needed.

## 2. Live content

- **Risk level:** low
- **Evidence:** the briefs' tests are local: `python3 tools/backlog.py check`, `git grep`, `git show main:...`,
  and `amc_check.py --host ~/Projects/amc-release/claude issues --base main` (git only). I ran the
  suites at HEAD: `common/tests` 137 tests OK, `claude/tests` 57 OK, `tools` 32 OK, `codex/tests`
  OK, none using the network. Only the reviewer's laps need the network and Codex's usage limit
  (as the spec's report said).
- **Mitigation:** none to the design; read Codex's limit before each lap, as the usage gate does.

## 3. Secrets

- **Risk level:** none
- **Evidence:** `plan.md` names no key, token or account. Its rows edit text, delete files and change one
  function. `grep -i -E 'token|secret|api key|password'` over the plan found nothing.
- **Mitigation:** none needed.

## 4. Sandbox limits

- **Risk level:** low
- **Evidence:** every brief needs `TMPDIR` under `~/Projects/amc-probes/<title>/`, outside the repo;
  the folder exists and my own probe folders there were created and removed without refusal.
  Row 2 (`plan.md:191-192`) deletes 82 files with `git ls-files -z ... | xargs -0 git rm -q --`, and
  Codex's handoff has a scripted `git rm` of 143 (`:153`). Phase 7 had a brief's test ending in `rm`
  refused (`phase-7/closeout.md`, "Facts to know"). I probed both forms in a throwaway repository
  under `~/Projects/amc-probes/` (4 `.py` files and one `.md` in nested folders, committed): (1) row 2's
  form with other paths ran, exit 0, `git status` showed the 3 nested `.py` files `D`; (2) the direct
  `git rm -q -- 'a/*.py' 'b/*.py' 'c/*.py'` ran, exit 0, all 4 nested `.py` files `D` (`*` crosses `/`,
  as `plan.md:95` says), the `.md` kept. My Bash refused neither. A builder's permissions may differ
  from mine, so a refusal there is possible. `.claude/settings.json` denies only `Edit(/codex/**)`.
  No GPU, server, browser or fixed port. The probe folder was removed.
- **Mitigation:** none needed. Row 2's own `xargs -0 git rm` form ran with exit 0 in my probe, so the
  plan is sound as written. The probe ran under a scout's Bash and a builder's permissions may differ
  (unverified). Optional, not applied: the direct form for row 2 and the Codex table's `git rm`
  (`plan.md:153`), `git rm -q -- '<folder>/*.py' ...` with each folder's glob (also exit 0 in the
  probe); it replaces existing text (0 lines net). A refusal at build time is a blocker put to the
  owner, not a different route.

## 5. Missing tools

- **Risk level:** none
- **Evidence:** `command -v` found `python3` (3.12.3), `git`, `xargs`, `gh`; `claude --version` 2.1.332 and
  `codex --version` 0.172.0. The suites and `tools/backlog.py` are stdlib only. The plan uses
  `grep`, `git grep` and an `ast` walk, all available. Release 2 at `~/Projects/amc-release` is present
  (its `amc_check.py` names KNOWN-ISSUES 8 times by `grep -o -i` and "backlog" never, `grep -c -i`).
- **Mitigation:** none needed.

## 6. Size and time

- **Risk level:** low
- **Evidence:** `wc -l plan.md` is 280 of the 300-line cap: 20 spare. The "For the owner at the plan
  stop" block (`plan.md:107-143`, 37 lines) has each option inline in its question's bullet, so
  dropping unchosen options saves about one line a question, and the context and "Told" lines stay;
  I count no useful saving there. I read O1 to O7: every recommended answer is what the rows already
  plan (O1 row 4, O2 row 5, O3 row 2, O4 row 6 and 7, O5 and O7 row 7 and 5, O6 row 7 leaves).
  Non-recommended answers add no row except O7's "Fix it now": one wave 4 row on
  `claude/templates/progress.html` plus a Briefs line, about 4 lines. O4's "One backlog entry" and O2's
  "Close B53" are already named in rows 5 and 4; "Codex removes them" (O3) shrinks row 2 and adds only
  to the handoff file. A lap's findings add more, with a cap overrun forcing a trim at every gate
  after. Timings I measured at HEAD with `TMPDIR` under `~/Projects/amc-probes/`: `common/tests`
  2.5 s, `claude/tests` 0.8 s, `tools` 0.6 s, `codex/tests` 145.7 s (about 2.4 minutes, under 5, run
  at row 6's end, row 8 and the merge). The Codex output includes "FAIL synthetic failure" and a
  controller prompt, printed by tests that pass (the run ended "OK";
  `codex/tests/test_shared_runtime.py:106, 114`). `plan.md:265` says only "suites pass", and row 6's end
  condition (`:244`) says "Codex suite passes", so a reader could take that output for a failure.
  Row 4's BL edit (2043 lines) is scripted and row 2 is one command; no brief looks too large.
- **Mitigation:** none needed. "Suite passes" in rows 6 and 8 means exit status, so the plan is sound
  as written. Optional, not applied: one sentence for the "Checks" bullet (`plan.md:173-176`): "Judge
  the Codex suite by its exit status and a final "OK", not by a "FAIL" line in its output." (about 1
  line). The worst owner answer alone adds about 4, so the plan stays near 284 of 300 (the optional
  sentence not counted); the rest is for a lap's findings.

## 7. Shared resources

- **Risk level:** low
- **Evidence:** the plan says wave 1's rows 1, 2, 3 and 9 share no file and wave 4's rows 7 and 8
  share none (the Briefs table: eight different file sets; BL is shared by rows 4 and 5, which
  are in waves 2 and 3, in sequence). Codex works in this same checkout on this branch: its handoff has
  a start condition (waves 1-3 merged, no brief branches, one worktree, `git status` clean) and
  wave 4 starts at Codex's commit. Release 2's own reads of this repo while the phase runs: `spec.md`
  Constraints lists KNOWN-ISSUES, `review-policy.md`, `deliverables.md`, `handoff.md` and the deliverable
  folder, and the spec's report rates it medium. Only row 7 changes any (KI: it removes lines and
  rewrites `summary:`). I read `issue_provenance` (`amc_check.py:448-509`, run by `issues`): a line also
  in `main`'s list is skipped, the `summary:` line and the title are exempt, other new lines fail. I ran
  `PYTHONDONTWRITEBYTECODE=1 python3 ~/Projects/amc-release/common/scripts/amc_check.py --host
  ~/Projects/amc-release/claude issues --base main` at HEAD: `ok`. `plan.md:88-95` states that a
  kept line must stay byte for byte, and row 7's test (`:257-259`) checks that and runs that command.
  Codex's suite and the Claude briefs use separate `TMPDIR` folders.
  Row 7 reads Codex's handback for O4's lines, and row 8's Codex suite needs Codex's three tests
  fixed first (`test_review_sessions.py:491, 513, 570`, confirmed at HEAD to call
  `render_lap` with no `meta`; `:472` and `test_runtime.py:115` pass it). If Codex leaves
  one unfixed, row 8's change fails the Codex suite.
- **Mitigation:** none needed for KI (row 7's byte-for-byte test and `issues --base main` run are in the plan; a failure
  there is row 7's own finding); handoff 1's `unsettled:` already carries a call Codex keeps,
  and the plan already says the wave 4 start waits for a clean Codex commit.

## 8. Terms and licences

- **Risk level:** none
- **Evidence:** `git ls-files 'docs/supporting/*.py'` gave 225 files, `git ls-files` per folder 77 + 2 + 3
  (Claude's three, 82) and 115 + 24 + 4 (Codex's three, 143), matching the plan. They are this
  project's own records, and the phase deletes content; it fetches or republishes nothing.
- **Mitigation:** none needed.

## 9. Tool facts

- **Risk level:** low
- **Evidence:** `questions_for` (Claude Code 2.1.317, Codex 0.166.0) differs from `checked_with` (Claude Code
  2.1.332, Codex 0.172.0), and the guide's "Verified tool facts" were checked with 2.1.316 and 0.165.0
  (`amc-release/claude/AGENTS.md:108-110`). Questions that may no longer hold on the newer versions
  because they rest on version-sensitive behaviour: Q4 (what the sandbox and permissions refuse; my
  probe ran on 2.1.332) and Q7 (Codex working in the same checkout, 0.172.0, behind a clean-tree start).
  Q2's usage limit and Q6's timings are measured here on the newer versions. Q1, Q3, Q5 and Q8 do not
  depend on a version. The plan relies on two tool facts: the clean-tree start condition for Codex
  (`plan.md:155-157`, plain `git`), and the `Edit(/codex/**)` deny (`.claude/settings.json`), under which
  `sed -n` on `codex/` was refused (the task says so). It does not rely on `git worktree add` or on the
  `summary.md` refusal. I did not re-probe the deny on 2.1.332 and 0.172.0 (unverified). The plan's
  `PYTHONDONTWRITEBYTECODE=1` suite run on Codex 0.172.0 passed at HEAD, as I measured above.
- **Mitigation:** none to the plan; a brief that hits an unexpected refusal reports it in `unsettled:`,
  not a way round.
