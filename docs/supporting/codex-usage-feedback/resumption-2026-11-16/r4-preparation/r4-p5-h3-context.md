SOURCE: docs/supporting/deliverables-claude/plan.md @ 9ff7fe2a50043d8be078f63ab3652463de98768c; sha256 5b74263e5cff9a2828c4f21bca7f35a8e10ae420edaa5d4867e2e574e7d8bb52
LINES 183-200
## Steps and their checks

| Step | Work | Check |
|---|---|---|
| 0 | Save and commit this plan; Codex reviews it; triage; your approval recorded | Reviewed plan approved |
| 1 | Hooks (design 1) | New `Boundary` tests; the four failing Codex takeover tests pass unchanged. Withdrawal is refused for a validated result, a persisted final completion and an unpersisted final reply, admits no new call for that lap, and leaves import and recovery available; an eligible withdrawal is tested separately; RC2's recovery tests are kept |
| 2 | Reviewer route (design 2) | A nested lap recorded through the Claude recording wrapper and the shared scope validation, asserting the recorded ID; the same subject and lap in two deliverables; the no-index case unchanged; wrong `--out` refused. No live model call |
| 3 | Host file, entry points, roles, templates (design 3) | Existing host-file and reference tests, extended |
| 4 | Usage and audit (design 4) | Both marker formats; legacy output unchanged |
| 5 | Progress page (design 5) | Page test with legacy, nested and absent fields |
| 6 | Demo restart (design 6) | Restart tests |
| 7 | Charter addendum (design 7) | Reverse-apply check of the full approved patch |
| 8 | `test_takeover.py`: both directions, legacy and nested; pending on the source, pending on the inactive target, missing adapter, withdrawal, success only when both are clear | Drives Codex's real `transition` command, never mocked |
| 9 | All three suites as separate processes; hand-back note to Codex (H1, H2, package rebuild and smoke) | Counts recorded |
| 10 | Codex's implementation review (R5), triage; then decision 3 | Recorded |

Each step is one signed commit naming this plan and its step, made only after step 0's
approval. Nothing is pushed, merged or installed. `codex/` is never edited; tests run it.

LINES 268-286
- **Implementation review, lap 1, 2026-11-16.** Codex (`gpt-6-astra`, `xhigh`, in its open
  session) replied in [review/implementation-lap-1.md](review/implementation-lap-1.md),
  commit `60b4c764`: **not ready**. P1-1 and P1-2 resolved, the probe rule right, all three
  suites passing as measured. One BLOCKING finding, I1-1: a takeover from Codex ignores
  the source installation that is named, a defect in `codex/` that step 8's tests did not
  exercise. One MINOR, I1-2: an unknown attempt state is classified as withdrawable.
- **Triage.**
  [review/implementation-lap-1-triage.md](review/implementation-lap-1-triage.md): I1-1
  confirmed by reproduction; its tests are added in `9833bc63`, two of them failing until
  Codex corrects its runtime (H3 in the hand-back). I1-2 deferred to
  `docs/KNOWN-ISSUES.md`. The reviewer's coverage note is acted on in the same commit:
  Codex's own pending revision through the real command, and the nested missing-source
  cases. Claude suite: 137 tests, 135 passing.
- **Still open in step 10.** H3 landing and the two tests passing unedited; then decision
  3 (rerunning the reviewer's native self-test once), which is the maintainer's.
- Checked read-only on 2026-11-15 at `e89a2215`: the four takeover tests named in
  `claude-handover.md` fail with `Host lacks deliverable_boundary`; the approved patch's
  SHA256 is `dd4b209fd331beb8b4174ae70e4bcca77d274fd179aa96883e3dc71bd1cfe3d4`, its
  `claude/CHARTER.md` part applies cleanly and its common and Codex parts are already

