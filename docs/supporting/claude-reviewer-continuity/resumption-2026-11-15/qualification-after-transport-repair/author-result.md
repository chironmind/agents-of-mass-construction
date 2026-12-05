The requalification is done: all of N1–N7 pass at the signed repair `f08d6db7`, using exactly the 12 permitted native threads (N1 7, N2 1, N3 1, N4 2, N5 1), with no retries. Before any model call I confirmed all 10 product hashes in `implementation-validation.json` match HEAD, and that the two drivers differ from the earlier successful ones only in paths and import location.

| Case | Result |
|---|---|
| N1 | PASS. Qualified receipt `bed9f4ad…` (binding `d5008981…`) binds the signed modules `c9a0b4ee…` and `d9e0e252…`; committed in the fixture as `2a06847`. 7 threads, all sealed on the same 10 tools with no problems. Q1 ready in all six cases; Q2 found exactly the two defects. |
| N2 | PASS. 209,974-byte packet in two acknowledgement turns; admission records match the native counters; maximum aggregate 236,896 of 600,000. |
| N3 | PASS. New directory and thread; findings carried and RESOLVED; sidecar written. |
| N4 | PASS, controlled case only. The production rerun printed `running` after its real 60.2 s wait; after SIGCONT the group exited by itself about 50 ms later. The attempt then became `replaceable`, and one fresh attempt recorded once. |
| N5 | PASS. `import`, `import …/recording.json`, then the recording completed exactly once; this also ran the repaired L1-1 resume path natively. |
| N6 | PASS. `unqualified:` with nothing started. |
| N7 | PASS. 4 lap threads and 8 unattributed threads, each counted once. |

**Records:**
- **Canonical record.** I rebuilt `rc2-native-qualification.json` once (23,705 bytes) from this campaign's evidence only. The new `build_record.py` drops the old first-run N4 and computes figures the previous builder hard-coded (N1's inputs and growth, N3's carried findings, tool versions). It writes nothing unless every check holds. Afterwards I re-checked all 12 thread rows against the files on disk, and they match.
- **Previous PASS.** It stays archived unchanged. I added `pre-transport-repair/evidence.json`, an index confirming its detailed evidence is still committed at the cited hashes; nothing was copied or moved, and root's `archive.json` is untouched.
- **Case evidence.** The detailed per-case evidence is in this folder's `cases.json`, and the raw streams stay private.

**Decision for you:** `claude/AGENTS.md` changed in two lines. "14 threads" became "12 threads" to match the new record. I also changed "about 0.48 / 0.24 tokens per request byte" to "about 0.56 / 0.28": neither this campaign (0.565 / 0.284) nor the earlier one's retained receipt (0.562 / 0.282) reproduces the old figures. That second change fixes an existing error rather than something this run caused, so revert it if you consider it out of scope. Every other fact in that entry still holds.

**Checks:**
- **Docs:** plugin validate and details passed, with logs byte-identical to the earlier ones; the frontmatter check prints `ok`; the inventory check passes.
- **Suites:** I reused the earlier 488 passing tests rather than rerunning them, because no code byte changed and no test reads `claude/AGENTS.md`.

**Also:**
- `n3.json`'s `open_findings` field captures prompt text because of a driver quirk; the builder reads the lap's actual section instead.
- Your untracked `review-preparation/verify_repaired_candidate.py` appeared during the run; I left it alone.
- Nothing was committed in AMC; only fixture commits.
- Only the verified owned processes were signalled; your Codex 0.169.0 daemon was not touched.

Files are in `docs/supporting/claude-reviewer-continuity/resumption-2026-11-15/qualification-after-transport-repair/`:
- `result.md`
- `validation.json`
- `cases.json`
- `build_record.py`
