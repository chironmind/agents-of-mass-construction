All seven qualification cases (N1–N7) now pass at the signed candidate `42fdc224`. The canonical record and the `claude/AGENTS.md` facts entry are written and ready for you to sign.

**Source check.** Before any model call, all 10 product files equalled the gate's signed hashes and HEAD. They still do, apart from the authorized `AGENTS.md` entry. Native versions: codex-cli 0.167.2 (user agent `amc_claude_review/0.167.2`) and Claude Code 2.1.325.

**Supplementary N4** (new subject `rc2-n4-controlled`, script `qualification-completion/n4_controlled.py`). It stopped at the same point as before: ack-1 finished, ack-2 in flight.
- **Ownership:** before sending any signal, I confirmed the recorded process group was this helper's own app-server, from the manifest, the parent process, the working directory, the command line and the group members.
- **`running`:** I suspended (SIGSTOP) that group, then terminated (SIGTERM) the helper (exit −15). The production rerun waited its real 60.2 s and printed `running …13976550`. It created no new attempt, thread or rollout, and the old rollout, log and state were unchanged.
- **Resume:** I resumed the group in a `finally` block, and it exited on its own about 50 ms later. Nothing was force-killed.
- **Replaceable boundary:** the unchanged production `inspect()` returned None with the attempt `replaceable`. My wrapper then stopped the process (−9) before anything was sent, with no new rollout, attempt or reviewer directory. A manifest snapshot is kept (`b271bcb2…`).
- **Fresh attempt:** one ordinary dispatch printed `ok`, and its rollout was the only new one. It recorded once. The duplicate recording (`FAIL this attempt is already recorded`) and duplicate dispatch (`FAIL lap already recorded`) were both refused with no native call.

**N5–N7:**
- **N5:** the dispatch stopped at `validated`, and the rerun printed `import` with no native call. The recording stopped right after the lap file was written; the rerun printed `import … recording.json`, and finishing it left one lap, one sidecar and a `recorded` attempt. Duplicates were refused.
- **N6:** in a throwaway copy with `amc_codex_rpc.py` changed, only the `modules` binding differed. Dispatch printed `unqualified:` and created no attempt, rollout or reviewer directory.
- **N7:** `usage --json` counts the 5 lap threads and the 9 unattributed threads (7 qualification, 2 interrupted N4) exactly once each. I took the expected IDs from the retained manifests. Threads from attempt 1 and the O1/O2 observations are not counted.

**Thread count:** 14 in total (N1 7, N2 1, N3 1, first N4 2, controlled N4 2, N5 1). Attempt 2 had used 11; I wrongly reported 10.

**Receipt:** sha256 `ea2ecee65cc53afb947b35d0a92dac30fdfe171ddf545af3da8b75866574ee41`, binding `32770e6d4c63cdb230f5835edb59cfa5c9dd188472d78c535aa95a9d10c45f84`. It is committed in the synthetic fixture as `bff2873`; the fixture is clean at `6a1d5f4`.

**Canonical record:** `docs/supporting/claude-reviewer-continuity/rc2-native-qualification.json`, state PASS, 24,973 bytes, sha256 `16d67f8d…`.
- It holds every thread and turn ID, each turn's admission counters and native token counts, each thread's boundary row, and the hashes of the native rollouts and private logs.
- It replaces attempt 1's FAIL, which is archived byte-for-byte under `qualification-attempts/attempt-1/`.
- It was built by a new `build_pass_record.py`, which recomputes every check from the retained evidence and writes nothing unless all pass.
- The attempt-2 records, scripts and private manifest are unchanged.

**`claude/AGENTS.md`:** one dated "Checked 2026-11-15" entry of 21 lines under "Verified tool facts" (`ceed5406…` → `122cb66e…`). It covers:
- the reviewer profile values;
- the 10 declared tools despite `environments: []`;
- what each rollout records;
- the app-server exiting when its client dies;
- how tokens per byte vary with content.

After the edit, plugin validation passed with the known distribution warnings, and plugin details still lists 8 skills and 5 agents. Both logs are byte-identical to step 7's, and the frontmatter check prints `ok`. I didn't rerun the suites because no code changed.

I made no AMC Git changes; signing, and dispatching the independent code reviews, are yours.

Files are in `docs/supporting/claude-reviewer-continuity/resumption-2026-11-15/qualification-completion/`:
- result.md
- validation.json
- cases-completion.json
- n4_controlled.py
- build_pass_record.py

Private evidence is under `docs/supporting/codex-usage-feedback/dump/rc2-native-qualification-attempt-2/work/`. `private-manifest-completion.txt` lists the 174 retained private files (`2228f5d2…`).
