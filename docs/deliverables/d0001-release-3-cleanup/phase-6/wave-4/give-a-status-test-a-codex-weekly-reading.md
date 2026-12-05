---
type: brief
summary: Add one status test in claude/tests/test_usage.py that gives project_status a Codex session with a weekly limit and asserts the codex_weekly window's percentage and reset time (fix for C32).
phase: 6
wave: 4
model: sonnet
effort: low
depends_on: [wave-1/take-usage-by-deliverable-and-the-token-report-out-of-the-claude-hosts-status, wave-2/trim-the-compact-status-and-the-stage-marker-and-share-the-lap-file-pattern]
files: [claude/tests/test_usage.py]
test: "P=$HOME/Projects/amc-probes/give-a-status-test-a-codex-weekly-reading && mkdir -p $P && ( export TMPDIR=$P PYTHONDONTWRITEBYTECODE=1; python3 -m unittest discover -s claude/tests -p test_usage.py -k test_status_reports_a_codex_weekly_reading && python3 -m unittest discover -s common/tests && python3 -m unittest discover -s claude/tests && python3 -m unittest discover -s tools && claude plugin validate claude && python3 tools/backlog.py check; s=$?; rm -rf $P; exit $s )"
status: merged
---

# Give a status test a Codex weekly reading

## Task

In `claude/tests/test_usage.py` add one test that gives `project_status` a Codex session carrying a weekly limit and asserts the `codex_weekly` window it returns, so that an edit to `usage_status` that keeps the key and loses or alters the reading fails the suite. Change no other file; `claude/scripts/amc_host.py` and everything under `codex/` stay as they are.

## Context

Line numbers are at the branch HEAD (`fbde0045`); recheck with `grep -n`.

- **The gap** (`docs/deliverables/d0001-release-3-cleanup/supporting/issue-candidates.md` → `## C32`; owner's approval: `docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261129T121550Z-merge-phase-6-add-fix-brief.md`): the two `StatusUsage` tests (`claude/tests/test_usage.py:69-85`) run with no Codex session and expect `codex_weekly: None`. An edit that drops the key already fails them; none catches an edit that keeps the key and loses or alters the reading. Fix only that, nothing more.
- **How the status reaches the reading.** `project_status(root, activity="", usage=True)` (`common/scripts/amc_check.py:1218`) calls the host's `usage_status` through `_hook` (`:133-134`, `HOST_MODULE`; hook call `:1251-1255`). `usage_status(root, paths=None)` (`claude/scripts/amc_host.py:525-530`) takes `paths` from `_usage_paths()` (`:57-65`: `AMC_CLAUDE_PROJECTS`, `AMC_CODEX_SESSIONS`, `AMC_CLAUDE_USAGE`), calls `read_windows` (`:398-434`) and returns each window as `{"pct", "resets_at": _iso(epoch)}` or `None`. `read_windows` takes `codex_weekly` from `latest_codex_weekly(paths["codex_sessions"])` (`:282-289`, newest `rate_limits` weekly entry of any `rollout-*.jsonl` under that folder, account-wide, no cwd filter), and sets it `None` when its `resets_at` is not after now (`:430-433`). `_weekly_limit` (`:217-224`) takes a `primary` or `secondary` entry whose `window_minutes` is `10080` (`WEEK_MINUTES`).
- **How a test hands `project_status` a Codex session.** `UsageFixture` (`claude/tests/test_usage.py:93-`) sets `AMC_CODEX_SESSIONS` to `self.codex` and `AMC_CLAUDE_USAGE` to `self.snap` in `os.environ` (restored by `TempDir`'s patch, `:37-47`), and its `codex_session(tid, cwd, start, total, weekly=None, last_ts=None)` (`:133-145`) writes a rollout file there with a `token_count` event whose `secondary` entry has `used_percent = weekly[0]`, `resets_at = weekly[1]`, `window_minutes = 10080`. `total` must be truthy or no rate-limit event is written. No patch is needed. `StatusUsage` (`:69`) extends `TempDir`, which points `AMC_CODEX_SESSIONS` at an empty folder and has no `codex_session`, so the new test lives in a new class after `UsageFixture`, not inside `StatusUsage`.
- **The reset must be in the future.** `usage_status` compares with the real clock (`datetime.now`), so the fixture's `1794000000` (`:190`, early November 2026) already reads as expired. Use `4102444800` (`2100-01-01T00:00:00+00:00`).
- **The test.** New class `StatusUsageCodex(UsageFixture)` with `test_status_reports_a_codex_weekly_reading`: `self.codex_session("T1", self.root, "2026-11-02T10:00:00Z", 5, weekly=(37, 4102444800))`; `usage = core.project_status(self.root, "testing")["usage"]`; assert `usage["windows"]["codex_weekly"] == {"pct": 37, "resets_at": "2100-01-01T00:00:00+00:00"}` and `usage["windows"]["claude_five_hour"] is None` and `usage["windows"]["claude_weekly"] is None` (no snapshot file is written, so the Claude windows stay `None`). Verified in a throwaway probe on this branch: the status gave `{'pct': 37, 'resets_at': '2100-01-01T00:00:00+00:00'}`.
- **Nothing weakened.** `test_status_has_usage` and `test_status_reads_no_transcript_and_builds_no_report` keep proving an empty reading with no Codex session, and no transcript read and no report built; do not edit, skip or delete them or any other test.
- **Prove the test bites, leaving nothing in `amc_host.py`.** In a throwaway script under `$TMPDIR` (a folder under `~/Projects/amc-probes/`, never `/tmp`, removed after), run `python3 -I` with `sys.path` holding `claude/tests`, `import test_usage as T`, load the new class with `unittest.defaultTestLoader.loadTestsFromTestCase`, and run it twice: once as is (passes), once inside `mock.patch.object(T.amc, "latest_codex_weekly", return_value=None)` (fails: `None != {'pct': 37, ...}`; the probe showed exactly this). `T.amc` is the same module `project_status` hooks, so the patch reaches `usage_status` (the existing test patches `amc.usage_report` the same way, `:81-83`). An altered reading (a patch returning `{"pct": 38, "resets_at": …}`) fails the same assertion. Commit only `claude/tests/test_usage.py`; `git status` shows no other file changed, and the script is gone.
- **`test` now (on this branch, no new test).** Its first command, `python3 -m unittest discover -s claude/tests -p test_usage.py -k test_status_reports_a_codex_weekly_reading`, finds no test, prints `NO TESTS RAN` and exits 5 on this machine's Python 3.12.3, so the whole `test` fails now. With the test in place it runs exactly that one test and passes; the rest are the spec's checks (`docs/deliverables/d0001-release-3-cleanup/spec.md` → `## Checks`). The Codex suite is not run: no file under `common/` or `codex/` changes.
- **Names, not renames.** The brief removes and renames no name, so the spec's leftover check has nothing to search for.

## Tests that pin this behaviour

- `claude/tests/test_usage.py` `StatusUsage` (`:69-85`): the status's usage block with no Codex session (empty windows; no transcript read, no report built); kept as they are.
- `claude/tests/test_usage.py` `BudgetCommand` (`:384-397`, `:466-476`): `read_windows` and `latest_codex_weekly` through `budget`, with Codex sessions carrying a weekly limit; does not reach `usage_status`.
- `common/tests/test_amc_check.py` (`:730`, `:1149`): the status's usage hook with a fake host (no hook gives no usage block; a fake `usage_status`); it does not read Codex sessions.
- No other file under `common/tests`, `claude/tests` or `tools` names `usage_status` or `codex_weekly` (`git grep -n -E 'usage_status|codex_weekly' -- common/tests claude/tests tools`, hits only in the two files above and `common/tests/fixture_host/defaults.json:5`, a policy key).

## New names

- `StatusUsageCodex` (class, `claude/tests/test_usage.py`): a `UsageFixture` subclass that holds the status test below.
- `StatusUsageCodex.test_status_reports_a_codex_weekly_reading` (test method): `project_status` with a Codex weekly limit of 37% resetting at `2100-01-01T00:00:00+00:00` returns that `codex_weekly` window and `None` for the two Claude windows.
