# AMC charter: the Claude Code edition's addendum

Addendum to the AMC charter (`common/CHARTER.md`), release 3, 2026-11-23. It says how the Claude
Code edition meets the common rules; it adds no rule and never contradicts the common charter.
Only the maintainer changes it. Entries are keyed by the common rule they serve.

- **RULE-1 The orchestrator.** It is one Claude Code session. Its subagents are the plugin's
  agents, `amc:amc-*`.
- **RULE-2 Models.** Opus for writing the spec and plans, for the design and for the Claude
  reviewer, Sonnet for writing other documents, checking and inspecting, and Sonnet or Opus for a
  builder as its brief says, named by alias so new releases are picked up without a change. The
  session runs on the model the user starts it with; Opus is recommended. Fable is used only when
  the settings say so. No rule names a model version.
- **RULE-3, RULE-12 The reviewer.** It is Codex by default. Each lap is a fresh read-only Codex
  session in the project's checkout, or in the brief's worktree for a change, started with the
  model, effort and context window the host file names; the lap records the session and the model
  and effort it ran with. When Codex cannot run or the usage gate stops it, the Claude reviewer
  takes that lap, and a setting can choose it for every lap: a fresh Claude subagent, never the
  orchestrator or an agent that wrote, built or checked the work, on its role's model and effort;
  the run says so in chat and the lap records it. No reviewer session is continued; when neither
  can review, the run saves its work and stops.
- **RULE-4, RULE-27 One question at each stop.** Context can't be cleared programmatically, so at
  the end of each stage the session commits everything and has the user clear it: by approving the
  next step with plan mode's clear-context option, which carries the run on in the fresh context,
  or by typing `/clear` before the next command. At a stop that ends its stage, that approval is
  the stop's own answer; when it clears context, an approved merge is done at the start of the
  next stage's context. Declining with text is a change request, and the stop is asked again.
- **RULE-5 Design.** When the project has a user interface and the settings allow it, intake
  offers a Claude Design artifact after the interview, before the spec. The user changes it in the
  artifact or asks the session for changes. Saving the approved design keeps every file its pages
  load in the deliverable's design folder.
- **RULE-19 Host files.** `CLAUDE.md` at the project root points to `AGENTS.md`;
  `.claude/settings.json` holds the project's Claude Code settings (the clear-context option, deny
  rules).
- **RULE-21 The pointer file.** Project setup also writes a `CLAUDE.md` that points to
  `AGENTS.md`, when it is missing; if one exists, the user is asked before a section is added.
- **RULE-28 The progress page.** It is a private claude.ai artifact. It is opened at the start of
  every run and updated from the committed records at the points the procedures name. Where
  artifacts are not available, the orchestrator says so once and carries on without it. It shows
  the active deliverable and the completed ones, with its source revision and update time, and
  Codex's weekly window's meter.
- **RULE-30 Usage.** Codex's weekly window is read from Codex's session files. Claude's 5-hour and
  weekly windows are not read, since AMC writes nothing to the user's Claude Code settings: the
  usage gate reports them as unknown.
