---
type: log
summary: RC2 engineering closeout. The Claude edition's fresh Codex reviewer is qualified at its recorded binding and effectively ready in all three code children; raw verdicts, policy deferrals and limits are preserved. RC3, installation, landing, release and owner acceptance remain.
---

# RC2 review closeout

The exact hashes and bindings are in [rc2-review-validation.json](rc2-review-validation.json). The next stage is in [rc3-handoff.md](rc3-handoff.md). This closes plan step 10 of [`astra-model-amendment/lap-7/candidate.md`](astra-model-amendment/lap-7/candidate.md) (`b6ee785a…`). It is not another review or implementation round.

## Status

RC2 engineering is complete at the settled product trees:

| Tree | Hash |
|---|---|
| `claude` | `4607151d` |
| `common` | `97dcadb6` |
| `codex` | `0da4ea15` |

Root's settlement, [`resumption-2026-11-15/rc2-effective-review-readiness.json`](resumption-2026-11-15/rc2-effective-review-readiness.json), committed in `297df062`, verified at `8993f036` with no controller problem, settles all three RC2-code children.

That settlement is **effective readiness** under the adopted [review policy](../review-policy.md): attributed triage over unchanged raw records. It is not a raw ready verdict in every child, and it is not owner acceptance.

The closeout records still need root's verification, signature and commit. That is the plan's last RC2-code condition.

## RC2-code reviews

There were 5 shared laps (transport 2, host 2, docs 1), and 4 were used. Each review went through the independent Codex fresh route (`gpt-6.1-sol`, `xhigh`), with complete actual packets within 588,000 + 12,000 = 600,000 bytes.

| Child | Laps | Raw verdict (last lap) | Effective | Deferred | Unused |
|---|---|---|---|---|---|
| transport | 2 of 2 | **not ready** (lap 2, `01a1dfb8…`) | ready | L1-3 | 0 |
| host (`cross_part`) | 1 of 2 | ready (`01a1dfc3…`) | ready | none | 1 |
| docs | 1 of 1 | ready (`01a1dfc7…`) | ready | L1-1 | 0 |

The spare host lap is not needed, because host is ready and settlement holds. It is neither spent nor carried into RC3.

### Transport

- **Lap 1** (`dc205dbb`, `01a1df7c…`) raised four BLOCKING findings.
- **Root's triage** selected L1-1, L1-2 and L1-4 for repair, and reclassified L1-3 as MINOR, deferred.
- **The repair** is `f08d6db7`. It was locally tested, and N1–N7 were requalified before lap 2.
- **Lap 2** (`5a26b3f4`) marked L1-1, L1-2 and L1-4 RESOLVED, with no new findings. It marked L1-3 **NOT RESOLVED**.
- **Root** kept the deferral on the same trigger and impact.

The raw verdict stays not ready.

### The other subjects

- **Host lap 1** returned ready, with no finding.
- **Docs lap 1** returned ready, with one MINOR finding, which was deferred.
- **RC2-plan.** Its ledger has 7 laps: not ready, not ready, ready, not ready, ready, not ready, ready. Its final ready lap 7 resolved RC2-plan L6-1.
  - The original plan (`cb678794`) has the owner's launch approval in [`approval.json`](approval.json).
  - The amended plan's [`adoption.json`](astra-model-amendment/adoption.json) records `approved-for-gated-execution`. That is root's application of the owner's allowance decision, not a claim that the owner named this digest.
- **RC2-sizing-plan.** It stopped by the owner's instruction after 6 laps, all not ready ([`owner-review-stop.json`](sizing-amendment/owner-review-stop.json)).
  - Its own L6-1, distinct from RC2-plan's, remains locally checked and not independently re-reviewed.
  - The RC2-code split that followed was adopted as root's application of existing owner approvals ([`decision.md`](resumption-2026-11-15/decision.md)).

## Findings, by stable ID

| ID | Raw | Outcome |
|---|---|---|
| transport L1-1: resumed recording could certify missing or changed output | BLOCKING | RESOLVED at lap 2 |
| transport L1-2: a CRLF input could not complete a review | BLOCKING | RESOLVED at lap 2 |
| transport L1-3: an oversized MCP-name inventory can exceed the initialization envelope | BLOCKING | triaged MINOR, policy-deferred at laps 1 and 2; NOT RESOLVED in the lap-2 reply |
| transport L1-4: shutdown-time protocol activity could escape validation | BLOCKING | RESOLVED at lap 2 |
| docs L1-1: the AGENTS interruption timing omits the controlled pause | MINOR | policy-deferred |
| RC2-DOC-1: AGENTS "within P + B on every turn" overstates the first-turn bound | root observation | triaged MINOR, policy-deferred |
| RC2-A1 to RC2-A6: author observations | — | policy-deferred ([`author-triage.md`](resumption-2026-11-15/author-triage.md)) |

Every deferral is listed in [`docs/KNOWN-ISSUES.md`](../../KNOWN-ISSUES.md). None is an individual owner acceptance, a waiver or a compliance claim.

## Candidate, tests and checks

**The commits:**

| Commit | What it did |
|---|---|
| `632c9c9f` | the addendum |
| `8d0fbf55` | the adapter |
| `42fdc224` | the fixture correction |
| `f08d6db7` | the selected repairs |
| `6898c6bd` | the requalification, plus the AGENTS facts |

`common/` and `codex/` are unchanged from the pinned base `d10bf7bd`.

**Tests.** 488 in total: common 128, claude 105 and codex 255.
- They ran once each at the test source `f08d6db7`.
- They are reused, not rerun or relabelled. Since then, only `claude/AGENTS.md` has changed (2 lines), and no test reads it.

**Documentation checks** on the settled tree:
- `claude plugin validate claude` passed with the known distribution warnings;
- `plugin details` shows 8 skills and 5 agents, and both logs are byte-identical to earlier runs;
- the AGENTS frontmatter check prints `ok`;
- the inventory check passes.

**Native qualification.** [`rc2-native-qualification.json`](rc2-native-qualification.json) (`23764b07…`) records PASS for N1–N7 at `f08d6db7`, with codex-cli 0.167.2 and 12 threads. Root verified it, at `da414e6d…`.
- The receipt binds the modules `c9a0b4ee…` and `d9e0e252…`, the Astra/xhigh profile (500,000 requested, 475,000 observed), and the sealed 10-tool set `f6aebfc1…`.
- N4 ran only as the controlled live-process case.

**Earlier attempts** are historical evidence at their own bindings, archived unchanged. None is a current failure:
- attempt 1 at `8d0fbf55`: N1 FAIL, which was fixed by the additive fixture correction;
- attempt 2 at `42fdc224`: N1–N3 passed, then it stopped for triage at N4;
- the 14-thread PASS at `42fdc224`, superseded when a bound module changed.

## What RC2 claims, and what it does not

**RC2 claims** that the Claude edition's fresh Codex app-server route is qualified at the recorded binding. That covers the explicit start controls, the fixed reviewer profile, and the accepted-record guarantee below. Any bound change requires N1–N7 again.

**The accepted-record guarantee.**
- At codex-cli 0.167.2, every review thread still declares the 10 native tools bound by the receipt. `thread.environments` is `[]` and every start control is in effect, but no control removes the tools.
- Before any evidence, the seal binds that exact declared set.
- Any attempted or executed tool activity fails the attempt: an item other than `userMessage`, `agentMessage` or `reasoning`, a tool-call record, or a server request, refused or answered.
- A verdict is accepted only after two checks:
  - a bounded recheck of every dispatched turn's complete durable history;
  - after shutdown, a check of the complete protocol log and of unchanged rollout bytes.
- **The limit.** This is detection after the event. It keeps activity out of accepted records, but it is not containment or prevention, and it does not prove that a rejected thread lacked access. No thread is tool-free.

**RC2 does not claim:**
- Codex continuation, which is unavailable in this edition and stays unavailable in both editions;
- cross-host qualification, or either RC-integration verdict;
- installation, landing, merge, push, publication or release readiness;
- owner acceptance;
- that RC1 or the Astra observation qualifies this route;
- that 475,000 is the backend's maximum capacity.

Native reasoning content was never read.

## Known limitations

These are recorded as they stand, without a request for defensive fixes or another review:

- **L1-3.** An extreme local MCP-name inventory can push the initialization-only `thread/start` envelope past 600,000 bytes. The preflight admission still stops before any model turn or evidence. Recovery: reduce the inventory.
- **docs L1-1 and RC2-DOC-1.** Two AGENTS wording precisions. The canonical record's N4 timeline and first-turn counters are the authority.
- **RC2-A1 to RC2-A6** stay as triaged.
- **The guarantee's limits**, above.
- **The receipt is binding-specific.** Any change to codex-cli, the profile, the protocol schema, the rollout types, the features or the adapter modules requires N1–N7 again.
- **A driver quirk.** The qualification case driver's `open_findings` field parses the wrong heading. This is disclosed, and the canonical builder reads the lap's real section.

## What remains: not RC2

- **RC3.** Cross-host qualification and both `RC-integration` verdicts, each within its own five-lap cap and normal RULE-3 selection. Root measures the complete first packets and full cycles before RC3 coding, as deterministic preparation, not a new sizing-review loop. Already-authorized scope needs no new approval. See [rc3-handoff.md](rc3-handoff.md).
- **Not authorized here:**
  - installation, landing, merge, push, publication and release;
  - owner acceptance;
  - P3–P7, which wait until RC1, RC2 and RC3 settle;
  - the deliverable and Sites features.
- **Recorded for later.** The owner's approval of the exact lifecycle/Sites charter patch is in [`protected-wording-approval.json`](../codex-usage-feedback/resumption-2026-11-15/protected-wording-approval.json), patch `dd4b209f…`. It applies at its later dependency point. It is not an RC2 product edit, and it adds no hosting or publishing authority.
