---
type: log
summary: Candidate issues raised in d0003's runs, each with its source, where it is, its disposition and any decision.
---

## C1

- Source: the writer's fix of spec review lap 1 (spec stage, 2026-12-05)
- Where: spec → `### Run boundaries`; `docs/GLOSSARY.md` "run boundary"
- Disposition: fix within scope (the user's answer: "Agents' writes only (Recommended)"): the rule covers what AMC's agents, scripts and tests write
- Decision: docs/deliverables/d0003-public-ci-and-marketplace/supporting/decisions/20261205T223805Z-spec-candidate-c1-run-boundary-scope.md

candidate issue: The run boundary, now a write rule, does not say whether the hosts' own writes outside the project count (Claude Code's transcripts, Codex's session files and its `/tmp` use) — spec → `### Run boundaries`, `docs/GLOSSARY.md` "run boundary" — outside L1-1's scope, and the intake does not settle it — worth fixing at phase agent-rules' plan. Trigger: a checker or reviewer reading "nothing written outside the project" literally; impact: a finding that no run can meet; evidence: unverified; origin: existing limitation (B16 → "What is still missing": what Codex CLI writes under `/tmp`); recovery: the plan scopes the rule to what agents write.
