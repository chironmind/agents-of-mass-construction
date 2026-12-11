---
type: supporting
summary: The prompt for Codex's first session of release 5 (plan.md, step 2) - before the release, at the maintainer's word, drop from the Codex edition's texts the condition that the marketplace install waits for the owner to publish (codex/README.md line 9 and the same condition in codex/reference/offerings.md line 14, with the test that pins it), plan and review it as Codex's guide asks, and hand back; no package build, no backlog change, nothing pushed. The maintainer starts this session.
---

# Codex's session for release 5: your "once published" lines

You are Codex, working in `~/Projects/amc` on the branch `main`, the work line. d0003 and
your three Codex briefs are on `main`, and both rounds of your follow-ups are checked and
passed (`docs/supporting/after-d0003/codex-check-2.md`). Nothing has been pushed: the public
`main` is at `e831518`, and `~/Projects/amc-release` is still release 4.

This is step 2 of `docs/supporting/release-5/plan.md`. Read `AGENTS.md`, your guide
(`codex/AGENTS.md`), then that plan's "Rules for every step" and "Step 2". While you work,
no Claude session edits this repository. When you stop, Claude checks what you did (step 3).

Where this prompt and `plan.md` differ, this prompt holds. `plan.md` is Claude's record: do
not edit it. Your record of this step is the handback.

## Why

Release 5 publishes both package branches for the first time: `claude-package`, then
`codex-package`, which you build in a second session after the release merge (the plan's
step 6). Your edition's texts still make the marketplace install wait for that. Read on
2026-12-11 at `e96ebfa`:

- `codex/README.md:9`, the first line under "Install from the public marketplace":
  "Once the owner publishes the default-branch catalog and `codex-package` branch:"
- `codex/reference/offerings.md:14`, the "Native skills/local cache" row, its limit cell:
  "Install from a local build, or through `.agents/plugins/marketplace.json` once the owner
  publishes the catalog and the `codex-package` branch"
- `codex/tests/test_host_layer.py:107`, in
  `test_offerings_names_catalog_and_owner_publication`, asserts `'owner publishes'` in that
  cell.
- `git grep -n -i "owner publishes" -- codex` finds these three lines and no other.

The maintainer's decision, 2026-12-11 (`plan.md` → "The interview, word for word"), on the
README line quoted above: "Codex drops it before the release". The released texts then say
the install plainly, although the branch is pushed only after the merge; that is the
maintainer's choice.

## Scope

The whole class, not one line: every text under `codex/` that makes the marketplace install
wait for a publication still to come.

1. **`codex/README.md:9`**: the condition goes. What opens the section instead is your
   wording; it must not make the install wait for anything.
2. **`codex/reference/offerings.md:14`**: the same condition goes from the limit cell. The
   cell still names a local build, `.agents/plugins/marketplace.json` and `codex-package`.
3. **The test** at `codex/tests/test_host_layer.py:107`: it keeps the literals `'local
   build'`, `'.agents/plugins/marketplace.json'` and `'codex-package'`, and asserts that
   `owner publishes` is absent from the cell, whatever its case. Its name changes to fit.
   Add an assertion that `codex/README.md` holds no `owner publishes` either. Expected values
   are these literals, never read from the code or text under test.
4. **Anything else of the class** you find under `codex/`: fix it the same way and list it in
   the handback.

`codex/README.md:18`, "Source changes alone do not publish either the catalog or package.",
stays as it is: it is true after publishing too.

Plan and review this change as your guide asks of your own changes, with your records where
your guide puts them (as `docs/supporting/codex-after-d0003-2/` did).

## Not in scope

- No package build, no `codex/.package/release.git`, no reinstall and no change to
  `~/.codex`: all of that is your second session, after the release merge.
- `codex/plugin.json` keeps version `0.2.0` (the maintainer: "Keep both (Recommended)").
- No change to `README.md` or `AGENTS.md` at the repo root, `.agents/plugins/marketplace.json`,
  `common/`, `claude/`, `tools/`, `docs/ROADMAP.md` or `docs/supporting/release-5/plan.md`.
- `docs/BACKLOG.md` is not edited: B134 stays open until the plan's step 7, where Claude
  removes it. Do not close it.
- No dated note in a text that is copied into projects; a dated observation goes in your
  record.
- A fault you find outside this scope goes in the handback and becomes a backlog entry.
- Push nothing.

## Done when

- `git status --porcelain` was empty at the start, and `git rev-parse HEAD` is recorded as
  `<start>`.
- `git branch --show-current` prints `main`.
- `git grep -n -i "owner publishes" -- codex` finds only your test's assertions of absence.
- `git diff <start>..HEAD -- codex/README.md` shows line 18 unchanged.
- The changed test fails on the texts as they were at `<start>` and passes on yours.
- `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s codex/tests` passes, with
  `TMPDIR` from `python3 common/scripts/amc_check.py temp --label <x>`: read the `Ran N
  tests` line and `OK`.
- `git diff --stat <start>..HEAD` names only `codex/README.md`,
  `codex/reference/offerings.md`, `codex/tests/test_host_layer.py`, any other file under
  `codex/` that your handback lists under Scope item 4, your record folder and
  `docs/supporting/release-5/codex-handback-1.md`.
- `git ls-remote origin refs/heads/main` still shows
  `e831518e433ee8e64d7a40cd8f864c4cafb9f1f4`. If your session cannot reach GitHub, say so in
  the handback: Claude runs the same check in step 3.
- `python3 tools/backlog.py check` passes, `bash tools/leak-check.sh` gives 0 hits, and
  `git status --porcelain` is empty.

Stop and say so in the handback if one of these cannot be met. Do not work around it.

## Handback

Write `docs/supporting/release-5/codex-handback-1.md` (`type: supporting`) with:
- `<start>`, and each commit you made
- each changed line, as it read and as it reads
- anything else of the class you found, or that you found none
- your plan's review laps: reviewer, verdict, and what was done with each finding
- the suite's result line ("Ran N tests", and OK or the failures)
- the output of each "Done when" command
- anything you did not do, and why, and any fault you found

Commit on `main`, each commit with a `Backlog: B134` line. Commits are signed
automatically. Push nothing. Then stop: the handback committed and a clean tree are what
tell Claude you have finished.
