---
type: log
summary: Claude's RC3 handoff after RC2 settled. It covers the Claude edition's settled facts, the accepted-record guarantee, every section-14 RC3 requirement with its owner and evidence, an updated RC2 status for the RC3 execution map, the B1 audit inventory and the entry rules. RC3 is not executed here.
---

# RC3 handoff from the Claude edition

**Sources.**
- The RC3 needs come from §14 of [`astra-model-amendment/lap-7/candidate.md`](astra-model-amendment/lap-7/candidate.md) (`b6ee785a…`) and from the parent plan's RC3 and subject rules ([`codex-usage-feedback/reviewer-continuity/plan.md`](../codex-usage-feedback/reviewer-continuity/plan.md), `c11274f8…`).
- The coverage map is Codex's [`rc3-execution-map.md`](../codex-usage-feedback/resumption-2026-11-15/rc3-execution-map.md) (`7de73994…`), reused here. The section after next replaces its historical RC2 status.

**What this is not.** It adds no subject, allowance, approval requirement or authority, and it runs no test, probe or review. Everything listed is already authorized RC3 scope.

## Entry

- **RC1 and RC2 are on one branch.**
  - RC2 settled at the trees below. See [rc2-review-closeout.md](rc2-review-closeout.md) and [rc2-review-validation.json](rc2-review-validation.json).
  - RC1's reviewed `99b251fa` and tested `20f9e976` sources are both ancestors of the settled HEAD, on `codex/deliverable-plan`.
  - RC3 still pins the actual joint source and revalidates every reused binding. Common and package identity changed after RC1.
- **Integration subjects.** These keep their original five-lap caps, separate counts and normal RULE-3 selection, and both verdicts are required:
  - `RC-integration/codex` reviews Codex-authored bytes; preferred reviewer Claude.
  - `RC-integration/claude` reviews Claude-authored bytes; preferred reviewer Codex.

  Nothing from RC2-code is borrowed or reset. The unused RC2 host lap does not transfer.
- **Before RC3 coding, root measures** each subject's complete first-review packet and full-cycle forecast. Then it measures the exact complete serialization before each dispatch, and remeasures before each repair.
  - This is deterministic preparation, not a new sizing-review loop.
  - The ceiling stays 600,000 bytes complete, including the 12,000 transport reserve. There is no truncation, silent partition or larger cap.
- **Gates.** All three suites run separately before implementation review. P3–P7 wait until RC1, RC2 and RC3 settle.

## RC2 status at handoff

This supersedes the map's RC2 lines. Those were written at the pre-correction `8d0fbf55`, while RC2 was pending.

| Map item | Now |
|---|---|
| RC2-code allocation | Settled by effective readiness. Transport used 2 of 2: raw **not ready**, effective ready, L1-3 policy-deferred. Host used 1 of 2: ready, with 1 unused lap that is not needed. Docs used 1 of 1: ready, L1-1 deferred. |
| Settled source | Trees `claude 4607151d`, `common 97dcadb6`, `codex 0da4ea15`. Product commits `632c9c9f`, `8d0fbf55`, `42fdc224`, `f08d6db7`, `6898c6bd`; settlement verified at `8993f036` and committed in `297df062`. |
| Baseline tests | 488 (common 128, claude 105, codex 255) at `f08d6db7`, not the earlier 483. Only `claude/AGENTS.md` changed afterwards, and no test reads it. |
| Claude test details | Final `claude/tests/test_codex_review.py` is `47c1fef7…`. `Compatibility`, `Lock`, `Recovery`, `Recording` and `Activity` are unchanged in purpose. Since the map was written, three tests were added: CRLF to recording, shutdown-time activity, and resumed-transaction checks. They are now settled for reuse. |
| Native qualification | [`rc2-native-qualification.json`](rc2-native-qualification.json) (`23764b07…`): N1–N7 PASS at `f08d6db7`, codex-cli 0.167.2, 12 threads. It binds the modules `c9a0b4ee…` and `d9e0e252…`. Earlier attempts are historical, not current failures. |
| Deliverables | `rc2-native-qualification.json` and this handoff are delivered. |

## What the Claude edition hands over

- **The route.** `codex-review` starts one fresh `codex app-server` thread per attempt, with transport id `claude-app-server-v1`.
  - The profile is fixed: `gpt-6-astra` at `xhigh`, 500,000 requested and 475,000 effective, and reserves of 128,000 output, 64,000 host and 64,000 safety.
  - Each thread runs in an empty reviewer directory outside every Git checkout, with a read-only sandbox, no network, approval `never`, `environments: []`, MCP servers disabled and 15 features off.
  - Evidence goes as acknowledgement chunks, then one final turn. No thread is ever resumed.
- **No continuation.** The Claude edition has no continuation code. Its laps carry no `review_session` block. Unavailable continuation never blocks a fresh review, and a failed attempt uses no lap.
  - **Codex continuation is unavailable in both editions.** Do not infer it from the Codex edition's qualified Claude-provider continuation, which is a different route.
- **The sidecar** (`lap-<n>.meta.json`).
  - **Keys:** `admission`, `bundle_hash`, `cli_version`, `continuation` (`{state: unavailable, reason}`), `dispatch`, `dispatch_sha256`, `effort`, `model`, `native` (which includes `guarantee: accepted-record`, `declared_tools`, `rollout_sha256` and per-turn counters), `provider: codex`, `qualification`, `review_scope`, `reviewer_profile`, `revisions`, `route: fresh`, `session_id` and `transport`.
  - **Never present:** an absolute path, `review_session` or `selection`.
  - **Real samples.** Four real samples exist in the private, synthetic requalification fixture (committed there at `aa64478`, `~/.local/share/amc/rc2-native-qualification-after-transport-repair/fixture`): `rc2-synthetic` lap 1 `395f5592…` and lap 2 `8707af5c…`, `rc2-n4-controlled` lap 1 `a733a13a…`, and `rc2-n5-recovery` lap 1 `a2848399…`. RC3 may consult them, but builds its own fixtures at its own binding.
- **Recording.** `review` through the Claude host, `cmd_review_bound`, records only this edition's own Codex laps, as one transaction under the shared lock: lap, sidecar, then `recorded`.
  - It refuses Codex-provider metadata without `transport: claude-app-server-v1`.
  - Metadata from any other provider passes to the common `review` unchanged.
  - A Codex-edition lap is recorded through the Codex host's own registration.
- **Lock and recovery.**
  - Dispatch, recovery, qualification and recording all take `fcntl.flock(LOCK_EX | LOCK_NB)` on `<git common dir>/amc-review-dispatch.lock`. Claude opens it `O_RDWR | O_CREAT`, mode 0600.
  - Read-only inspection of the current trees shows that Codex's dispatch, session, budget and preflight paths name the same file with the same `flock` call, opened in append mode. That is static similarity, not cross-process evidence.
  - Recovery (`inspect`):
    - a live recorded process group prints `running`;
    - a validated attempt or an incomplete recording prints `import`, with no model call;
    - a dead attempt with a persisted final turn is validated once;
    - otherwise the attempt becomes `replaceable` or `recovery-needed`.
- **Usage.** The Claude host's reader counts verified isolated attempt threads and legacy in-project sessions. N7 counted 4 lap threads and 8 unattributed threads, each once, in one edition.

## The Claude edition's guarantee

The guarantee is the **accepted-record guarantee** (option B, §3.3). No cross-host case may assume a tool-free Claude-edition thread.

**What happens.**
- At codex-cli 0.167.2, every thread still declares 10 native tools (`f6aebfc1…`):
  - `collaboration.` followup_task, interrupt_agent, list_agents, send_message, spawn_agent and wait_agent;
  - `functions.` exec, request_user_input, request_user_input_async and wait.
- No start control removes them.
- The seal binds that set before any evidence.
- Attempted or executed tool activity fails the attempt: any item other than `userMessage`, `agentMessage` or `reasoning`, any tool-call record, or any server request, refused or answered.
- A verdict is accepted only after two checks:
  - a bounded recheck of complete durable history;
  - after shutdown, the complete protocol log and unchanged rollout bytes.

**The limit.** This is detection after the event. It is not containment, and it does not prove that a rejected thread lacked access.

## Section 14 requirements and their coverage

Each case uses isolated synthetic projects, the real common CLI with each edition's host root, and no live-project migration. Native evidence is required only for routes actually claimed, at their own binding. Mocked success is never native qualification. Each vendor extends its own approved files; neither copies the other's code.

| # | Requirement (§14) | What RC3 must show | Starting point | Owner |
|---|---|---|---|---|
| 1 | Both host orders through the common `review` | In one subject, Claude-edition fresh laps and Codex-edition chain laps, in both orders. Each recorded through its own host. Findings carried, lap sequence and metadata pairs correct, no duplicate result. | Claude `Compatibility.test_mixed_subjects_and_continued_metadata`; the common chain test; Codex `ProductionSession` | Each vendor, its own host side |
| 2 | Foreign lap breaks a continuation chain | A Codex `continued` lap after a Claude-edition lap is rejected, and the next real dispatch is a full `baseline`, with the latest findings and an unchanged lap budget. | Claude laps carry no `review_session` block, so the chain cannot pass through them. Codex reader/session code. | Codex |
| 3 | Unavailable continuation | In the Claude edition it neither blocks a fresh review nor uses a lap. | Already true by design, since there is no continuation code and a failed attempt uses no lap. RC3 asserts it in the mixed subject. | Claude |
| 4 | Legacy missing sidecar | A legacy standalone prior lap without `.meta.json`, kept unchanged: each host's next fresh review stays possible without spending a lap on a refusal. Continuation is diagnosed as unavailable, and no provenance is invented or backfilled. | Claude records a fresh lap after such a lap, but its continued-after-legacy refusal is asserted only as `assertRaises(Exception)`, so RC3 defines the expected diagnostic. For every lap after the first, Codex `Session.packet()` calls `verify_lap` and then reads the previous `.meta.json` with no missing-file branch (`codex/scripts/amc_review_session.py:282-284` at `0da4ea15`). | Codex fix; Claude asserts its side |
| 5 | Codex reads real Claude-edition sidecars | Codex previous-lap verification and next-baseline evidence accept the keys above as legitimate host metadata, and reject a changed sidecar, record hash or subject. | `codex/scripts/amc_review.py::verify_lap`, `amc_review_session.py::packet`; the samples above. Claude sidecars have no top-level `inputs`. They record delivered inputs under `dispatch.inputs` as `{path: "<source>:<relative path>", source, revision, sha256, bytes}`. `packet()` reads `previous_meta.get('inputs', [])`, so over a Claude-edition previous lap its delivered-context check sees an empty set. RC3 settles the intended reading. | Codex |
| 6 | Shared dispatch lock and recovery | Hold the lock in one edition and attempt dispatch, qualification and recording in the other, in both directions: each is refused before any send or write. After an owned interruption, exactly one lap and sidecar, and no accidental resend. | The same path and primitive on both sides; Claude `Lock` and `Recovery` | Both |
| 7 | Mixed usage | Both usage readers over the mixed fixtures, twice and after recovery. Accepted, interrupted and qualification threads keep their categories, each counted once. | Claude `IsolatedAttribution.test_mixed_legacy_and_isolated_threads`, RC2 N7; Codex session usage tests | Both |
| 8 | Packaged Codex execution | Build with `python3 -I -B codex/scripts/amc_package.py --out <isolated>`. Run the review, session and recovery paths without the source checkout on any import path. Every loaded AMC module stays inside the package. Revalidate the package's actual receipt binding. | Codex `Bundle` tests. No installation. | Codex |
| 9 | B1: declaration observation and retained-lap audit | See below. | `native-entry-amendment/saved-route-tool-audit.json` (`b57c649c…`, RC2-plan lap 3: 10 declared tools, no invocation recorded) | Codex |
| 10 | Replacement segments and provider switches | As the parent plan requires. | Codex `ProductionSession` | Codex |

This table is a coverage map. It is not a finding that every boundary listed is broken.

## B1: finite observation and retained-lap activity audit (Codex-owned)

1. **Why.** The Codex edition's fresh Codex route uses the same features and start controls, and its RC1 qualification records no check of the rollout's tool-declaration record.
2. **Observe.** At the settled Codex-edition binding, run one finite synthetic declaration observation with the real controls. Record:
   - the CLI, model and effort, and the source, package and profile binding;
   - the isolation metadata;
   - the declaration names and hashes, and the activity counts.

   Provoke no tool use. Take no sample as proof of containment. State the isolation claim from what is observed.
3. **Inventory.** The starting index, which still has to be reconciled against every ledger:
   - **13 laps under `claude-reviewer-continuity/reviews/`:** RC2-plan 1–7 and RC2-sizing-plan 1–6.
   - **4 new RC2-code laps, all Codex fresh route at `gpt-6.1-sol`/`xhigh`:**
     - transport 1, `01a1df7c-a714-7640-9cf3-d2f77fff7b50`;
     - transport 2, `01a1dfb8-7e86-7113-9fe9-62bef2377699`;
     - host 1, `01a1dfc3-367f-7272-ba5d-5e59a1b1e29c`;
     - docs 1, `01a1dfc7-4e16-7da2-a238-88b85bdafaf4`.
   - **16 laps under `codex-usage-feedback/reviews/`:** RF-plan 1–2, RF-code 1–3, R0 8–11, R1 1–4 and R2-A 1–3.
   - **Out of scope:** the review-readiness policy laps, which used the Claude provider; the Claude edition's own N1–N7 threads, which were validated by its own recheck; and the O1/O2 observation threads.
4. **Audit.** For each covered thread, read its retained native events and rollout for attempted or executed activity:
   - any item other than `userMessage`, `agentMessage` or `reasoning`;
   - any tool-call record;
   - any server request, refused or answered.

   Note that `amc_rpc.AppServer.pump()` routes server requests apart from the notification handler. Bind each observation to file hashes, per evidence channel.
5. **Outcomes.**
   - Evidenced activity in a lap's thread reopens that verdict, recorded beside the preserved original.
   - Declarations alone never reopen a verdict.
   - A missing or ambiguous channel is **unknown**, for the owner. It neither reopens nor clears the verdict, and it starts no rerun.
   - RC1 receipts, laps and validations, and this work's reviews, are never rewritten.
6. **Reasoning stays opaque.** Read only types, methods, item types, declaration names, ids and status fields. Never print or dereference reasoning text, summaries or encrypted content.

## Known RC2 limitations that RC3 inherits

These are recorded only. No fix or review is requested.

- **Transport L1-3.** An extreme local MCP-name inventory can push the initialization-only `thread/start` past the ceiling; preflight still stops before any model turn. Keep fixture MCP inventories ordinary.
- **docs L1-1 and RC2-DOC-1.** AGENTS wording precision. The canonical record's N4 timeline and first-turn counters are the authority.
- **RC2-A1 to RC2-A6**, as triaged.
- **The Claude receipt is binding-specific.** If RC3 changes any Claude bound file, codex-cli, the profile, the protocol schema, the rollout types or the features, Claude reruns N1–N7 before its next integration lap.

**Later authority, not RC3 scope.** The owner-approved lifecycle/Sites charter patch (`dd4b209f…`) is applied by each vendor at its later dependency point. It adds no hosting, publishing, merge or installation authority.

**Not claimed by RC3 or here:** Codex continuation, installation, landing, release or owner acceptance. RC3 can qualify only routes that already have native evidence.
