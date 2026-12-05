---
type: review
summary: Codex lap 2 on vendor-split steps 2-6 (fix 9d286714): not ready; lap 1's four resolved, 2 new blocking, both fixed.
lap: 2
verdict: not ready
codex_session: 01a1b171-8b84-7b80-a31a-4a3dd873aaff
reviewer: codex
reviewer_model: gpt-6-astra
reviewer_effort: xhigh
reviewed: 9d286714
---

# Codex lap 2 on steps 2-6

## Prompt

You are the adversarial reviewer (RULE-3) of an implementation in the AMC repository in the current directory. This is lap 2 on steps 2 to 6 of the vendor split. Read only: docs/supporting/vendor-split/plan.md (the approved plan and the maintainer's decisions), docs/supporting/vendor-split/review/steps2-6-lap-1.md (lap 1 and its Outcome), the fix's diff `git show 9d286714`, and files under common/ and claude/ as they now stand. Do not read other docs/supporting/ files.

Lap 1's open findings, verbatim:
1. S26-L1-1 BLOCKING claude/reference/host-claude.md:207 — The approval handler stages its decision record before entering merge Inputs, which requires a clean checkout, so an approved merge immediately becomes a blocker. At a plan approval with a spec-change proposal, the same staged record violates the stray check allowing only the proposal's target documents. Fix: Commit the decision record before entering either path, retaining B for the subsequent approval or merge commit body.
2. S26-L1-2 BLOCKING common/reference/stages/merge.md:20 — The candidates file and its linked decisions are assigned to the orchestrator, but omitted from the closeout writer's inputs, which the checker inherits. Because the hand-in forbids documents outside those inputs, the workers cannot reliably report candidate dispositions or perform D5's required check that none remain undecided. Fix: Add issue-candidates.md, KNOWN-ISSUES.md and their linked decision records explicitly to the closeout writer and checker inputs.
3. S26-L1-3 BLOCKING common/reference/settings.md:57 — Settings commits amc.json before Project setup creates the progress page and writes progress_url, including null when artifacts are unavailable. Project setup then skips its amc.json commit because settings supposedly committed it already, leaving first-time settings setup dirty and the progress setting uncommitted. Fix: Run project setup's settings-producing actions before committing amc.json and the settings decision records.
4. S26-L1-4 BLOCKING common/reference/stages/build.md:83 — The common procedure unconditionally ends the run after a wave's continue answer, retaining Claude's behaviour despite D15 explicitly making this per vendor. Adopting it changes Codex ordinary-chat builds, which must continue within build, and provides no host action for Codex's controller-managed wave boundary. Fix: Delegate the wave-stop and continuation mechanism to a defined host action, retaining only wave ordering and the continue-or-stop decision in common.

First, for each finding in order, say RESOLVED or NOT RESOLVED with evidence. Then review the whole of steps 2 to 6 again (`git diff bd00d80a 9d286714`), only for what matters: contradictions with a maintainer decision or Charter Draft 9, a host action common names that claude/reference/host-claude.md does not define, a <check> command a procedure calls that does not exist, host-specific behaviour left in common that the Codex edition could not adopt, lost records or steps. Do not repeat a lap-1 finding unless it is NOT RESOLVED. Suggest no speculative edge cases. Flag keys, tokens or other secrets (RULE-17).

A finding is BLOCKING only if it would change behaviour; anything else is MINOR (RULE-12). Report at most 10 findings, each with its file, line (null if none), the problem in one or two sentences, and one concrete fix.

Verdict: "ready", "ready with edits" or "not ready".

## Reply

### Earlier findings

1. **RESOLVED** — claude/reference/host-claude.md:210 now commits the decision record before acting and retains B for the approval or merge commit.
2. **RESOLVED** — common/reference/stages/merge.md:26 explicitly supplies candidates, known issues and linked decisions to the writer, and line 44 gives the checker those same inputs.
3. **RESOLVED** — common/reference/settings.md:57 now runs project setup before its settings commit, with common/reference/session.md:44 placing progress creation before that commit.
4. **RESOLVED** — common/reference/stages/build.md:84 delegates wave continuation to the host's Clear action, and claude/reference/host-claude.md:187 defines Claude's existing behavior.

### Findings

1. **BLOCKING** — `common/reference/stages/build.md:61` — Recording a candidate replaces the previous immediate known-issue commit, but neither this step nor “Known issues” commits the candidate file when its decision is postponed until merge. The next builder's stray check at line 54 therefore treats the orchestrator's own uncommitted candidate record as an out-of-worktree write and blocks the build. **Fix:** Commit candidate-record additions and updates before processing another builder's stray check, even when the user's disposition is deferred until merge.
2. **BLOCKING** — `common/reference/settings.md:24` — Selecting nothing jumps directly to Finish without committing the answer's decision record; selecting existing values likewise reaches project setup's instruction to skip the commit when amc.json is unchanged. These ordinary paths leave answers unrecorded or their records uncommitted, contradicting D8 and RULE-1/RULE-18. **Fix:** Commit the settings questions' decision records on both unchanged-settings paths without rewriting amc.json.

**Verdict:** not ready

## Open findings

1. **S26-L2-1** **BLOCKING** — `common/reference/stages/build.md:61` — Recording a candidate replaces the previous immediate known-issue commit, but neither this step nor “Known issues” commits the candidate file when its decision is postponed until merge. The next builder's stray check at line 54 therefore treats the orchestrator's own uncommitted candidate record as an out-of-worktree write and blocks the build.
2. **S26-L2-2** **BLOCKING** — `common/reference/settings.md:24` — Selecting nothing jumps directly to Finish without committing the answer's decision record; selecting existing values likewise reaches project setup's instruction to skip the commit when amc.json is unchanged. These ordinary paths leave answers unrecorded or their records uncommitted, contradicting D8 and RULE-1/RULE-18.

## Outcome

2026-11-06. Laps used: 2 of 5. S26-L1-1 to S26-L1-4 resolved (this lap).
- S26-L2-1: a candidates-file addition or update is committed at once (`stage-common.md` → "Known issues"; `stages/build.md` step 3).
- S26-L2-2: an unchanged `amc:settings` answer commits its decision records alone as `settings: unchanged by user` (`settings.md`, `session.md` → "Project setup" step 4).
Fix commit: the next commit after 9d286714. follow-up review: due (lap 3).
