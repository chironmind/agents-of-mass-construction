# AMC glossary

Each term below means only this in AMC. Where a term comes from a rule in `CHARTER.md`, the
rule's id is given.

| Term | Meaning |
|---|---|
| **blocker** | A problem the orchestrator cannot resolve on its own, so it asks the user. RULE-13. |
| **brief** | One short task, written as one file in its wave's folder. Its frontmatter states the model, effort, wave, dependencies, allowed files, proving test and status. RULE-8. |
| **cap** | The maximum length of a document, checked by a script. RULE-19. |
| **change** | The code a subagent produces for one brief, in its own worktree. |
| **checks** | The commands named in the spec that check the code, such as tests, linting and type checks. RULE-6. |
| **Codex** | The reviewer. Required in v1. RULE-3. |
| **demo project** | The AI news reader, built with AMC in its own repository to show AMC in action. RULE-26. |
| **finding** | One point a Codex review raises. A *blocking* finding would change behavior and must be fixed, unless the user accepts it under RULE-12. A *minor* finding is recorded in the summary unfixed. RULE-12. |
| **intake** | The interview that opens a project, one question at a time. RULE-5. |
| **intake record** | The word-for-word questions and answers from intake, in `docs/supporting/`, with any secret replaced by a placeholder. RULE-5. |
| **lap** | One Codex review of a document, a brief set or a change. At most two by default, then the user decides whether to run another. RULE-12. |
| **maintainer** | Whoever maintains the AMC plugin itself. Only the maintainer changes the charter. |
| **orchestrator** | The one Claude Code session that runs the stages and hands tasks to subagents. RULE-1. |
| **parked list** | `PARKED.md`: ideas nobody has agreed to build. Agents add to it but never take work from it. RULE-24. |
| **phase** | A part of a project's build, named in the spec and planned when it starts. It ends with a summary and a merge into main. |
| **phase branch** | The branch a phase's reviewed changes merge into before the phase merges into main. RULE-9. |
| **plan** | One phase's breakdown into waves of briefs, ending with a one-line-per-brief table. RULE-7. |
| **send-back** | The orchestrator returning a draft or change that is not ready to a fresh subagent, before review. At most two by default. RULE-11. |
| **spec** | A project's goals, non-goals, constraints, phases, checks and decisions. RULE-6. |
| **stage** | One of AMC's six steps: intake, spec, plan, briefs, build, and summary and merge. Intake and spec come first, once per project. The spec is revisited only under RULE-16. The other four repeat for each phase. RULE-5 to RULE-10. |
| **status** | A brief's state: *draft*, *approved* or *merged*. RULE-8. |
| **subagent** | A fresh agent given one task, such as writing a document or building a brief. RULE-2. |
| **summary** | The file that ends a phase: what each brief built, why, and the review findings fixed or left unfixed. RULE-10. |
| **supporting folder** | `docs/supporting/`: the intake record, logs and raw review exchanges. Read to answer "why" questions, not by default. RULE-23. |
| **user** | Whoever runs AMC on their own project: answers intake and approves. RULE-4. |
| **wave** | A group of briefs in a phase that can run in parallel. The next wave starts once the whole wave has merged. RULE-9. |
