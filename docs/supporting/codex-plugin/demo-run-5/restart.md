---
type: log
summary: Run 5 archived and owner-authorized cleanup completed; private archives and local Git refs verified unchanged.
status: archived; cleanup complete
---

# Run 5 archive and run 6 preparation

The maintainer asked: "ok, want to run the archive script? and we'll start wave 6".
Interpreted as archiving demo run 5 and preparing for demo run 6. Earlier explicit
direction remains: `--clean` runs only after confirmation. This archive operation does
not authorize publishing or a force-push, changing the plugin, or launching product work.

## Completed

- Ran the unchanged `demo/restart.py` dry run through `run_restart.py`, then inspected
  its proposed actions and ran `--apply`. Exact arguments and full output are saved in
  `restart-dry-run-invocation.json`, `restart-dry-run.log`,
  `restart-apply-invocation.json` and `restart-apply.log`.
- Tag `run-5/amc-codex-0.1.0` preserves old main
  `2af60f4106d8df0fbe5f96f62bf03ca162284596`.
- New local main is the single root commit
  `9c2faaf14917f6a413d9dce67044a9ed53146eae`, containing the previous archives and
  `archive/amc-codex-0.1.0/`. Both the tag and new commit signatures verified.
- The Git archive includes the interrupted-run report, reconstructed native usage,
  feedback, preparation record, checkpoint manifest and reproduction scripts under
  `maintainer/`. Legacy `usage.json`/`audit.json` retain their documented limitations;
  `maintainer/native-usage.json` is the reconstructed Codex accounting.
- Canonical private archive `~/.local/share/amc/runs/project-t/run-5/` contains the 39
  Codex transcript files selected by the restart script. Added 104 hash-verified files
  from the existing interrupted checkpoint: both Claude attempt directories, the raw
  dump, private AMC state and the exact installed package. Inventory is in
  `restart-supplement-manifest.json` here and `codex-supplement-manifest.json` there.
- The earlier `run-5-interrupted-2af60f4/` checkpoint is retained unchanged, including its
  verified Git bundle. The reviewer stdout that AMC discarded in attempt 1 remains
  unavailable byte-for-byte; its error is preserved in the native Claude transcript.
- All archive staging used this repository's supporting directory through `TMPDIR`.
  No new scratch was placed under `/tmp`. No remote refs were changed.

## Cleanup completed

The unchanged script offers no private-evidence classification, so the 28 raw dump files
were declared `--discard dump/` only after checking every byte against the private archive.
This flag records a future cleanup list; `--apply` does not delete them. They are unique
run evidence with verified private copies, not disposable/rebuildable material. Never run
the recorded cleanup without repeating that hash check.

`cleanup-plan.json` retains the original pending plan. The maintainer subsequently confirmed
cleanup, and it is now complete. After their move to `docs/supporting/temp/amc/run-5/spec/`,
all 28 files were verified against the archive again and removed, along with the three stale
Codex state files and the relocation ignore rule. The unchanged restart script performed
its own cleanup first. Main/tag and all 104 private supplement files remain unchanged,
and the working tree is clean. See [cleanup.md](cleanup.md) for the exact execution and
per-file journal. No app database existed for this interrupted run.

## Run 6 is not launched

The reset intentionally removed the former tracked project files, including
`.codex/config.toml`. It generated only the legacy Claude archive guard. Before starting
Codex run 6, restore an appropriate Codex archive guard and verify reviewer/network and
Git behavior through the actual host. Do this after cleanup, because the legacy cleanup
validation requires main to remain its single archive root commit.

Since archiving, the plugin fixes were implemented, reviewed ready by Claude Opus 5.5/xhigh,
and installed as Codex 0.1.1; see [the implementation record](../run5-fixes/implementation.md).
Start a fresh session for the next run rather than reusing the old demo conversation.
