---
type: brief
summary: Merge the common checks' duplicated readers (known-issue lines, lap files, open findings, run lock, labels, stamps) into one each, with the progress page's known-issue `when` fix.
phase: 6
wave: 1
model: opus
effort: high
depends_on: []
files: [common/scripts/amc_check.py, common/tests/test_amc_check.py, common/tests/test_deliverables.py]
test: "mkdir -p ~/Projects/amc-probes/merge-the-duplicated-readers-in-the-common-checks && export TMPDIR=~/Projects/amc-probes/merge-the-duplicated-readers-in-the-common-checks && python3 -m unittest discover -s common/tests && python3 -m unittest discover -s claude/tests && python3 -m unittest discover -s tools && claude plugin validate claude && python3 tools/backlog.py check && PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s codex/tests; s=$?; rm -rf ~/Projects/amc-probes/merge-the-duplicated-readers-in-the-common-checks; exit $s"
status: merged
---

# Merge the duplicated readers in the common checks

## Task

In `common/scripts/amc_check.py` (CHK) give each record one reader and each constant one definition, as below. Keep every name Codex calls, with its signature, return shape and messages. Add no guard, recovery path or fallback. Delete any code the change leaves without a caller.

## Context

Design: none (no design folder).

Line numbers are at `33b02e1d` (the branch's base); recheck each with `git grep -n` before editing. `test` is valid bash joined with `&&`: its `TMPDIR` folder is outside the worktree and removed last, keeping the exit status. It runs the spec's checks and the Codex suite (`docs/deliverables/d0001-release-3-cleanup/spec.md` → `## Checks`).

**S26, one known-issue line reader.**
- `issue_provenance` (CHK `:480-483`) splits `line[2:]` on `" — "` and needs six non-empty parts, the first a date, the last starting `decision: `. `_known_issues` (CHK `:1119-1140`) splits at most five ways, so `when` keeps ` — decision: <path>`; the progress page shows "fix when: <when>". All 64 lines of `docs/KNOWN-ISSUES.md` have six parts.
- Add `_issue_parts(text)`: returns `{date, issue, where, why, when, decision}` when `text.split(" — ")` has six non-empty parts, the first a date (`DATE`) and the last `decision: <path>` (`decision` the path, backticks stripped); else `None`. `issue_provenance` uses it, its problem texts unchanged. `_known_issues` returns it, or today's fallback `{"date": None, "issue": text, "where": "", "why": "", "when": ""}` with `decision: ""` added. A five-part line is not parsed: it shows as the fallback.
- `_known_issues` and `_proposals` (CHK `:1095-1140`) read their files through one `_list_items(root, name)`, `name` a path relative to `root` (`_proposals` passes `"docs/PROPOSALS.md"`, `_known_issues` passes `KNOWN_ISSUES`): frontmatter stripped (`_strip_frontmatter`), `- ` items with their indented continuation lines joined, `[]` on any error (as now). `_proposals` keeps its three-part split and its fallback.

**S23-S24, one lap reader.**
- Add `_lap_parts(text, strict=False)`: returns `None` when the lap has no `## Open findings` heading, else `(findings, appendix)`: `findings` the lines after the last such heading up to the first line starting `#` (exclusive), `appendix` the text from that line to the end (`""` when none). The heading is the last line equal to `## Open findings` (over `splitlines()`); with `strict=True` it is the last `"\n## Open findings\n"` (newline both sides), the rule `_owner_answer` has today. `_open_findings_text` (CHK `:575-590`) calls it non-strict and raises today's `CheckError(f"{path}: no `## Open findings` section")` on `None`. `_owner_answer` (CHK `:943-953`) calls it `strict=True`, returns False on `None`, and splits `appendix` on `^(## .*)$` as now. So each keeps its result on a heading at the start of the file, at its end without a newline, or with `\r\n` endings. `read_open_findings` and `APPENDIX` keep their results.
- One `LAP_FILE = r"lap-([1-9][0-9]*)\.md"` used by `review_location` (CHK `:882`), `_subject_laps` (`:933`) and `_reviews` (`:987`). Row 4 of this phase later moves `claude/scripts/amc_host.py`'s `_lap_sessions` onto it by `re.fullmatch(core.LAP_FILE, ...)`, as a string; do not change that file.
- `_reviews` and `_subject_laps` list laps through one `_lap_paths(src, prefix, subject=None)`: it calls `review_root(src)` once, lists `prefix` (an absolute project path without a trailing slash, as `_reviews` gets it from its caller) or, when `subject` is given, `review_root(src) + subject` (then `prefix` is `None`), and returns rows `(subject, number, path)` sorted, for each listed path matching `re.escape(root) + "(.+)/" + LAP_FILE`, keeping only rows whose subject equals `subject` when it is given. `review_root` is read once per listed path today, each read running `amc_context.index`; neither caller calls it. `_subject_laps` calls `_lap_paths(src, None, subject)` and returns `[(number, path), ...]` sorted. `_reviews` calls `_lap_paths(src, prefix)`, still counts laps by file name and reads only the last lap's `verdict`, with no frontmatter check; it returns `{subject: {laps, verdict}}` (Codex calls `_reviews(src, prefix)` at `codex/scripts/amc_sites.py:113`). `_subject_laps` still raises `CheckError('Review lap filename and metadata differ: ' + path)` for a lap whose `lap` or `verdict` differs (CHK `:936-938`). With `LAP_FILE`, `_reviews` stops counting `lap-0.md` and `lap-01.md` (today's `lap-(\d+)` counts them; the other two already ignore them).

**S27, one run-lock take.**
- Two places create `amc-run.lock` with `O_CREAT | O_EXCL`: `_run_lock` (CHK `:791-805`, writes `{'what': 'deliverable start', 'pid': ...}`) and `cmd_lock` `take` (CHK `:1355-1370`, writes `{"time", "what"[, "deliverable"]}`).
- Add `_take_run_lock(root, what, context=None, unlink_on_error=False)`: one `O_CREAT | O_EXCL` take of `_require_common(root) / RUN_LOCK` (`RUN_LOCK` the name, one constant), writing `{"time", "what"[, "deliverable"]}` (`deliverable` is `context.id`, written only when `context` is not `None`); returns the lock's path. It opens first, outside any `try`: a held lock is signalled by `FileExistsError` from that open, not caught inside, and nothing is unlinked. It then writes inside `try/except BaseException`: when `unlink_on_error` is true it does `path.unlink()` (the file it just created) before re-raising the write's error unchanged; when false it re-raises with the file left. `unlink_on_error` is only what keeps today's two results: `_run_lock` unlinks on a failed write today, `cmd_lock take` does not. `cmd_lock take` reads `deliverable_context(args.root)` first, as now (after its `--what` check), passes it, catches `FileExistsError`, prints `held <text>` and raises `Reported` as now. `_run_lock` passes no `context` (and never reads one, so the clean-main refusals in `start_deliverable` still come before any index error) and `unlink_on_error=True`; the call sits before its `try`, so a held lock is never unlinked; it catches `FileExistsError` and raises today's `ContextError('Project run lock is held; resume or recover its owner first')` (CHK `:798`); its `try/finally` around `yield` still unlinks the returned path after the block. `cmd_lock take` passes the default `False`, adds no cleanup, and a failed write leaves the file, as today. `cmd_lock`'s `release` and `show` keep their output.
- Not built: one atomic write. `cmd_mark` (CHK `:1324-1331`) is common's only `os.replace`; `claude/scripts/amc_statusline.py` `write_atomic` stays (the status line imports nothing from AMC; common cannot import from `claude/`).

**S29, S30-S31.**
- `start_deliverable`'s local `git` (CHK `:817-821`) goes: call `_git` and re-raise its `CheckError` as `amc_context.ContextError` with its text (`git <args>: <stderr>`). Every refusal text stays. `_git_run`, `_git`, `_git_ok` keep their signatures (Codex tests call them).
- `LABEL = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]*")` for the two copies at CHK `:420, 517` (`cmd_decision`, `cmd_temp`); error texts unchanged. `_stamp()` for `"%Y%m%dT%H%M%SZ"` at `:435, 524`. `DATE = r"\d{4}-\d{2}-\d{2}"` for `:482, 1108` and `_issue_parts`. `KNOWN_ISSUES` (`:414`, `docs/KNOWN-ISSUES.md`) for `_known_issues`' `name` (`:1120`). `_prefix()` returning `getattr(HOST_MODULE, "COMMAND_PREFIX", "amc:")` for `:1067, 1188`.

**Tests, expected values written out.**
- (a) `common/tests/test_amc_check.py` `:771-783`: the first known-issue line gains ` — decision: docs/supporting/decisions/x.md` and gives `when == "an OAuth key is available"`, `decision == "docs/supporting/decisions/x.md"`; the second line stays the fallback case, with `decision: ""`.
- (b) New: wrap `amc_context.index` to count calls; over a committed ledger of one subject `spec` with `lap-1.md`, `lap-2.md`, `lap-3.md` (valid frontmatter), `_reviews(src, <reviews root>)` and `_subject_laps(src, "spec")` each call it once (today 3 and 4).
- (c) New, in `common/tests/test_deliverables.py` beside `:64-71`: wrap `amc._git_run` to keep the JSON of `.git/amc-run.lock` the first time it exists; a start on the fixture (no deliverable yet) leaves keys `{"time", "what"}`, `what == "deliverable start"`, and no lock after. It fails at `33b02e1d` (keys `{"what", "pid"}`). TC `LockCommand` (`:1238-1250`) and TD `:64-71` pass unchanged.
- (d) New: `amc.LABEL.pattern == r"[A-Za-z0-9][A-Za-z0-9._-]*"`; guard only: `temp --label ../x` (TC `:604-605`) and `decision --body-file <a valid body> --label ../x` each exit 1 and write no record.
- (e) New, a second fixture (not (b)'s): a committed ledger of subject `spec` with `lap-1.md`, `lap-2.md`, `lap-0.md`, `lap-01.md`; `_reviews(src, <reviews root>)["spec"]["laps"] == 2` (today 4).
- (f) New, the lap reader: `_owner_answer` of a text whose only `## Open findings` heading is its first line, followed by `## User decision` and a body, is False (as today); `_open_findings_text` of the same text reads that section without raising.
- (g) New, the lock's three results: with `os.fdopen` (or `json.dump`) patched to raise `OSError`, a start (`_run_lock`) raises it and leaves no lock; `lock take` raises it and leaves `amc-run.lock`; with a lock file already present, a start raises the `ContextError` and the file is still there.

**Leftover check, last step after the suites.** `git grep -n -E 'split\(" — ", 4\)|amc-run\.lock|%Y%m%dT%H%M%SZ|lap-\(\\d\+\)' -- common claude tools AGENTS.md CLAUDE.md docs/templates docs/GLOSSARY.md` returns only: one CHK line each for the lock's name (`RUN_LOCK`) and the stamp, `common/tests/test_deliverables.py` `:66, 186`, and your new test lines. `lap-\(\\d\+\)` returns only `claude/scripts/amc_host.py` (row 4's), none in CHK; no new test line matches it. A hit elsewhere: report it under `unsettled:`.

Do not change `docs/KNOWN-ISSUES.md`, `docs/BACKLOG.md`, `claude/`, `codex/` or `tools/`.

## Tests that pin this behaviour

- `common/tests/test_amc_check.py` (in `files`): `test_known_issues` `:771-783` (`_known_issues` items); `test_proposals` `:756` (`_proposals`); `read_open_findings` `:304, 313`; the `issues` check tests `:929, 1063, 1081` (`issue_provenance`); `temp` and `decision` `--label` tests `:586-605, 1033, 1052`; `LockCommand` `:1238-1250`.
- `common/tests/test_deliverables.py` (in `files`): the run lock `:64-71, 186`; `_reviews` and `start_deliverable` callers; `decision` `:216`.
- `common/tests/test_common_layer.py:79`: the known-issues template, unchanged; kept passing.
- `tools/test_backlog.py:174`: its own known-issues reader, unchanged; kept passing.
- Codex tests, run by `test` and left unchanged: `codex/tests/test_iteration.py` (`issue_provenance`, `_git_run`), `test_review_policy.py` (`read_open_findings`, `review_location`), `test_deliverables.py`, `test_runtime.py` (`start_deliverable`), `test_sites.py`, `test_review_budget.py` (`_reviews`).

## New names

- `_issue_parts(text)` in CHK: the one reader of a six-part known-issue line.
- `_list_items(root, name)` in CHK: the one reader of a list file's items; `name` is a path relative to `root`.
- `_lap_parts(text, strict=False)` in CHK: `None`, or `(findings lines, appendix text)` of a lap's last `## Open findings`; `strict` is the newline-bounded match.
- `LAP_FILE` in CHK: the one lap file name pattern, `lap-([1-9][0-9]*)\.md`.
- `_lap_paths(src, prefix, subject=None)` in CHK: sorted `(subject, number, path)` rows of lap files, reading `review_root(src)` once.
- `_take_run_lock(root, what, context=None, unlink_on_error=False)` in CHK: the one `O_EXCL` take of the run lock; returns its path, raises `FileExistsError` when held; on a failed write it re-raises the error, unlinking the new file only when `unlink_on_error`.
- `RUN_LOCK` in CHK: the lock file's name, `amc-run.lock`.
- `LABEL` in CHK: the compiled `--label` pattern.
- `_stamp()` in CHK: the UTC `%Y%m%dT%H%M%SZ` stamp.
- `DATE` in CHK: the `YYYY-MM-DD` pattern.
- `_prefix()` in CHK: the host's `COMMAND_PREFIX`, default `amc:`.
- New tests: the ledger index-call count, the start's lock record, the `LABEL` pattern with its `--label ../x` guards, the `lap-0.md`/`lap-01.md` count, the lap reader's heading-at-start case, and the lock's failed-write and held results.
