---
type: decision-proposal
summary: Lap-3 correction of the RC2 step-2 sizing proposal. It keeps the RC2-code split into transport and host, sharing the unchanged five laps 3+2 with host as the cross-part child. Admission goes through the work ReviewLedger, not the common split API. It adds deterministic selections, a repair sequence and complete regenerated inventories. For review and owner decision only; not adopted.
status: proposal
---

# RC2-code split: corrected proposal (sizing amendment, lap 3)

- **Base plan:** `astra-model-amendment/lap-7/candidate.md` (`b6ee785a…`), which is unchanged.
- **Corrects:** lap-2's candidate (signed at `7a2f77d8`) for the open findings L1-1, L1-3 and L1-5, restated as L2-1, L2-2 and L2-3. See `responses.md` and `fix-map.json`.
- **Unchanged:**
  - product behaviour, the Astra/xhigh/500,000/475,000 profile, native guards and N1–N7;
  - the 600,000-byte ceiling including the 12,000 reserve;
  - the five shared code laps (3+2), normal usage and the earlier finding history.
- **Pinned at:** `155b84c0`.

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
- **Authoritative binding.** Before dispatch, `rc2_code_split.bind` records from git, at one commit:
  - the candidate: the commit, the whole `claude/` tree, and `common/` and `codex/` trees equal to the pinned base;
  - the complete packet-input manifest: the path, sha256 and bytes of every input, each committed there.

  It refuses a missing commit, an uncommitted input or a required input left out (`selection.json` `fixed` and `generated`).
- **Lap metadata.** `work_review_scope` holds the admitted scope (parent, parent limit, child, subject, lap, limit, `cross_part`, declaration sha256) and that binding, and `revisions.head` equals the bound commit.
- **Recording and settlement recompute.** `record` and `gate` recompute the binding from git and refuse any difference, such as a fabricated commit, a stale or altered input, or a nonexistent path. They never trust a caller's or the metadata's values.
- **Dispatch.** Use the existing qualified work route: the Codex-edition fresh adapter through the work driver with the request-byte guard, read-only, in a fresh session, with every author and orchestrator session forbidden.
  - It runs at the route's exact qualified binding, with no provider or model switch.
  - The usage gate runs before each lap.
  - The exact serialization is measured before dispatch: it must be at most 600,000 bytes including the reserve, and actual requests are guarded at 588,000.
- **Before any code, all of these must pass:**
  1. `rc2_code_split.adopted` verifies the committed adoption record: its sha256 bindings for the committed `amended-requirements.md`, the declaration, `selection.json`, this proposal, the decision and the base plan, and requirements equal to this proposal's marked part byte for byte (a fixture record is refused);
  2. `test_lap3.py` passes;
  3. `measure_lap3.py --mode adopted --revision <adoption commit>` shows every child's L1 fitting and no forecast lap HIGH. It reads every input from that commit, checks baseline trees separately, refuses differing working copies or an unverified adoption, and never falls back to draft. `--mode draft` is labelled DRAFT and cannot satisfy this gate;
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

All figures come from `measure_lap3.py --mode draft`, which is labelled DRAFT: it ran at the pin, with no adoption committed. Before code, the gate needs `--mode adopted --revision <adoption commit>`. Each child's packet is exactly `selection.json`'s fixed and generated inputs, `selection.json` and the real selector outputs included. These are forecasts, not admissions; each dispatch measures its exact packet.

| Child | S + 12,000 | L1 (lower-bound projection) | L2 | L3 |
|---|---|---|---|---|
| transport (allocation 3) | 514,902 | 518,314, LOW, headroom 81,686 | 578,215, MEDIUM, headroom 21,785 | 378,955, LOW |
| host (allocation 2, cross_part) | 479,952 | 483,335, LOW, headroom 116,665 | 543,236, MEDIUM | — |

Notes on the table:
- **Host L2, conservative.** Counting the change map's growth from a repair gives 575,909, MEDIUM, headroom 24,091.
- **Host's first lap after transport repairs:** 494,226, LOW.
- **Context-limited chunking** adds 408 bytes per extra chunk: transport L2 becomes 578,623, still MEDIUM.
- **Margins are thin.** HIGH starts below 20,000 bytes of headroom. Transport L2 (578,215) has 21,785 bytes of headroom below the 600,000 ceiling, so 1,785 above the HIGH threshold; context-limited (578,623), 21,377 of headroom, so 1,377 above HIGH. Host's conservative L2 (575,909) has 24,091 of headroom, so 4,091 above HIGH.

**Context window.** At 475,000, the final demand is:

| Child | At 3.699 bytes/token | At 3.0 bytes/token | Result |
|---|---|---|---|
| transport | 403,504 | 435,350 | fits |
| host | 394,048 | 423,540 | fits |

**Refinements used to stay out of HIGH.** All are attributed in `selection.json`, and each omitted range is quoted complete in the other child:
- transport no longer quotes plan lines 1–6, the §4 records list (235–248), §7 "In this work" (634–645), §11, or lines 1034–1071, nor O1's `exec_surface`, `continuation` and `matches_rc1_schema_facts`;
- host no longer quotes §3 item 3's transport-mechanism bullets (152–167);
- neither quotes §10 step 1 (818–866), the completed and signed pre-code definitions, whose outcomes are the supplied records;
- host quotes only the review subparser and register merge of `main()`;
- the prose in `selection.json` is compressed.

**Usage.**
- The last numeric reading is O2's 23%; the sizing reviews recorded none.
- Three calls since leave 65 admissible under the strict gate.
- Worst case is 8 amendment-review calls plus 53 code calls, 61 in total, with 4 to spare.

**Reproduce:**
- `python3 -I -B docs/supporting/claude-reviewer-continuity/sizing-amendment/lap-3/measure_lap3.py --mode draft`
- `python3 -I -B -m unittest discover -s docs/supporting/claude-reviewer-continuity/sizing-amendment/lap-3 -p test_lap3.py`
