Continue as the same Claude author in PLAN MODE with no tools. Make only these two precise corrections to your just-returned draft, preserving every other word and both variants. This is a bounded author correction, not another review, probe or implementation. Do not redesign or re-examine the entire plan. Return only the small structured patch requested.

A1: In candidate-validated-review.md the paragraph below accidentally demands future adapter qualification before any code exists. Replace it with two correctly ordered gates: O2 must observe the selected boundary before step2/code; every subsequent qualification thread must observe it before a qualified receipt or production review. Preserve all seven qualification threads and per-dispatch checks. Do not change candidate-strict.md.
EXACT BEFOREIMAGE:
     - **Unknown facts keep the route unqualified.** Until O2 and every qualification thread observe the sealed set, `environments: []` and the recheck at the exact binding, no receipt is `qualified`, no lap starts and RC2 writes no code (§11 step 1b).

A2: In proposal.md, the summary and limits say no probe has run, but section1 correctly records the completed Astra work observation. Make only minimal wording replacements clarifying that no new Claude-edition O2/qualification probe or RC2 product code has run. Preserve the completed Astra observation, proposed-only status, all choices and limits.
FULL CURRENT PROPOSAL:
---
type: plan-amendment
summary: Astra model amendment to the ready RC2 candidate (option A, the model edits), plus an optional, unapproved boundary change (option B, the boundary edits) for an exact owner decision. Nothing is approved, and no code, probe or review has run.
base_candidate_sha256: 650e96548900be819c9b58cf21b2a5ded71ada5075bd9812512ae72adba726ac
prior_ready_gate_sha256: 7a5e281a8f6e66e3ad0718d9d7839216e1d00236f14ddaada42a7a989e0a5890
status: proposed, not approved
---

# RC2 amendment: the Astra reviewer profile, and an optional boundary change

## 1. Where things stand

- **The current candidate.** An independent review found candidate `650e9654…` ready at RC2-plan lap 5 of 5. Its digest is not approved. It stays on disk unchanged, and the edits below build a new candidate from it.
- **The owner's answer.** The owner answered "Agreed": to Astra at `xhigh`, to checking its larger review window, and to keeping Sol only as an explicit alternative (`astra-model-amendment/interview.md` and `direction.json`). That sets a direction. It approves no digest, no lap and no implementation.
- **One synthetic thread at codex-cli 0.167.2** (`astra-model-amendment/observation.json`):
  - It ran with `-c model_context_window=500000`, for that process only, and `config/read` echoed 500,000.
  - `thread/start` showed `gpt-6-astra` at `xhigh` with provider `openai`, a read-only sandbox, no network, approval never and `environments: []`.
  - All three turns reported an effective window of 475,000.
  - The unchanged reserves (128,000, 64,000 and 64,000) admitted the staged flow, and both intentional fixture bugs were found.
  - The rollout still declared the 10 native tools, and no tool item appeared.
  - The global settings are unchanged.
- **What that observation is not.**
  - It is not a maximum-context stress test.
  - It does not qualify the future Claude-owned adapter, because it ran through the Codex-edition adapter.
  - It does not prove the backend's capacity.
  - The model catalog, cached by client 0.169.0, lists a 272,000 default, an 872,000 maximum and a 95% effective share. That is stated capability, not a native result.

## 2. Option A: the model change (model edits)

**In plain words.**
- The reviewer becomes Astra at `xhigh`.
- For each review, AMC asks Codex for a 500,000-token window, for that one process only, and checks that Codex reports 475,000 usable.
- With the same safety margins, that leaves 219,000 tokens for evidence. The old setup left 2,400.
- Your Codex settings are not touched.
- **But the other gate still fails.** At codex-cli 0.167.2 the reviewer's thread still offers the model 10 tools, and the model change does not fix that.
- **Under option A, no product code is written until a Codex release passes that gate.**

**What the edits change.**
- **The profile (§3.8).** Each fact is checked only where Codex exposes it:
  - model and effort at `config/read`, `model/list`, the `thread/start` response and each `turn_context`;
  - the 500,000 request at `config/read`;
  - the 475,000 effective window only at the bound counters.

  Counters are not treated as proof of the backend's maximum capacity.
- **Compaction.** How the larger window interacts with automatic compaction is unobserved. No compaction control is set or assumed, and any compaction still fails the attempt.
- **Sol.** It is used only by a separate recorded owner choice, with its own correction and receipt. It is never an automatic switch, and no new setting or interface is added.
- **Synchronized:**
  - the launch flags and the `config/read` checks (§6.5);
  - `requested_window` in the metadata, and the receipt's binding;
  - tests 1, 2 and 17;
  - O2's flags and records, and N2;
  - the host file's "Review lap" text and the records list;
  - the risks, the claims and §16.
- **The block, stated in the plan:**
  - §3.3 and §6.5 step 8;
  - §10: O2 is not run at 0.167.2, where it would only repeat a known failure;
  - §11 step 1b: RC2 stops before step 2.

**Unchanged:** the reserves, the byte limits, every start control, the no-declaration gate, and continuation staying unavailable.

## 3. Option B: an optional boundary change (boundary edits, applied after A)

**In plain words.**
- At this release, Codex will not hide its 10 tools from the reviewer. Option B accepts that and makes a narrower promise: **no review that used, or tried to use, a tool is ever accepted.**
- Before any project evidence, AMC records exactly which tools the thread shows, and refuses any change to that set.
- AMC stops the reviewer at the first sign of a tool call. That includes a request Codex sends for permission, which AMC refuses.
- Before keeping a verdict, AMC rechecks the complete native event log and the session record, and rejects any altered or unexplained history.

> **The tradeoff.** Option B cannot prove that the reviewer did not read something outside the packet before it was stopped. It only guarantees that such a review is thrown out. Option A promised that the reviewer could not reach anything at all. B is weaker. It deliberately changes that promise, it needs your exact authorization and its own independent review, and it is never presented as equivalent.

**What stays under B:**
- read-only sandbox, no network, approval never, no environment, no MCP, every start control and role isolation;
- a receipt for every qualification thread, requalification on any binding change, and a fresh seal at every dispatch.

**What B does not do:** provoke any native tool call, use a canary, or add a new isolation scheme.

**Unknown facts keep the route unqualified.** O2 and every qualification thread must observe all of these at the binding:
- the exact declared set;
- `environments: []`;
- the recheck, including the session record at the seal being a byte prefix of the final one.

**What B amends:**
- the summary, §1, §3.3, §6.1 and §6.3;
- §6.5 steps 5 and 9–11, §6.6, §6.7, §6.9 and §7;
- tests 2, 8, 10, 14 and 17;
- O2 and N2 (§10), and §11 step 1b;
- §12, the claims and the RC3 handoff (§14), and §16.

Historical reviews, receipts and verdicts are never rewritten. If you keep the strict promise, option A stands alone.

## 4. Pending choices (none decided)

1. Option A alone, or A plus B.
2. **One more RC2-plan lap, lap 6, for the selected candidate.** RC2-plan has used 5 of 5 laps. Without lap 6 the amendment cannot be reviewed or approved. Nothing resets.
3. **The reviewer for that lap.** One possibility is a transitional formal plan review through the existing tested Sol work route (`gpt-6.1-sol` at `xhigh`, the work's own driver), while the product reviewer remains Astra. This is not selected or authorized.
4. After the review, approval of the selected candidate's exact digest.
5. Sol as the product reviewer: only by its own recorded choice, correction and receipt. Nobody has requested it.

## 5. Recommended next step

Ask the owner one plain question:

"Do you keep the strict promise that the reviewer cannot reach any tool, and pause RC2 until a Codex release makes that possible (A)? Or do you accept the narrower promise that any review touched by a tool is thrown out, so RC2 can go on now (A + B)? Either way, may one more plan-review lap, lap 6, check the chosen version?"

- If going on with RC2 at this Codex release matters, A + B is the only path available, and only with the tradeoff above accepted in those words.
- Otherwise, A keeps the stronger promise and RC2 waits.
- After the answer:
  1. review the selected candidate in lap 6, with its complete diff and evidence;
  2. if it is ready, ask for approval of its digest;
  3. then run O2 under the selected option.

## 6. Size, laps and usage

- **Size.**
  - The pre-author projection is 588,620 bytes.
  - Estimated net growth, unmeasured: about 4.0 KB for A, and about 6.0 KB for A + B. Both are within the 8,000-byte allowance.
  - The orchestrator measures the exact serialization of the selected candidate, its complete diff and its evidence against 600,000 bytes, including the 12,000 reserve. If it does not fit, the work stops. No limit is raised.
- **Laps.** RC2-code is at 0 of 5. The RC3 budgets stay separate, and P3–P7 come only after RC1–RC3.
- **Usage**, under normal measured usage:
  - O2: 1 thread, when it runs;
  - `codex-qualify`: 7 threads;
  - a review cycle: about 13 threads.

## 7. Preserved

- The interview, word for word.
- Continuation stays unavailable.
- The 600,000-byte cap with its 12,000 reserve, and the token reserves.
- Ownership: Claude owns `claude/`; Codex owns `codex/` and its RC3 audit.
- No setting, default, permission or global configuration changes.
- The historical candidate, reviews and receipts.

## 8. Limits

- This is not approval, review, qualification or owner acceptance.
- No probe has run and no product code exists.
- It does not include installation, publication or a merge.


Return edits as objects {file,old,new}, each old a unique exact substring of the named current file. Allowed files: candidate-validated-review.md and proposal.md only. Also return summary. No other edits or output.
