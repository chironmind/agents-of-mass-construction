EXCERPT common/CHARTER.md at faf6d49f049903dbf0e45a5b50eda32b5cf1c170; full source sha256 bb9fcec12117e57514e0f034552927bfc0dc087433cf4f72f59941a8a96f69b0. Complete applicable reviewer independence, review scope/budgets, user decisions, pre-v1 plan approval, vendor ownership, model and usage rules. Other unchanged product stage procedures do not govern this work-only findings/fix review.

QUOTED LINES 19-49
## Who does what

- **RULE-1 The orchestrator** is one host session that runs each stage itself, following
  the stage's procedure. It gives every document, check and brief to a subagent and has
  each result checked before it goes to review; it never reads a whole document, diff or
  source file itself. It checks usage before each batch of subagents or review laps
  (RULE-32), and it is the only part that talks to the user. Every answer is recorded word
  for word, with its question, in the commit or record that acts on it and in a decision
  record (RULE-18).
- **RULE-2 Subagents** write each document and build each brief. Their context holds only
  what the task needs, which keeps the work focused and the orchestrator's context small.
  A subagent's task carries the facts it needs, by path and line range, and names what it
  must not read: hand-in over read-in.
- **RULE-3 The reviewer** is independent of the orchestrator and the agents that wrote,
  built or checked the subject. Prefer the other provider for its different training.
  When that provider's measured usage gate or explicit quota refusal prevents a review,
  a recorded project policy may select a fresh reviewer from the host's own provider.
  The selected provider must pass its own usage, capability and packet/context checks.
  Each subject starts in a fresh read-only reviewer session with complete scoped evidence.
  That independent reviewer may continue correction laps with verified retained evidence
  and complete intervening changes. The orchestrator and authors never review their own
  work. Each lap records the actual provider, model, effort, session and fallback reason.
  Continued laps additionally bind native turn/result identities and the evidence chain.
  Every initial, replacement or provider-switch session receives complete scoped evidence.
  Replacement sessions and provider switches preserve subject, lap count, findings and
  owner decisions. Every continued turn checks its new packet and retained context;
  unknown or altered history cannot authorize an incremental review. A reviewer remains
  required in v1; if no configured reviewer is admitted, save the work and stop.
- **RULE-4 The user** answers intake questions, chooses settings when the defaults don't
  suit, and approves at the points in RULE-13.


QUOTED LINES 106-131
- **RULE-12 Reviews stop.** At most five review laps per document, brief set or change by
  default. From the third lap, a lap checks only the earlier findings and the fix's diff.
  Earlier laps review the complete subject; verified retained baseline evidence plus
  complete intervening changes may supply that context without resending unchanged files.
  Session continuation never adds laps or changes a finding's owner or disposition.
  Only a finding that would change behavior blocks. Every open minor finding is fixed
  before approval or merge, and the checks run again. While laps remain, a fix also gets
  another lap, a fix of minor findings or minor checker notes included, because fixing a
  minor finding can introduce a major one. Laps stop when every finding is resolved or
  accepted and no follow-up lap is due; unused laps are not a target. After the lap limit,
  minor fixes get the checks without another lap, and the record and any approval question
  covering them say they were not re-reviewed. A minor finding is left unfixed only by the
  user's recorded decision. A blocking finding still open after the last lap comes to the
  user as one plain question: accept it as is, apply a proposed fix, or run one more lap.
  This limit and RULE-11's are settings the user can change.
- **RULE-13 The user is asked only** during intake (the design step included, RULE-34),
  when they change the settings, at the spec, at the stops the settings name, for a change
  under RULE-16, for a limitation an agent found (RULE-36), for a usage stop (RULE-32), for
  a held run lock or uncommitted work found at resume (RULE-33), where the host needs the
  user to carry a run into the next stage's fresh context (RULE-27), and for a blocker the
  orchestrator cannot resolve. The stops are any of:
  each plan, each brief set, each wave, each phase's merge into main. By default they are
  each plan and each merge. Anything the user must read to decide is in the question itself
  or where the host shows progress (RULE-28), never only as a file path.
- **RULE-14 Words mean one thing.** The plugin's terms are defined in its glossaries
  (`common/GLOSSARY.md`, and each edition's for its host's terms), which every agent is

QUOTED LINES 225-241
- **RULE-25 The plugin is not built with its own process until v1 is done.** Each edition
  is built by its own vendor with a reviewed plan: the plan and the change are reviewed by
  an independent reviewer selected under RULE-3, within RULE-12, the maintainer approves
  the plan, and the edition is then
  tried on other projects. After v1, the plugin may be used for its own changes.
- **RULE-37 Each vendor owns its edition.** The repository has three areas: `common/`,
  shared by both editions; `claude/`, the Claude Code edition; and `codex/`, the Codex
  edition. Claude changes only `common/`, `claude/`, the repository root and `docs/`; Codex
  changes only `common/`, `codex/`, the root and `docs/`. Either may read the other's area.
  A change to `common/` lands only when every edition's tests pass; when the other edition
  must adapt, its vendor does so on the same branch, from a handoff note. Each vendor writes
  its records in its own `docs/supporting/<work>/` folders.
- **RULE-26 The demo project** is the AI news reader, in its own repository. It fetches the
  latest AI news from several sources and shows it in a local browser as a personal
  newspaper. It shows AMC in action and may be published alongside the plugin, with secrets
  and API keys kept out.


QUOTED LINES 263-274
- **RULE-31 Models are set per role.** Each role runs on the model its provider documents
  as best suited to it, as the edition's addendum names them; every subagent role's model
  and effort is a setting. Each review lap records the reviewer's model and effort as the
  host reports them.
- **RULE-32 Usage is measured and checked.** Token use per stage, role and model is
  measured from the hosts' records and shown with the project's progress. Before each batch
  of subagents or review laps, the orchestrator checks the usage windows of both providers
  against the settings; a batch that would not fit is not started.
  When the preferred review provider cannot admit a batch, evaluate the configured
  RULE-3 fallback before stopping. This never extends a quota or waives usage reserves.
  A stop saves the work: it commits the work in progress with a handoff note and gives the one-line command that
  resumes it.

OMITTED UNCHANGED RANGES
[{"first":1,"last":18,"bytes":991,"sha256":"0c0e48d8f3c44efd81516433394eff67218356e795854cfc2d80c1e55852eb5e"},{"first":50,"last":105,"bytes":4367,"sha256":"adf562707208e4c360afba677da733c1d8cb124deec1a0d77205e5b486fe352b"},{"first":132,"last":224,"bytes":5946,"sha256":"a66e49c6414794f485cd2738c88b339bb70525d6da031cb9447a3e796cd550f2"},{"first":242,"last":262,"bytes":1614,"sha256":"557dc7df2829181369a050bb88e91583dd3196b6deff0b6850e0aebd48323a13"},{"first":275,"last":303,"bytes":1707,"sha256":"e8290c9cd6628d1e7eb5cd82ee3e0411945dc6f4d41ae49a076aee984b7095b7"}]
