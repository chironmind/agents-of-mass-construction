I've finished the three selected corrections (L1-1, L1-2, L1-4), and they're verified locally. L1-3 is not fixed: root deferred it, and `responses.md` cites the triage committed at `ed7f37ce` (sha256 `cf8b2bdb…`). There are no remaining blockers for the selected fixes. I made no native, model, reviewer or qualification call, and no Git change.

**What changed** (only in `amc_codex_review.py` `0a0c1d41…` → `c9a0b4ee…` and its test file `8500aacd…` → `47c1fef7…`; `amc_codex_rpc.py` didn't need to change):
- **L1-1:** every recording run now checks first, whatever step it resumes at, before writing anything:
  - the saved intent must belong to this attempt: expected lap/sidecar hashes and lengths, `out`/`lap`/`previous`/admission, and its own prompt, reply and meta;
  - the lap and sidecar on disk must match it.
  
  A missing or torn file is rebuilt from that verified transaction; foreign bytes or a foreign intent become `recovery-needed`, with nothing removed or recorded.
- **L1-2:** `packet.txt` is now written and read as exact UTF-8 bytes everywhere, so CRLF and lone CR survive through dispatch, finish and recording.
- **L1-4:** after the server has shut down, the complete protocol log is checked before anything is accepted, alongside the existing rollout comparison.

**Evidence:**
- **Red:** the three new tests failed on the original source in all 15 subcases.
- **Green:** they pass on the repaired source.
- **Load-bearing:** removing any one new guard fails exactly the cases it protects.
- **Suites:** common 128, Claude 105 (102 + 3 new), Codex 255, all OK.
- **Other checks:** plugin validate and details logs are byte-identical to the earlier ones; AGENTS frontmatter is ok; the inventory check exits 0.
- **Growth:** +11,496 bytes, against the forecast's 30,000. `responses.md` plus the findings extract is 12,283 bytes, under the 15,000 cap.

**Decisions you should check:**
1. **Lap fsync.** The common writer doesn't fsync, and the triage named that as evidence, so I now fsync the lap and its folder before `lap-written` is saved. This goes slightly beyond "validate on resume".
2. **Unreadable messages.** An inbound line that isn't a JSON object now counts as activity instead of being skipped. This also applies to the live recheck and to recovery, not just after shutdown. The live reader already treats such a line as fatal, so this only ever fails closed.
3. **Reader still running.** If the reader is still running after `close()` waits its 5 seconds, the attempt fails, because the log may be incomplete. The test for this case uses a mocked reader.
4. **Truncated lap on resume.** A lap that is a truncated copy of the expected bytes is rebuilt (the §6.7 torn-write rule), not refused.
5. **Earlier refusal.** A foreign sidecar at a fresh intent is now refused before the lap is written, not after.

The retained native N1–N7 logs show nothing arriving after the final `turn/completed`, so the stricter shutdown check should fit native behaviour. That's an observation from the logs, not a requalification.

**Disclosures:**
- My first red run had a harness flaw (later cases failed during setup). I fixed it and regenerated the red evidence on the final tests; all runs are recorded.
- During my turn, root's changes to `handoff.md`, `launch_qualification_after_transport_repair.py` and `qualification-attempts/pre-transport-repair/` appeared in Git status. I didn't touch them.

**Next:** `amc_codex_review.py` is a bound file, so the current qualification receipt no longer matches. You need to sign the candidate, requalify N1–N7, and measure the actual packets before the remaining transport lap.

Files are in `docs/supporting/claude-reviewer-continuity/resumption-2026-11-15/transport-repair/`:
- `result.md`
- `validation.json`
- `responses.md`

Raw logs are in `docs/supporting/codex-usage-feedback/dump/rc2-transport-repair/author/`.
