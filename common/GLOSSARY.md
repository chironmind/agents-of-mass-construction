# AMC glossary

Each term below means only this in AMC, in both editions. Where a term comes from
`common/CHARTER.md`, the charter wins over this page. Each edition's own glossary
(`claude/GLOSSARY.md`, `codex/GLOSSARY.md`) defines its host's terms; every agent is given both.

| Term | Meaning |
|---|---|
| **approval brief** | A bounded summary a fresh read-only writer prepares for an approval question: goals and non-goals, the work approved, important decisions, checks, mitigations, accepted limitations, review coverage and laps used, and what approval permits. It goes into the question itself. |
| **blocker** | A problem the orchestrator cannot resolve on its own, so it asks the user. |
| **brief** | One short task, written as one file in its wave's folder. Its frontmatter states the model, effort, wave, dependencies, allowed files, proving test and status. |
| **candidate issue** | A reported limitation, kept verbatim in the deliverable's `supporting/issue-candidates.md`. It is fixed, or stays open only by the user's own recorded decision on it, which lists it as a known issue. A worker report is not acceptance or authority to fix. |
| **cap** | The maximum length of a document, checked by a script. A limit, not a target: a draft over it is tightened, then split, never cut. |
| **change** | The code a subagent produces for one brief, in its own worktree. |
| **checker** | The subagent that checks a draft or change before review: the first check reads all of it against its inputs, the charter and the glossaries (a change: its brief, the brief's inputs and the project's glossary); every later check reads only the open notes and the fix's diff. Returns pass or checker notes. |
| **checker note** | One evidenced concern from a checker. A note is blocking as a finding is; a blocking note sends the work back before review; every note, blocking or minor, is fixed as a finding is. The orchestrator records what was done; raw notes remain unchanged. |
| **checks** | The commands named in the spec that check the code, such as tests, linting and type checks. The spec may also name document checks, run on the documents a stage commits. |
| **closeout** | The file that ends a phase, `docs/deliverables/<id>-<slug>/phase-<N>/closeout.md`: what each brief built, why, the findings that changed something, and any finding the user chose to leave unfixed. |
| **Codex brief** | A brief for a phase's matching change in Codex's area, drafted by a writer in AMC's own repo as `<deliverable-root>/phase-<N>/codex-brief.md` beside the phase's briefs and outside its briefs table, with a handover document beside it only when the brief alone is not enough. Codex builds it once that phase merges, not in step. |
| **common root** | `common/`: the files both editions share (the charter, the glossary, the shared procedures, templates, schema and checks). A procedure names them as `<common-root>/…`. |
| **decision record** | `supporting/decisions/<id>.md` in the deliverable's folder, or in `docs/supporting/project-decisions/` for a project-wide question: one question the user answered, with its options and the answer word for word, committed with the work that acts on it, so a line elsewhere (a known issue) can link to it. |
| **design** | A project's optional approved design of its user interface, saved in the deliverable's `design/` folder with every file it needs, for the spec, the plans and the builders. How it is made or supplied is the host's. |
| **edition** | One host's AMC: the Claude Code edition (`claude/`) or the Codex edition (`codex/`), each with its own entry points, agents, host file and addendum, over the common root. |
| **finding** | One review concern with a stable ID, evidence, impact and proposed severity. It is BLOCKING when it stops the deliverable or its next stage, breaks a constraint of the spec, or breaks behaviour that worked; any other is MINOR. Each, blocking or minor, is fixed before its subject is approved or merged; it stays open only by the user's own recorded decision on it, which lists it as a known issue. Defensive purpose alone does not determine severity. |
| **follow-up lap** | The lap any fix, minor included, gets, until a lap finds nothing or the lap limit is reached; from the third lap it reads only the earlier findings and the fix's diff. A bookkeeping change causes no lap. After the limit, minor fixes get the checks only and are reported as not re-reviewed; no automatic reset. |
| **frontmatter** | The fields at the top of every document AMC writes: its type, a one-line summary and, where they apply, phase, wave and status. An agent reads it to decide whether a document is relevant before reading the rest. |
| **gate record** | `supporting/gates/<subject>.md` in the deliverable's folder: every pre-review check of one subject, round by round, with the checker's notes word for word and any user decision on them. |
| **handoff note** | The deliverable's `supporting/handoff.md`, written and committed when a run stops: what is done, what was in flight, what comes next. `docs/supporting/handoff.md` points to the active one. |
| **host** | The agent CLI that runs the session and its subagents: Claude Code or Codex, one per edition. How it does each host action is in its edition's host file, `reference/host-<name>.md` under its plugin root, which the command's entry point names. |
| **host action** | A step the shared procedures name and the host file says how to do: ask, subagent, continue a subagent, review lap, versions, progress page, usage, clear, design, project files, models. |
| **intake** | The interview that opens a deliverable, one question at a time. |
| **intake record** | The word-for-word questions and answers from intake, in the deliverable's `supporting/` folder, with any secret replaced by a placeholder. |
| **issue route** | The step at each merge stop (only when `merge` is in `stops`) that lists the phase's new maintainer notes for the user to pick from. In AMC's own repo a picked note becomes a backlog entry; in another project, a GitHub issue on AMC's public repo, drafted without the project's names, paths, files or people and shown in the merge question before it is filed. Notes left unpicked stay. |
| **known issue** | A finding or limitation the user's own recorded decision leaves open: date, issue, where it is, why it stays, when to revisit it, and the decision record, which gives the stable ID and names the review or report that holds the finding's text. |
| **known issues list** | `docs/KNOWN-ISSUES.md`: what the user decided to leave open. Only the user's recorded decision adds a line or moves one into work; fixing an issue removes its line, and git keeps its history. |
| **lap** | One review by the reviewer of a document, a brief set or a change. At most five by default; from the third, a lap checks only the earlier findings and the fix's diff. After the limit, the user is asked once about the blockers left: accept them, have them fixed with no further review, or allow one more lap. |
| **maintainer** | Whoever maintains the AMC plugin itself. Only the maintainer changes the charter. |
| **maintainer notes** | `docs/supporting/amc-notes.md` in a project: problems with AMC itself found during a run, for the maintainer. Agents never write to the plugin's folder. The issue route offers them at each merge stop. |
| **orchestrator** | The one host session that runs each stage itself, gives every document, check and brief to a subagent, checks usage before each batch, and is the only part that talks to the user. |
| **outcome** | A dated `## Outcome` appended after a fix: the unchanged raw verdict; each affected finding id with its fix commit and gate round or later lap, or the user's decision and known-issues line; laps used and left; the reviewed and fixed commits; and `follow-up review: due`, `complete` or `not performed: lap limit reached`. Never rewrites the original reply. |
| **phase** | A part of a deliverable's build, named in the spec and planned when it starts. It ends with a closeout and a merge into main. |
| **phase branch** | The branch a phase's reviewed changes merge into before the phase merges into main. |
| **plan** | One phase's breakdown into waves of briefs, ending with a one-line-per-brief table. |
| **progress** | Where a project stands, the meters of its usage windows, and anything awaiting the user, from the committed records, shown as the host's addendum says; it shows no token use. |
| **proposals list** | A project's `docs/PROPOSALS.md`: ideas nobody has agreed to build, one dated line each. The plugin's ideas are its repository's backlog entries. Agents add to a project's list but never take work from it. |
| **reviewer** | The independent agent that reviews the builder's documents and code, the other provider by preference: Codex in the Claude edition, Claude in the Codex edition. |
| **risk check** | The step after a spec or plan is drafted and before the reviewer's first lap, in which a subagent answers the risk questions and a writer applies the recommended mitigations. A setting runs it after the spec and each plan, after the spec only, or never. |
| **risk questions** | The plugin's fixed list of questions about what could stall a project, written for named Claude Code and Codex releases and updated at each release. |
| **risk report** | A subagent's answers to the risk questions for one project, after the spec or a plan: each with a risk level, evidence and a mitigation. `risks.md`. |
| **run** | One execution of an AMC command on a project, from its start until it completes or stops; the run lock keeps two from working at once. |
| **run boundary** | What AMC's agents, scripts and tests write stays in the project: nothing under `/tmp` (the host's scratch folder included), test runs' `TMPDIR` is the test temp folder, and no write to the user's own settings. It limits writes only: Claude Code's and Codex's own files are outside it. The reads allowed outside the project are those the "Run boundary" section of `stage-common.md` lists. |
| **run lock** | A file that marks a run as active, so two runs never work on one project at once. |
| **send-back** | Returning a draft or change with an open blocking checker note to a fresh subagent before review. At most two per revision by default; then the user decides. |
| **reviewer session** | The reviewer's conversation for one lap, which the lap records with the reviewer's provider, model and effort, as the host reports them. How a lap's session runs is the edition's addendum. |
| **settings file** | `amc.json` at a project's root, committed: overrides the plugin's defaults (send-backs, review laps, caps, stops, models and effort per role, the risk check, the design step, usage limits), so any raised limit shows in git history, and any host settings its edition's addendum names. |
| **spec** | A deliverable's goals, non-goals, constraints, phases, checks and decisions. |
| **stage** | One of AMC's six steps: intake, spec, plan, briefs, build, and closeout and merge. The settings command is not a stage: an optional command that changes the settings file away from the defaults intake writes on its first run. Intake and spec come first, once per deliverable. An approved spec changes only by a change to an approved document; a change to goals, non-goals or phases goes back through the spec stage. The other four repeat for each phase: each has its own command, and the pbbm command runs all four in order. The session runs each stage itself. |
| **status** | A document's approval state, in its frontmatter. The spec and each plan are *draft* or *approved*; a brief is *draft*, *approved* or *merged*. The user approves the spec; a plan or brief set is approved by the user at a stop, or once the review passes when there is no stop. |
| **stop** | A point where a run pauses for the user's approval: any of each plan, each brief set, each wave and each phase's merge, as the settings name. By default, each plan and each merge. |
| **subagent** | A fresh agent given one task, such as writing a document or building a brief, on the model its role is set to. |
| **supporting folder** | A deliverable's `supporting/` folder, or the project's `docs/supporting/` for project-wide records: the intake record, logs, raw review exchanges, decision records and maintainer notes. Read to answer "why" questions, not by default. |
| **test temp folder** | The folder a run sets `TMPDIR` to for every test run and check, at the gate and the merge included: `<check> temp` makes it under the project's `docs/supporting/temp/`, git-ignored by its own `.gitignore` (`*`); in a brief's worktree, `<check> temp --root <worktree>`. The build stage hands it to the builder. |
| **usage gate** | The check before each batch of subagents or review laps that the batch fits within the usage windows the edition's addendum names, any window it cannot read reported unknown. A batch that would not fit is not started: the part that fits may start, and the rest is checked as the next batch; when nothing fits, the run stops with its work saved. |
| **user** | Whoever runs AMC on their own project: answers intake, chooses settings when the defaults don't suit, and approves at stops. |
| **vendor** | Anthropic (Claude) or OpenAI (Codex), as owner of its edition: each changes only its own area, the common root, the repository root and `docs/`. |
| **wave** | A group of briefs in a phase that can run in parallel. The next wave starts once the whole wave has merged. |

## Deliverable context

A deliverable is one separately interviewed, specified and completed unit of work in a
continuing project, in its own folder, `docs/deliverables/<id>-<slug>/`; one is active at a
time. The shared resolver supplies its stable ID, fixed paths and branch names.
A new deliverable has a fresh intake/spec and independent phase numbering; prior approvals
never authorize its scope.
