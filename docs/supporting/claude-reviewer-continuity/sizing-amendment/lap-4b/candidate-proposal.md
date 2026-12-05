---
type: decision-proposal
summary: Lap-3 correction of the RC2 step-2 sizing proposal. It keeps the RC2-code split into transport and host, sharing the unchanged five laps 3+2 with host as the cross-part child. Admission goes through the work ReviewLedger, not the common split API. It adds deterministic selections, a repair sequence and complete regenerated inventories. For review and owner decision only; not adopted.
status: proposal
---

# RC2-code split: corrected proposal (sizing amendment, lap 4b: alternative B, three children)

- **Base plan:** `astra-model-amendment/lap-7/candidate.md` (`b6ee785a…`), which is unchanged.
- **Corrects:** lap-3's candidate (reviewed at `ed754fd8`) for the open findings L1-1, L1-5, L2-1, L2-3 and L3-1 to L3-4. See `responses.md` and `fix-map.json`.
- **Unchanged:**
  - product behaviour, the Astra/xhigh/500,000/475,000 profile, native guards and N1–N7;
  - the 600,000-byte ceiling including the 12,000 reserve;
  - the five shared code laps (3+2), normal usage and the earlier finding history.
- **Pinned at:** `765a92ee`.

<!-- requirements:begin -->
## Amended requirements (replace plan section 12's single RC2-code subject; nothing else changes)

**A1. Subjects and authority.** RC2-code splits into three children sharing the unchanged five laps (2+2+1):

| Child | Subject | Laps | Owns |
|---|---|---|---|
| `RC2-code/transport` | `rc2-code-transport` | 2 | the three new transport files |
| `RC2-code/host` (`cross_part`) | `rc2-code-host` | 2 | `amc_host.py`, `test_usage.py` and the receipt |
| `RC2-code/docs` | `rc2-code-docs` | 1 | `claude/CHARTER.md`, `host-claude.md`, `GLOSSARY.md`, `AGENTS.md` and `test_host_layer.py` |

- The split is declared in `lap-4b/rc2-code-split-declaration.json`.
- It takes effect only when an owner decision (`sizing-amendment/decision.md`) and an adoption record (`sizing-amendment/adoption.json`) bind the sha256 of this text, the declaration and `selection.json`.
- Nothing resets and no lap is added. Allocations are fixed once a ledger exists.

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
  2. `test_lap4b.py` passes;
  3. `measure_lap4b.py --mode adopted --revision <adoption commit>` shows every child's L1 fitting and no forecast lap HIGH. It reads every input from that commit, checks baseline trees separately, refuses differing working copies or an unverified adoption, and never falls back to draft. `--mode draft` is labelled DRAFT and cannot satisfy this gate;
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
- **Per-lap inventories** (`selection.json` `per_lap`): every lap packet is assembled complete. Lap 2 adds every earlier lap record. Lap 3 adds the fix change map: removed lines verbatim plus hunk references, at most 30,000 bytes under the plan's fix-diff bound.
- **Excerpts.** The plan and parent excerpts together cover every RC2-relevant parent line and every plan line except §10 step 1 (lines 818–866). Those lines define the completed, signed O2 pre-code observation; its outcomes are the supplied O1 and O2 records.
- **Charter.** `common/CHARTER.md` is complete in both children.
- **Applicable helpers in both:** `review_ledger.py`, `rc2_code_split.py`, the declaration and `selection.json` itself.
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
8. Settle when every child's last lap is ready at the final tree, with zero canonical open findings and identical inputs (`rc2_code_split.gate`), all suites pass and N1–N7 PASS.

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
- the subject and lap split;
- the work admission path, which replaces the canonical split admission;
- per-child inventories, which replace "this plan, complete" and the single-packet items 2–9 by the `selection.json` excerpts and allowances;
- the observer, which is measured (`b5e89118…`) and bound by O2's observer block but is not in child packets;
- the host change map, which replaces the diff (bound 53,236);
- the per-child forecast and settlement.

§14 "RC2-code settles when" gains the gate (A5 step 8). Nothing else in the base plan changes.

## Evidence and figures

**Measured result: the unchanged pre-code gate PASSES** (`measure_lap4b.py --mode draft`, labelled DRAFT). Every allocated lap packet, plus the conservative variants, is assembled complete from its authoritative inventory, with its own chunks and envelope overhead.

| Lap packet | Total | Headroom | Risk | Context-limited | Above HIGH | Risk |
|---|---|---|---|---|---|---|
| transport-L1 | 516,720 | 83,280 | LOW | 517,128 | 62,872 | LOW |
| transport-L2 | 575,228 | 24,772 | MEDIUM | 576,044 | 3,956 | MEDIUM |
| host-L1 | 437,695 | 162,305 | LOW | 438,103 | 141,897 | LOW |
| host-L2 | 496,136 | 103,864 | LOW | 496,136 | 83,864 | LOW |
| host-L2-conservative | 528,338 | 71,662 | LOW | 528,746 | 51,254 | LOW |
| docs-L1 | 344,459 | 255,541 | LOW | 344,459 | 235,541 | LOW |
| docs-L1-at-final-after-two-repairs | 449,348 | 150,652 | LOW | 449,756 | 130,244 | LOW |

**Why three children fit where two did not.** Each child carries only its own bodies, its own change map and its consumed surfaces, with every applicable governing and dependency input complete. Every plan line except the attributed §10 step-1 exception, and every RC2-relevant parent line, is quoted in at least one child.

The changes against lap 4, all justified by what each child owns or consumes:
- `register`, `claude-handoff.md` and the RC1 blocks leave transport. Transport consumes only `_usage_paths` and `read_windows`; host and docs quote the rest complete.
- Host's own bodies and change map cover two files instead of seven.
- Docs reviews once.

**Margin.** Transport L2 is MEDIUM but thin: 3,956 bytes above the HIGH threshold (headroom 23,956, context-limited).

**Schedule** (A5). The settling paths use 3, 4 or 5 laps. An owner decision follows:
- any finding at D1;
- any repair after T2 or H2;
- T2 ready but H1 not.

No hidden re-review, finding waiver or lap reset.

**Usage.**
- The last numeric reading is O2's 23%; sizing laps 1–3 recorded none.
- Four calls since leave 64 admissible.
- Worst case is 7 amendment-review calls plus 41 code calls (14 + 14 + 1 + 12), 48 in total, with 16 to spare.

**Reproduce:**
- `python3 -I -B docs/supporting/claude-reviewer-continuity/sizing-amendment/lap-4b/measure_lap4b.py --mode draft`
- `python3 -I -B -m unittest discover -s docs/supporting/claude-reviewer-continuity/sizing-amendment/lap-4b -p test_lap4b.py`
