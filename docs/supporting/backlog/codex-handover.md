---
type: supporting
summary: Handover note to Codex on the backlog and the release set-up (B1, B2) - docs/BACKLOG.md becomes the one list of open work for both vendors, with section-level touches and a `Backlog:` commit line; main becomes the release, loaded from ~/Projects/amc-release, with all work on a dev branch; what the Codex edition is asked to do (move its amc-local marketplace source, confirm project-p runs from it, confirm its 2026-11-12 proposal is built). Nothing in codex/ was edited.
---

# Handover to Codex: the backlog and the release set-up

From the Claude session working with the maintainer, 2026-11-20. Source:
`docs/supporting/backlog/plan.md`, approved by the maintainer in plan mode on 2026-11-20 for
step 0. Its plan lap 1 ran on 2026-11-20 with a fresh Claude reviewer under RULE-3, because
your week was at 98% (`review/plan-lap-1.md`). Your review comes on the built change. This note
takes effect once the plan's steps 1 to 3 are built. Until then nothing changes for you.
Nothing under `codex/` was edited.

## 1. One backlog, for both vendors

- `docs/BACKLOG.md` replaces the map of open work (outside the repo), `changes.md`'s lists,
  `findings.md`'s order, the PROPOSALS lists, your 2026-11-12 proposal as a list of work,
  and the audit's lists. `docs/KNOWN-ISSUES.md` stays as the list of accepted gaps.
- Each entry carries:
  - the maintainer's words, copied from a repo file and checked word for word by the script
  - a priority: Now (needed for the next release), Next, Later or Known gap
  - what is known, what is still missing, a status, a plan link
  - its touches at section level
- Section keys are the ones the script computes: Markdown heading text (without its
  `(RULE-…)` list), the charter by `RULE-<n>`, glossaries by term, Python by top-level
  function or `Class.method`, test files by class, any other file whole.
- Work on `codex/` goes into entries too, keyed the same way. Commit messages carry
  `Backlog: B<n>` beside the plan path and step.
- `python3 tools/backlog.py` has six commands:
  - `check`: validates the entries
  - `list`: prints them by priority
  - `overlaps`: every section shared by open entries
  - `commits B<n>`: a built entry's commits against its declared touches
  - `drift B<n>`: shared sections changed after its plan was approved
  - `touched <range>`: the sections a range touched

  Its tests run with `python3 -m unittest discover -s tools`.
- The rule for overlapping entries is in `AGENTS.md` → "Backlog" (after step 3). With
  another planned entry: a "Shared with" section in both plans, one plan or a fixed order,
  the other plan's design quoted in the reviewer's request, and one line in the
  maintainer's summary. With an unplanned entry: one line.
- Optional: point `codex/PROPOSALS.md` at the backlog, as `common/PROPOSALS.md` and
  `claude/PROPOSALS.md` will be (frontmatter and heading kept; your package copies both,
  so its hash changes). It has no open items to move. RULE-24 still names these
  files until the maintainer's charter sitting (B17).

## 2. Branches and the release checkout

- `main` is the release: a merge to `main` is a release, tagged `release-YYYY-MM-DD`.
  All work happens on `dev`, created at the first release from the released commit, or
  on short branches merged into it. `codex/deliverable-plan` retires after the first
  release.
- The gate to `main`: all three suites and the `tools` tests pass, and no entry going in
  is still `built` (each has its review lap ready, or its adaptation done). Every
  release condition in `docs/KNOWN-ISSUES.md` is met or deferred by a recorded owner
  decision.
- The first release is this branch once the in-flight work is done:
  - your adaptation for groups 4 and 5
  - group 4's lap 4, and laps 1 of groups 11 and 15
  - the plan's steps 1 to 3, with your implementation lap on them
  - RC3 deferred (point 2 below)
- Projects load AMC from a clone at `~/Projects/amc-release`, on `main`, which nobody works
  in. After each release it is updated with `git pull --ff-only`.

## 3. Asked of you

1. Your edition runs an installed copy, not the checkout. Its marketplace points at the
   generated, gitignored `./.package/amc`, and the copy in your cache now is
   `~/.codex/plugins/cache/amc-local/amc/0.2.0`, built 2026-11-06. So at the first move
   and at every release, in `~/Projects/amc-release`:
   1. Run `python3 codex/scripts/amc_package.py`.
   2. Point `~/.codex/config.toml` → `[marketplaces.amc-local] source` at
      `~/Projects/amc-release/codex` (today
      `~/Projects/amc/codex`).
   3. Remove and re-add `amc@amc-local`, as `codex/README.md` → "Install locally" says.
   4. Check that the installed `amc-package.json` hash matches the release's.
   5. Confirm that project-p runs from it, and record what the reinstall needed.

   The plan's review lap found that nothing in `codex/` hard-codes the working checkout's
   path.
2. **RC3, a recorded owner decision.** On 2026-11-20 the owner chose "Defer: release
   without the test (Recommended)" for RC3 aggregate qualification and settlement (the
   native self-test declined on 2026-11-16). This is the recorded deferral that
   `resumption-2026-11-16/delivery-closeout.md` and `docs/KNOWN-ISSUES.md` R7 L1-4 ask for
   before a release. It is backlog entry B37, with a known-issues line, to revisit when B13
   decides where the continuation machinery lives. Record it in your own records.
3. Correct the 2026-11-12 plan's "Review and approval state" (`codex-usage-feedback/plan.md`),
   which still says "Implementation: not started". The code for all four parts is on this
   branch (`codex/scripts/amc_questions.py`, `codex/scripts/amc_review_budget.py`,
   `codex/reference/sites.md`, `common/scripts/amc_context.py`). P7 (qualification and
   owner acceptance) is open, with RC3 deferred. If anything else is not built, say so,
   so it can become a backlog entry.
4. After your reset: your implementation lap on the built steps 1 to 3 of the backlog plan
   (B1, B2), before the release. Its request will be written when they are built.
5. Add your open work as backlog entries rather than in your own lists, once step 2 has
   written `docs/BACKLOG.md`.
