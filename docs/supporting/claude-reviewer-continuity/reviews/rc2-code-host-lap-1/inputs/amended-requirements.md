<!-- requirements:begin -->
## Amended requirements (replace plan section 12's single RC2-code subject; nothing else changes)

**A1. Subjects and authority.** RC2-code splits into three children sharing the unchanged five laps (2+2+1):

| Child | Subject | Laps | Owns |
|---|---|---|---|
| `RC2-code/transport` | `rc2-code-transport` | 2 | the three new transport files |
| `RC2-code/host` (`cross_part`) | `rc2-code-host` | 2 | `amc_host.py`, `test_usage.py` and the receipt |
| `RC2-code/docs` | `rc2-code-docs` | 1 | `claude/CHARTER.md`, `host-claude.md`, `GLOSSARY.md`, `AGENTS.md` and `test_host_layer.py` |

- The split is declared in `rc2-code/rc2-code-split-declaration.json`: lap 4b's, reviewed at lap 4, rebased to `d10bf7bd`.
- It takes effect only when a decision (`resumption-2026-11-15/decision.md`) and an adoption record (`resumption-2026-11-15/adoption.json`) bind the sha256 of this text, the declaration, `selection.json` and `mechanism.json`.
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
- **Mechanism.** `mechanism.json` binds the work route and, by sha256, the controller, `rc2_code_dispatch.py`, `rc2_code_split.py`, the guard and the assembler; the current readiness reader, run only in its own process; and the frozen producer package (source revision `f885d693`, its proof and identity, and every module the route loads, each equal there, frozen and loaded). Admission and the execution manifest carry it. Admission, record and settlement verify it against the committed and the loaded bytes.
- **Before any code, all of these must pass:**
  1. `rc2_code_split.adopted` verifies the committed adoption record: its sha256 bindings for the committed `amended-requirements.md`, the declaration, `selection.json`, `mechanism.json`, this proposal, the decision and the base plan, and requirements equal to this proposal's marked part byte for byte (a fixture record is refused);
  2. `python3 -I -B -m unittest discover -s docs/supporting/claude-reviewer-continuity/resumption-2026-11-15/rc2-code -p test_rc2.py` passes;
  3. `python3 -I -B docs/supporting/claude-reviewer-continuity/resumption-2026-11-15/rc2-code/measure_rc2.py --mode adopted --revision <adoption-commit>` shows every child's L1 fitting and no forecast lap HIGH. It reads every input from that commit, checks baseline trees and the mechanism, refuses differing working copies or an unverified adoption, and never falls back to draft. `--mode draft` is labelled DRAFT and cannot satisfy this gate;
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
7. Dispatch in this order (*ready* as in step 8):
   - transport reviews alone while it is not ready and has two laps left;
   - host first reviews at the tree where transport is ready or has one lap left;
   - after any repair, both code children review the new tree;
   - docs reviews once, at the frozen final candidate where both code children are ready.
8. Settle when every child's last lap is effectively ready (the current readiness reader's `gate_complete` and effective `ready`, after recorded triage; raw records unchanged) at the final tree with identical inputs (`rc2_code_dispatch.gate`), all suites pass and N1–N7 PASS.

**Settling paths:**

| Path | Laps | Calls |
|---|---|---|
| C1: T1 and H1 ready, then D1 | 3 | 15 |
| C1: T1 ready, H1 not; C2: T2 and H2, then D1 | 5 | 29 |
| C1: T1 not; C2: T2 and H1, then D1 | 4 | 28 |

**Stop for the owner (one plain question)** in each of these cases:
- a blocking finding at D1;
- any repair after T2 or H2;
- C2 with T2 ready but H1 not;
- a packet that does not fit.

A stale ready lap is never carried, no finding is waived, and no lap is added or reset.

**A6. Usage.**
- **Rule.** A batch is admitted only if reading + calls × 1% + 3% < 95%, strictly.
- **Amendment review calls:** none (owner stop).
- **This proposal changes no quota.**
<!-- requirements:end -->