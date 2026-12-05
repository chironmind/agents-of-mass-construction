---
type: log
summary: Pre-review gate of spec: each round's checker notes, word for word.
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft

read: docs/deliverables/d0003-public-ci-and-marketplace/spec.md, docs/GLOSSARY.md, docs/deliverables/d0003-public-ci-and-marketplace/supporting/intake.md, docs/BACKLOG.md, docs/ROADMAP.md, docs/supporting/project-decisions/20261205T172054Z-public-ci-and-marketplace-deliverable.md, .github/workflows/ci.yml, ~/Projects/amc-release/common/templates/spec.md, docs/PROPOSALS.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md

notes:
G1-1 [minor] docs/deliverables/d0003-public-ci-and-marketplace/spec.md:62 — Citations into the CI workflow by line numbers (`.github/workflows/ci.yml:3-7`, `:23-24`, `:27-29`, `:30-32`, `:33-35`, `:36-38`, `:39-41`, `:42-44`, `:45-47`; also lines 71 and 106-119) instead of by name. A later edit to ci.yml silently breaks them. Origin: new in this work. Evidence: code path (the spec text). — Cite the workflow's `on:` block and each step by its `name:` ("Common tests", "Set TMPDIR", and so on).
G1-2 [minor] docs/deliverables/d0003-public-ci-and-marketplace/spec.md:86 — "never the agent that wrote or built the work" is narrower than charter RULE-3, which makes the reviewer independent of the agents that "wrote, built or checked" the subject, and of the orchestrator. The plan writer could let the checker, also a Claude subagent, act as the fallback reviewer. Origin: new in this work. Evidence: code path (RULE-3 against the spec line and the glossary entry "Claude reviewer"). — Say "never the orchestrator or an agent that wrote, built or checked the work", here and in the "Claude reviewer" glossary entry.
G1-3 [minor] docs/deliverables/d0003-public-ci-and-marketplace/spec.md:88 — The spec says only the Claude addendum changes, and only for the reviewer. But dropping the `statusLine` write (spec lines 171-174) also contradicts the Claude addendum's RULE-30 ("read from the status line") and RULE-28 meters. It contradicts charter RULE-30 ("both providers' windows") and the plugin glossary's "status line" and "Codex" ("no fallback reviewer") terms. Nothing tells the plan writer these texts change, or that the charter wording stays or goes. Origin: new in this work. Evidence: code path (the addendum and plugin glossary as read). — Add a constraint listing the addendum, charter and plugin glossary texts the phases change (RULE-3 and RULE-12 reviewer, RULE-30 usage, the "status line" and "Codex" glossary terms), or say the maintainer edits them.
G1-4 [minor] docs/deliverables/d0003-public-ci-and-marketplace/spec.md:66 — "Editions differ on main by at most one phase" does not say what happens when a phase's `common/` change breaks the Codex suite. Charter RULE-26 says a `common/` change lands only when every edition's tests pass, with the other vendor adapting on the same branch from a handoff note. Intake Q3 and Q4 settle only the new-feature half. The plan writer cannot tell whether a failing Codex suite blocks the merge or waits for the Codex brief. Origin: new in this work. Evidence: code path (RULE-26, spec Constraints and Checks). — State that RULE-26 still holds for breakage: Codex adapts on the phase branch in step, and the Codex brief covers only the new feature. If the owner meant otherwise, ask.
G1-5 [minor] docs/deliverables/d0003-public-ci-and-marketplace/spec.md:159 — The issue route says "on AMC's own repo, a backlog entry instead" but not how AMC knows it runs on its own repo. B80's "What is still missing" lists this and intake Q7 does not settle it. The spec leaves it silent, not named as open for the plan. Origin: new in this work. Evidence: code path (B80, intake Q7, spec Decisions → Issue route). — Name it as left to the plan, or settle it (ask the owner).
G1-6 [minor] docs/deliverables/d0003-public-ci-and-marketplace/spec.md:120 — "The package's build and its directory-profile validation are proved by phase marketplace's own tests" and "the Codex suite ... result in that question" cite Q15 and Q16. Those two were answered with questions, not choices. Q17's chosen option text does not state the package-tests claim. The cited basis is the question and option text only. Origin: new in this work. Evidence: code path (intake Q15-Q17). — Cite Q17 only, and flag the package-tests wording as read from Q15/Q16's option 1 text. Or have the owner confirm it.

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: risk mitigations

All six open notes are resolved, and I found no new notes.

G1-1 [minor] resolved. The line-number citations are gone. The spec now cites the `on:` block and CI steps by `name:`. I checked each step name against ci.yml: Set TMPDIR, Install the CLIs, Common tests, Claude tests, Codex tests, Tools tests, Backlog check, Plugin validation, Leak check.
G1-2 [minor] resolved. The spec constraint and the "Claude reviewer" glossary entry now read "never the orchestrator or an agent that wrote, built or checked the work". That matches charter RULE-3.
G1-3 [minor] resolved. A new constraint lists the texts that change, each tied to a phase. They are the addendum's RULE-3, RULE-12, RULE-28 and RULE-30. The Claude glossary's "Codex" and "status line" terms, the common glossary's "usage gate" and charter RULE-30 are also listed. It says the maintainer edits the charter and addenda, which matches the charter's own statement that the maintainer changes it. Charter RULE-30's wording is left to phase agent-rules' plan.
G1-4 [minor] resolved. The spec now says a failing Codex suite blocks a phase's merge until Codex adapts on the phase branch from a handoff (charter RULE-26). It also says the Codex brief covers only the new feature. It cites Q3's question text, not an answer, and says so.
G1-5 [minor] resolved. The spec now names "how AMC knows it runs on its own repo" as unsettled and left to phase agent-rules' plan.
G1-6 [minor] resolved. The package-tests claim now cites Q17 only. The spec flags that the wording is read from option 1's text in Q15 and Q16, and that Q17's chosen option does not state it. I read Q17 and confirmed that.

Risk report mitigations:
- Q2 (medium): applied.
  - Phase agent-rules proves the temp folder is git-ignored with a test.
  - The release script is built and tested on a local bare repo, offline.
  - The branch-pointing check is changed from the report's by-hand step to an offline schema lookup, plus tests that validate the marketplace file. This keeps the report's goal, a check that needs no network. It does not stretch the report, and no owner decision is claimed for it. I did not re-run the Claude Code schema lookup.
- Q4 (medium): applied.
  - Phase marketplace's plan re-runs the directory profile and writes its failures into tests.
  - The phase adds `author` to the plugin manifest.
  - The release script's tests avoid git behaviour that differs between 2.43.0 and 2.56.1.
  - The release re-check bumps CI's Claude Code pin.

No new statement claims an owner decision the intake does not hold. Where the spec adds something the intake does not settle (the icon, "how AMC knows it runs on its own repo"), it says so and leaves it to a phase plan.

read: git diff be54817 -- docs/deliverables/d0003-public-ci-and-marketplace/spec.md docs/GLOSSARY.md, docs/deliverables/d0003-public-ci-and-marketplace/risks.md, docs/deliverables/d0003-public-ci-and-marketplace/supporting/intake.md, .github/workflows/ci.yml, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md, docs/GLOSSARY.md, docs/deliverables/d0003-public-ci-and-marketplace/spec.md

pass

## Round 3 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: fix of lap 1

L1-1 [blocking] resolved. The spec and the glossary now say the run boundary limits writes only. "No carry-over" limits reads, and the carve-outs are named: the user's own instruction files, the repo intake names, and the plugin's own files via the hand-in. This removes the contradiction with the release checkout and the external charter and glossaries.

Checks against the intake and backlog:
- Q8 (test TMPDIR inside the project) and Q9 (nothing written outside the project; the owner chose option 3, drop the settings write) support the write boundary. The glossary's "no write to the user's own settings" matches Q9.
- Q11 supports "reads nothing from other repos", "own instruction files stay in force" and "only a repo named at intake is read".
- The plugin-file read rests on the glossary's hand-in entry, not on an owner decision. The text says so, and it claims no intake decision for it.
- Leaving other reads (Codex session files for RULE-30, the host's memory) to phase agent-rules is flagged as not settled by intake. B85's "What is still missing" lists host memory and the user's global files as open, so the cross-reference holds. I did not check RULE-2 text or RULE-30's wording in the Claude addendum beyond confirming RULE-30 exists and covers usage reading.

No new notes.

read: docs/deliverables/d0003-public-ci-and-marketplace/supporting/intake.md, docs/BACKLOG.md, docs/GLOSSARY.md, ~/Projects/amc-release/claude/CHARTER.md, docs/deliverables/d0003-public-ci-and-marketplace/spec.md, docs/GLOSSARY.md (diff only)

pass

## Round 4 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: user's edits

read: `docs/deliverables/d0003-public-ci-and-marketplace/spec.md`, `docs/GLOSSARY.md`, `docs/deliverables/d0003-public-ci-and-marketplace/supporting/intake.md`, `docs/deliverables/d0003-public-ci-and-marketplace/supporting/decisions/20261205T223805Z-spec-candidate-c1-run-boundary-scope.md`, diff

The new `### Run boundaries` bullet and the glossary entry say what the owner decided: AMC's agents, scripts and tests write nothing outside the project, and Claude Code's transcripts, Codex's session files and Codex's `/tmp` use are outside the rule. Neither stretches it or adds a scope. The decision record is cited by its path. Intake Q8 and Q9 are still cited in the spec, and Q8, Q9 and Q11 in the glossary.

The two lines the writer left alone under-state the decision:
- The `## Goals` line, "A run writes nothing outside its project and nothing under `/tmp`, test runs included (B16)", is the unqualified literal rule the owner's question warned no run can meet.
- The `## Constraints` bullet, "The run boundary: nothing written outside the project, setup included; nothing under `/tmp`, Claude Code's scratchpad included", also has no qualification. Its "Claude Code's scratchpad included" could read as covering Claude Code's own `/tmp` files. The scratchpad is where agents write, so that part is probably fine once the scope is stated. The unqualified wording around it is the problem.

A reviewer or plan writer who reads Goals or Constraints alone, and not `### Run boundaries`, could flag the unmeetable literal rule again.

notes:
G4-1 [minor] `docs/deliverables/d0003-public-ci-and-marketplace/spec.md:33` — Trigger: a reader or reviewer takes the Goals line or the Constraints bullet at line 73 without `### Run boundaries`. Consequence: they read the rule as covering Claude Code's and Codex's own files, which the owner excluded, and may flag it on every lap. Evidence: code path, the diff changed only `### Run boundaries` and the glossary. Origin: new in this work, an incomplete fix of the owner's decision. — Add "what AMC's agents, scripts and tests write" to the Goals line, and a clause or pointer to `### Run boundaries` to the Constraints bullet. The scope clause there should say Claude Code's and Codex's own files are outside the rule.

## Round 5 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: minor fix of lap 2

G4-1 [minor] resolved. The Goals line now says "What AMC's agents, scripts and tests write in a run stays inside its project and out of `/tmp`". The Constraints bullet now says "over what AMC's agents, scripts and tests write, not Claude Code's or Codex's own files" and points to `## Decisions` → `### Run boundaries`. Both match the owner's answer, "Agents' writes only", and add nothing beyond it.

No new notes. The glossary has no change in the diff since a7f8e00.

read: docs/deliverables/d0003-public-ci-and-marketplace/spec.md (diff only), docs/GLOSSARY.md (diff only), docs/deliverables/d0003-public-ci-and-marketplace/supporting/decisions/20261205T223805Z-spec-candidate-c1-run-boundary-scope.md

pass
