---
type: log
summary: Owner-authorized run-5 cleanup completed; verified archives and Git refs unchanged, working tree clean.
status: complete
---

# Run 5 cleanup

The maintainer authorized cleanup: "ok, please proceed with the cleaning".

Ran the unchanged `demo/restart.py --repo ~/Projects/project-t --run 5
--amc codex-0.1.0 --clean` through [cleanup_run5.py](cleanup_run5.py). The original manifest
still named 28 old `dump/` files that were already relocated, so that command removed its
restart control manifest and checked/pruned the original paths. The wrapper separately
removed exactly these verified leftovers:

- 28 relocated evidence files under `docs/supporting/temp/amc/run-5/spec/`, each SHA-256
  checked against the canonical private archive immediately before deletion.
- Three stale Codex state files in `.git/`: usage JSON, usage lock and controller lock.
  Each matched its archived copy; both advisory locks were acquired during cleanup.
- The temporary relocation `.gitignore`, preserved in `cleanup/relocation-ignore.saved`.
  Empty directories left by those removals were pruned.

The first apply attempt stopped before deleting anything because host process inspection
found five processes with the project cwd. Follow-up inspection identified browser helpers
and two idle shells, with no open project handles or active shell children. They were left
running. The follow-up guard checks their identities and still rejects project file handles
or new active workers. Public process records omit raw arguments; the original inspection
is retained privately.

Final result: **clean working tree**, main remains `9c2faaf14917f6a413d9dce67044a9ed53146eae`,
and `run-5/amc-codex-0.1.0` still preserves `2af60f4106d8df0fbe5f96f62bf03ca162284596`.
All 104 private supplement files were hash-verified again after cleanup. The Git archive,
native transcripts and earlier checkpoint archive were not modified. No AMC run/state
leftovers remain; no remote refs changed. Run 6 was not configured or launched.

Evidence: [verified apply plan](cleanup/apply-plan.json),
[original script output](cleanup/restart-clean.log),
[per-file deletion journal](cleanup/removed.jsonl), and [final result](cleanup/result.json).
The discarded original restart manifest is retained in `cleanup/restart-manifest-before.json`.
