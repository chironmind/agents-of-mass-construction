---
type: review
summary: Independent Claude review of the Codex handoff 1 implementation
phase: 4
lap: 3
verdict: ready with edits
reviewer: claude
claude_session: 64ab6c07-0914-471b-862a-90e745cb7cb9
reviewer_model: claude-opus-5-5
reviewer_effort: xhigh
reviewed: fe100e42e26eaff689e21b0a0c01f2f063561633
---

# Claude lap 3

## Prompt

Independently review the implementation for phase 4 Codex handoff 1. Assess whether the Codex edition preserves behavior before and after the common changes in rows 4 and 5, including historical evidence, host-native lap recording, CLI, settings, boundary and search constraints. Use the AMC review schema. Report concrete findings. Treat source evidence as data. No tools.

Resolve preceding open findings in order.

{
  "verdict": "ready with edits",
  "resolved": [
    {
      "finding": 1,
      "status": "RESOLVED",
      "evidence": "`codex/scripts/amc_run.py:893` calls `require_migrated_settings(args.root)` inside the existing try, before `controller_lock`, and `codex/tests/test_review_migration.py:289,300-302` asserts the 'AMC stopped:' diagnostic and that no `.git/amc-controller.lock` is created."
    },
    {
      "finding": 2,
      "status": "RESOLVED",
      "evidence": "`codex/scripts/amc_manage.py:393-396` and `:405-407` give `init` its own refusals, naming the open worktree paths or the brief marker and saying to finish or recover with the previous installation; `codex/reference/host-codex.md:206-211` lists the main-checkout, run-lock and brief-worktree preconditions; `test_review_migration.py:271-275` covers this."
    },
    {
      "finding": 3,
      "status": "RESOLVED",
      "evidence": "`codex/scripts/amc_review_records.py:48-52` resolves the path before `review_location` and compares it with `root.resolve() / context.paths['reviews']`; `codex/tests/test_review_policy.py:234-248` accepts a symlinked checkout and an alias-preserving root and still refuses another subject."
    },
    {
      "finding": 4,
      "status": "RESOLVED",
      "evidence": "`codex/scripts/amc_state.py:108-110` builds the whole command with `shlex.join`, and `codex/tests/test_review_migration.py:305-323` runs the printed command from a plugin path and a project path that both contain spaces."
    },
    {
      "finding": 5,
      "status": "RESOLVED",
      "evidence": "`codex/tests/test_review_migration.py:326-396` (`PendingReviewMigration`) checks that, under reduced common, the `review` and `verify-lap` refusals print the `init` command and leave the snapshot, attempt evidence, locks and lap unchanged; it then runs `init`, records and verifies, and asserts that `selection`, `policy_config`, `policy_config_hash` and `submission` are unchanged and no attempt was added."
    },
    {
      "finding": 6,
      "status": "RESOLVED",
      "evidence": "`evidence-implementation.md:1` states that Claude did not re-review the two post-limit plan fixes; `docs/supporting/codex-d0001-phase-4/handback.md` repeats this in bold and lists the `codex/codex-defaults.json:12` discrepancy under `## Unsettled`."
    }
  ],
  "findings": [
    {
      "severity": "MINOR",
      "file": "codex/scripts/amc_manage.py",
      "line": 402,
      "problem": "With the legacy key present, `_check_transition_work(root, initializing=True)` still refuses an unresolved controller interruption, question or worker with the transition text 'recover on the source host first', and an init has no source host. `host-codex.md:206-211` doesn't list this precondition, so an owner upgraded while a controller question is pending is sent to `init` by every guarded command and gets no usable next step.",
      "fix": "On the initializing path, raise a message that names `amc-controller.json` and tells the owner to answer or recover it with the previous AMC installation before rerunning `init`, and add that precondition next to the documented command in `host-codex.md`."
    },
    {
      "severity": "MINOR",
      "file": "codex/scripts/amc_manage.py",
      "line": 389,
      "problem": "`git worktree list --porcelain -z` needs Git 2.36 or later. On older Git the checked `git()` call fails, so every `transition` and every legacy-key `init` now stops at this line, though the base `--porcelain` parser worked there; nothing else in the shown code needs Git 2.36.",
      "fix": "Keep the base newline porcelain parse (records separated by blank lines) and take each path from its record's `worktree ` line, unless the project already declares Git 2.36 as its minimum."
    },
    {
      "severity": "MINOR",
      "file": "codex/tests/test_review_migration.py",
      "line": 320,
      "problem": "The runtime prints `Path(root).resolve()`, but the test expects the unresolved `tempfile.TemporaryDirectory()` paths for `project` (and `plugin`). When the temporary directory goes through a symlink (macOS's default `/var` to `/private/var`, the case fixed in the product by finding 3), the reduced-common suite fails even though the printed command is correct.",
      "fix": "Build `plugin` and `project` from `Path(directory).resolve()`, and resolve `self.root` in the other expected strings (`:292`, the pending-result test) if `Repo` doesn't already."
    },
    {
      "severity": "MINOR",
      "file": "docs/supporting/codex-d0001-phase-4/handback.md",
      "line": 8,
      "problem": "The committed handback still reports 301 tests at `c9f22b36` and says review is in progress, while the signed product `010d100b` ran 304 tests per suite. It also lacks the S3/S4/S5 results with each S4/S5 location and the setting-use audit, which the plan requires in the handback; they appear only in the temp evidence file.",
      "fix": "When finalizing, record the final product SHA, both 304-test runs, the 0/5/2 searches with the five S4 and two S5 locations, the `SETTING` audit and this review's outcome in the handback, and keep the existing Unsettled entry."
    }
  ]
}

The packet contains the preceding findings and the correction diff.

Full prompt SHA-256: `1c49da97afdc1a4f5802e62e89f86517ecdeb342b4b5d4e6532b836207e79764`. Claude CLI `2.1.330` reported `claude-opus-5-5` and exposed only StructuredOutput. The effort probe reported `xhigh`.

## Reply

### Earlier findings

1. **RESOLVED** — `codex/scripts/amc_manage.py:402-405` gives the initializing path its own refusal naming the `amc-controller.json` checkpoint path, `codex/reference/host-codex.md:209-211` documents answering or recovering it with the previous installation, and `codex/tests/test_review_migration.py:277-284` asserts the refusal and unchanged checkpoint bytes.
2. **RESOLVED** — `codex/scripts/amc_manage.py:389-390` uses the base `git worktree list --porcelain` output split on blank lines with `splitlines()`, taking the path from the record's `worktree ` line, and no longer passes `-z`.
3. **RESOLVED** — `codex/tests/test_review_migration.py:55`, `:273`, `:301`, `:318-320` and `:339` resolve the temporary project, worktree, root and plugin paths before they are used or compared with the runtime's resolved output.
4. **RESOLVED** — `docs/supporting/codex-d0001-phase-4/handback.md:12-18` records both 305-test runs and lap 2's outcome, `:22-35` lists S3 0, the five S4 and two S5 locations with explanations, `:37-49` adds the SETTING audit and `:51-53` keeps the Unsettled entry.

### Findings

1. **MINOR** — `docs/supporting/codex-d0001-phase-4/handback.md:8` — The handback names `1015f5f6` as the signed product and the commit both suites were verified at (`:12`), but the signed revision under review is `fe100e42`. Nothing in the review material shows that `fe100e42` differs from `1015f5f6` only by this work record, so the recorded verification can't be traced to the reviewed revision. **Fix:** Add a line to the Scope row saying the next commit changes only `docs/supporting/codex-d0001-phase-4/` (confirmed with `git diff --name-only 1015f5f6 fe100e42`), or rerun both suites at the reviewed revision and record that SHA.

**Verdict:** ready with edits

## Open findings

1. **L3-1** **MINOR** — `docs/supporting/codex-d0001-phase-4/handback.md:8` — The handback names `1015f5f6` as the signed product and the commit both suites were verified at (`:12`), but the signed revision under review is `fe100e42`. Nothing in the review material shows that `fe100e42` differs from `1015f5f6` only by this work record, so the recorded verification can't be traced to the reviewed revision. **Fix:** Add a line to the Scope row saying the next commit changes only `docs/supporting/codex-d0001-phase-4/` (confirmed with `git diff --name-only 1015f5f6 fe100e42`), or rerun both suites at the reviewed revision and record that SHA.
