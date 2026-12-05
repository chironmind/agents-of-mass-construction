---
type: decision-proposal
summary: Lap-7 correction of the RC2 step-2 sizing proposal. RC2-code splits into three children (transport 2, host 2 as the cross-part child, docs 1) sharing the unchanged five laps. A work controller runs each child lap through adoption-bound admission, the qualified native send and canonical recording; acceptance verifies the producers' own evidence; an adopted mechanism record binds the work code. For review and owner decision only; not adopted.
status: proposal
---

# RC2-code split: corrected proposal (sizing amendment, lap 7: three children, 2+2+1)

- **Base plan:** `astra-model-amendment/lap-7/candidate.md` (`b6ee785a…`), which is unchanged.
- **Corrects:** lap 6's candidate (reviewed at `87119af2`) for its one open finding, L6-1: an admission persisted before the first attempt save could not be recovered. Lap 6 resolved L2-1, L2-3, L3-2, L4-2 and L5-1 to L5-6; that code is unchanged. See `responses.md` and `fix-map.json`. Lap 4 stays as evidence that the two-child split fails.
- **Unchanged:**
  - product behaviour, the Astra/xhigh/500,000/475,000 profile, native guards and N1–N7;
  - the 600,000-byte ceiling including the 12,000 reserve;
  - the five shared code laps (2+2+1), normal usage and the earlier finding history.
- **Pinned at:** `765a92ee`.

<!-- requirements:begin -->
## Amended requirements (replace plan section 12's single RC2-code subject; nothing else changes)

**A1. Subjects and authority.** RC2-code splits into three children sharing the unchanged five laps (2+2+1):

| Child | Subject | Laps | Owns |
|---|---|---|---|
| `RC2-code/transport` | `rc2-code-transport` | 2 | the three new transport files |
| `RC2-code/host` (`cross_part`) | `rc2-code-host` | 2 | `amc_host.py`, `test_usage.py` and the receipt |
| `RC2-code/docs` | `rc2-code-docs` | 1 | `claude/CHARTER.md`, `host-claude.md`, `GLOSSARY.md`, `AGENTS.md` and `test_host_layer.py` |

- The split is declared in `lap-4b/rc2-code-split-declaration.json`, reviewed at lap 4 and pinned unchanged.
- It takes effect only when an owner decision (`sizing-amendment/decision.md`) and an adoption record (`sizing-amendment/adoption.json`) bind the sha256 of this text, the declaration, `selection.json` and `mechanism.json`.
- Nothing resets and no lap is added. Allocations are fixed once a ledger exists.

**A2. Work admission and recording (RULE-25 pre-v1 maintenance).**
- **Not the common split API.** The common `review_admission`/`_split_requirements` path needs `docs/spec.md` and a canonical phase/wave/brief parent, and this repository has neither (tested).
- **One ledger per child.** Each child has the unchanged work `ReviewLedger` (`docs/supporting/codex-usage-feedback/review_ledger.py`, `846be082…`), with limit equal to its allocation:
  - ledger at `reviews/<subject>-ledger.json`;
  - laps at `reviews/<subject>-lap-<n>/`, holding `admission.json`, `attempt.json`, `prompt.md`, `reply.json`, `metadata.json` and `review.md`.
- **Recording.** These records sit outside `docs/supporting/reviews/`, so the common `cmd_review` records them, carries findings, and never calls `review_admission` (tested).
- **`rc2_code_split.py`.** This work-only module admits each child lap. It enforces:
  - the parent limit of 5 as a shared total;
  - the next lap within the child's allocation;
  - no unregistered result before dispatch;
  - one native session per lap, never counted in two children.
- **Authority and inventory.** `rc2_code_split.authority` reads the declaration, `selection.json` and `mechanism.json` from the commit and requires each to equal the verified owner adoption's bindings. `required_inputs` derives each child lap's inventory from that selection's `per_lap` rule:
  - fixed plus generated inputs;
  - from lap 2, for each earlier lap, the findings extract `findings-lap-<k>.json` and the author `responses.md`. The extract is derived deterministically from the committed ledger, record and reply, and verified by recomputation. The two together are at most 15,000 bytes per earlier lap, refused rather than truncated. Full signed review records stay outside the packet;
  - the fix change map, at lap 3. No child has a third lap under 2+2+1; the rule is kept for completeness.

  A packet's inputs must equal that inventory exactly. No caller supplies a required list.
- **Admission before send.** `admit` writes `admission.json` before anything is sent: the scope, the binding (candidate commit, whole `claude/` tree, `common/` and `codex/` trees equal to the pinned base, every input's committed bytes), the verified mechanism binding and the sha256 of the packet assembled from those bytes.
- **Controller.** `rc2_code_review.py` runs each lap in the producers' order. The order is: authority and mechanism, the dispatch lock, then the usage gate, the qualified receipt, profile and route. Next come admission and the execution manifest, which binds the mechanism and the admission. Then the budget admission and the guarded native send, read-only, in a fresh session at the route's exact binding, with every author and orchestrator session forbidden and actual requests guarded at 588,000 bytes. Then `reply.json`, `metadata.json` and `prompt.md`, then `rc2_code_dispatch.record`, and last the usage registration and the validated execution and attempt. `attempt.json` records each boundary. `resume` continues from it and never re-sends a spent native call.
- **Recording and settlement.** `rc2_code_dispatch.record` and `gate` read only the canonical lap files; no caller names a reply, metadata, prompt or record. They require:
  - the admission, its binding and the sent `prompt.md`, equal to a fresh assembly from git;
  - the qualified profile, the committed receipt and the native identity, through the producers' own validators;
  - the guard's written requests, complete: `thread/start` and every `turn/start` equal to the qualified driver's role, inputs, ACK and review schemas, final control text, model, effort and session;
  - the native turns, with the final result equal to `reply.json`;
  - a ledger entry recording exactly those verified files.
- **Mechanism.** `mechanism.json` binds the work route and, by sha256, the controller, `rc2_code_dispatch.py`, `rc2_code_split.py`, the guard, the assembler, the ledger and every producer module the route loads. Admission and the execution manifest carry it. Admission, record and settlement verify it against the committed and the loaded bytes.
- **Before any code, all of these must pass:**
  1. `rc2_code_split.adopted` verifies the committed adoption record: its sha256 bindings for the committed `amended-requirements.md`, the declaration, `selection.json`, `mechanism.json`, this proposal, the decision and the base plan, and requirements equal to this proposal's marked part byte for byte (a fixture record is refused);
  2. `python3 -I -B -m unittest discover -s docs/supporting/claude-reviewer-continuity/sizing-amendment/lap-7 -p test_lap7.py` passes;
  3. `python3 -I -B docs/supporting/claude-reviewer-continuity/sizing-amendment/lap-7/measure_lap7.py --mode adopted --revision <adoption-commit>` shows every child's L1 fitting and no forecast lap HIGH. It reads every input from that commit, checks baseline trees and the mechanism, refuses differing working copies or an unverified adoption, and never falls back to draft. `--mode draft` is labelled DRAFT and cannot satisfy this gate;
  4. the product trees still equal the pinned base.
- **What this path does not do.** It adds no dummy phase or spec record, and it does not change `common/`, `codex/` or `claude/`.

**A3. Ownership and the cross-part review.** Findings belong to the child that owns the file, the definition or the integration agreement.
- **Transport:** plan §3 and §6.2–§6.9 (the wrapper and transaction included), §7 (product) and tests 1–15.
- **Host:** §6.10, §6.11, test 16 and the receipt N1–N7. It is also the `cross_part` child: it reviews every agreement between the parts and owns every integration finding, even when the fix lands in another child. The agreements are:
  - registration and the handlers;
  - manifest, sidecar and receipt fields against the usage reader;
  - the reviewer base;
  - the result lines against "Review lap";
  - glossary terms;
  - test 19 over the transport modules.
- **Docs:** §6.1, the addendum diff (exact), the glossary, `AGENTS.md` and tests 17–20.

**A4. Evidence per child.** `selection.json` is authoritative, and each child's inventory is as listed there.
- **Own files** are complete.
- **Per-lap inventories** (`selection.json` `per_lap`): every lap packet is assembled complete. Lap 2 adds the findings extract of every earlier lap and the author responses, at most 15,000 bytes per earlier lap. Lap 3 adds the fix change map: removed lines verbatim plus hunk references, at most 30,000 bytes under the plan's fix-diff bound. No child has a third lap under 2+2+1.
- **Excerpts.** The plan and parent excerpts together cover every RC2-relevant parent line and every plan line except §10 step 1 (lines 818–866). Those lines define the completed, signed O2 pre-code observation; its outcomes are the supplied O1 and O2 records.
- **Charter.** `common/CHARTER.md` is complete in every child.
- **Applicable helpers in every child:** `review_ledger.py`, `rc2_code_split.py`, the declaration and `selection.json` itself. The controller, `rc2_code_dispatch.py` and the guard are work code, not child inputs; `mechanism.json` binds them (A2).
- **Cross-part selections** are produced by `select_sources.py` from committed source at the bound commit.
  - **Roots:** declared names, names the other part references (`mod.X` or from-imports), and definitions whose string constants hold a contract token.
  - **Also quoted complete:** each root's direct function references, and the transitive closure of every module-level value, import and class any quoted definition reads.
  - **Deeper function bodies** are named with their line ranges; they are quoted complete in the defining child.
  - **Refusals:** the wrapper first resolves every declared root and consumer reference per module, and refuses an unresolved, misattributed or missing name or source and an unquoted read. Only not-yet-written new files, all absent, before code, may be placeholders. A selection over its allowance stops before dispatch.
  - **Transport sees host:** `_usage_paths` and `read_windows` (what transport consumes), with their closure, plus the 7,000-byte growth allowance. `register` belongs to host's cross-part review.
  - **Host sees transport:** the referenced and token roots, within 20,000 bytes. As cross-part owner, host also sees the complete "Review lap" and "Host-specific files" sections, `GLOSSARY.md` and `test_host_layer.py`, plus their 14,000-byte growth allowance.
  - **Docs** consumes no code surface; it carries the receipt and the O1, O2 and RC1 facts its files state.
- **Allowances for text not yet written or adopted:**

  | Text | Allowance |
  |---|---|
  | Instructions, each child | 4,000 |
  | These requirements | none: the exact marked part (draft mode) or the committed adopted file |
  | Adoption record | 3,000 |
  | Decision | 2,000 |
  | Check results, each child | 10,000 (names and outcomes, no timings) |

  If an actual text exceeds its allowance, the forecast is regenerated and the gate decides. A selection over its allowance stops before dispatch.

**A5. Candidate, repair and review sequence.** The candidate is the whole `claude/` tree. Each cycle:
1. Freeze the candidate.
2. Refresh the selections, change maps and per-child checks.
3. Run the three suites, plugin validation and the inventory check.
4. Requalify N1–N7 if a bound file changed.
5. Find every stale earlier lap: a lap is stale when the tree or any of its evidence digests changed.
6. Measure each packet exactly before dispatch.
7. Dispatch in this order:
   - transport reviews alone while it is not ready and has two laps left;
   - host first reviews at the tree where transport is ready or has one lap left;
   - after any repair, both code children review the new tree;
   - docs reviews once, at the frozen final candidate where both code children are ready.
8. Settle when every child's last lap is ready at the final tree, with zero canonical open findings and identical inputs (`rc2_code_dispatch.gate`), all suites pass and N1–N7 PASS.

**Settling paths:**

| Path | Laps | Calls |
|---|---|---|
| C1: T1 and H1 ready, then D1 | 3 | 15 |
| C1: T1 ready, H1 not; C2: T2 and H2, then D1 | 5 | 29 |
| C1: T1 not; C2: T2 and H1, then D1 | 4 | 28 |

**Stop for the owner (one plain question)** in each of these cases:
- a finding at D1;
- any repair after T2 or H2;
- C2 with T2 ready but H1 not;
- a packet that does not fit.

A stale ready lap is never carried, no finding is waived, and no lap is added or reset.

**A6. Usage.**
- **Rule.** A batch is admitted only if reading + calls × 1% + 3% < 95%, strictly.
- **Amendment review calls** are forecast separately from code cycles.
- **This proposal changes no quota.**
<!-- requirements:end -->

## Requirement changes against the base plan

These are §12 only:
- the three-child split, 2+2+1 (A1, A3);
- the work admission, controller and acceptance path, which replaces the canonical split admission (A2);
- per-child, per-lap inventories with derived findings extracts, which replace "this plan, complete" and the single-packet items 2–9 (A4);
- the observer, measured (`b5e89118…`) but not in child packets;
- per-child change maps;
- the per-child forecast, schedule and settlement (A5).

§14 "RC2-code settles when" gains the gate (A5 step 8). Nothing else in the base plan changes.

## Work mechanism (how A2 is met)

- **Files** (lap 7, all in the sizing review, none in child packets except `rc2_code_split.py`):
  - `rc2_code_review.py` is the controller;
  - `rc2_code_dispatch.py` is acceptance and settlement;
  - `rc2_code_split.py` is admission and the findings extract;
  - `mechanism.json` is the binding.
- **The controller** is work code, not product code. It runs the same sequence as the producer controllers `review_sizing_lap5.py` and `review_model.py`, over the same producers:
  - `amc_review_codex.run` with the request-byte guard;
  - `Execution`;
  - `amc_review_budget.admit` and `qualified`;
  - `bind_submission`;
  - `ReviewLedger`.

  It records the canonical reply before it marks the attempt validated, as the producers do. Recording requires the attempt at `replied` or `recorded`; settlement requires `validated`.
- **Recovery from each boundary:**

  | Interrupted | What happens |
  |---|---|
  | before admission | nothing is persisted |
  | admitted, attempt not yet saved | a new dispatch re-verifies and reuses the admission (same revision, still the next lap); `resume` points there |
  | admitted, nothing sent | a new dispatch reuses the re-verified admission |
  | requests written, no reply | the attempt is retained for the owner; no automatic re-send |
  | replied | `resume` verifies and records |
  | recorded | `resume` finishes the states (the ledger is idempotent) |

- **Qualification** reuses the producers' validators. `profile_for` checks state, the driver's source binding, binding, window and ceiling. `qualified` checks the receipt committed in the route fixture. `validate_meta` and `validate_bundle_meta` check provider, session, fresh thread, effective controls, sandbox, empty MCP tools, CLI, window and aggregate bytes. On top of these, the profile must equal the one in the metadata and the execution manifest, the manifest's source binding must equal `source_binding()`, and the budget admission must equal the manifest's.
- **Request payloads** are compared whole with the qualified driver's:
  - `thread/start`: `ROLE`, the controls, model, effort and cwd, with every MCP server disabled and no other key;
  - each evidence `turn/start`: one text item, its chunk prefix and offset, `ack_schema(k)`, the thread and effort;
  - the final `turn/start`: the driver's exact `FINAL REVIEW` text (read from the source-bound `run`) and the review schema.

  Each native turn's `wire_sha256` must match its request.
- **The mechanism binding** is stable and never hashes itself. `adoption.json` binds `mechanism.json`, and `mechanism.json` binds the files. No file holds its own digest.
- **Producer compatibility, honestly stated.** The lap-7 tests run the whole controller sequence against the real producers, with only the app-server process, the `codex --version` binary and the reviewer directory replaced. The earlier root probe passed on an already completed lap-4 record; it shows only that the recorder reads existing records, not that the live sequence works.

## Evidence and figures

**Measured result: the unchanged pre-code gate PASSES** (`measure_lap7.py --mode draft`, labelled DRAFT). Every allocated lap packet, plus the conservative variants, is assembled complete from its authoritative inventory, with its own chunks and envelope overhead. Later laps carry the derived findings extract and author responses at their full 15,000-byte cap, never an earlier full review record.

| Lap packet | Total | Headroom | Risk | Context-limited | Above HIGH | Risk |
|---|---|---|---|---|---|---|
| transport-L1 | 516,560 | 83,440 | LOW | 516,968 | 63,032 | LOW |
| transport-L2 | 575,864 | 24,136 | MEDIUM | 576,680 | 3,320 | MEDIUM |
| host-L1 | 437,532 | 162,468 | LOW | 437,940 | 142,060 | LOW |
| host-L2 | 496,764 | 103,236 | LOW | 496,764 | 83,236 | LOW |
| host-L2-conservative | 528,966 | 71,034 | LOW | 529,374 | 50,626 | LOW |
| docs-L1 | 344,299 | 255,701 | LOW | 344,299 | 235,701 | LOW |
| docs-L1-at-final-after-two-repairs | 449,188 | 150,812 | LOW | 449,596 | 130,404 | LOW |

**Margin.** Transport L2 is MEDIUM but thin: 3,320 bytes above the HIGH threshold (headroom 23,320, context-limited). Lap 6's figure was 3,304; lap 7 adds nothing to any child packet (the L6-1 fix is in the controller, outside them), and the shorter history note in `selection.json` saves 16 bytes per packet.

**What is not in child packets.**
- The controller, `rc2_code_dispatch.py` and the guard verify the dispatch and are bound by `mechanism.json` (A2).
- The full signed review records stay outside the packet; their extracts are verified by recomputation.

**Usage.**
- The last numeric reading is O2's 23%; sizing laps 1–6 recorded none.
- Seven calls since (the O2 thread and six sizing reviews) leave 61 admissible.
- Six of the ten amendment reviews are complete and four remain; nothing is reset.
- Worst case is 4 amendment-review calls plus 41 code calls (14 + 14 + 1 + 12), 45 in total, with 16 to spare.

**Reproduce:**
- `python3 -I -B docs/supporting/claude-reviewer-continuity/sizing-amendment/lap-7/measure_lap7.py --mode draft`
- `python3 -I -B -m unittest discover -s docs/supporting/claude-reviewer-continuity/sizing-amendment/lap-7 -p test_lap7.py`
