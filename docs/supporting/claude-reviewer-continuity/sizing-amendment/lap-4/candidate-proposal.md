---
type: decision-proposal
summary: Lap-3 correction of the RC2 step-2 sizing proposal. It keeps the RC2-code split into transport and host, sharing the unchanged five laps 3+2 with host as the cross-part child. Admission goes through the work ReviewLedger, not the common split API. It adds deterministic selections, a repair sequence and complete regenerated inventories. For review and owner decision only; not adopted.
status: proposal
---

# RC2-code split: corrected proposal (sizing amendment, lap 4)

- **Base plan:** `astra-model-amendment/lap-7/candidate.md` (`b6ee785a…`), which is unchanged.
- **Corrects:** lap-3's candidate (reviewed at `ed754fd8`) for the open findings L1-1, L1-5, L2-1, L2-3 and L3-1 to L3-4. See `responses.md` and `fix-map.json`.
- **Unchanged:**
  - product behaviour, the Astra/xhigh/500,000/475,000 profile, native guards and N1–N7;
  - the 600,000-byte ceiling including the 12,000 reserve;
  - the five shared code laps (3+2), normal usage and the earlier finding history.
- **Pinned at:** `765a92ee`.

<!-- requirements:begin -->
## Amended requirements (replace plan section 12's single RC2-code subject; nothing else changes)

**A1. Subjects and authority.**
- RC2-code is split into two children:
  - `RC2-code/transport`: subject `rc2-code-transport`, allocation 3;
  - `RC2-code/host`: subject `rc2-code-host`, allocation 2, the `cross_part` child.
- The split is declared in `rc2-code-split-declaration.draft.json`. It takes effect only when two records bind this text's, the declaration's and `selection.json`'s sha256:
  - an owner decision, `sizing-amendment/decision.md`;
  - an adoption record, `sizing-amendment/adoption.json`.
- The 3+2 allocation is the unchanged five-lap budget. Nothing resets and no lap is added. Allocations are fixed once a child's ledger exists.

**A2. Work admission and recording (RULE-25 pre-v1 maintenance).**
- **Not the common split API.** The common `review_admission`/`_split_requirements` path needs `docs/spec.md` and a canonical phase/wave/brief parent, and this repository has neither (tested).
- **One ledger per child.** Each child has the unchanged work `ReviewLedger` (`docs/supporting/codex-usage-feedback/review_ledger.py`, `846be082…`), with limit equal to its allocation:
  - ledger at `reviews/<subject>-ledger.json`;
  - laps at `reviews/<subject>-lap-<n>/`, holding `prompt.md`, `reply.json`, `metadata.json` and `review.md`.
- **Recording.** These records sit outside `docs/supporting/reviews/`, so the common `cmd_review` records them, carries findings, and never calls `review_admission` (tested).
- **`rc2_code_split.py`.** This work-only module admits and records each child lap. It enforces:
  - the parent limit of 5 as a shared total;
  - the next lap within the child's allocation;
  - no unregistered result before dispatch;
  - one native session per lap, never counted in both children.
- **Authority and inventory.** `rc2_code_split.authority` reads the declaration and `selection.json` from the commit and requires both to equal the verified owner adoption's bindings. `required_inputs` derives each child lap's inventory from that selection's `per_lap` rule:
  - fixed plus generated inputs;
  - every earlier lap record, from lap 2;
  - the fix change map, at lap 3.

  A packet's inputs must equal that inventory exactly. No caller supplies a required list.
- **Admission before send.** `admit` writes `admission.json` before anything is sent. It holds the scope and the binding: the candidate commit, the whole `claude/` tree, `common/` and `codex/` trees equal to the pinned base, and every input's committed bytes. It also holds the sha256 of the packet assembled deterministically from those bytes.
- **Recording and settlement.** `record` and `gate` require all of these:
  - the metadata binding equals the admission, and `revisions.head` is the admitted commit;
  - the binding, recomputed from git, is unchanged;
  - the sent `prompt.md` equals the admitted digest and a fresh assembly;
  - the transport's saved request files have matching hashes, start with `thread/start`, have chunks in order with correct offsets whose bodies equal the packet, and end with the final review schema.

  A switched snapshot, an altered packet, omitted or stale sent evidence, or a fabricated manifest is refused. `gate` takes only the final revision and the adoption path.
- **Dispatch.** Use the existing qualified work route: the Codex-edition fresh adapter through the work driver with the request-byte guard, read-only, in a fresh session, with every author and orchestrator session forbidden.
  - It runs at the route's exact qualified binding, with no provider or model switch.
  - The usage gate runs before each lap.
  - The exact serialization is measured before dispatch: it must be at most 600,000 bytes including the reserve, and actual requests are guarded at 588,000.
- **Before any code, all of these must pass:**
  1. `rc2_code_split.adopted` verifies the committed adoption record: its sha256 bindings for the committed `amended-requirements.md`, the declaration, `selection.json`, this proposal, the decision and the base plan, and requirements equal to this proposal's marked part byte for byte (a fixture record is refused);
  2. `test_lap4.py` passes;
  3. `measure_lap4.py --mode adopted --revision <adoption commit>` shows every child's L1 fitting and no forecast lap HIGH. It reads every input from that commit, checks baseline trees separately, refuses differing working copies or an unverified adoption, and never falls back to draft. `--mode draft` is labelled DRAFT and cannot satisfy this gate;
  4. the product trees still equal the pinned base.
- **What this path does not do.** It adds no dummy phase or spec record, and it does not change `common/`, `codex/` or `claude/`.

**A3. Ownership and the cross-part review.**
- **Transport owns:**
  - files: `amc_codex_rpc.py`, `amc_codex_review.py` and `test_codex_review.py`;
  - behaviour: plan §3, §6.2–§6.9 (the wrapper and recording transaction included), §7 (product) and tests 1–15;
  - every finding on those, except integration findings.
- **Host owns:**
  - files: the seven modified files and `rc2-native-qualification.json`;
  - behaviour: §6.1, §6.10, §6.11, §8 and tests 16–20.
- **Host is `cross_part`.** It performs the independent review of every agreement between the parts:
  - `register` and the handlers;
  - the manifest, sidecar and receipt fields against the usage reader;
  - the reviewer base;
  - the result lines against "Review lap";
  - test 19;
  - the glossary terms;
  - the receipt N1–N7 at the exact candidate binding.
- **Integration findings.** Host owns every integration finding, even when the fix changes transport code. An integration finding is one about an agreement between the parts or their joint native evidence.

**A4. Evidence per child.** `selection.json` is authoritative, and each child's inventory is as listed there.
- **Own files** are complete.
- **Per-lap inventories** (`selection.json` `per_lap`): every lap packet is assembled complete. Lap 2 adds every earlier lap record. Lap 3 adds the fix change map: removed lines verbatim plus hunk references, at most 30,000 bytes under the plan's fix-diff bound.
- **Excerpts.** The plan and parent excerpts together cover every RC2-relevant parent line and every plan line except §10 step 1 (lines 818–866). Those lines define the completed, signed O2 pre-code observation; its outcomes are the supplied O1 and O2 records.
- **Charter.** `common/CHARTER.md` is complete in both children.
- **Applicable helpers in both:** `review_ledger.py`, `rc2_code_split.py`, the declaration and `selection.json` itself.
- **Cross-part selections** are produced by `select_sources.py` from committed source at the bound commit.
  - **Roots:** declared names, names the other part references (`mod.X` or from-imports), and definitions whose string constants hold a contract token.
  - **Also quoted complete:** each root's direct function references, and the transitive closure of every module-level value, import and class any quoted definition reads.
  - **Deeper function bodies** are named with their line ranges; they are quoted complete in the defining child.
  - **Refusals:** the wrapper first resolves every declared root and consumer reference per module, and refuses an unresolved, misattributed or missing name or source and an unquoted read. Only not-yet-written new files, all absent, before code, may be placeholders. A selection over its allowance stops before dispatch.
  - **Transport sees host:** `register`, `_usage_paths` and `read_windows` (at the pin: 20 definitions, `SNAPSHOT_MAX_AGE` included), plus the 7,000-byte growth allowance.
  - **Host sees transport:** the referenced and token roots, within 20,000 bytes.
- **Allowances for text not yet written or adopted:**

  | Text | Allowance |
  |---|---|
  | Instructions, each child | 4,000 |
  | These requirements | none: the exact marked part (draft mode) or the committed adopted file |
  | Adoption record | 3,000 |
  | Decision | 2,000 |
  | Check results, each child | 10,000 (names and outcomes, no timings) |

  If an actual text exceeds its allowance, the forecast is regenerated and the gate decides. A selection over its allowance stops before dispatch.

**A5. Candidate, repair and review sequence.** The candidate's identity is the whole `claude/` tree. Each cycle k runs these steps:
1. **Freeze** candidate C_k as a commit, and record its trees.
2. **Refresh** the selections, the change map, each child's check results and each child's evidence digests.
3. **Check.** All three suites pass separately, `claude plugin validate` and `plugin details` show 8 skills and 5 agents, and the inventory check passes.
4. **Requalify.** Every repair reruns these checks and N1–N7 at C_k before the next lap.
5. **Find stale laps.** A child's earlier lap is stale when C_k's `claude/` tree differs from the tree it reviewed, or when any of its evidence digests differ.
   - So every product change, in either child's files, tests included, makes every earlier ready lap stale.
   - Each stale child needs a follow-up lap.
6. **Measure** each packet to be dispatched. If it does not fit, stop.
7. **Dispatch in this order.**
   - Transport reviews alone while it is not ready and has at least two laps left.
   - Host's first lap runs at the first candidate where transport is ready, or where transport has one lap left.
   - At that candidate, both children review the same tree.
   - After any repair, both children review the new tree.
8. **Settle** when all of these hold at one final tree:
   - each child's last lap is ready;
   - each has zero canonical open findings (`read_open_findings` of its last `review.md`, enforced by `rc2_code_split.gate`);
   - each reviewed that tree and its final packet's evidence digests;
   - the three suites pass;
   - N1–N7 PASS at that binding.
9. **Stop for one plain owner question (RULE-12)** if a needed follow-up lap does not exist, if the shared budget is spent, or if a packet does not fit. A ready lap is never carried across a changed tree or changed evidence, and laps are never added.

**Settling paths within 3+2.** T is transport and H is host. Each repair makes a new tree, and each Q is a 12-call requalification.

| Path | Laps | Codex calls |
|---|---|---|
| C1: T1 ready, then H1 ready | 2 | Q + 2 = 14 |
| C1: T1 ready, H1 not; C2: T2 and H2 ready | 4 | Q + 2 + Q + 2 = 28 |
| C1: T1 not; C2: T2 ready, then H1 ready | 3 | Q + 1 + Q + 2 = 27 |
| C1: T1 not; C2: T2 ready, H1 not; C3: T3 and H2 ready | 5 | Q + 1 + Q + 2 + Q + 2 = 41 |
| C1: T1 not; C2: T2 not; C3: T3 and H1 ready | 4 | Q + 1 + Q + 1 + Q + 2 = 40 |

**When a repair cannot settle.** Any further repair after the last laps of these paths cannot settle within the allocation, because it makes the tree stale for a child with no lap left. This holds even for a test-only or minor fix after the lap limit. Such a repair goes to the owner as one plain question.

**A6. Usage.**
- **Rule.** A batch is admitted only if reading + calls × 1% + 3% < 95%, strictly.
- **Amendment review calls** are forecast separately from code cycles.
- **This proposal changes no quota.**
<!-- requirements:end -->

## Requirement changes against the base plan

These are §12 only:
- the subject and lap split;
- the work admission path, which replaces the canonical split admission;
- per-child inventories, which replace "this plan, complete" and the single-packet items 2–9 by the `selection.json` excerpts and allowances;
- the observer, which is measured (`b5e89118…`) and bound by O2's observer block but is not in child packets;
- the host change map, which replaces the diff (bound 53,236);
- the per-child forecast and settlement.

§14 "RC2-code settles when" gains the gate (A5 step 8). Nothing else in the base plan changes.

## Evidence and figures

**Measured result: the pre-code gate FAILS.** These are draft figures (`measure_lap4.py --mode draft`, labelled DRAFT). Every lap packet was assembled complete from its authoritative inventory, with its own chunks and envelope overhead.

| Lap packet | Total | Headroom | Risk | Context-limited | Risk |
|---|---|---|---|---|---|
| transport-L1 | 527,766 | 72,234 | LOW | 528,174 | LOW |
| transport-L2 | 586,274 | 13,726 | HIGH | 587,498 | HIGH |
| transport-L3 | 666,976 | -66,976 | HIGH | does not fit the window | HIGH |
| host-L1 | 492,787 | 107,213 | LOW | 493,195 | LOW |
| host-L2 | 550,157 | 49,843 | MEDIUM | 550,565 | MEDIUM |
| host-L2-conservative | 582,323 | 17,677 | HIGH | 583,547 | HIGH |
| transport-L3-zero-repair-growth | 601,196 | -1,196 | HIGH | 602,420 | HIGH |
| host-L3-if-allocated | 628,969 | -28,969 | HIGH | 631,417 | HIGH |

**Blocker.** Each child must carry its complete governing and dependency context, now including the larger admission helper and `selection.json`. Together with the plan's growth allowances, that leaves too little room:
- transport L2 is HIGH;
- host's conservative L2 is HIGH;
- a complete transport L3 cannot fit at all: even with zero repair growth it is 601,196, over 600,000;
- moving the third lap to host does not help: host L3 is 628,969.

No justified complete excerpt refinement closes a gap of over 86,000 bytes for transport L3 at the plan's growth. Fitting would mean omitting mandatory context or lowering allowances, so this candidate does not claim a fit.

**Alternatives for an owner decision (not adopted; each changes this candidate's A2/A5 gate):**
- **A. Exact-admission contingent laps.** Keep complete inventories and 3+2. Before code, require only both L1s, which are LOW. Admit each later lap only on its exact measured packet with at least 20,000 headroom.
  - Derived from the measured points, transport L2 then admits a cumulative repair of at most about 23,115 raw bytes, and host's conservative L2 a change-map growth of at most about 26,743.
  - Transport's third lap can never be dispatched with complete context. Any finding open after transport L2 goes to the owner as one plain question (RULE-12).
- **B. A different split.** For example, three children with the same five laps reallocated. This is not measured here and would need its own design and review.

**Usage.**
- The last numeric reading is O2's 23%; sizing laps 1–3 recorded none.
- Four calls since leave 64 admissible under the strict gate.
- Worst case is 7 amendment-review calls plus 53 code calls, 60 in total, with 4 to spare.

**Reproduce:**
- `python3 -I -B docs/supporting/claude-reviewer-continuity/sizing-amendment/lap-4/measure_lap4.py --mode draft`
- `python3 -I -B -m unittest discover -s docs/supporting/claude-reviewer-continuity/sizing-amendment/lap-4 -p test_lap4.py`
