EXCERPT docs/supporting/claude-reviewer-continuity/astra-model-amendment/lap-7/candidate.md at be5142a1552895bbeb7a49c7e4d69c505e0ee7b1; full source sha256 b6ee785a30eded42e19deea71cc4096d6a8a89ddc37e005c05e70a71cebb737d; 1151 lines. Verbatim quoted lines; original numbering.
QUOTED LINES 1-142
---
type: plan
summary: RC2, the Claude edition's reviewer-continuity adapter - a Claude-owned fresh Codex app-server transport with the parent's explicit start controls and a fixed, explicitly bound reviewer profile; complete evidence by message, sent only after a seal binds the thread's exact observed native tool declarations and confirms no environment, with any tool activity failing closed and a complete recheck before a verdict is accepted; byte and context admission, bound turns, durable recovery and an exact qualification receipt; continuation reported unavailable; the approved addendum wording, tests, native qualification and review gates.
status: draft
---

# RC2: the Claude edition's reviewer-continuity adapter

Draft dated 2026-11-14. Claude is the author, because this edition is Claude-owned work (RULE-37). This plan is **not approved**. It goes first to an independent fresh Codex review (RC2-plan) and then to the maintainer. No source changes until both gates pass. Codex never edits `claude/`. Claude does the implementation.

The parent plan is approved: `docs/supporting/codex-usage-feedback/reviewer-continuity/plan.md` (sha256 `c11274f855a0c5a11d5e09f07aff25d8f73806918596b13854685e208e114cb3`). It comes with `claude-handoff.md` (`9f31c581c958d8586cbfd070025838b0b88eaa1a45d2a6b89d2e49c6eb9d3658`) and `claude-protected-wording.diff` (`75441e90e5a0d4e4a6edcfc6e709bdd4b44fb740c9c3fd20bd15f98c990560bc`). That work's `approval.json` binds all three by digest.

## 1. Context

- **What the owner asked for (§2).** One independent reviewer, kept across correction laps. The approved parent plan splits the work into four parts, in this order:
  - RC1: the shared contract and the Codex edition.
  - RC2: the Claude-owned adoption (this plan).
  - RC3: cross-host qualification.
  - P3–P7: only after RC1–RC3 settle.
- **RC1 is independently ready.** The evidence is in `rc1-review-validation.json`:
  - RC-code was ready at lap 3 of 5, reviewed source `99b251fa`.
  - All 430 tests across the three suites passed at `20f9e976`.
  - Codex cannot edit `claude/`, so this pass also shows the current Claude suite already passes against RC1's common changes.
- **Native limits.** These come from `rc1-native-validation.json`, candidate `20f9e976`.
  - **Claude continuation is qualified**, with these details:
    - provider `claude`, model `claude-opus-5-5` at `xhigh`;
    - Claude Code 2.1.325, protocol 1, Codex-edition package `4dbbee7b…`;
    - checks passed: production-baseline, process-restart, complete-fix-delta, history-chain, effective-controls, cached-context-upper-bound, multiple-request-accounting, duplicate-result, canonical-record;
    - evidence: two turns of one synthetic session.

    This qualifies only the Codex edition's Claude-reviewer adapter. It is engineering evidence, not a review and not owner acceptance.
  - **Codex continuation is unavailable** on codex-cli 0.167.2:
    - `ThreadStartParams` accepts `dynamicTools`, `selectedCapabilityRoots` and `allowProviderModelFallback`.
    - `ThreadResumeParams` cannot set any of them.
    - Neither `ThreadReadResponse` nor `ThreadResumeResponse` has a typed field that proves their retained values.

    No supported API proves `dynamicTools=[]`, `selectedCapabilityRoots=[]` or `allowProviderModelFallback=false` after a resume. This plan invents none.
  - **Fresh Claude and Codex routes are qualified**, but only for the Codex edition's own adapters and package binding (`4dbbee7b…`; codex-cli 0.167.2; `gpt-6.1-sol` at `xhigh`; window 475,000; aggregate ceiling 600,000). That qualifies neither the Claude edition's legacy `codex exec` lap nor any new Claude adapter. The Codex adapter sources supplied with RC2-plan lap 1 are a protocol and interface reference only. RC2 qualifies its own transport (§6.9, §10).
- **What the Claude edition does today.**
  - `claude/reference/host-claude.md` → "Review lap" runs one fresh `codex exec --json -s read-only …` per lap.
  - In `claude/scripts/amc_host.py`, `codex_lap_meta` takes model and effort with `setdefault` from the *first* `turn_context` record. That is "first wins": the first turn's values label the lap even if later turns differ. The handoff forbids this for later turns.
  - `claude/tests/test_usage.py` → `CodexMeta.test_reads_the_turn_context` locks in that first-wins behaviour.
  - Laps carry no `review_session` block and no `.meta.json` sidecar. The common `review` command validates them as legacy standalone records.
  - `host-claude.md` has no Claude-reviewer route and no fallback route.
  - The exec lap runs with `-C <dir>` in the project or brief worktree. It is read-only but can read the checkout, and it uses the user's Codex defaults. It sets no MCP, feature, `dynamicTools`, `selectedCapabilityRoots` or `allowProviderModelFallback` control, binds no per-turn identities and admits no context.
- **What follows for this edition.** Its preferred reviewer is Codex, and it has no Claude-reviewer route, so no continuation can be qualified here. The parent still requires the fresh Codex session to start with explicit controls (read-only sandbox, network disabled, approval never, no MCP, `dynamicTools=[]`, `selectedCapabilityRoots=[]`, `allowProviderModelFallback=false` and the configured feature exclusions) and to use a separately qualified fresh session where continuation cannot be proved. Keeping the legacy exec surface cannot waive that. RC2 therefore replaces the exec lap with a Claude-owned fresh app-server transport. It sets and natively verifies those controls and a fixed reviewer profile, delivers complete evidence by message only after sealing the thread's exact declared tool set, fails any tool activity closed, accepts a verdict only after a complete native recheck, admits every native request against bytes, context and usage, binds every acknowledgement and the final turn, recovers without duplicate calls or laps, and checks its exact qualification before sending evidence. Continuation is reported unavailable.
- **Revisions.** The first revision corrected the six blocking findings of RC2-plan lap 1 (L1-1 to L1-6), and lap 2 resolved all six. This revision corrects lap 2's four blocking findings:
  - L2-1, the transport reserve kept across cumulative requests: §6.4;
  - L2-2, the admitted review scope bound before dispatch and at recording: §6.5–§6.7;
  - L2-3, usage attribution of isolated reviewer threads: §6.11;
  - L2-4, the durable recording transaction under the shared lock: §6.7, §6.8.

  Laps 1 and 2 are kept under `reviews/rc2-plan-lap-1/` and `reviews/rc2-plan-lap-2/`. RC2-plan had used 2 of its 5 laps at that revision.
- **Step-1 correction.** Lap 3 found that revision ready, at 3 of 5 laps with all 10 findings resolved (`reviews/rc2-plan-lap-3/`). The maintainer then authorized its digest `cb678794…` (`approval.json`). Steps 0 and 1 ran: `rc2-entry-validation.json` and `rc2-protocol-observation.json`, signed at `f90943fa`. Step 0 passed, with 430 tests. Step 1 hit §10's stop rule three times, and this correction answers each:
  - **B1.** The thread declared 10 native tools that no start control removed: §3.3, §6.3, §6.5, §6.9, §7, §10, §14.
  - **B2.** The inherited model `gpt-6-astra` reports a window of 258,400, which leaves 2,400 tokens under the 256,000 reserves: §3.8, §6.4, §6.5, §6.9, §8.
  - **C1.** No generated config schema exists; the feature set's source is native: §6.5 step 5.

  The correction is reviewed in RC2-plan's remaining laps, 4 and 5, under RULE-12's scope from lap 3: B1, B2 and C1 and this correction's diff. Nothing resets. It needs the maintainer's approval of its own new digest; the approval of `cb678794…` does not cover it. Continuation stays unavailable.
- **Lap-4 repair.** Lap 4 (`reviews/rc2-plan-lap-4/`) was not ready, with six blocking findings. This revision corrects five of them:
  - L4-1: a sampled tool call cannot prove containment, and detecting a call afterwards does not prevent access. The sampled probe O3 is removed. The route qualifies only on an enforced boundary: a thread that declares no native tool, observed at the exact binding. Otherwise the route stays unqualified (§3.3, §6.5, §7, §10).
  - L4-2: O3's unbounded calls and child threads go with it, and so does Q0. No RC2 probe provokes a native tool call (§6.9, §10, §12).
  - L4-3: every receipt binds the boundary as its own qualification threads observed it, and every dispatch re-proves it before evidence (§6.9).
  - L4-4: each model, effort, provider and window fact is checked only at a source that exposes it (§3.8, §6.5).
  - L4-6: the RC3 audit covers attempted and executed tool activity, refused server requests included (§14).

  L4-5 concerns the work's review driver, which Codex owns; Codex supplies its repair and verification to lap 5. Lap 5 is RC2-plan's last. A blocking finding still open after it goes to the user as one plain question (RULE-12).
- **Model amendment.** Lap 5 found that revision ready at 5 of 5 (`reviews/rc2-plan-lap-5/`); its digest is still unapproved. The owner then answered "Agreed" to Astra at `xhigh` with a larger review window, keeping Sol only as an explicitly chosen alternative (`astra-model-amendment/`). One synthetic thread at codex-cli 0.167.2 ran through the Codex-edition adapter, as work evidence only (`astra-model-amendment/observation.json`). It observed:
  - `config/read` echoing the process-only `model_context_window=500000`, `thread/start` showing `gpt-6-astra` at `xhigh`, and every turn's counter window at 475,000;
  - the staged flow admitted under the unchanged reserves, with both fixture defects found;
  - `environments: []` echoed as `[]`, yet all 10 tools still declared in the rollout, with no tool item and the global configuration unchanged.

  It is a small observation, not a maximum-context test, and it qualifies nothing here. The model change does not touch the boundary, which stays unavailable at this binding (§3.3, §10). This amendment changes the profile (§3.8) and records that block. RC2-plan has no lap left, so reviewing it needs a recorded owner decision (§16).
- **Boundary option B.** By a separate, exact owner authorization (§16), option B replaces the no-declaration boundary with an accepted-record guarantee (§3.3). It deliberately changes the earlier guarantee and is not claimed equivalent. Detection protects accepted reviews, but it does not prove that no out-of-packet access happened before a rejection.
- **L6-1 repair.** Before accepting a verdict, the final recheck now waits, for a fixed bound, for the final `task_complete` and for every dispatched turn's complete history (§6.5 step 11, §6.8, §6.9, §9, §10).

## 2. Interview and authority

### The owner's words

Verbatim, from `docs/supporting/codex-usage-feedback/reviewer-continuity/interview.md`, 2026-11-13.

User:

> I'm confused as to why the size keeps growing

User:

> Is there a way to keep a reviewer sub agent alive until it returns ready? That way we only ask it to review the diff which should alleviate my concerns, right?

Between those two messages, the assistant gave an explanation of the size growth. The parent record keeps it only as context.

### The assistant's reply

As recorded there. The parent notes that it keeps the prose and list wording but leaves out emphasis and citation links.

> Yes—we can reuse the same independent reviewer across review laps. Both Claude and
> Codex support resuming a saved session, so the process needn’t stay running continuously.
>
> I’d recommend this workflow:
>
> 1. First review: give a fresh reviewer the relevant baseline, requirements and complete change.
> 2. Follow-up reviews: send that reviewer the exact diff since its last review, responses to its findings, new test results and any necessary additional context.
> 3. Finish: stop when ready, or when the agreed review/context limit is reached. Record each lap separately.
>
> The reviewer stays independent because it never writes the implementation. Independence
> does not inherently require forgetting its previous review.
>
> The caveat is that a small follow-up message does not mean a small total context. The
> original evidence and subsequent conversation still count toward the model’s context
> window. Cached history also occupies that window. This would reduce repeated packet
> construction, but wouldn’t by itself eliminate context overflow or guarantee quota savings.
>
> AMC currently enforces fresh reviewer sessions, so this requires changing its review
> rule and adapters. My recommendation is one fresh reviewer per subject, retained across
> correction laps, combined with leaner evidence selection. That addresses the underlying
> problem more directly than another ceiling increase.

User:

> Let's do that

### What has been established since

- **The earlier statement was general.** The sentence "Both Claude and Codex support resuming a saved session" was a general statement about the CLIs, made before any qualification.
- **What the measurements show.** Both CLIs have a resume command. Only Claude continuation has qualified, and only through the Codex edition's adapter at the versions in §1.
- **Codex resume is not qualified for either edition.** It cannot prove the three controls above.
- **The owner's request is not met in this edition.** Here the reviewer is Codex, so "keep a reviewer sub agent alive until it returns ready" is not delivered by RC2. Every lap stays a fresh Codex session.
- **What partly addresses the owner's concern.** RULE-12 already narrows later laps: from lap 3, a lap reviews only the earlier findings and the fix's diff.
- **Nothing else is inferred.** No 672,000-byte work ceiling or other owner answer is read into these messages.

### Authority

- **Parent approval.** The owner's answer was **"Approved"**. It is recorded in `approval.json`:
  - question sha256 `4ecb15216d3c566453bf8754751b1a1768ba1e69f3978f488a19068b19f8b2ee`; the question text is not supplied here;
  - interpreted scope "Approve full plan and exact changes (Recommended)";
  - reviewed source `24f53fc4`;
  - adoption: "Common/Codex protected wording is authorized for RC1 after P2 settlement; Claude-owned wording remains for Claude under RC2.";
  - limits: "Normal measured usage; existing 600000 complete-packet ceiling including12000 reserve; no additional R0/R2 laps. No installation, push, publication or merge."
- **The Claude addendum wording.** The patch is the approved `claude-protected-wording.diff`, bound by digest. RC2 applies it byte for byte. Any other wording in `claude/CHARTER.md` needs a new explicit maintainer approval.
- **This RC2 authoring request.** The work's orchestrator dispatched it. It is not an owner answer and adds no authority. No owner question was asked while drafting this plan.

QUOTED LINES 170-266
4. **Laps carry no `review_session` block.**
   - The common validator requires chain fields only for `continued` laps.
   - A `baseline` block from this edition would have no consumer.
   - Its digests (`binding_sha256`, `history_sha256`, `checkpoint_sha256`, `repository_id`) get their meaning from Codex-owned RC1 runtime, which this edition must not import.
   - Legacy standalone metadata stays valid (parent: "common adoption does not retroactively require identity fields the current host cannot emit").
5. **The approved addendum wording is applied exactly.** It already says "Unavailable continuation retains the qualified fresh-review route; existing standalone metadata remains valid".
6. **No Claude same-vendor reviewer route is added.** That would be a new offering outside the handoff. §6.10 documents existing behaviour when the Codex usage gate stops a lap.
7. **Independent implementation.** Claude writes the transport in `claude/scripts/`, with Python's standard library only (RULE-21).
   - The Codex-edition sources supplied with lap 1 (`amc_review_codex.py`, `amc_rpc.py`, `amc_review.py`, `amc_review_budget.py`, `amc_review_session.py`, `amc_evidence.py`) are a protocol and interface reference only. They are never imported, named by path or copied.
   - Native method and field names come from the CLI's generated app-server schema, whose hash the receipt binds. Rollout record names (`session_meta`, `turn_context`, `additional_tools` and the others in §6.5 step 9) are not in that schema. They come from step 1's observation, and the receipt binds them too.
   - The RC1 qualification of those sources qualifies nothing here.
8. **A fixed reviewer profile; settings stay unchanged.**
   - **The profile** is a code constant in `amc_codex_review.py`:
     - model `gpt-6-astra`, effort `xhigh`, provider `openai`;
     - a requested window `model_context_window=500000`, passed only as a process-local `-c` flag and never written to a configuration file, and an expected effective window of 475,000;
     - reserves: output 128,000, host 64,000 and safety 64,000.
   - **Set on every launch, thread and turn** (§6.5 steps 5–10). Each value is checked only at a native source that exposes it; no source is asked for a value it does not carry.
     - **Model.**
       - Before `thread/start`: `config/read`'s `model` (from the session flag), and `model/list`.
       - Before the preflight: the `thread/start` response's `model`.
       - After each turn, before the next request: that turn's rollout `turn_context.model`.
     - **Effort.** At the same points:
       - `config/read`'s `model_reasoning_effort`, and the model's `supportedReasoningEfforts` in `model/list`;
       - the response's `reasoningEffort`;
       - each turn's `turn_context.effort`.
     - **Provider.**
       - Before the preflight: the response's `modelProvider`.
       - At the seal: the rollout's `session_meta.model_provider`.
     - **Requested window.** Before `thread/start`: `config/read`'s `model_context_window`, which must be 500,000, from the session flag. It shows the request only.
     - **Effective window.** Only the `modelContextWindow` of each `thread/tokenUsage/updated` bound to this thread and turn, checked after that turn and before the next request. It must be 475,000. The preflight's update gives the first reading, before any evidence. Counters show what this client reports for the thread, not the backend's maximum capacity.
     - **Not used as checks,** because they do not carry the value:
       - `model/list` and `thread/start` for the window;
       - counters for model or effort;
       - `config/read`'s `model_provider`, null at O1, and its `model_context_window` for the effective window;
       - `thread.model` and `thread.reasoningEffort`, which the schema calls "not per-turn execution telemetry".
     - Every `turn/start` sends the profile's `model` and `effort`. A `model/rerouted` notification fails the attempt.
     - The transport never switches model, never falls back and never lowers a reserve.
     - **Compaction.** How the larger window interacts with automatic compaction is unobserved. The plan sets no compaction control and assumes no threshold. Any compaction item or notification fails the attempt (§6.5 step 10).
   - **A departure from the exec lap,** which inherited the user's Codex model and effort.
     - Step 1 resolved the user's configuration to `gpt-6-astra` at `xhigh` with a window of 258,400. That left W − 256,000 = 2,400 tokens, so a 581-byte synthetic packet failed before its second turn (B2).
     - The profile keeps that model and effort, but sets them itself, with the process-local 500,000 request. That was observed as an effective 475,000, which leaves 219,000. A change to `~/.codex/config.toml` does not change the reviewer.
     - The host file and every lap's metadata state the profile, and that it does not come from `~/.codex/config.toml`.
     - That file is read, never written.
   - **Nothing transfers.** The effective window and reserves equal the RC1-qualified Codex-edition profile's (§1), but the model differs. Neither that qualification nor the Astra observation, which used the Codex-edition adapter, transfers. O2 (§10) and this edition's own receipt (§6.9) must observe the values for this transport.
     - If `model/list` lacks the model or effort, the attempt fails before any thread starts and names the reason.
     - If a counter reports another window, the attempt stops before the next request.
   - **Sol is an explicit alternative only.** `gpt-6.1-sol` at `xhigh` is used only after a separate recorded owner choice, with its own reviewed correction and receipt. The transport never switches to it, and no model-selection setting or interface is added.
   - **The addendum.** Step 3 checks that the addendum, once the approved diff is applied, names no other Codex reviewer model. If it does, RC2 stops for the maintainer's decision, because RC2 changes the addendum only by that diff.
   - **No setting changes.** No setting, default or global configuration is added or changed. Reserves, ceilings and chunk size are code constants, not settings.

## 4. Bounded file inventory

| File | RC2 change |
|---|---|
| `claude/CHARTER.md` | Apply `claude-protected-wording.diff` exactly. Nothing else changes, including the date line. |
| `claude/reference/host-claude.md` | Rewrite "Review lap" (§6.1). List the new scripts and subcommands in "Host-specific files". No other section changes. |
| `claude/scripts/amc_codex_rpc.py` (new) | A bounded stdio JSON-RPC client for `codex app-server`, with a PID-gated launch (§6.2). |
| `claude/scripts/amc_codex_review.py` (new) | The reviewer profile, the evidence packet, admission and review scope, the fresh transport with its declaration seal, the dispatch manifest, the recording check and transaction, attempts and recovery, and qualification (§3.8, §6.3–§6.9). |
| `claude/scripts/amc_host.py` | `register` adds `codex-review` and `codex-qualify`, and returns `review` as the wrapper (§6.7). The usage selector also admits verified isolated attempt threads (§6.11). Remove `codex_lap_meta`, `cmd_codex_meta` and `codex-meta`, which only the retired exec lap called. Update the docstring. |
| `claude/tests/test_codex_review.py` (new) | The transport, admission, scope, binding, recovery, recording-transaction, qualification and wrapper tests, against a scripted fake app-server the test writes to a temporary folder (§9). |
| `claude/tests/test_usage.py` | Remove `CodexMeta` together with `codex-meta`. Add the multi-turn and mixed legacy-and-isolated attribution tests (§9). |
| `claude/tests/test_host_layer.py` | Add host-file, addendum, no-resume and no-cross-import assertions (§9). |
| `claude/GLOSSARY.md` | Add **review attempt**, **qualification receipt** and **declared tool** (RULE-14), each citing RULE-3, RULE-12 and RULE-32. |
| `claude/AGENTS.md` | Add a dated "Verified tool facts" entry from the RC2 probes. Mark the `codex-meta` fact retired. Add `claude-reviewer-continuity/` to the records list. |

Records go under `docs/supporting/claude-reviewer-continuity/`:

- this plan;
- `approval.json`;
- `rc2-protocol-observation.json`, `rc2-protocol-observation-2.json` (O2) and `probes/observe_app_server.py`, the work-only observation client (§10);
- `astra-model-amendment/`: the owner's model direction and its synthetic observation (§1);
- `rc2-code-estimate.json` and `rc2-code-forecast.json` (§12);
- `rc2-native-qualification.json`;
- `reviews/rc2-plan-lap-<n>/` and `reviews/rc2-code-lap-<n>/`, each holding `prompt.md`, `reply.json`, `metadata.json` and `review.md`, with failed attempts under `attempts/`;
- `rc2-review-validation.json`;
- `rc2-review-closeout.md`;
- `rc3-handoff.md`.

Scratch paths are recorded as `<review-dir>` or `<probe-dir>`. Native session files stay in native storage and are never committed. No secret is recorded (RULE-17).

In a user's project, the product writes:

- attempt folders under `docs/supporting/temp/amc-claude/codex-review-<id>/`, ignored by the temp folder's own `.gitignore`, which is created as `cmd_temp` creates it;
- qualification receipts at `docs/supporting/review-profiles/claude-edition-codex-<binding sha256>.json`, committed;
- lap sidecars `docs/supporting/reviews/<subject>/lap-<n>.meta.json`, committed with their lap;
- reviewer directories under `~/.local/share/amc/claude-edition-reviewer-cwd/<attempt id>/`, outside every repository, and empty.

Everything else stays unchanged. That includes:

- `common/` and `codex/`;
- `claude/defaults.json`;
- skills, agents and templates;
- `amc_statusline.py`;
- `.claude/settings.json` and `.codex/config.toml`.

Any change outside this inventory needs a reviewed plan correction first.

QUOTED LINES 293-319
### 6.1 Host file, "Review lap"

Rewritten to say the following (RULE-3, RULE-12, RULE-17, RULE-31, RULE-32):

1. **Preflight** is unchanged: `codex --version` and `codex login status`, at the start of every run.
2. **Fresh only.** Continuing a reviewer session is unavailable in this edition, for two reasons. Codex's resume cannot set `dynamicTools`, `selectedCapabilityRoots` or `allowProviderModelFallback`, and its thread read cannot prove their values (checked with codex-cli 0.167.2). And the edition has no qualified continuation adapter. Every lap, retry and replacement is a new thread with the complete evidence for its RULE-12 scope. Every lap runs the fixed reviewer profile, `gpt-6-astra` at `xhigh` with a process-local window request of 500,000 (§3.8). The transport sets it; it does not come from `~/.codex/config.toml`, which is never changed. The thread declares native tools that no control removes. Evidence is sent only after the seal binds that exact set. Any tool activity fails the attempt, and a verdict is kept only after a complete recheck (§6.5). This protects accepted reviews; it does not prove that no out-of-packet access happened before a rejection.
3. **Inputs.**
   - The filled prompt is in `$P`.
   - Every file the prompt refers the reviewer to is named as `--input`: the subject, its inputs, the glossaries and the charter.
   - A change also names its diff, with `--base`, `--head` and one `--path` per brief file.
   - The reviewer may call no tool, and any tool activity fails the attempt, so a file that is not supplied is not reviewed.
   - Denied paths are never named ("Project files").
4. **The usage gate** is unchanged: `<check> budget --codex-laps 1`.
5. **Dispatch**, from the project root: `<check> codex-review --subject <subject> --lap <n> --prompt "$P" --dir <dir> [--input <path>]... [--base <ref> --head <ref> --path <path>...]`. `<dir>` is the project root, or the brief's worktree for a change. It prints one result line:
   - `ok <attempt>`: the attempt folder holds `reply.json`, `meta.json` and `instructions.md`. Record it (step 6).
   - `import <attempt>`: a validated result for this subject and lap whose recording never started or never finished. No model call was made. Record it (step 6). For an unfinished recording, the line also names the attempt's `recording.json`, and step 6 reuses its arguments.
   - `unqualified: <why>`: no app-server was started. Run `<check> budget --codex-laps 7`, then `<check> codex-qualify`. Commit the receipt alone as `<stage>[ phase <N>]: qualify Codex reviewer` (RULE-15), then dispatch again. If `codex-qualify` prints `FAIL boundary: <why>`, no Codex reviewer is admitted. Save the work and stop (RULE-3), telling the user that line.
   - `running <attempt>`: an earlier attempt's processes are still alive. Never start a second one. Tell the user, and dispatch again once it has stopped.
   - `recovery-needed <attempt>: <why>`: ask the user (a blocker) with that line. Never resend.
   - `stop: <why>`: a packet, context or usage limit refused the attempt, before or during dispatch. Nothing is recorded and no lap is used. For a usage limit, stop as `stage-common.md` → "Stopping" says. For a packet that does not fit, ask the user (a blocker).
   - `FAIL <why>`: the attempt failed. It is kept, and no lap is used. Ask the user (a blocker) with that line. A retry dispatches again, and recovery first proves the old attempt has finished.
6. **Record:** `<check> review <attempt>/reply.json --prompt <attempt>/instructions.md --meta <attempt>/meta.json --out <lap file> --lap <n> [--previous <the dispatch's admitted previous lap>] --reviewer codex --reviewer-session <thread id> --summary <text>`.
   - The host's wrapper takes the shared dispatch lock and rechecks the binding and the admitted review scope. It then records the lap, its `.meta.json` sidecar and the attempt's `recorded` state as one durable transaction (§6.7).
   - If the wrapper was interrupted, rerun this step with the arguments its `recording.json` holds. The transaction completes exactly once.
   - Commit both files.
7. **No fallback reviewer** (§6.10).

QUOTED LINES 617-633
## 7. Independent role isolation

### In the product

- **Orchestrator.** The Claude Code session dispatches and records laps. It never reviews.
- **Subagents.** `amc:amc-*` writers, builders, checkers, scouts and designers write or check the subject. They never review it.
- **Reviewer.**
  - One fresh Codex app-server thread per attempt, from the other vendor. It starts with the explicit controls of §6.5, in a new empty directory outside every Git checkout.
  - Its thread selects no environment and declares exactly the native tools the receipt binds, as the seal proves before any evidence (§6.5 step 9). No known control removes them (B1, §1 Model amendment), and the plan claims no removal.
  - It has no MCP tools and no network, its working directory holds no project files, and it has no Claude transcripts. Everything it judges is in the packet.
  - Its read-only sandbox can read the filesystem (step 1's `world_state` grants read on `:root`). Nothing structural keeps a declared tool out of the model's reach.
  - The first tool activity fails the attempt (§6.5 step 10), and that thread's reply is never used. That does not undo anything the thread may have read.
  - Until the sealed set and the recheck are observed at the exact binding (§10 O2, §6.9), the route is unqualified and no lap dispatches.
  - The transport proves the controls, the profile and the sealed declarations before sending evidence (§6.5). The wrapper proves at recording that the lap is exactly that thread's final turn (§6.7).
  - Because no session is ever resumed, the reviewer cannot inherit an author's conversation.
  - Fixes go to a fresh writer or builder, never to the reviewer.

QUOTED LINES 646-681
## 8. Compatibility

- **Legacy laps.** Laps recorded before RC2 have frontmatter only and no sidecar. They stay valid, both as records and as `--previous`.
- **The retired route.** The `codex exec` lap and the `codex-meta` subcommand are retired together. Only `host-claude.md` called `codex-meta`, and both change in the same commit. Legacy laps keep their `codex_session` attribution in `usage`.
- **New laps.**
  - Each gains a committed `lap-<n>.meta.json` sidecar, without `selection` or `review_session`.
  - The common `immutable_review_text` returns such a lap's bytes unchanged.
  - Their metadata binds `review_scope`, so their frontmatter also carries `review_subject` and `review_lap_limit`, plus `review_source` for a split child.
  - The common `_subject_laps` and the host's `usage` read only `lap-*.md`.
- **Mixed subjects.** A Claude-edition fresh lap can follow a legacy lap or a Codex-edition chain lap, and carries the open findings forward.
- **Continuing from a Claude-edition lap.** A Codex-edition `continued` lap cannot extend a Claude-edition lap. It must start a `baseline` replacement.
  - After a new Claude lap, the sidecar has no block, so the common validator rejects the continued lap with a `FAIL` line.
  - After a legacy Claude lap with no sidecar, the supplied validator raises an uncaught file error instead. RC2 does not edit `common/`. The item goes to `rc3-handoff.md`, and RC2's test asserts the rejection without locking in the exception type.
- **The Codex edition reading Claude laps.** How the Codex edition's `verify_lap` treats a Claude-edition sidecar is a Codex-owned question. It goes to `rc3-handoff.md` with the shared `amc-review-dispatch.lock` name, which makes the two editions mutually exclusive on one project.
- **New project artifacts.**
  - Committed: qualification receipts and lap sidecars.
  - Ignored: attempt folders.
  - Outside the repository: reviewer directories (§4).
  - Raw native streams stay private, and no secret is written (RULE-17).
- **What the reviewer sees.** It no longer sees the checkout, so the session names every input (§6.1). The Codex edition's tool-free Claude reviewers already receive the same common templates together with an evidence bundle. A missing input is a review gap, never a silent file read.
- **Existing offerings.**
  - Still 8 skills and 5 agents.
  - The artifacts and the progress page are unchanged.
  - These host-file sections are unchanged: "Clear", "Approval", "An approval with the clear", "Design", "Project files", "Settings" and "Models".
  - Permissions are unchanged: the deny rules in `.claude/settings.json` and the profile in `.codex/config.toml`.
- **Denied paths.** The evidence builder also refuses any input that matches a `Read(...)` deny rule (§6.3).
- **The Codex edition is untouched.** Its suite runs unedited.
- **Settings.** No new user setting is added, and no setting or default changes.
  - The reviewer no longer inherits the user's Codex model and effort. It runs the fixed profile (§3.8).
  - The host file, each lap's metadata and its frontmatter (`reviewer_model`, `reviewer_effort`) show the profile.
  - `~/.codex/config.toml` is never written.

## 9. Tests

Standard-library `unittest`, with fixtures in temporary folders and never the real home folder.

QUOTED LINES 774-817
### `claude/tests/test_usage.py`

16. `CodexMeta` is removed together with `codex-meta`. Every other existing test is unchanged, `test_attribution_dedup_window_and_codex` included.
    - Mixed attribution in one fixture, with eight threads:
      - counted once each under `laps`: a legacy in-project session with its legacy lap, and an isolated lap thread with its lap and sidecar;
      - counted once each under `unattributed`: a failed attempt known only from its manifest, a qualification probe known from a committed receipt, an attempt whose thread id was never persisted, and an isolated thread whose id differs from its attempt's;
      - not counted at all: a rollout in an unknown directory under the reviewer base, and one in a foreign directory.
    - With the attempt folders deleted, the isolated lap is still attributed through its committed sidecar.
    - A multi-turn lap thread counts once, and `usage_status` shows the same totals.

### `claude/tests/test_host_layer.py`

17. "Review lap":
    - says fresh only and that continuation is unavailable;
    - names `codex-review`, `codex-qualify` and the recording wrapper;
    - says the thread's declared native tools are sealed, not removed; that any tool activity fails the attempt; and that this protects accepted reviews without proving that no out-of-packet access happened before a rejection;
    - names the fixed profile, `gpt-6-astra` at `xhigh` with the process-local 500,000 request, says it does not come from the user's Codex configuration, and names Sol only as a separately chosen alternative;
    - holds no sentence saying the reviewer has no tools.

    No file under `claude/reference`, `claude/skills` or `claude/agents` holds a `codex exec` lap. No file under `claude/scripts` or `claude/reference` holds `thread/resume`, `exec resume` or `--last`.
18. The addendum:
    - contains the approved "RULE-3, RULE-12 The reviewer" bullet exactly as written in the diff;
    - no longer contains "**RULE-3 The reviewer** is Codex, run read-only";
    - still passes the existing tests that every cited rule exists.
19. No `claude/scripts/*.py` file imports or names a `codex/` path or a Codex-edition module: `amc_rpc`, `amc_review_codex`, `amc_review_budget`, `amc_review_session`, `amc_evidence`, `amc_core`, `amc_state`, `amc_usage`, `amc_paths`, `amc_package`, or `amc_review` as a whole module name.
20. "Host-specific files" names both new scripts.

### Commands

Run the three suites separately:

- `python3 -m unittest discover -s common/tests`
- `python3 -m unittest discover -s claude/tests`
- `python3 -m unittest discover -s codex/tests`

Then run `claude plugin validate claude` and `claude --plugin-dir claude plugin details amc`. The second must still show 8 skills and 5 agents.

## 10. Native qualification

This is RC2's engineering qualification of the Claude edition's own fresh route: a finite set of synthetic probes under the normal measured usage policy, with `<check> budget --codex-laps <k>` before each batch.

- Every probe runs in a throwaway git repository outside the AMC checkout.
- The actual output of `claude --version` and `codex --version` is recorded.

QUOTED LINES 867-894
### Step 8: qualification through the production code

- **N1.** `codex-qualify` runs Q1 and Q2 (7 threads), each with the seal and re-check. It writes a `qualified` receipt holding each thread's boundary evidence, and the receipt is committed.
- **N2.** A lap 1 of a synthetic subject of about 200,000 bytes, so that production chunking gives at least two evidence turns, through `codex-review` and the wrapper. The admission records are checked against the native counters, and every request must have kept C + B + R + 12,000 ≤ 600,000. The preflight turn and the seal pass, with the bound declared set and a `thread.environments` of `[]`, and the recheck, after its bounded wait, finds complete history and no tool activity; every counter reports the window 475,000, and every `turn_context` names `gpt-6-astra` at `xhigh`, and `config/read` shows the 500,000 request.
- **N3.** After a synthetic fix, a lap 2 with `--previous`: a new directory and thread, the findings carried, and a sidecar written.
- **N4.** The helper gets SIGTERM after the first acknowledgement.
  - Rerunning `codex-review` prints `running` while the processes live, then makes the attempt `replaceable` with no native call (no new rollout file).
  - A fresh attempt then records the same lap number once.
- **N5.** The helper is stopped after `validated`, and `codex-review` prints `import` with no native call. The wrapper is then stopped after the lap write. `codex-review` prints `import` again, and rerunning the recording completes it with one lap, one sidecar and one `recorded` state. A second recording is refused.
- **N6.** One bound component is changed in a copy of the plugin root. Dispatch prints `unqualified:` and starts no app-server.
- **N7.** `usage --json` counts the N2 and N3 lap threads, which ran in isolated reviewer directories, once each under `laps`. It counts the qualification and interrupted-attempt threads once each under `unattributed`. The observation threads belong to no project attempt and are not counted.
- **Not provoked natively:** compaction, context overflow, tool calls and server requests. Provoking them costs usage, and a provoked tool call could not be bounded. The fake app-server covers them, and the allowlists fail closed.

### Receipt: `rc2-native-qualification.json`

- **Contents.**
  - The versions, the date and the full binding.
  - For each case: the thread and turn ids, the result line, the counters and admission records, and the sha256 of each private native file.
  - Paths recorded as `<probe-dir>`.
- **Pass rule.** It is `PASS` only if N1–N7 pass at the exact candidate sources. A later change to any bound file reruns N1–N7 before the next RC2-code lap.
- **Limits.**
  - It is engineering evidence for the Claude edition's fresh Codex app-server route at the recorded binding.
  - It is not an independent review or cross-host qualification.
  - It does not qualify Codex continuation.
  - It is not owner acceptance.
- **AGENTS.md.** "Verified tool facts" gains a dated entry holding only what these probes showed (RULE-30).
- **Scope of the RULE-30 recheck.** Only the review-lap facts are rechecked. The rest of the release review is still owed.

QUOTED LINES 1041-1151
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

### RC3 needs (not done here)

- RC1 and RC2 together on one branch.
- All three suites plus the cross-host cases:
  - Claude-edition fresh laps and Codex-edition chain laps in one subject, in both orders, through the common `review`;
  - a Codex-edition `continued` lap rejected after a Claude-edition lap, so it starts a `baseline` instead;
  - unavailable continuation in the Claude edition neither blocks fresh review nor uses up a lap;
  - each session's usage counted once;
  - the legacy missing-sidecar item resolved;
  - the Codex edition's reading of Claude-edition sidecars, and the shared dispatch lock, settled;
  - the Codex edition's fresh Codex route audited against B1. This is a Codex-owned item, scoped in `rc3-handoff.md`:
    - why: its adapter uses the same feature and start controls, and its committed RC1 qualification records no check of the rollout's tool-declaration record;
    - what Codex does: re-observes, at its own binding, which native tools its threads declare, and states its isolation claim from what it observes there. It takes no sampled call as proof of containment;
    - the activity audit: Codex covers each retained lap of its fresh route, and this work's own Codex review laps. For each, it reads the lap's retained native events and rollout for tool activity, attempted or executed. That means any item other than `userMessage`, `agentMessage` or `reasoning`, any tool-call record, and any server request, refused or answered;
    - what reopens a verdict: such activity found in that lap's thread. Declarations alone never do. Where a lap's native events and rollout are no longer retained, the audit records its activity as unknown, for the owner, and neither reopens nor clears the verdict;
    - what stays as recorded: its historical RC1 receipts, laps and validations, and the laps of this work's reviews. They are evidence of what ran and are never rewritten; a reopened verdict is recorded beside them.
    - the Claude edition's guarantee: under option B it is the accepted-record guarantee (§3.3). `rc3-handoff.md` says so, so that no cross-host case assumes a tool-free Claude-edition thread.
- Separate verdicts from `RC-integration/codex` (Claude preferred) and `RC-integration/claude` (Codex preferred), each within 5 completed laps.
- The Codex-owned cases: replacement segments, provider switches, and the built package tested without a source checkout.
- **Limits of RC3.** It can qualify only routes that already have native evidence. Codex continuation stays unavailable for both editions.

### Codex continuation in this edition, later

This would need all of the following, and none of it is scheduled:

- a Codex release whose resume can set, or whose supported read can prove, `dynamicTools=[]`, `selectedCapabilityRoots=[]` and `allowProviderModelFallback=false`, along with the other production controls;
- per-turn identities;
- an upper bound on retained context;
- then a new Claude plan, its review and approval, its implementation, and native qualification including a process restart.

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

## 16. Owner decisions

The earlier decision approved `cb678794…`. This corrected plan needs one new decision, once its independent review settles: approval of its exact digest (see `unresolved_decisions`). That approval covers:
- the fixed reviewer profile, `gpt-6-astra` at `xhigh` with a process-local request of 500,000 and an expected effective 475,000, a disclosed departure from inheriting `~/.codex/config.toml`. The owner's "Agreed" set this direction but approves no digest;
- `environments: []` as a start control and, only by a separate exact authorization, option B's accepted-record guarantee in place of the no-declaration boundary (§3.3);
- the O2 observation, 1 thread, which provokes no tool;
- this amendment's review: RC2-plan has used 5 of 5 laps, so one more, lap 6, needs a recorded owner decision. Nothing resets (RULE-12).

Option B deliberately weakens the earlier guarantee. Detection protects accepted reviews, but it does not prove that no out-of-packet access happened before a rejection. Option B needs the owner's exact authorization and an independent review, and it is never claimed equivalent. Without it, option A's boundary stands and RC2 stays stopped at 0.167.2. If O2 fails, how to go on is a separate owner decision (§10).

The owner could choose instead any of these, each needing its own recorded choice, reviewed correction and receipt:
- Sol, `gpt-6.1-sol` at `xhigh`;
- inheriting the user's model, with a separately qualified profile per model;
- the user changing their own Codex configuration.

None is planned here.
OMITTED LINES 143-169 (4866 bytes, sha256 4ebeac2c99e13e74bec0d4a55dedc7b6b04375ff8908da43f1e75b51e579ef66): section 3 items 1-4: transport and host
OMITTED LINES 267-292 (2556 bytes, sha256 2bca2c5732c1342d27f793b27e3042b3a2f48332cb080acc3bfa346c5bb713a0): section 5: transport and host
OMITTED LINES 320-616 (32868 bytes, sha256 c4a840d883f079239c42d1504f6c3d9ded2150b92eaad39fe685aa31dd2b66c2): 6.2-6.11: transport and host
OMITTED LINES 634-645 (793 bytes, sha256 2dd17f679a0a71201c316e608fb010ae6f9586c28874c0bb7087b10736cc5c0b): 7 in this work: host
OMITTED LINES 682-773 (9544 bytes, sha256 ff3ac63818b30efcf2ef57d8797f3e5fac74a147d8703aef754e2fab253ae226): tests 1-15: transport
OMITTED LINES 818-866 (5540 bytes, sha256 d4a37b80cbe8c9e35f724fb62dfb37a3d0e59bc0f9999c26939765238c317540): section 10 step 1: completed, signed pre-code definitions; outcomes in O1/O2
OMITTED LINES 895-1040 (11538 bytes, sha256 1a7cd4b6d66e01886147c4ea747299e212c1a042e09e9ebcfacd6280ac084d51): 11-12: host
