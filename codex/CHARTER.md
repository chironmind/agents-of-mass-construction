# AMC charter: the Codex edition's addendum

Addendum to the AMC charter (`common/CHARTER.md`), release 3, 2026-11-23.
Each entry describes how Codex meets the named common rule. The common charter takes
precedence. Only the maintainer changes this addendum.

- **RULE-1** Codex orchestrates through fresh native writer/checker/builder/scout
  agents. In PBBM the visible chat relays real decisions; independent stage threads do the work.
- **RULE-2** Shared project settings (`amc.json`, under `roles`) select each worker's
  model and effort. The Codex defaults use `gpt-6.1-sol` at medium effort for writers,
  checkers and scouts, and high effort for design writers. Each brief names its builder's
  model and effort. The host settings (`amc-codex.json`) default to `gpt-6.1-sol` at high
  effort for the orchestrator, `claude-opus-5-5` at xhigh for the reviewer and
  `gpt-6.1-sol` at xhigh for the fallback reviewer. The host records the model and effort used for
  each role and makes any fallback explicit.
- **RULE-3, RULE-12** Prefer Claude for independent review. An independent fresh Codex
  reviewer takes each lap when `codex_reviewer` is `always`; otherwise it may take a lap
  under the project fallback policy when Claude usage is blocked or its configured
  executable is proven absent before dispatch. The Codex reviewer's own usage stop
  still stops the lap.
  Both routes independently review explicit tool-free evidence. Each subject starts in a
  fresh session with complete scoped evidence; qualified correction turns resume that
  exact session with verified history, complete deltas and necessary new context.
  Codex review laps remain fresh.
  Every attempt, including failures, retains durable evidence. Each route has native
  model/effort/session binding and packet admission; continued laps additionally bind
  native turns and evidence history and check retained-context admission on every turn.
  Completed laps require validated metadata and a verdict. Replacement sessions and
  provider switches receive complete scoped evidence and preserve the subject's budget
  and findings. Unavailable continuation uses a qualified fresh baseline or checkpoints
  without claiming a completed review.
- **RULE-4, RULE-31** Guided mode uses configured stops. A recorded one-shot grant after
  spec approval covers named phases and local merges only. Changes to the spec, host or scope
  revoke it; permissions, blockers and scope changes still require actual decisions.
  The walkthrough option explains a spec or plan without approving it. Each grant binds
  the deliverable ID, spec hash, host, phases and decision receipt. It is valid only for
  that deliverable.
- **RULE-16** A PBBM revision request is preserved verbatim and runs the unfinished active
  deliverable's spec first. After its review and actual approval, the same invocation
  continues under current execution scope. A request after completion is preserved and
  directed to next-deliverable intake without reopening the completed spec.
- **RULE-18** Handoffs, decisions, review metadata and safe execution records are committed.
  Private prompts, streams and diagnostics stay under ignored `docs/supporting/temp/`, retained
  until archived and explicitly cleaned. Nothing required for resume goes into system temp.
- **RULE-27** Each stage and build wave has a fresh native thread. Individual stage commands
  end with a committed handoff; PBBM continues automatically after normal approvals. No
  programmatic clear of the user's chat or implicit approval is claimed. Each stage or
  wave and its handoff retain the pinned deliverable identity.
- **RULE-28** Native progress and inline approval briefs remain the default. With recorded
  project opt-in and presentation scope, native Sites tools may present committed progress
  and deliverable designs, separately from product deployment. Progress identifies the
  active deliverable, completed history, source revision and update time. Its three meters
  cover Claude's five-hour and weekly windows and Codex's weekly window. New Sites start
  owner-private; unavailable or failed hosting retains native progress and local design.
  Hosted settings stay disabled until a separately owner-authorized synthetic private-Site
  trial qualifies actual access, source export, version/update and resume behavior for the
  tool/skill versions in use. Hosted presentation never answers a question or grants an
  approval; the recorded question flow remains authoritative. Permission and recovery
  details are excluded from the allowlisted projection of committed records.
- **RULE-30** The usage gate reads native account windows. Registered sessions supply
  usage totals on request. Unavailable readings stay unknown. The host's default estimate
  for a first spawn is 2 percent.
- **RULE-5** Intake design uses a native design writer when the user enables it.
  Native visuals are optional and off by default. Supplied designs,
  image generation/editing and browser inspection are used only when available and authorized.
  Capability checks, asset provenance and owner acceptance are separate evidence.
  A selected hosted design saves its complete portable source/assets, content hashes,
  Site/version, inspection record and actual user choice in the resolved design directory;
  later Site edits cannot change that accepted snapshot.
- **RULE-19** `amc-codex.json` holds project settings specific to Codex. When archive
  exclusion is enabled, the host uses its guarded Git operations and dirty inventory.
- **RULE-21** The project pointer is the marked AMC section in `AGENTS.md`. Setup asks
  before appending it to an existing unmarked file and preserves the owner's text.
- **RULE-26** Codex edits `codex/` and shared areas, reads Claude's edition, and leaves
  changes to `claude/` to Claude. Installed bundles carry a generated common runtime.
