---
type: review
summary: Spec review lap 1: run boundary read rule too absolute (blocking); risk report's brief split guidance conflicts with shared files (minor).
lap: 1
verdict: not ready
reviewer: codex
codex_session: 01a24852-60e1-7300-af49-999d97eecf14
reviewer_model: gpt-6-astra
reviewer_effort: xhigh
---

# Codex lap 1

## Prompt

You are the adversarial reviewer of docs/deliverables/d0003-public-ci-and-marketplace/spec.md for the project in this
repository. Read only: docs/deliverables/d0003-public-ci-and-marketplace/spec.md, docs/GLOSSARY.md, docs/deliverables/d0003-public-ci-and-marketplace/supporting/intake.md, docs/deliverables/d0003-public-ci-and-marketplace/risks.md, docs/deliverables/d0003-public-ci-and-marketplace/supporting/gates/spec.md. Do not look anywhere else.

Report missing necessary context instead of guessing.

What this document must do: goals, non-goals, constraints, phases, the commands that check the code and, optionally, the commands that check documents, and the decisions from intake, each pointing to the intake question it came from.

Review as an adversary, but only for what matters:
1. Contradictions within the document, or with its inputs or the glossary.
2. Gaps that would leave a later stage or an agent unable to act.
3. Wording an agent would plausibly misread in a way that changes what it does.
4. Anything likely to cause bloat or review loops that never end.
5. Keys, tokens or other secrets in any file you read.
Suggest no speculative edge cases.

A finding is BLOCKING when it stops the deliverable or its next stage (the next agent unable to act included), breaks a constraint of the spec, or breaks behaviour that worked; any other finding is MINOR.

No style or formatting findings. Report at most 10 findings, most important first, each
with its file, line (null if none), and one concrete remedy in `fix`. In `problem`, state
workflow/requirement, trigger, impact, evidence and reason for severity; distinguish a
confirmed regression (before revision and changed behaviour), an incomplete earlier fix,
an existing limitation, new functionality, or unknown origin. Label untested recovery and
uncertainty. First reported now does not establish a regression.

`resolved` is an empty list.

Verdict: "ready", "ready with edits" or "not ready".

## Reply

### Findings

1. **BLOCKING** — `docs/deliverables/d0003-public-ci-and-marketplace/spec.md:211` — The new B16/B85 rules can forbid required workflow inputs: this line prohibits reads from other repositories, while docs/GLOSSARY.md:49 says a run may touch nothing outside its project. Yet the glossary places AMC in a separate release checkout (line 45) and requires hand-ins of its external charter and glossaries (line 24); spec lines 212–214 also permit user instructions and an intake-named repository. An agent enforcing the absolute prohibitions would be unable to read required or expressly authorized inputs. This is BLOCKING because normal runs could not proceed under that interpretation; it is a wording contradiction, not a demonstrated runtime regression. **Fix:** Define the filesystem boundary as a write restriction and scope the read prohibition to unrelated project sources, explicitly allowing installed AMC resources, user instructions, and the intake-named reference repository in both the spec and glossary.
2. **MINOR** — `docs/deliverables/d0003-public-ci-and-marketplace/risks.md:41` — The new planning mitigation says to split agent-rules into briefs by area while forbidding any shared file between briefs, although spec lines 163–165 and intake Q2 explicitly group those areas because they edit the same agent and procedure files. Applying both directions can force an oversized combined brief or repeated repartitioning during planning. This is MINOR because implementation remains possible, but the conflicting guidance invites avoidable planning loops; no runtime regression is established. **Fix:** Allow successive briefs to edit shared files and restrict the no-overlap requirement to briefs executed concurrently.

**Verdict:** not ready

## Open findings

1. **L1-1** **BLOCKING** — `docs/deliverables/d0003-public-ci-and-marketplace/spec.md:211` — The new B16/B85 rules can forbid required workflow inputs: this line prohibits reads from other repositories, while docs/GLOSSARY.md:49 says a run may touch nothing outside its project. Yet the glossary places AMC in a separate release checkout (line 45) and requires hand-ins of its external charter and glossaries (line 24); spec lines 212–214 also permit user instructions and an intake-named repository. An agent enforcing the absolute prohibitions would be unable to read required or expressly authorized inputs. This is BLOCKING because normal runs could not proceed under that interpretation; it is a wording contradiction, not a demonstrated runtime regression. **Fix:** Define the filesystem boundary as a write restriction and scope the read prohibition to unrelated project sources, explicitly allowing installed AMC resources, user instructions, and the intake-named reference repository in both the spec and glossary.
2. **L1-2** **MINOR** — `docs/deliverables/d0003-public-ci-and-marketplace/risks.md:41` — The new planning mitigation says to split agent-rules into briefs by area while forbidding any shared file between briefs, although spec lines 163–165 and intake Q2 explicitly group those areas because they edit the same agent and procedure files. Applying both directions can force an oversized combined brief or repeated repartitioning during planning. This is MINOR because implementation remains possible, but the conflicting guidance invites avoidable planning loops; no runtime regression is established. **Fix:** Allow successive briefs to edit shared files and restrict the no-overlap requirement to briefs executed concurrently.

## Outcome

2026-12-05
- L1-1 (blocking): fixed in 2824cac (spec and docs/GLOSSARY.md), gate round 3 on spec, recheck, resolved.
- L1-2 (minor): fixed in 8bbeb3a (risk report), gate round 2 on spec/risks, recheck, resolved; that round left G2-1 (minor) open on the risk report.
- Laps used: 1 of 5; left: 4.
- Reviewed commit: 48d422b. Fixed commits: 8bbeb3a, 2824cac.
- follow-up review: due (lap 2)
