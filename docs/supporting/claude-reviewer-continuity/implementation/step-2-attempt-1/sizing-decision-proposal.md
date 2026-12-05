---
type: decision-proposal
summary: RC2 step 2 sizing came out over the ceiling. The complete first RC2-code packet measures 853,165 bytes against the 600,000 ceiling. This proposes splitting RC2-code into RC2-code/transport and RC2-code/host, using attributed excerpts, with the unchanged 5-lap budget shared between them. For the owner to decide only; not adopted, not reviewed, not approved.
status: proposal
---

# RC2-code sizing: decision proposal

This is for the owner to decide. It has not been adopted, reviewed or approved. The active plan is unchanged and RC2 stays stopped before code.

Pinned starting HEAD: `ef7094d7e19096a617dedae0861316272d0d2713`. At measurement time HEAD was `deb7c432`, which differs only in `implementation/step-2-attempt-1/metadata.json` and `session-handoff.md`; neither is a measured input.

The plan is `astra-model-amendment/lap-7/candidate.md` (`b6ee785a…`), under authority `adoption.json` (`80f9032d…`). Unchanged: the 600,000-byte ceiling including the 12,000 reserve, 5 RC2-code laps, normal usage, no quota change, and the Astra/xhigh/500,000/475,000 profile.

All figures are serialized bytes from the work review driver's own framing (`assemble`, `encoded`, `request_bytes.serialized`), measured with placeholders at the full allowance sizes. Reproduce them with `measure_rc2_code.py` and then `build_outputs.py`.

## 1. What the current plan measures

| Packet (section 12, complete) | Bytes |
|---|---|
| S, the logical packet | 841,165 |
| S + 12,000 reserve | **853,165**, over by **253,165** |
| Actual-request projection (thread/start, preflight, 6 maximal chunks, final turn, reserve) | 857,915 |
| Context (P + B + 256,000 ≤ 475,000) at lap 7's 3.699 bytes/token, and at 3.0 | stops: no chunk room before the evidence ends |

Largest serialized parts:

| Part | Bytes |
|---|---|
| Plan | 118,303 |
| O1 (with the 470-hash-map substitution) | 111,670 |
| Diff bound | 89,914 |
| `test_codex_review.py` allowance | 84,948 |
| Observer | 76,036 |
| `amc_codex_review.py` allowance | 64,392 |
| Modified candidate bodies (7 files) | 134,729 |
| O2 | 32,170 |
| Receipt | 26,839 |
| Parent excerpt | 25,392 |
| Interfaces | 19,188 |
| Framing | 16,098 |

Forecast for the current plan (`rc2-code-forecast.json`):

| Lap | Bytes | Risk |
|---|---|---|
| L1 | 857,915 | HIGH (over) |
| L2 | 917,816 | HIGH (over); 983,162 if the repair's diff growth is counted |
| L3 | 544,527 | MEDIUM |
| L4 | 593,537 | HIGH (headroom 6,463) |
| L5 | 642,546 | HIGH (over) |

## 2. Why a single leaner packet is not enough (measured reason)

Some parts of one RC2-code packet are fixed, even in its leanest form:

| Fixed part | Bytes |
|---|---|
| New files at their allowances | 160,067 |
| O2, complete | 32,170 |
| RC1 blocks | 4,626 |
| Receipt | 26,839 |
| Checks | 10,342 |
| Reserve | 12,000 |
| Framing | 16,098 |
| Request overhead | 4,750 |
| **Total** | **266,892** |

Adding the leanest excerpts measured below brings this to 535,041:

| Leanest excerpt | Bytes |
|---|---|
| Plan excerpt | 89,395 |
| O1 trimmed | 102,433 |
| Interfaces | 19,188 |
| Change map | 57,133 |

The minimal authority and parent excerpt add 21,134, and the modified files cut to their changed regions add at least 33,317. That gives **589,492**: L1 is HIGH (headroom 10,508) and L2 is over (≈649,392). It would also drop the complete modified-file bodies. So a leaner single packet cannot keep review complete under this ceiling.

## 3. The proposal: split RC2-code (plan section 12's own example)

### Subjects and ownership

| | `RC2-code/transport` | `RC2-code/host` |
|---|---|---|
| Code | `claude/scripts/amc_codex_rpc.py`, `claude/scripts/amc_codex_review.py`, `claude/tests/test_codex_review.py` | `claude/CHARTER.md`, `claude/reference/host-claude.md`, `claude/scripts/amc_host.py`, `claude/tests/test_usage.py`, `claude/tests/test_host_layer.py`, `claude/GLOSSARY.md`, `claude/AGENTS.md` |
| Behaviour | §3; §6.2–§6.9, the recording wrapper and transaction included (they live in `amc_codex_review.py` per §4); §7 product; §8 for the wrapper; §9 tests 1–15 | §6.1, §6.10, §6.11; §8's retirement of `codex-meta`; §9 tests 16–20; the AGENTS.md verified-facts entry |
| Receipt findings | N1–N6 | N7 |
| Findings owned | every finding on the code and behaviour above (`owned_finding_ids`) | every finding on the code and behaviour above |
| Lap allocation (common split: `starting_lap` 1 + `allocation`) | 3 | 2 |

The two allocations, 3 + 2, are the unchanged RC2-code budget of 5. Nothing resets and no lap is added.

### Integration interfaces

Each interface is owned by the side that defines it, and both packets carry it:

- `register` exposes `codex-review`, `codex-qualify` and the `review` wrapper. The host registers them; transport implements them.
- The usage reader consumes the attempt-manifest, sidecar and receipt fields (`transport`, `dispatch.attempt_id`, `session_id`, and the probe attempt and thread ids). Transport writes them; the host reads them.
- The reviewer base `~/.local/share/amc/claude-edition-reviewer-cwd`, with `AMC_CLAUDE_REVIEWER_CWD`, is shared.
- The "Review lap" result lines: transport prints them and the host documents them.
- Test 19's no-cross-import check: a host test over transport files.

### Shared integration gate

This is deterministic; it is not a lap. RC2-code settles only when both children are ready and all of these hold:

1. Both final ready laps are at one candidate `source_revision`. If either side's integration surface changes later, its owning child takes its next lap within its allocation.
2. The three suites pass separately at that revision.
3. N1–N7 pass at that exact binding.
4. The inventory check passes, and `claude plugin validate` and `plugin details` are unchanged (8 skills, 5 agents).
5. Each child's packet carried the other child's surface at that revision.

### Measured proposed packets

Inventories with sha256 are in `split-proposal-manifest.json`.

**`RC2-code/transport`** (L1 measured; the projection includes the reserve)

| Item | Bytes |
|---|---|
| S | 494,709 |
| S + 12,000 | 506,709 |
| Projection | **510,117** |

| Part | Bytes |
|---|---|
| Plan excerpt (quoted lines 1–12, 143–292, 320–592, 598–773, 801–956, 1034–1083, 1114–1151; omitted ranges named with sha256) | 89,395 |
| Adoption, review gate, owner decision, approval, `claude-handoff.md` | 10,614 |
| Parent lines 1–14 and 76–189 | 10,520 |
| RC1 blocks, complete | 4,626 |
| O1 with the substitution, less 9 historical step-1 blocks carried by sha256 | 102,433 |
| O2, complete | 32,220 |
| `amc_check` interfaces, the complete item-4 set | 19,188 |
| Review schema | 1,772 |
| New files at their allowances | 160,067 |
| Host surface: base `_usage_paths`, `select_codex_sessions`, `_lap_sessions` and `register`, plus the existing 7,000 `amc_host.py` growth allowance | 11,192 |
| Receipt | 26,839 |
| Checks | 10,342 |
| Framing | 15,501 |

**`RC2-code/host`** (L1 measured; the projection includes the reserve)

| Item | Bytes |
|---|---|
| S | 467,268 |
| S + 12,000 | 479,268 |
| Projection | **482,767** |

| Part | Bytes |
|---|---|
| Plan, **complete** | 118,303 |
| Full authority chain, the handoff and the wording diff | 14,060 |
| Parent lines 1–75, 190–303 and 331–350 | 16,544 |
| RC1 blocks, complete | 4,800 |
| O1 excerpt (identities, `o0.exec_surface`, `o0.continuation`, `o1.rollout`, `o1.thread_started_notification`, `o1.notifications`; all other blocks by sha256) | 14,013 |
| O2, complete | 34,426 |
| Interface excerpt (`_parse_list`, `parse_frontmatter`, `parse_frontmatter_text`, `validate_meta`, `main`) | 10,492 |
| Review schema | 1,772 |
| 7 modified candidate bodies, complete | 134,729 |
| Transport surface (**new allowance**, 12,000 raw) | 12,981 |
| Receipt | 26,839 |
| Change map (bound 53,236 raw) | 57,133 |
| Checks | 10,342 |
| Framing | 10,834 |

### Per-lap forecasts

These use the same section-12 rules. They are forecasts, not admissions.

| Lap | Transport | Host |
|---|---|---|
| L1 | 510,117, headroom 89,883, LOW | 482,767, headroom 117,233, LOW |
| L2 | 570,018, headroom 29,982, MEDIUM | 542,668, headroom 57,332, MEDIUM (575,341 with the change map's repair growth counted, still MEDIUM) |
| L3 | 407,859, headroom 192,141, LOW (497,254 if the plan excerpt is added) | — |

Context fits for both children's L1 at 3.699 bytes/token: final demand 401,288 for transport and 393,894 for host, against 475,000. It also fits at 3.0 bytes/token: 432,618 and 423,351.

Usage: the latest Codex weekly reading is 23%; 92% is admissible (95 − 3). That leaves room for 69 calls at the 1% planning value, i.e. 5 cycles of 13 calls (65%), ending at 88% if the window does not reset. The split needs the same 65%. Claude weekly is 6%.

## 4. Exactly which current-plan requirements would change

1. **§12 Subjects.** RC2-code becomes a split parent with the two children above, allocations 3 + 2, through the common split declaration. The plan requires an owner decision for this and says it resets nothing.
2. **§12 item 2, "this plan, complete".** It stays complete in host. Transport gets the attributed excerpt; its omitted ranges are §1–§2, §6.1, §6.10, tests 16–20, the §12 estimate and forecast, and §14's RC3 and later-continuation parts. All of them are in host.
3. **§12 item 2, parent parts.** Split by child, as above. The union is the complete-estimate excerpt, lines 1–303 and 331–350.
4. **§12 item 3, O1.** Transport keeps it complete with the allowed substitution, except 9 historical blocks carried by sha256: `plan_checks`, `blockers`, `corrections_needed`, `non_blocking_observations`, and `o1.budget_gate`, `login_status`, both `native_rate_limits_*` and `rate_limit_comparison`. Host gets the named excerpt. O2 complete, both RC1 blocks complete and the receipt allowance are unchanged, in both children.
5. **§12 item 4, interfaces.** The complete set goes to transport; host gets the excerpt above.
6. **§12 items 5 and 6.** Modified bodies go to host only; new files to transport only. Each child sees the other side's surface: transport through a base quote plus the existing 7,000 allowance; host through a **new 12,000-byte allowance**.
7. **§12 item 6, observer.** It is measured (73,571 bytes, `b5e89118…`) but sent to neither child. It is carried by sha256 plus O2's observer block. It is a work-only probe client outside the RC2-code inventory, the root verified it at step 1b, and its outputs are supplied complete.
8. **§12 item 8, diff.** Host gets a lossless change map: zero-context hunks, removed lines quoted verbatim, and additions given as candidate line ranges, because the candidate bodies are complete. Its bound is 7,645 + 30,591 + 15,000 = 53,236, instead of 83,827. Transport has no diff.
9. **§12 forecast and §14 "RC2-code settles when".** These become per child, plus the shared integration gate.

Nothing else changes. That covers product behaviour, admission, the profile, N1–N7, the ceiling, the reserve, the usage policy and the 5-lap total.

## 5. Tradeoffs and options

- **Tradeoff.** No single reviewer sees both modules complete. Integration faults are caught only through the shared surfaces and the gate. Host has 2 laps, and transport's third lap has the narrower findings-and-fix scope. The allocations could equally be 2 + 3; that is the owner's choice.
- **Options.**
  - (a) Adopt this split as a plan amendment. It is a genuine amendment, so its plan review gets a fresh configured allowance, but it still needs review and owner approval. RC2-code's 5 laps stay unchanged.
  - (b) Keep the plan as it is. RC2 stays stopped before code, because the estimate is over.
  - (c) Choose another split.
