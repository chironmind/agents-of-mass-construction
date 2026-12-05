---
type: spec
summary: Release 3 of AMC for its owner - remove what no real run needs, a lean charter numbered from 1 with no rule citations, minor findings always fixed, barrier sentences, a lean backlog and code-free records; Codex in step.
status: approved
phases: [unused-code, charter, minors-fixed, reviewer, deliverables, scripts, procedures, backlog-and-records]
checks: ["python3 -m unittest discover -s common/tests", "python3 -m unittest discover -s claude/tests", "python3 -m unittest discover -s tools", "claude plugin validate claude", "python3 tools/backlog.py check"]
doc_checks: []
merge: local
---

# amc spec: d0001, Release 3: a clean and lean AMC

Paths under `supporting/` are this deliverable's: `docs/deliverables/d0001-release-3-cleanup/supporting/`.
The intake record is `supporting/intake.md`; the exploration reports are `supporting/exploration/*.md`.
Every rule id (`RULE-<n>`) in this spec means release 2's charter
(`~/Projects/amc-release/common/CHARTER.md` and its Claude addendum), not the lean charter's numbering.

## Goals

- Every rule, step, script part, test and text in `common/`, `claude/`, `tools/`, the guides
  (`AGENTS.md`, `claude/AGENTS.md`, `CLAUDE.md`) and the non-record files of `docs/`
  (`BACKLOG.md`, `GLOSSARY.md`, `KNOWN-ISSUES.md`, `PROPOSALS.md`, `templates/`) meets the test
  for what stays (Decisions → purpose); what fails it is removed. The records
  (`docs/deliverables.md`, `docs/deliverables/`, `docs/supporting/`) lose only their record code
  (Decisions → Records).
- A lean charter of principles and its Claude addendum, numbered from 1, cited by no
  procedure, agent or template, approved word for word by the owner.
- Release 3's review rule: every finding, minor included, is fixed before its subject is
  approved or merged, and every fix gets a lap while laps remain.
- The barrier sentences that close the text gaps G2-G6 are in the builder, checker, plan and
  brief writers and change review, with the two habits written in.
- The Codex edition ends release 3 as clean as the Claude edition, in step, phase by phase.
- `status` stops computing the token report on every call.
- `docs/BACKLOG.md` lists only open work with no section tracking; `docs/supporting/` holds no
  record code (Codex's record folders cleaned by Codex, in step); `docs/KNOWN-ISSUES.md` holds
  only lines the owner decided.

## Non-goals

- Reviewer continuity or a same-vendor fallback reviewer for the Claude edition (B13 stays open).
- A clear after each wave (B11).
- Redesigning the stage-end dialog, the risk check or the design step.
- New scripts for the barriers; those parts become backlog entries.
- Compatibility with projects built on earlier releases, and moving project-a or project-p to the
  new layout: they adapt.
- Cleaning the orchestrator's memory: it is outside the repo; the owner goes through it by hand.
- Thinning the written records (plans, interviews, decisions, review laps).
- Building B31, B33 or B35, or a Git-read cache for `status` unless phase 6's re-measure shows
  the need.
- Building any backlog entry not named in Decisions; such an entry stays open as it is, less
  the section-tracking fields (Decisions → Backlog tool).

## Constraints

- No brief lists a file under `codex/` or in Codex's record folders (Decisions → Records).
  Claude agents may read them and never change them (charter RULE-37; `AGENTS.md` →
  `## How changes are made`, "Areas and who edits them").
- Codex's matching change for a phase is Codex's own plan, made and built by Codex at the
  owner's word, on the phase branch in this checkout, before the phase merges, from a Codex
  handoff the phase writes; its path is the plan's (`AGENTS.md` → `## How changes are made`).
  A phase may write several Codex handoffs, one after another; the phase plan orders them among
  the Claude briefs, so a handoff may come before the Claude briefs that remove what Codex still
  calls. Claude's briefs and Codex's work never share the working tree and index at once
  (`<deliverable-root>/risks.md` → `## 7. Shared resources`). This sequential-handoff rule
  replaces that mitigation's wording that Codex waits until all of the phase's Claude briefs
  have merged, which made a circular prerequisite with removing shared code Codex still calls
  (`<deliverable-root>/supporting/reviews/spec/lap-1.md` → `## Open findings`, L1-1):
  - Codex starts on a handoff only when every Claude brief the plan puts before it has merged to
    the phase branch, no Claude brief is building, and `git status` is clean.
  - Claude's briefs resume only when Codex's change for that handoff is committed on the phase
    branch and `git status` is clean. One handoff's work ends before the next handoff starts.
  - Every suite, the Codex suite included, passes on the phase branch before the phase merges
    into `main`, however the plan orders the work.
- A change to `common/` lands only when every edition's tests pass. Before the merge question
  the session runs the Codex suite (Checks) on the phase branch and gives its result in the question.
  On a failure the session asks the owner (a blocker), who chooses a fix brief for a
  regression in `common/` (RULE-16) or Codex's adaptation on the phase branch from a Codex
  handoff, reviewed as Codex's own work is (`AGENTS.md` → `## How changes are made`).
- Shared code Codex calls, so its removal waits on Codex in step (at 39b859f0): the plan puts
  the Claude brief that removes such code after a Codex handoff whose committed change stops
  the call; which handoff, and the order of the rest, are the plan's to choose. The plans of
  phases `reviewer` and `deliverables` name, for each call below, that handoff and that brief;
  the brief's `test` runs the Codex suite (Checks; `<deliverable-root>/risks.md` → `## 7. Shared resources`):
  - Codex's controller reads `status`'s `review_policy` key; Codex calls `_Core` (it stays in
    common for `set_host`: `## Phases`) and `readiness_policy`, and `amc_review_policy.py`'s
    `select`, `receipt` and `policy_hash`.
  - Codex calls `Lifecycle.start` directly, with `_Core()` and `controller=True`, and
    `Context.branch(brief=)`; it has its own `Controller.recover`, and its host transition calls
    Claude's `context --boundary`.
  - `claude/tests/test_takeover.py` runs Codex's transition script, a call from Claude into Codex's
    area: the Claude brief that deletes that test comes before the Codex handoff that lets Codex
    remove the script.
  - Sources: `supporting/exploration/core-check-scripts.md` → `## 2. The outside plan, checked
    at HEAD`; `supporting/exploration/host-and-context-scripts.md` → `## 2. The outside plan,
    for these files`.
- This deliverable runs on release 2 (`~/Projects/amc-release`), which no brief writes to
  (charter RULE-24). Changing the plugin in this repo does not change the running release.
  Release 2 reads this repo's records while it runs:
  - `docs/supporting/review-policy.md`: no review lap runs without an adoption record (RULE-36).
  - `docs/deliverables.md`, `docs/supporting/handoff.md` and this deliverable's folder.
  - `docs/KNOWN-ISSUES.md`, through its `issues` check at each merge.
  Each phase's plan lists these four files and this folder as ones no brief changes beyond
  the edits this spec states for them (Goals; Decisions → Known issues, Records). Each phase's
  closeout gate runs release 2's own check on the phase branch:
  `python3 ~/Projects/amc-release/common/scripts/amc_check.py --host ~/Projects/amc-release/claude issues --base main`
  (`~/Projects/amc-release/common/reference/stages/merge.md` → `## Closeout`;
  `<deliverable-root>/risks.md` → `## 7. Shared resources`).
- Phases `scripts`, `procedures` and `backlog-and-records` are planned within the plan cap from the
  start (`<deliverable-root>/risks.md` → `## 6. Size and time`): one area per brief, as phase
  `charter`'s split (Decisions → Rule ids); the record deletion as Decisions → Records gives it;
  an owner question this spec puts at a plan stop is asked there, not worked out in the plan.
- Scripts use Python's standard library only (charter RULE-21).
- Every suite runs with `TMPDIR` outside `/tmp` and outside this repo (`AGENTS.md` →
  `## Commands`).
- A test that exists only for removed code goes with that code, in the same phase. No other
  test is weakened, skipped or deleted to make a check pass.
- The usage gate keeps its behaviour: it reads only the status-line snapshot, its own ledger
  and Codex's latest limit.
- Where a report corrects attachment 2, the report holds: S2 and S3 are still in the code; S11
  needs no Codex wait; S34's deliverable is not always None; `deliverable-start` has run once,
  for this deliverable; step 5 is about 178 lines, not 151
  (`supporting/exploration/core-check-scripts.md` → `## 2. The outside plan, checked at HEAD`).

## Phases

- `unused-code`: unused code (B20), leftovers of removed features (B21) and the bypass in `review` closed (B23) are done, and the demo tools are removed with their tests and every line naming them.
- `charter`: the lean charter and Claude addendum, numbered from 1, in the wording the owner approved; rule citations and the two tests requiring them removed; every other live rule id handled as Decisions → Rule ids lists, with `tools/backlog.py check` passing; both plugin glossaries fixed to match.
- `minors-fixed`: the deferral machinery is gone from scripts, tests and texts, and draft 9's review rule and lap rule are back.
- `reviewer`: the Codex-only review code and `review_fallback` are out of common, `Context.branch(brief=)` and `Lifecycle`'s controller parameter included (intake step 5; Codex first stops passing `brief=` and `controller=True`).
- `deliverables`: the deliverables code is down to a one-commit start, with the start journal, index guards, host takeover, legacy hand-over, AGENTS.md block and legacy layout removed; Codex's direct `Lifecycle(check._Core(), …).start` call is this phase's Codex handoff work, and `_Core` stays in common for `set_host`.
- `scripts`: one reader per record (B22), with the progress page's `when` fix; the smaller compact status (B10); the token report on demand, with no split by deliverable (B26).
- `procedures`: `stage-common.md` and `host-claude.md` split by when they are read (B29); the risk questions trimmed (B32); the small text fixes (B27); the barrier sentences and both habits; setup steps for older projects removed; the guides cut to instruction.
- `backlog-and-records`: `tools/backlog.py` down to `check` and `list`; section tracking and finished entries out of `docs/BACKLOG.md`; this intake's entry changes made; record code out of `docs/supporting/`; every remaining known-issues line fixed or put to the owner.

## Checks

Each runs on every brief and at each merge (`AGENTS.md` → `## How changes are made`).

- `python3 -m unittest discover -s common/tests`: the common scripts and texts pass their tests.
- `python3 -m unittest discover -s claude/tests`: the Claude edition passes its tests.
- `python3 -m unittest discover -s tools`: the backlog tool passes its tests.
- `claude plugin validate claude`: Claude Code accepts `claude/` as a plugin.
- `python3 tools/backlog.py check`: `docs/BACKLOG.md` has valid fields, ids and statuses, and
  each quote of the owner is word for word.
- Not in `checks`: the Codex suite (`AGENTS.md` → `## Commands`). Wherever the Claude side runs it
  (Constraints), it runs with `PYTHONDONTWRITEBYTECODE=1`, so nothing is written under `codex/`.

## Decisions

- **Purpose.** The charter's sentence holds. The owner adds that AMC "fills in the gaps and
  provides barriers to AI agents in cases where they normally fall short" (intake Q1).
- **The test for what stays.** A rule, step or piece of code stays only if a real run needs it
  to keep the audit trail or to drive spec, plan, briefs, build and review, or if it is a
  barrier. Anything else names the incident that justifies it, or it goes (intake Q1).
- **Incidents are for what gets built.** No rule makes a backlog entry need an incident. The
  lean charter words "The plugin starts small" as a rule about what gets built, and says
  outright that an idea needs no incident to be a backlog entry. Owner: "not every backlog
  item needs an incident ... that seems excessive and should be removed or reworded" (intake Q26).
- **Inputs.** The seven exploration reports are inputs to the spec and each plan. Where they
  differ from the intake record, the intake record decides (intake Q23). Q26-Q28 override two
  of their assumptions: an idea needs no incident, and nothing is kept for earlier projects
  (intake Q26, Q27, Q28).
- **No compatibility with earlier releases.** Owner: "we can make breaking changes, they will
  adapt". There is one layout, folder per deliverable; the old single-folder layout, old record
  shapes and setup steps kept for projects set up before a feature existed all go. project-a and
  project-p move to the new layout before they run release 3. Backlog entries with evidence
  from project-a stay as ordinary entries (intake Q27).
- **Minor findings always fixed (release 3).** Every finding, blocking or minor, is fixed before
  its subject is approved or merged. One stays open only by the owner's own recorded decision
  on that finding, which puts it on the known issues list. The deferral machinery is removed
  (intake Q2).
- **Lap rule (release 3).** Draft 9's rule: any fix, minor included, gets another lap until a
  lap finds nothing or the limit of five is reached. From the third lap, a lap reads only the
  earlier findings and the fix's diff. Every fix passes the gate first: the brief's test, the
  project's checks and a checker reading the fix's diff. After the limit, minor fixes get the
  checks only and are reported as not re-reviewed (intake Q18).
- **This deliverable's review policy.** The project's recorded choice is `release-readiness-v1`,
  adopted 2026-11-15 (`docs/supporting/review-policy.md`). On this deliverable, by the owner's
  standing word, every minor checker note and review finding on its documents and changes is
  fixed now, not deferred, and recorded as fixed. Release 2 reports such a fix as "not
  re-reviewed" unless a later lap covers it. Decision record:
  `supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md`. This spec's
  approval is not a policy adoption answer (intake Q7).
- **Codex in step.** Codex makes the matching removals in its own area from Codex handoffs, in
  a plan of its own. Each phase merges only when every suite passes. Both editions end release
  3 clean (intake Q3, Q24).
- **Reviewer.** The Claude edition keeps a fresh Codex reviewer each lap and no fallback. The
  settings stop offering a fallback (`review_fallback` leaves `common/defaults.json` and
  `validate_settings`). The shared scripts drop the Codex-only review code, and Codex takes it
  into its own area in step. B13 stays open, to be built after release 3 through AMC (intake Q4).
- **Merge.** Local git merge: each phase branch merges into main in this checkout once its
  checks and every suite pass and the owner approves. Nothing is pushed until the release. The
  release stays a pull request from main to `release`, as the guide says (intake Q5).
- **Phase order.** Intake's parts (a) to (g), in that order, are the eight phases above, part (d)
  as two (Decisions → Phase split): small first, then the charter, so every later phase is
  measured against it. Each phase ends with the owner's approval of its plan and of its merge,
  once Codex has made its matching changes and its checks and every suite pass (Checks; intake Q24).
- **Phase split.** Intake part (d) is two phases (`## Phases`). Owner, spec revision 1: "Split
  phase `reviewer-and-deliverables` into two phases, in this order: `reviewer` (the Codex-only
  review code and `review_fallback` are out of common) and `deliverables` (the deliverables code
  is down to a one-commit start, with the start journal, index guards, host takeover, legacy
  hand-over, AGENTS.md block and legacy layout removed); each has its own plan, Codex handoff and
  merge." (`supporting/decisions/20261124T163653Z-spec-revision-1-request.md`). Why: the single
  phase's plan was 322 lines against its 300-line cap after its risk mitigations; at that plan's
  stop the owner chose "Split the phase in two" over raising the cap, moving sections out or
  stopping (`supporting/decisions/20261124T162714Z-plan-phase-4-split-the-phase.md`).
- **Lean charter.** It holds about 30 rules in 165 to 190 lines: the audit trail, the staged
  process, independent review and the barriers. Mechanics move to the procedures, rules about
  this repo move to its guide, and the "v1" sections go. The owner approves the wording before
  it lands (intake Q15). It states the decisions above: purpose, minors fixed, lap rule,
  incidents, reviewer, one layout and one-commit start (intake Q1, Q2, Q4, Q10, Q18, Q26, Q27),
  and the token report on demand: progress keeps the window meters and shows no token use on
  every call, where release 2's RULE-28 and RULE-32 show token use with progress and the
  addendum's RULE-32 reads it from the session transcripts (intake Q11; Decisions → Token
  report on demand). It and its addendum name no demo tool, demo project or demo run, which
  release 2's charter names in RULE-26, RULE-18 and `## v1 is done when`; both plugin glossaries
  follow in phase `charter` (intake Q12; Decisions → Demo logic removed). Release 2's charter and
  glossaries name no demo tool.
- **Rule ids.** Procedures, agents and templates stop carrying rule lists, and the two tests
  that demand them go: about 740 citations here, and Codex's 295 in step. Where a text really
  means a rule, it says so in words. The lean charter is numbered from 1. Owner (intake Q16):
  "Also do you know why all of these documents must have the rule Id? Is there a reason, it
  feels a little excessive" (intake Q16, Q17). Phase `charter` handles every live id the
  renumbering breaks, as `supporting/exploration/charter.md` → `## 5. What renumbering or
  retiring costs (V)` lists them (line ranges as that report gives them):
  - the two citation tests, with their hard-coded RULE-31 to RULE-34 lists:
    `common/tests/test_amc_check.py:1317-1334` and `claude/tests/test_host_layer.py:272-302`;
    they go, as above;
  - the strings `claude/tests/test_host_layer.py` pins word for word: the addendum's RULE-3/12
    paragraph (`:186`, `:223`) and `claude/agents/amc-checker.md:52` (`:182`);
  - the ids in the guides (`AGENTS.md` and `CLAUDE.md`, 26) and in `docs/BACKLOG.md` (65), and
    the 8 in `tools/test_backlog.py`;
  - `tools/backlog.py check` (`backlog.py:412-441`, `:102-105`): it requires each Touches line
    naming `common/CHARTER.md → RULE-n` to match a `- **RULE-n` heading (14 such lines) and each
    Touches heading key to exist, yet section tracking goes only in phase `backlog-and-records`;
  - Codex's own citations and citation test, by Codex in step.
  Phase `charter`'s plan splits the citation removal by area, one brief each: `common/`,
  `claude/`, the guides (`AGENTS.md`, `claude/AGENTS.md`, `CLAUDE.md`) and the backlog
  (`docs/BACKLOG.md`, `tools/`) (`<deliverable-root>/risks.md` → `## 6. Size and time`).
  `python3 tools/backlog.py check` passes at every phase's merge (Checks), including after a later
  phase renames a heading a Touches line names. The owner's answer at phase `charter`'s plan stop:
  phase `charter` brings the Touches part of the backlog-tool change forward, so `check` no longer
  reads Touches from its first wave and no later phase re-points them. The Touches fields stay,
  unchecked, their rule ids meaning release 2's charter, until phase `backlog-and-records` removes
  section tracking (Decisions → Backlog tool; `<deliverable-root>/risks.md` → `## 6. Size and time`). Phase `unused-code` comes before that
  stop: a brief of it that deletes or moves a file or section an entry's Touches names drops
  that item, or re-points it to where the code moved, in that brief or an earlier one.
- **Deliverables code.** Successive deliverables keep their folders. A start is one commit,
  with no start journal, recover or abandon (the owner's choice of 2026-11-20, restated in
  intake Q10). Also removed: the index guards, the host takeover (Codex drops its side in
  step), the legacy hand-over and the AGENTS.md block (intake Q10).
- **Token report on demand.** The `usage` command stays. Status and the progress page stop
  computing it on every call; the page keeps the three window meters. The split by deliverable
  goes (intake Q11).
- **Demo logic removed.** Everything that treats the demo project as part of AMC goes, from
  `common/`, `claude/`, `tools/`, the guides and the non-record files of `docs/`, and from Codex's
  area in step, except `common/demo/rough-idea.md` and its part of the `claude/AGENTS.md` →
  "Layout" row, which wait for a change to a phase's wording (below). Owner (2026-11-22): "I think
  it's time to remove demo logic from our codebase"; "let's remove all demo logic"; on the notes
  that cite a past demo run: "Keep those three notes"
  (`supporting/decisions/20261122T224735Z-plan-phase-1-steering-remove-all-demo-logic.md`,
  `supporting/decisions/20261122T224735Z-plan-phase-1-demo-incident-notes-stay.md`). Not demo
  logic, so it stays: a note citing a past demo run as the incident behind a rule, as the test for
  what stays keeps what names its incident (Decisions → The test for what stays). This rule, not a
  count, decides. The owner was shown three: `claude/AGENTS.md` → "Verified tool facts", "demo run
  2 showed it hid the work" and the block "Checked 2026-11-05 on demo run 4's transcripts", and
  `common/reference/stages/intake.md` → "The interview", "run 6's scope drifted from an earlier
  demo's that way". The same rule keeps the others citing a numbered run as their evidence
  (`git grep -nE "\b[Rr]uns? [0-9]|\brun[0-9]"`, 2026-11-22; over `claude/AGENTS.md`, `AGENTS.md`,
  `CLAUDE.md` and `common/reference`): in `claude/AGENTS.md` → "Verified tool facts", the block
  "Checked 2026-11-03 on runs 1 and 2's transcripts" (that opening, "run 2's new input" and "in
  run 2, 7,430 of 12,051"), "Shell variables" ("run 3") and, in the 2026-11-05 block, "Deny rules"
  ("run 4: 5 refusals of `archive`; run 3: 4"); over the rest of `claude/` and `common/`,
  `claude/agents/amc-designer.md` (runs 2 and 4), the comments at `claude/scripts/amc_host.py:130`
  (run 3) and `common/scripts/amc_check.py:73-74, 452` (run 6), and the docstrings at
  `claude/tests/test_usage.py:254` and `common/tests/test_amc_check.py:113, 1000`. A hit of that
  search that names a deleted demo tool or sits in one of their deleted tests is not a kept note: it
  goes with them under `unused-code` (the "Audit check" bullet of `claude/AGENTS.md` → "Verified
  tool facts", `claude/tests/test_audit.py` and `claude/tests/test_restart.py`).
  `claude/AGENTS.md` calls runs 2 and 4 demo runs; for runs 1, 3 and 6 the text does not say.
  Either way such a note stays: it is not demo logic unless it treats the demo project as part of
  AMC. Also not demo logic: the records (Decisions → Records), a record folder's name included
  (`demo-restart/` in `claude/AGENTS.md` → "How changes are made"); a quote kept word for word
  (`docs/BACKLOG.md`, B31's "Your words"); a test's sample text (`common/tests/test_amc_check.py`,
  "The AI news reader."); `claude/agents/amc-scout.md`'s "never the project's `archive/` folder",
  a general guard that names no demo; and `docs/GLOSSARY.md` → "demo tools" and "demo logic",
  terms the spec uses. By phase:
  - `unused-code`: `claude/demo/restart.py` and `claude/demo/audit.py` go, with their tests and
    every line naming them (intake Q12).
  - `charter`: RULE-26, RULE-18's "After the demo project" clause and the demo run of
    `## v1 is done when` leave the charter, and `common/GLOSSARY.md` → "demo project" goes
    (Decisions → Lean charter).
  - `procedures`: the host-file example "(the demo's `archive/**`)" in
    `claude/reference/host-claude.md` → "Project files", the demo repo's `archive/`, which
    `claude/demo/restart.py` wrote and denied. No line of `## Phases` names this edit; it rides on
    that phase's rewrite of the file (B29, its text moved and its behaviour unchanged: Decisions →
    Backlog entries in release 3), and the example drives no behaviour: the session reads the
    denied paths from the project's `.claude/settings.json`.
  - `backlog-and-records`: B8's "each edition's demo-run test" goes with B8, a finished entry
    (Decisions → Finished entries).
  - No phase's line covers deleting `common/demo/rough-idea.md`, the demo project's idea, or the
    rough-idea part of its row in `claude/AGENTS.md` → "Layout". They stay until a change to a
    phase's wording gives them a phase; such a change goes back through the spec stage
    (`amc:spec <the change>`), the owner's command to give, between phases. Codex's package copies
    the file by name and refuses a missing input (`codex/scripts/amc_package.py:14, 28-29`), so
    Codex's change must first stop packaging it, before a brief deletes it (Constraints, the
    sequential-handoff rule).
  - Codex removes its own part, in its own plan, from the Codex handoff of the phase that removes
    the matching common part: its demo profile (`codex/demo/permissions.toml`, packaged at
    `codex/scripts/amc_package.py:12`, and its lines in `codex/README.md` and
    `codex/reference/host-codex.md` → "Project files") from phase `charter`'s handoff, as that phase
    removes the demo project from the charter. Whether its `exclude_archives` setting, given there
    for a demo, is demo logic is Codex's to judge by this rule. Not demo logic by it: its notes citing demo
    run 5 (`codex/reference/host-codex.md` → "Subagent", "Review lap"; `codex/tests/test_evidence.py:1`)
    and its lines on the owner's acceptance of a build (`codex/README.md` → "Qualification and
    later work", "Native images and visual checks"; `codex/reference/visuals.md` → "Generate or
    edit", "Browser and screenshot checks").
- **Backlog tool.** Section tracking goes: `overlaps`, `drift`, `commits`, `show` and
  `touched`, and the entries' Touches, Approved at and Commits fields. The tool keeps `check`
  (quotes word for word, valid ids and statuses) and `list`. Overlap tracking for the process
  stays an open entry, B60 (intake Q13).
- **Finished entries.** The backlog lists only open work. An entry is removed when it is done
  or closed, and git history is its record (intake Q25).
- **Backlog entries in release 3.** These are built: B20, B21, B22, B23 and B24, B25 and B26
  (intake Q10, Q11), B27, and B10's compact trim with its small tidy-ups (the Git-read cache only
  if a re-measure after the index guards go shows the need). B29 is built with its text moved and
  its behaviour unchanged. B32 drops two questions and merges two, without its new version check;
  "Missing tools" stays and checks tool versions against CI's. B11 is not built (intake Q14).
- **Backlog ideas.** B34 ("`claude plugin eval` suites") is closed (intake Q8, Q28: "Keep
  configurable values only"). Like every finished entry it is removed from `docs/BACKLOG.md` in
  phase `backlog-and-records` (intake Q25). Its reason, Q8's option text "The entry itself says no
  rule needs them.", stays in the intake record (Q8, Q28), and git history keeps the entry's text
  (intake Q8, Q25). B31 ("Every value configurable") stays as Later (intake Q8, Q28). B35 (the
  session-start hook) stays as it is (intake Q9). B33 (the dense agent-only format) stays as
  Later (intake Q8).
- **Entries the intake did not name.** Per `supporting/exploration/backlog-and-known-issues.md` →
  `## 1. Open entries (50)` and `## 3. Entries against the test`:
  - B9 (minor findings by context, paused) is closed, by the report's reading of Q2 (`## Questions
    only the owner can answer`, 1): its direction, that the AI decides per finding, is the option
    intake Q2 turned down for "Always fixed". Phase `backlog-and-records` removes it (intake Q25).
  - B17 (one charter sitting): the report reads the lean charter (intake Q15) as its sitting, but it
    also waits for wordings from B11 and B13-B15, which stay open. The owner's answer at phase
    `charter`'s plan stop: it closes once phase `charter` merges, and phase 8 removes it (intake Q25).
  - B28 (the step-8 tidy list, D5's record): the report puts its list inside the known-issues
    sweep; D5 records the owner accepting three findings as minor, which the report sets against
    Q2. Its end state is put to the owner at phase `backlog-and-records`' plan stop.
  - B44, B48 and B53 stay open: each assumes minor findings are deferred (report). Each is
    re-checked once phase `minors-fixed` has merged; any part found moot is put to the owner at
    phase `backlog-and-records`' plan stop before the entry is rewritten or closed.
- **Practices to the backlog.** Four become entries, added in phase `backlog-and-records`: intake
  Q22 asked which to add and the owner's answer names all four. They are: a choice says what
  happens now, what is suggested and what is recommended; things are said to the user in words,
  never ids; only the user's words are theirs; and close against the ask, whose entry carries the
  owner's note word for word: "Close against the ask was a good idea but executed poorly it will
  need to be revisited and improved on" (intake Q22).
- **Barriers.** Every gap that a sentence or two to the right agent closes is in release 3, and
  each part that needs new script becomes a backlog entry (intake Q20). Split as the gaps text
  gives it (`supporting/intake.md` → `## Rough idea`, attachment 2, "Gaps in AMC's texts and
  checks, at release 2"), built in phase `procedures`; the split is read from that text:
  - G2, sentences: the builder deletes code its change leaves without a caller and prefers
    changing or removing code; the checker notes orphaned code; `stages/plan.md` → Draft and
    `review-change.md` ask for both.
  - G3, sentence: `stages/plan.md` → Draft puts the files that name what a row deletes or renames
    in the brief's `files`. Backlog entry: `cmd_diff` reports a deleted path still named elsewhere.
  - G4, sentences: `common/templates/brief.md` and its writer say `test` runs the tests
    `## New names` lists, with expected values from a source independent of the code under test.
  - G5, sentences: the checker notes each added lint suppression, and each needs its own reason in
    the brief or the builder's report. Backlog entry: the gate lists every added suppression for
    the checker (`cmd_diff`).
  - G6, sentence: `stages/spec.md` → Draft asks for a formatter's check mode and for what CI runs.
    Risk question "Missing tools" (`common/reference/risk-questions.md`) stays and also checks
    tool versions against CI's: the owner's answer at phase `procedures`' plan stop (2026-11-29,
    "Keep it, with versions"). Q19 keeps the risk check; Q14 leaves out B32's new version check.
  - G7, no sentence: RULE-1 and RULE-18 already ask for a decision record for every answer.
    Backlog entry, added in phase `backlog-and-records`: a deterministic check that every
    `## User decision` section links a record at its own scope, the deliverable's or the
    project's, through step 4's single decision reader (the gaps text).
  Two habits are written in: a plan names the incident that a new guard, recovery path or
  fallback answers, and a release record lists what it removed (intake Q20).
- **Kept as they are.** The stage-end dialog, the risk check and the design step keep their
  mechanics; their texts change only by the text clean-up every procedure gets (intake Q19). The
  one exception is B32's trim of the risk questions, two dropped and two merged, without its new
  version check, in phase `procedures` (intake Q14); "Missing tools" also checks tool versions against
  CI's (Decisions → Barriers). Any redesign goes to the backlog as its own entry (intake Q19).
- **Records.** The copied script folders and the probe and driver scripts are deleted from the
  tree (225 files, about 56,000 lines); git history still holds them. Phase `backlog-and-records`'
  plan carries this deletion as one brief whose build is a single scripted `git rm` of the listed
  paths, not file-by-file edits (`<deliverable-root>/risks.md` → `## 6. Size and time`). The
  written records stay: plans, interviews, decisions and review laps. Codex does the same in its
  own record folders, in step (intake Q6). Each vendor writes its records in its own
  `docs/supporting/<work>/` folders (`AGENTS.md` → "Areas and who edits them"). Codex's, as the
  inputs name them: `docs/supporting/codex-plugin/` (`claude/AGENTS.md`, `codex/AGENTS.md`),
  `docs/supporting/vendor-split-codex/` (`codex/AGENTS.md`) and
  `docs/supporting/codex-usage-feedback/` ("Codex's usage feedback (62 MB)", intake Q6), with any
  copies of Codex's scripts inside them. Codex removes their record code in step, from a Codex
  handoff; no Claude brief lists a file in them. A folder with record code whose vendor the inputs
  do not name is put to the owner at phase `backlog-and-records`' plan stop.
- **Known issues.** Every remaining line in `docs/KNOWN-ISSUES.md` is fixed or put to the owner,
  in phase 8 (intake Q2, Q24).
- **Memory.** The orchestrator's memory is outside the repo, so no brief touches it. The owner
  goes through it with the session, in small groups, before any memory changes (intake Q21).
