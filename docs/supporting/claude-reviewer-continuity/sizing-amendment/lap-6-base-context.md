EXCERPT docs/supporting/claude-reviewer-continuity/astra-model-amendment/lap-7/candidate.md at faf6d49f049903dbf0e45a5b50eda32b5cf1c170; full source sha256 b6ee785a30eded42e19deea71cc4096d6a8a89ddc37e005c05e70a71cebb737d. Focused authority/profile, metadata/recording, review/budget/forecast/settlement and owner boundaries for the remaining findings. The unchanged ownership partition, product design, source selection and completed observation were supplied previously and introduce no current changes. The complete current amendment and every before/current correction remain supplied. Original ranges; all quoted bytes retained.

QUOTED LINES 132-147
### Authority

- **Parent approval.** The owner's answer was **"Approved"**. It is recorded in `approval.json`:
  - question sha256 `4ecb15216d3c566453bf8754751b1a1768ba1e69f3978f488a19068b19f8b2ee`; the question text is not supplied here;
  - interpreted scope "Approve full plan and exact changes (Recommended)";
  - reviewed source `24f53fc4`;
  - adoption: "Common/Codex protected wording is authorized for RC1 after P2 settlement; Claude-owned wording remains for Claude under RC2.";
  - limits: "Normal measured usage; existing 600000 complete-packet ceiling including12000 reserve; no additional R0/R2 laps. No installation, push, publication or merge."
- **The Claude addendum wording.** The patch is the approved `claude-protected-wording.diff`, bound by digest. RC2 applies it byte for byte. Any other wording in `claude/CHARTER.md` needs a new explicit maintainer approval.
- **This RC2 authoring request.** The work's orchestrator dispatched it. It is not an owner answer and adds no authority. No owner question was asked while drafting this plan.

## 3. Resolved design: a fresh-only app-server adapter

1. **No continuation code.** No resume call of any form (`thread/resume`, `codex exec resume`, `--last` or a saved thread id) and no disabled stub exists in `claude/`.
   - Codex continuation cannot be qualified (§1), and unqualified code would be untestable surface (RULE-20).
   - Every lap, retry and replacement starts a new thread with complete scoped evidence: everything the lap's RULE-12 scope needs. From lap 3 the scope narrows as RULE-12 says, but delivery stays complete for that scope.

QUOTED LINES 470-534
### 6.6 Dispatch manifest and metadata

- **The `dispatch` block** is written once, with its sha256 beside it, and never changed. It holds:
  - the attempt id, subject and lap, the admitted `review_scope` (with `split` and `source_revision` for a split child), and the admitted previous lap's path;
  - the sha256 of `instructions.md`, of the packet and of its one-turn serialization;
  - each input's relative path, source, revision, sha256 and bytes;
  - the diff's base, head, paths and sha256;
  - the review schema's sha256;
  - the receipt path and sha256, and the binding sha256;
  - the forbidden thread ids.
- **`meta.json`** holds:
  - `provider: codex`, `session_id` (the thread id), `model` and `effort` (from the `thread/start` response), and `cli_version`;
  - `transport: claude-app-server-v1`, `route: fresh` and `continuation: {state: unavailable, reason}`;
  - `dispatch` and `dispatch_sha256`;
  - `native: {turns: [{label, turn_id, request_bytes, wire_sha256, echo_sha256, reply_sha256, last, window}], aggregate_request_bytes, transport_reserve, final_context_tokens, controls_verified, item_types, declared_tools: {names, tools_sha256}, thread_environments: [], tool_activity: "none", history: "complete", rollout_sha256: {seal, accepted}, guarantee: "accepted-record"}`, where `turns` begins with the `preflight` turn;
  - `reviewer_profile: {model, effort, provider, requested_window, window, reserves, source: "fixed"}`, equal to the receipt's;
  - `qualification: {receipt, sha256, binding_sha256}`;
  - `admission`, one record per turn;
  - `review_scope`, equal to the dispatch block's, so that the common `review` and `render_lap` see it;
  - `revisions: {base, head}`, where a split child's `head` is its admitted `source_revision`;
  - `bundle_hash`, the packet's sha256.
- **What it never holds:** an absolute path, a `review_session` block or a `selection` block.

### 6.7 The recording wrapper

`register` returns `review` → `cmd_review_bound(args)`.

- **Provider check.** When the metadata's provider is `codex` but it lacks `transport: claude-app-server-v1`, it fails with "new Claude-edition Codex laps come from codex-review". It checks only the lap being written, so legacy laps stay readable as `--previous`.
- **The shared lock.** The wrapper holds the exclusive non-blocking `<git common dir>/amc-review-dispatch.lock` for the whole recording. It is the same lock that dispatch, recovery and qualification hold. When the lock is already held, the wrapper fails with "another review dispatch or recording owns this project" and writes nothing.
- **Checks before the intent:**
  - `--out` is `docs/supporting/reviews/<subject>/lap-<lap>.md` for the dispatch's subject and lap. It must not exist, unless this attempt's own recording transaction is incomplete (below).
  - The attempt, found by id under the owner checkout's `docs/supporting/temp/amc-claude/`, is `validated`, and its `meta.json` equals `--meta`.
  - The `dispatch` sha256 matches, and the metadata's `review_scope` equals the dispatch block's.
  - `core.review_admission` runs again and must give the same scope. For a split child, that means the same `review_scope`, and the common source check confirms that the admitted `source_revision` is still current.
  - `--previous` is the dispatch's admitted previous lap.
  - If the admission has changed, recording is refused: the attempt stays `validated`, no lap is used, and the user is asked (a blocker).
  - `--prompt` has the bytes of the attempt's `instructions.md`, which equal the bytes between the packet's instruction markers.
  - The packet's sha256 matches.
  - The reply equals the attempt's reply and the final native turn's agent message.
  - The acknowledgements are exactly `{"received": 1..n}`, in order.
  - The preflight reply is exactly `{"preflight": "ok"}`, the seal recorded the receipt's exact declared set and an empty `thread_environments`, the recheck found complete history and no tool activity, and `reviewer_profile` equals the receipt's.
  - The receipt is still committed, unchanged and binding-equal.
- **The recording transaction.** Each step is persisted to the attempt's `recording.json`, atomically and with fsync, before the next one starts:
  1. **Intent.** It records:
     - the exact arguments: `--out`, `--lap`, `--previous`, `--summary`, `--phase` and `--reviewed`, and the sha256 of `--prompt`, `--reply` and `--meta`;
     - the admission that was checked;
     - the expected lap bytes and sidecar bytes, as sha256 and length.

     The expected lap bytes come from the same common functions `cmd_review` uses: `read_open_findings` of `--previous` (only the owned findings for a split child's first lap), then `open_after_lap` and `render_lap`.
  2. **Lap.** Run `core.cmd_review(args)`. The written lap must then equal the expected bytes, so a change in the common rendering fails closed here and in the suites. State `lap-written`.
  3. **Sidecar.** Write `lap-<n>.meta.json` (the safe metadata, with its `review_scope`) to a temporary file and rename it into place. State `sidecar-written`.
  4. **Attempt.** Mark the attempt `recorded` with the sha256 of the lap and of the sidecar. State `complete`.

  If `cmd_review` refuses before writing, the transaction is marked `aborted`. Nothing is written, and the attempt stays `validated`.
- **Completing an interrupted transaction.** An incomplete transaction is finished, never restarted.
  - The session reruns step 6 of "Review lap" with the arguments in `recording.json`. Any other argument is refused.
  - The admission is not checked again. It was checked at the intent, and an uncommitted lap would fail the common split-history check.
  - Each step is checked against what is on disk:
    - no lap file: run step 2;
    - a lap file equal to the expected bytes: step 2 is done;
    - a lap file that is a strict prefix of the expected bytes: this is the transaction's own torn write, so remove it and run step 2;
    - no sidecar: run step 3. No `recorded` state: run step 4;
    - any other lap content, or a sidecar with other bytes: `recovery-needed`. Nothing is removed, and the user decides.
- **Exactly once.** A `complete` transaction refuses any further recording of its attempt. A lap file that no transaction of this attempt wrote is never adopted.


QUOTED LINES 932-1083
## 12. Review subjects, budgets and the packet gate

### Subjects and lap rules

- **RC2-plan** covers this document.
- **RC2-code** covers the `claude/` changes in the inventory, with the RC2 records as evidence.
- Both subjects:
  - are allowed five completed laps;
  - have Codex as preferred reviewer, in a fresh session per lap, with the RULE-3 usage fallback only;
  - run under the normal measured usage policy;
  - must keep each lap's complete packet within 600,000 bytes, including the 12,000-byte transport reserve, measured on the exact serialization before dispatch. Nothing is claimed to fit before it is measured.
- **Lap accounting.**
  - Only completed laps count.
  - Failed attempts are kept and not counted.
  - Reviewing stops at ready; unused laps are not a target.
  - From lap 3, a lap reviews only the earlier findings and the fix's diff.
  - Extra laps happen only by a recorded owner decision.
  - Splitting a subject needs an owner decision and resets nothing.
- **Existing subjects keep their state; none resets.**
  - RC-code: closed, ready at lap 3 of 5.
  - RC-plan: ready at lap 4 of 5.
  - R0: 11 of 11.
  - R2: 9 of 9.
- **The RC-integration subjects.** `RC-integration/codex` and `RC-integration/claude` stay exactly as the parent declared them. RC2 neither uses them nor declares them again.

### The first-review estimate (`rc2-code-estimate.json`, step 2)

This is the complete first RC2-code packet, estimated before any code. Each measured component is recorded with its bytes and sha256, from `wc -c` and `sha256sum`, together with those commands and their outputs. Allowances are marked as allowances, not measurements.

1. **The framing.** The review instructions and the reply schema, plus the serialization overhead of the work's review driver, measured on the assembled estimate packet with placeholders of the allowance sizes.
2. **The authority:**
   - this plan, complete;
   - the approval record;
   - the RC2-relevant parts of the parent plan, quoted with their revision and line range;
   - `claude-handoff.md`;
   - `claude-protected-wording.diff`.
3. **The native facts:**
   - the `continuity` and `codex_continuity` blocks of the RC1 native validation, complete;
   - `rc2-protocol-observation.json`, complete and measured (173,941 bytes at step 1), with two exceptions:
     - its `o0.file_sha256` map of 470 private schema-file hashes (48,679 bytes compact) is carried only as its `manifest_sha256`, plus the hashes of the files the adapter uses, because the reviewer cannot open those private files;
     - its O0 schema excerpts are counted once, here;
   - `rc2-protocol-observation-2.json` (O2), complete and measured;
   - the RC2 receipt, at its allowance.
4. **The interfaces:**
   - quoted parts of `amc_check.py`: `validate_meta`, `validate_review_session`, `cmd_review`, `render_lap`, `immutable_review_text`, the open-findings readers and the review parser;
   - `review.schema.json`, complete;
   - the O0 app-server schema excerpts: already inside the observation (item 3), not sent again.
5. **Modified files.** The complete current body of each, measured at the pinned base: `claude/CHARTER.md`, `host-claude.md`, `amc_host.py`, `test_usage.py`, `test_host_layer.py`, `claude/GLOSSARY.md` and `claude/AGENTS.md`.
6. **New files, sent once as complete bodies and not again as diff.** Allowances: `amc_codex_rpc.py` ≤ 10,000; `amc_codex_review.py` ≤ 60,000, including the scope binding, the recording transaction, the profile and the declaration seal; `test_codex_review.py` ≤ 78,000, including the profile, seal and tool-activity tests. `probes/observe_app_server.py` is measured.
7. **Net growth of the modified files and records** (table below).
8. **A bound on the modified files' diff:**
   - twice their planned growth;
   - plus the measured bytes of the regions replaced or removed: `codex_lap_meta`, `cmd_codex_meta` and its `register` lines, `_usage_paths`, `select_codex_sessions`, `usage_report`, "Review lap", `CodexMeta`, and line 10 of the addendum;
   - plus 15,000 bytes for hunk headers and context.
9. **Check results:** the suites, plugin validation and the inventory check, ≤ 10,000.
10. **The transport reserve:** 12,000 bytes.

Planned net growth (allowances, not measurements):

| Item | Allowance |
|---|---|
| `claude/CHARTER.md` | the diff's net change, computed mechanically |
| `host-claude.md` | ≤ 8,000, including the profile and declared-tool disclosure |
| `amc_host.py` | ≤ 7,000, net of the `codex-meta` removal, including the isolated-attempt usage selector |
| `test_usage.py` | ≤ 6,000, net of the `CodexMeta` removal, including the mixed-attribution tests |
| `test_host_layer.py` | ≤ 4,000 |
| `claude/GLOSSARY.md` | ≤ 2,000, with **declared tool** |
| `AGENTS.md` | ≤ 3,000 |
| `rc2-native-qualification.json` | ≤ 25,000, including each probe thread's boundary evidence |

The total, including the 12,000 reserve, must be ≤ 600,000. If it is not, stop before any code, and propose either a leaner packet of quoted, attributed excerpts or a split, for the owner to decide. This plan does not claim the packet fits.

### The full-cycle forecast (`rc2-code-forecast.json`, step 2)

This is separate from the estimate, and it is also recorded before any code. Planned values are marked as planned. It is a risk forecast, not a guarantee.

- **Packets per lap.**
  - **L1:** the estimate.
  - **L2:** L1, plus a repair allowance of ≤ 30,000 bytes of code and tests per cycle, plus ≤ 15,000 for the lap-1 findings and responses, plus ≤ 10,000 for refreshed checks and receipt.
  - **L3–L5:** RULE-12's findings-and-fix scope at its worst case: every earlier finding, the complete fix diff and the complete current bodies of the files those fixes touch, plus the cumulative repair allowances.
- **Headroom and risk.** For each lap, headroom is 600,000 minus the projected total including the reserve.
  - Risk is LOW at ≥ 60,000, MEDIUM at 20,000–59,999, and HIGH below 20,000 or when the projection is over.
  - For a HIGH lap, a concrete split proposal is prepared before coding, for an owner decision only. For example: `RC2-code/transport`, the two new modules and their tests; and `RC2-code/host`, the host file, `amc_host.py`, the addendum, the glossary, `AGENTS.md` and the host tests.
  - Nothing is split without that decision.
- **Usage.**
  - Each review cycle needs one lap call plus the N1–N7 requalification calls: about 13 Codex threads.
  - Before any code, O2 uses 1 thread, once.
  - The forecast multiplies these by `default_lap_pct` (1% per call, a planning value, not a measurement) and compares the result with `codex_weekly_max` and `save_reserve_pct`.
  - When the weekly window cannot admit a cycle, the gate stops and the work is saved. Normal policy applies: there is no quota reset.
- **Other recorded risks:**
  - protocol drift between CLI releases, which forces requalification;
  - context limits on dense evidence;
  - usage taken by the remaining RC2-plan laps;
  - a binding change that brings declarations back, which the seal catches before evidence;
  - the profile's model becoming unavailable to the account, which stops review rather than switching model;
  - an O2 failure of option B's seal or recheck, which stops RC2 before any code (§10);
  - the residual risk option B accepts: a declared tool could read out-of-packet content before detection rejects the thread (§3.3);
  - the 500,000 request, which rests on one small observation and on a catalog cached by client 0.169.0 (872,000 maximum, 95% effective). Any other effective window stops review rather than adapting;
  - the estimate's fit: a rough, unmeasured tally of the estimate items above lands near or above 600,000 bytes. Step 2 measures it, and a result that does not fit triggers the existing leaner-packet or split decision.

  None of these raises the ceiling or adds laps.

### Gate rules

- **Entry.** Before any code, the estimate must fit and the forecast must be recorded.
- **Before each repair,** measure the complete next packet again, with all current findings and the planned fix growth, and update the forecast.
- **Before each dispatch,** measure the exact complete serialization. That is the admission gate.
- **Overrun.** Any overrun stops the work. Required context is never trimmed, laps are never added, and the ceiling is never raised.

## 13. Ownership

- **Claude** writes the RC2 plan, code, tests and records, and applies every fix.
- **Codex**
  - reviews read-only and never edits `claude/`;
  - owns the RC1 bytes;
  - receives any RC1 or common defect through `rc3-handoff.md`, to be resolved under RC-integration with every suite;
  - owns the audit of its own fresh Codex route against B1 (§14, RC3 needs).
- **The maintainer**
  - approves this plan;
  - owns the charter and the addenda;
  - decides splits, extra laps and acceptance.
- **RC2 itself** makes no edit to `common/` or `codex/`.

## 14. Completion

### RC2-plan settles when

- an independent review reaches ready, or every finding is resolved or accepted under RULE-12, within 5 laps; and
- the maintainer approves this exact plan by digest.

### RC2-code settles when

- only the inventory has changed;
- the addendum matches the approved diff;
- the three suites pass separately at the candidate;
- `claude plugin validate` and `claude --plugin-dir claude plugin details amc` are unchanged (8 skills, 5 agents);
- `rc2-native-qualification.json` shows `PASS` for N1–N7 at the exact candidate sources and binding;
- an independent review reaches ready within 5 laps, with no open or unaccepted finding and no follow-up due;
- the closeout records are committed.

### RC2 as a whole

RC2 settles when both subjects have settled.

- **It claims,** only if O2's boundary and N1–N7 pass, that the Claude edition's fresh Codex app-server route is qualified at the recorded binding. That covers:
  - the parent's explicit start controls;
  - the fixed reviewer profile;
  - a thread whose exact declared tool set and empty environment selection are observed by every qualification thread and re-sealed by every dispatch before evidence, with any tool activity failing the attempt, and a verdict accepted only after a bounded recheck of every dispatched turn's complete, durable history.

  Continuation is unavailable in this edition. If the boundary fails, RC2 claims nothing beyond its recorded observations.
- **It does not claim:** Codex continuation, cross-host qualification, landing, release readiness or owner acceptance. Nor a tool-free thread, nor that detecting tool activity prevents access or proves that no out-of-packet access happened before a rejection, nor that any RC1 Codex-edition qualification or the Astra observation covers this route, nor that 475,000 is the backend's maximum capacity.


QUOTED LINES 1114-1135
### Ordering

No P3–P7 implementation starts until RC1, RC2 and RC3 have all settled.

## 15. Not in RC2, and not authorized

- Codex continuation in this edition, in any form, including a disabled stub.
- A Claude same-vendor reviewer route, fresh or continued.
- Changes to `common/`, `codex/`, settings or defaults.
- Any resume path (`thread/resume`, `codex exec resume`, `--last` or a saved thread id), or reuse of a thread.
- Importing, naming or copying Codex-edition runtime.
- Automatic requalification, automatic retry, or importing an unpersisted reply.
- A full RULE-30 release review.
- Any work-record continuation driver.
- P3–P7.
- Writing the user's Codex configuration, an automatic or fallback reviewer model, or lowering a reserve to fit a window.
- Calling a declared tool, in a review or in a probe.
- Treating a declaration as removed without observing it, or inferring a tool's safety from its description.
- Counting detection of tool activity as prevention.
- Provoking a native tool call or a server request.
- Installation, push, merge, publication, API keys and quota resets.

END OF ATTRIBUTED CONTEXT
