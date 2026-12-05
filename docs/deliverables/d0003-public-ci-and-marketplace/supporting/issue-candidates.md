---
type: log
summary: Candidate issues raised in d0003's runs, each with its source, where it is, its disposition and any decision.
---

## C1

- Source: the writer's fix of spec review lap 1 (spec stage, 2026-12-05)
- Where: spec → `### Run boundaries`; `docs/GLOSSARY.md` "run boundary"
- Disposition: open, to be put to the user
- Decision: none yet

candidate issue: The run boundary, now a write rule, does not say whether the hosts' own writes outside the project count (Claude Code's transcripts, Codex's session files and its `/tmp` use) — spec → `### Run boundaries`, `docs/GLOSSARY.md` "run boundary" — outside L1-1's scope, and the intake does not settle it — worth fixing at phase agent-rules' plan. Trigger: a checker or reviewer reading "nothing written outside the project" literally; impact: a finding that no run can meet; evidence: unverified; origin: existing limitation (B16 → "What is still missing": what Codex CLI writes under `/tmp`); recovery: the plan scopes the rule to what agents write.
