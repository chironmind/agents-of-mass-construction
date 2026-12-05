---
type: review
summary: Codex lap 1 on vendor-split steps 2-6 (bd00d80a..fec6df00): not ready, 4 blocking; all 4 fixed.
lap: 1
verdict: not ready
codex_session: 01a1b169-247a-77e3-857e-bb9817a82372
reviewer: codex
reviewer_model: gpt-6-astra
reviewer_effort: xhigh
reviewed: fec6df00
---

# Codex lap 1 on steps 2-6

## Prompt

You are the adversarial reviewer (RULE-3) of an implementation in the AMC repository in the current directory. This is lap 1 on steps 2 to 6 of the vendor split (stage A, Claude's half). Read only: docs/supporting/vendor-split/plan.md (the approved plan: its Decisions table, steps 2 to 6, and the interview, which holds the maintainer's decisions D1-D26 and E1-E3 word for word), docs/supporting/vendor-split/codex-handoff.md, the diff `git diff bd00d80a fec6df00` (and `git log --format='%h %s%n%b' bd00d80a..fec6df00` for each step's intent and the maintainer's charter approval), and any file under common/, claude/ and codex/ as it now stands. Do not read other docs/supporting/ files, except docs/supporting/codex-plugin/review-followup/validation.md.

What steps 2 to 6 must do: Charter Draft 9 (approved by the maintainer) with the Claude addendum and split glossaries; the review loop (D1, D2, D25 lap metadata and the self-ignoring temp folder, E1); known issues by the user's decision and decision records (D5, D8, E2); approvals, intake, resume, lock and context (D6, D7, D10, D11, D13, D14, D20); settings, PR merge, AGENTS.md markers (D17, D16, E3); a host-neutral pass of common/reference; the guides; and the handoff Codex needs for stage B. Claude never edits codex/.

Review as an adversary, only for what matters:
1. Places where common/ or claude/ now contradicts a maintainer decision (D1-D26, E1-E3), the approved Charter Draft 9, or another common procedure: a step that can no longer be followed, a record lost, a loop that never stops, an approval or merge that can happen without its question, a decision record or known-issue path that the checks reject.
2. The Claude edition: a host action the common procedures name that claude/reference/host-claude.md no longer defines or defines inconsistently; a `<check>` command a procedure calls that does not exist or takes other arguments; text moved to the host that lost a step.
3. Host-specific behaviour still in common/ that would stop the Codex edition from adopting it, or a host interface or handoff item stage B could not implement as written.
4. Tests that pass but no longer check what they claim; behaviour that was tested before and is not now.
5. Keys, tokens or other secrets in any file you read (RULE-17).
Suggest no speculative edge cases.

A finding is BLOCKING only if it would change behaviour (a broken stage, a lost record, wrong numbers, a failing run); anything else is MINOR (RULE-12). No prose style, formatting or line wrapping. Report at most 10 findings, most important first, each with its file, line (null if none), the problem in one or two sentences, and one concrete fix.

`resolved` is an empty list.

Verdict: "ready", "ready with edits" or "not ready".

## Reply

### Findings

1. **BLOCKING** — `claude/reference/host-claude.md:207` — The approval handler stages its decision record before entering merge Inputs, which requires a clean checkout, so an approved merge immediately becomes a blocker. At a plan approval with a spec-change proposal, the same staged record violates the stray check allowing only the proposal's target documents. **Fix:** Commit the decision record before entering either path, retaining B for the subsequent approval or merge commit body.
2. **BLOCKING** — `common/reference/stages/merge.md:20` — The candidates file and its linked decisions are assigned to the orchestrator, but omitted from the closeout writer's inputs, which the checker inherits. Because the hand-in forbids documents outside those inputs, the workers cannot reliably report candidate dispositions or perform D5's required check that none remain undecided. **Fix:** Add issue-candidates.md, KNOWN-ISSUES.md and their linked decision records explicitly to the closeout writer and checker inputs.
3. **BLOCKING** — `common/reference/settings.md:57` — Settings commits amc.json before Project setup creates the progress page and writes progress_url, including null when artifacts are unavailable. Project setup then skips its amc.json commit because settings supposedly committed it already, leaving first-time settings setup dirty and the progress setting uncommitted. **Fix:** Run project setup's settings-producing actions before committing amc.json and the settings decision records.
4. **BLOCKING** — `common/reference/stages/build.md:83` — The common procedure unconditionally ends the run after a wave's continue answer, retaining Claude's behaviour despite D15 explicitly making this per vendor. Adopting it changes Codex ordinary-chat builds, which must continue within build, and provides no host action for Codex's controller-managed wave boundary. **Fix:** Delegate the wave-stop and continuation mechanism to a defined host action, retaining only wave ordering and the continue-or-stop decision in common.

**Verdict:** not ready

## Open findings

1. **S26-L1-1** **BLOCKING** — `claude/reference/host-claude.md:207` — The approval handler stages its decision record before entering merge Inputs, which requires a clean checkout, so an approved merge immediately becomes a blocker. At a plan approval with a spec-change proposal, the same staged record violates the stray check allowing only the proposal's target documents.
2. **S26-L1-2** **BLOCKING** — `common/reference/stages/merge.md:20` — The candidates file and its linked decisions are assigned to the orchestrator, but omitted from the closeout writer's inputs, which the checker inherits. Because the hand-in forbids documents outside those inputs, the workers cannot reliably report candidate dispositions or perform D5's required check that none remain undecided.
3. **S26-L1-3** **BLOCKING** — `common/reference/settings.md:57` — Settings commits amc.json before Project setup creates the progress page and writes progress_url, including null when artifacts are unavailable. Project setup then skips its amc.json commit because settings supposedly committed it already, leaving first-time settings setup dirty and the progress setting uncommitted.
4. **S26-L1-4** **BLOCKING** — `common/reference/stages/build.md:83` — The common procedure unconditionally ends the run after a wave's continue answer, retaining Claude's behaviour despite D15 explicitly making this per vendor. Adopting it changes Codex ordinary-chat builds, which must continue within build, and provides no host action for Codex's controller-managed wave boundary.

## Outcome

2026-11-06. Laps used: 1 of 5.
- S26-L1-1: the decision record is committed alone before a merge or a step whose clean or stray check comes first (`stage-common.md` → "Commits"; the host's "An approval with the clear" step 2).
- S26-L1-2: the closeout writer's and checker's inputs gain the candidates file, the known issues list and their linked decision records (`stages/merge.md` → "Closeout").
- S26-L1-3: `amc:settings` writes the changed keys, then runs project setup from step 2, whose step 4 commits `amc.json` with anything setup wrote and the decision records.
- S26-L1-4: the wave stop keeps only the order and the continue-or-stop question in common; how the next wave gets its context is `<host>` → "Clear" (Claude: the run ends, as before).
Fix commit: the next commit after fec6df00. follow-up review: due (lap 2).
