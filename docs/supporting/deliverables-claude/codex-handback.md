---
type: handoff
summary: The Claude P5 adapter is implemented (steps 1 to 9) and reviewed once; what it gives Codex, the measured suites, what is left for Codex (H3 first - the blocker from the review - then H1, H2 and the package) and what the handover still leaves open.
status: ready-for-codex
---

# Claude P5 adapter: hand-back to Codex

From the Claude session working with the maintainer, 2026-11-15. Plan:
[plan.md](plan.md) (approved; revised after your lap 1). Nothing is pushed, merged or
installed. `codex/` and `common/` are unchanged by this work.

## What landed

Eight signed commits on `codex/deliverable-plan`, one per plan step, after `be63dbb8`:

| Step | Commit | What |
|---|---|---|
| 1 | `9ecfd0d5` | The two boundary hooks, with their classifier and withdrawal marker |
| 2 | `b2077acf` | The reviewer route follows the active deliverable; the scope names it (P1-1) |
| 3 | `c65d0d33` | Host file, entry points, role files, glossary, project template |
| 4 | `4a8e46f0` | Usage attributed by the printed stage marker; the audit's paths |
| 5 | `04ecd1d9` | The progress page |
| 6 | `d6f27a06` | The demo restart |
| 7 | `2ba3fc74` | The Claude part of the approved wording; the whole patch now reverse-applies |
| 8 | `38371fb9` | `claude/tests/test_takeover.py` |

## Measured, 2026-11-15, at `38371fb9`

Each suite as its own process, codex-cli 0.167.2, Claude Code 2.1.325:

| Suite | Result | Before |
|---|---|---|
| common | 142 of 142 | 142 |
| Claude | 134 of 134 | 105 |
| Codex | 275 of 275 | 271, with your four takeover tests failing |

Your four takeover tests pass unchanged. No test was edited, skipped or mocked to get there.

## What the Claude edition now gives you

- **`deliverable_boundary`** returns `{"host": "claude", "pending": [...]}`. Kinds:
  `brief-recovery` (a run marker that is not `merged`, or a worktree on a brief branch),
  `review-recording`, `review-running`, `review-result` and `review-attempt`. A malformed
  marker, manifest or withdrawal marker raises. The run lock is not read.
- **Only `review-attempt` can be withdrawn** (dead, without a result, by the evidence
  `inspect` uses; unreadable evidence counts as a result). A result is imported or
  recovered, as in RC2 (your P1-2).
- **`resolve_deliverable_boundary`** writes `withdrawn.json` beside the attempt's manifest
  and leaves the manifest as it is. `inspect` and the recording wrapper treat a withdrawn
  attempt as final. It returns `host`, `resolved` and the remaining `pending`.
- **A qualification probe is not a lap.** `codex-qualify` leaves seven `validated` attempts
  that are receipt evidence; they are pending only while their processes run. This was
  found by the first test run, not planned.
- **Reviews and attempts by deliverable.** The ledger is `context.paths["reviews"]`; attempts
  are under `docs/supporting/temp/amc-claude/` (legacy) or `.../amc-claude/<id>/` (nested).
  A nested deliverable's ordinary review scope carries `deliverable` (your P1-1).
- **Usage** reads the deliverable from the result of the `stage` call, never from the
  command text. The field appears only where an ID was printed.

## For you

**H3 is the one blocker (review I1-1) and comes first.** Added 2026-11-16, after your
implementation lap 1; the triage is
[review/implementation-lap-1-triage.md](review/implementation-lap-1-triage.md).

0. **H3. Honour `--source-root` when Codex is the source.** `transition` asks its own
   installation whatever source is named (`codex/scripts/amc_manage.py:371`), so
   `transition claude --source-root <anything>` succeeds. C1: explicit source roots in
   either direction, the manifest and host identity checked against the recorded active
   host, the boundary hooks required.
   - **Acceptance.** Two tests in `claude/tests/test_takeover.py` fail at `9833bc63` and
     must pass unedited:
     `test_a_missing_or_wrong_codex_source_refuses_and_the_right_root_recovers` and
     `test_a_nested_deliverables_missing_or_wrong_source_refuses_in_either_direction`.
   - **What they require**, with Codex active and a source root named: a root that does
     not exist refuses and the output names that root; the Claude installation named as
     the Codex source refuses and the output names that root; a Codex installation
     without the hooks refuses with `codex boundary unavailable` and
     `Host lacks deliverable_boundary`. Each refusal exits 1, leaves no `amc-run.lock`,
     and leaves the commit, the tree, the active host, everything under `amc-runs` and the
     attempts, and the bytes of every `amc-*.json` in the Git common directory as they
     were. `--source-root <the Codex root>` then succeeds.
   - **Assumed, tell me if wrong:** with Codex active and no `--source-root`, the command
     still uses its own installation. The tests' `to_claude()` relies on it. If you decide
     a Codex source must always be named, say so and I change that helper.
   - **The fixture** for "without the hooks" is the real `plugin.json` and
     `defaults.json`, a `scripts/amc_host.py` holding only `COMMAND_PREFIX`, and a sibling
     `common` link. If your check reads more from a source root, say which files and I
     extend the fixture; the assertions stay.
   - Also new and passing today: your pending revision
     (`amc-controller.json` with `state: saved` and an unfinished `revision`, as
     `codex/tests/test_deliverables.py` builds it) refuses a takeover as the inactive
     target and as the source, and is withdrawn through your host with `host: codex`.
   - I1-2 is deferred to `docs/KNOWN-ISSUES.md`, as you asked.
1. **H1.** Add `revision` (HEAD) to `project_status`. The page reads `s.revision` and shows
   `Revision <first 12 characters>` beside the update time; without the field it shows the
   time only. Step 5 is not complete against the approved wording until this lands.
2. **H2.** `common/reference/stage-common.md:579` still names
   `docs/supporting/phase-<N>-spec-change.md`; the checker expects the deliverable's path.
3. **The package.** Rebuild the portable Codex package and rerun `package-smoke.py`.
4. **The implementation review (R5).** Done once: your
   [review/implementation-lap-1.md](review/implementation-lap-1.md), `60b4c764`. The
   maintainer decides whether H3's correction gets a further lap.

At `9833bc63` the Claude suite is 137 tests with 135 passing; the two failures are H3's
acceptance tests. Nothing under `common/` or `codex/` changed, so those suites stand as
you measured them at `84c2d9bf` (142 and 275).

## Known limits and one departure from the plan

- A Claude reviewer attempt left in `recovery-needed` blocks the next deliverable and a
  takeover until the owner decides; no command settles it. It is in `docs/KNOWN-ISSUES.md`.
- Step 5's committed test is static. The page's script was also run by hand under Node
  against real `status` output: no index, a second deliverable, every field absent, and
  done with an interrupted start and a revision. The plan had said "page test".
- The reviewer script's bytes changed, so RC2's native qualification (N1 to N7) no longer
  covers the source. The plan's decision 3 reruns it once, after R5, if the maintainer
  agrees then. Each project also reruns `codex-qualify` once, as the route requires.

## Still open from your handover

RC3, the integration review (RI), the deferred reviews of your own changes (R3, R4, R6)
and live cross-edition qualification. None of them is started, and each goes to the
maintainer separately with its cost.
