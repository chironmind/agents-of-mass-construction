---
type: decision-proposal
summary: Lap-2 correction of the RC2 step-2 sizing proposal. It keeps the RC2-code split into transport and host, sharing the unchanged five laps 3+2 with host as the cross-part child. Admission goes through the work ReviewLedger, not the common split API. It adds deterministic selections, a repair sequence and complete regenerated inventories. For review and owner decision only; not adopted.
status: proposal
---

# RC2-code split: corrected proposal (sizing amendment, lap 2)

- **Base plan:** `astra-model-amendment/lap-7/candidate.md` (`b6ee785a…`), which is unchanged.
- **Corrects:** `implementation/step-2-attempt-1/sizing-decision-proposal.md`, whose findings L1-1 to L1-6 are answered in `responses.md`.
- **Pinned at:** `f7da3707`. The `claude/`, `common/` and `codex/` trees are equal to those at `ef7094d7`.
- **Unchanged:**
  - product behaviour, the Astra/xhigh/500,000/475,000 profile, native guards and qualification N1–N7;
  - the 600,000-byte ceiling including the 12,000 reserve;
  - the five shared RC2-code laps, normal usage, and no quota change.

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
- **Authoritative scope.** Each lap's metadata `work_review_scope` must equal the admitted scope (parent, parent limit, child, subject, lap, limit, `cross_part`, declaration sha256), plus:
  - `candidate`: the commit and the `claude/`, `common/` and `codex/` trees;
  - `evidence`: the sha256 of every packet input.
- **Immutable bindings.**
  - The candidate is the `claude/` tree at the lap's commit. `common/` and `codex/` must equal the pinned base.
  - Every input is read from that commit and must equal its working bytes.
  - The packet and the instructions are bound by sha256.
- **Dispatch.** Use the existing qualified work route: the Codex-edition fresh adapter through the work driver with the request-byte guard, read-only, in a fresh session, with every author and orchestrator session forbidden.
  - It runs at the route's exact qualified binding, with no provider or model switch.
  - The usage gate runs before each lap.
  - The exact serialization is measured before dispatch: it must be at most 600,000 bytes including the reserve, and actual requests are guarded at 588,000.
- **Before any code, all of these must pass:**
  1. the decision and the adoption record exist and bind the digests above;
  2. `test_rc2_code_split.py` passes;
  3. `measure_lap2.py`, regenerated with every adopted file replacing its allowance, shows every child's L1 fitting and no forecast lap HIGH;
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
- **Excerpts.** The plan and parent excerpts together cover every plan line and every RC2-relevant parent line.
- **Charter.** `common/CHARTER.md` is complete in both children.
- **Applicable helpers in both:** `review_ledger.py`, `rc2_code_split.py` and the declaration.
- **Transport sees host:** the complete source of `register`, `_usage_paths`, `read_windows` and every other top-level `amc_host.py` name the candidate transport modules reference, with their depth-1 same-module callees complete. Allowance: base plus 7,000.
- **Host sees transport:** every top-level definition in the two transport modules that the candidate `amc_host.py` references by name, or whose source contains a contract token, complete, with the signatures and docstrings of its same-module callees. Allowance: 20,000.
- **Allowances for text not yet written or adopted:**

  | Text | Allowance |
  |---|---|
  | Instructions, each child | 4,000 |
  | These requirements | 12,000 |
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

All figures come from `estimate.json` and `forecast.json`, regenerated with `measure_lap2.py`. They are serialized bytes from the work driver's framing, with placeholders at full allowance sizes. These are forecasts, not admissions: each dispatch measures its exact packet.

| Child | S + 12,000 | L1 (lower-bound projection) | L2 | L3 |
|---|---|---|---|---|
| transport (allocation 3) | 509,995 | 513,463, LOW, headroom 86,537 | 573,364, MEDIUM, headroom 26,636 | 378,601, LOW |
| host (allocation 2, cross_part) | 471,972 | 475,411, LOW, headroom 124,589 | 535,312, LOW | — |

Notes on the table:
- **Transport L3.** Adding the plan excerpt, charter, requirements and helpers to its findings-and-fix scope gives 514,084, still LOW.
- **Host L2, conservative.** Counting the change map's growth from a repair gives 567,985, MEDIUM, headroom 32,015.
- **Host's first lap at a later candidate.** After transport repairs (A5 step 7), host's first lap is 486,302, LOW.

**Context-limited dispatch.** At the profile's 475,000 window and 256,000 reserves, using lap 7's 3.699 bytes/token and a stricter 3.0:

| Child | Final demand at 3.699 | Final demand at 3.0 | Result |
|---|---|---|---|
| transport | 402,193 | 433,733 | fits |
| host | 391,906 | 420,899 | fits |

Context-limited chunking adds one more chunk envelope (408 bytes) per packet: transport L2 becomes 573,772 and host L2 becomes 535,720.

**Largest parts, transport:**

| Part | Bytes |
|---|---|
| New-file allowances | 160,067 |
| Plan excerpt | 87,733 |
| O1 (O0 complete) | 80,977 |
| O2 | 33,735 |
| Charter | 21,939 |
| Interfaces | 19,188 |
| Host selection (5 functions + 7,000) | 13,051 |

**Largest parts, host:**

| Part | Bytes |
|---|---|
| Modified candidates | 134,729 |
| Plan excerpt | 83,710 |
| Change map | 57,138 |
| Receipt | 26,839 |
| Charter | 21,939 |
| Transport selection | 21,546 |
| Parent | 16,535 |
| Interfaces | 14,844 |
| O2 excerpt | 12,084 |

**Usage.**
- 23% allows 68 calls.
- O2 and sizing lap 1 have since used 2 calls, leaving 66.
- Planned use is 1 amendment-review call (9 worst case) plus 53 worst-case code calls, 62 in total, with 4 to spare at the planning value. The 53 is the longest settling path, 41 (13 + 14 + 14), plus one 12-call requalification for a fix after the limit, which then goes to the owner.

**The unsplit plan** stays as measured: 853,165, over by 253,165.

**Reproduce:**
- `python3 -I -B docs/supporting/claude-reviewer-continuity/sizing-amendment/lap-2/measure_lap2.py`
- `python3 -I -B -m unittest discover -s docs/supporting/claude-reviewer-continuity/sizing-amendment/lap-2 -p test_rc2_code_split.py`
