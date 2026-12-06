---
type: spec
summary: d0003, the Claude edition ready for the marketplace (run boundaries, no carry-over, issue route, Claude reviewer fallback, package branch, marketplace file, release re-check) after public CI is fixed by hand; Codex's half goes out as Codex briefs.
status: approved
phases: [agent-rules, same-vendor-reviewer, marketplace]
checks: ["python3 -m unittest discover -s common/tests", "python3 -m unittest discover -s claude/tests", "python3 -m unittest discover -s tools", "python3 tools/backlog.py check", "claude plugin validate claude", "bash tools/leak-check.sh"]
doc_checks: []
merge: local
---

# amc spec

Deliverable d0003, "Public CI and the marketplace": `docs/ROADMAP.md` → item 1. Entries, all
priority Now, in `docs/BACKLOG.md`:
- `## B119 · A Codex test fails on GitHub's newer git`
- `## B122 · Pushes to the public repo start no CI run`
- `## B16 · Run boundaries: nothing outside the project, no /tmp, no cross-vendor authoring (map group 14)`
- `## B85 · Agents don't copy a project's poor code or carry over other projects`
- `## B80 · AMC problems seen in a run: a GitHub issue from other projects, the backlog here`
- `## B86 · A same-vendor reviewer, in a separate reviewer subagent`
- `## B116 · Both plugins ready for the marketplace`
- `## B30 · The release re-check for newer Claude Code and Codex versions (T14)`

Owner's decision to do them as one deliverable:
`docs/supporting/project-decisions/20261205T172054Z-public-ci-and-marketplace-deliverable.md`.
Risk report: `docs/deliverables/d0003-public-ci-and-marketplace/risks.md` (cited below as "risk report").
CI steps are cited by their `name:` in `.github/workflows/ci.yml` ("CI step").

## Goals

- Public CI green on the public snapshot before phase 1 branches, by hand: B119 (Codex's
  test) and B122 (pushes start no run).
- What AMC's agents, scripts and tests write in a run stays inside its project and out of
  `/tmp`, test runs included (B16).
- Writers and builders follow a project's written conventions, not its existing code, and
  carry nothing over from other projects unless intake names a repo to resemble (B85).
- AMC problems in a run reach the maintainer: a GitHub issue on the public snapshot from
  another project, backlog entries on AMC's own repo, offered at each phase's merge (B80).
- The Claude reviewer: a review lap still runs when Codex cannot, and a setting can choose
  it always (B86).
- The Claude edition installs from a marketplace: a package branch, the marketplace file,
  and a package that passes the plugin directory's validation (B116).
- The release re-check run last, over the final content (B30).
- Each phase's Codex half written as a Codex brief, for Codex to build itself.

## Non-goals

- Claude editing Codex's area, by any tool; Codex's half is Codex's to build (intake Q3).
- B119 and B122 as phase work: both are by hand, before phase 1 (intake Q1).
- Submitting to the plugin directory: the owner does it by hand after the release (intake Q14).
- Document checks: none; the checker and review laps still read every document (intake Q17).
- A pull request per phase, or any push: merges are local (intake Q18).
- A scan of a project's code to rate its patterns (intake Q10, option not chosen).
- A copy of the shared files on main inside the Claude plugin folder (intake Q12, option not chosen).
- Any backlog entry outside the eight above.

## Constraints

- Before phase 1 branches, both by hand, outside the phases (intake Q1):
  - B119: Codex fixes its test on main from a handover document, under its own reviewed plan.
    The test fails on GitHub's runner (`ubuntu-24.04`, git 2.56.1) and passes on this machine's
    git 2.43.0 (B119 → "What is known").
  - B122: the owner reads the public snapshot's Settings → Actions → General page for the
    cause; GitHub Support if it shows nothing (B122 → "What is still missing"). Until fixed,
    `gh workflow run CI --ref main` starts a run (the workflow's `on:` block, `workflow_dispatch`).
- No Claude agent edits Codex's area; Codex's half of a phase is a Codex brief (intake Q3, Q4).
- A Codex brief sits beside its phase's briefs, outside the phase's briefs table: today the
  build stage builds every brief in the table with a Claude builder (intake Q4).
- Editions differ on main by at most one phase in new features: Codex picks up a phase's Codex
  brief once that phase merges (intake Q4). Breakage is not deferred: a phase's `common/` change
  lands only when every edition's tests pass, so a failing Codex suite blocks that phase's merge
  until Codex adapts in step on the phase branch from a Codex handoff (charter RULE-26; intake
  Q3's question text). The Codex brief covers only the new feature.
- The run boundary, over what AMC's agents, scripts and tests write, not Claude Code's or
  Codex's own files (`## Decisions` → `### Run boundaries`): nothing written outside the
  project, setup included; nothing under `/tmp`, Claude Code's scratchpad included (intake Q8,
  Q9).
- Every test run in a run, at the gate and the merge included, sets `TMPDIR` to the project's
  ignored temp folder (intake Q8). CI keeps its own `TMPDIR` (CI step "Set TMPDIR").
- Here that temp folder is git-ignored by its own `.gitignore` (`*`), not the root one
  (`git check-ignore -v`, 2026-12-05). Phase agent-rules proves with a test that the folder a
  run sets `TMPDIR` to is git-ignored, adding the ignore rule where it is not (risk report →
  `## 2. Live content and sandbox limits`).
- Until phase agent-rules fixes it, one common-suite test, the one that needs a folder
  outside any repository, fails with `TMPDIR` inside a repo and passes outside (B16 → "What is
  known", 2026-11-29). The fix must pass both ways: in a run and in CI.
- An issue drafted by the issue route carries none of the project's names or paths, and the
  user sees its text before it is filed (intake Q7).
- The repo is public: personal data stays out of every committed file; the leak check is in
  `checks`.
- Main keeps one copy of the shared files; the package exists only on the package branch
  (intake Q12).
- The package meets the plugin directory's checklist (B116 → "What is known"): a README of 40
  words or more, a licence file or `license` in its plugin manifest, no symbolic links, no
  submodules, no path that climbs out of the folder; `description`, `author` and `version`
  set.
- The directory profile today, on Claude Code 2.1.337 (2026-12-05):
  `claude plugin validate claude --profile directory` exits 0 with two warnings, no `author`
  and no icon (`ICON_MISSING`). It took README.md and LICENSE from the repository root because
  the plugin folder has none; for a submission from a git repository that root holds only what
  is committed there. B116 → "What is known" (exits 1, missing README and licence) is stale
  (risk report → `## 4. Missing tools`).
- Tool versions: this machine has git 2.43.0 and Claude Code 2.1.337; CI's runner has git
  2.56.1 and installs Claude Code 2.1.333 (CI step "Install the CLIs"). So
  `claude plugin validate claude` can differ between them, and git behaviour too (B119)
  (risk report → `## 4. Missing tools`).
- The Claude reviewer is a fresh subagent, never the orchestrator or an agent that wrote,
  built or checked the work (charter RULE-3; intake Q5).
- The shared charter's RULE-3 already says "prefer the other provider" (intake Q5). These plugin
  texts contradict the spec's decisions and change with the phase named:
  - same-vendor-reviewer: the Claude addendum's RULE-3, RULE-12 ("It is Codex", "no fallback
    reviewer"); the Claude glossary's "Codex" ("no fallback reviewer").
  - agent-rules (setup's `statusLine` write dropped): the Claude addendum's RULE-30 ("read from
    the status line") and RULE-28 (the three windows' meters); the Claude glossary's "status
    line"; the common glossary's "usage gate" ("both providers' usage windows"); the charter's
    RULE-30 ("checks the usage windows of both providers").
  - Only the maintainer changes the charter and the addenda (charter preamble): the phase's plan
    gives each new wording and the maintainer makes those edits; the phase changes the
    glossary entries. Whether charter RULE-30's wording stays or changes is the maintainer's,
    left to phase agent-rules' plan.
- Merge: local `git merge` into main per phase; nothing pushed, no PR (intake Q18).

## Phases

- agent-rules: run boundaries (`TMPDIR` in the project, AMC's own test fixed, setup's
  user-settings write dropped), written conventions over existing code, no carry-over with
  intake's resemble-a-repo question, and the issue route at the merge stop; plus its Codex
  brief (intake Q2, Q7-Q11).
- same-vendor-reviewer: the Claude reviewer as Codex's fallback and as a setting, a role in the
  settings file on Opus at xhigh; plus its Codex brief (intake Q2, Q5, Q6).
- marketplace: the release script that builds the package branch, the marketplace file, the
  package passing the directory's validation, then the release re-check last; plus its Codex
  brief (intake Q2, Q12-Q14).

## Checks

- `python3 -m unittest discover -s common/tests`: the shared suite passes (CI step "Common tests").
- `python3 -m unittest discover -s claude/tests`: the Claude edition's suite passes (CI step
  "Claude tests").
- `python3 -m unittest discover -s tools`: the tools suite passes (CI step "Tools tests").
- `python3 tools/backlog.py check`: `docs/BACKLOG.md` is valid (CI step "Backlog check").
- `claude plugin validate claude`: Claude Code accepts the Claude plugin folder as loaded in
  place (CI step "Plugin validation").
- `bash tools/leak-check.sh`: no personal data in tracked files (CI step "Leak check").
- `doc_checks`: none (intake Q17).
- These six run on every brief's code and at each merge (intake Q17).
- The Codex suite also runs on the phase branch before each merge question, and its result goes
  in that question (`docs/GLOSSARY.md` → "Codex suite"; read from Q15's and Q16's question
  text, not from an answer). CI runs it too (CI step "Codex tests"); it is not in `checks`.
- The package is built only at release, so its build and its directory-profile validation are
  proved by phase marketplace's own tests, not by `checks` (intake Q17). This wording is read
  from option 1's text in Q15 and Q16, which were answered with questions; Q17's chosen option
  does not state it.

## Decisions

### Public CI

- Public CI is fixed by hand before phase 1, not as a phase: Codex fixes B119 on main from a
  handover document under its own reviewed plan; the owner reads the Actions settings page for
  B122. This spec lists both as done before phase 1 branches; every phase is marketplace work
  (intake Q1).

### Phases and Codex's half

- Three phases: agent-rules (run boundaries, no carry-over, issue route: all edit the same
  agent and procedure files), same-vendor-reviewer, marketplace with the release re-check last
  so it covers the final content (intake Q2).
- Claude never touches Codex's code. For Codex's half, Claude writes a Codex brief, plus a
  handover document when the brief alone is not enough; Codex picks it up and implements it
  itself (intake Q3).
- Each phase writes its Codex brief with its own briefs; Codex picks it up once that phase
  merges, so the editions differ by one phase at most (intake Q4).
- Codex's halves named at intake: Codex reviewing Codex, Codex's own marketplace package and
  whatever Codex's directory requires, and the run-boundary and no-carry-over rules in Codex's
  agent files (intake Q3).

### Same-vendor reviewer

- Fallback plus a setting: Codex reviews by default. When Codex cannot run or the usage gate
  stops it, the Claude reviewer takes that lap instead of the run stopping, says so in chat and
  records it in the lap. A setting in the settings file lets the user choose the Claude
  reviewer always (intake Q5).
- The Claude reviewer runs on Opus at xhigh effort, matching Codex's highest effort
  (gpt-6-astra, xhigh). It is one more role in the settings file's models and effort per role,
  so a project can change it (intake Q6).

### Issue route

- Offered at each phase's merge stop, which lists the phase's new maintainer notes. The user
  picks which to file; the rest stay in the maintainer notes. In another project, a picked note
  becomes a GitHub issue on the public snapshot; on AMC's own repo, a backlog entry instead.
  Each issue is drafted without the project's names or paths and shown to the user before it is
  filed. No new stop; a note is at most one phase old (intake Q7).
- How AMC knows it runs on its own repo is not settled (B80 → "What is still missing"; intake
  Q7 does not settle it): left to phase agent-rules' plan.

### Run boundaries

- Test temp files inside the project: every test run sets `TMPDIR` to the project's ignored
  temp folder. Phase agent-rules fixes AMC's own test that needs a folder outside any
  repository. In other projects, a test that needs an outside folder fails only in a run and is
  reported as a maintainer note (intake Q8).
- Setup's `statusLine` write to the user's Claude Code settings is dropped: nothing is ever
  written outside the project. The usage gate always reports Claude's windows as unknown and
  checks only Codex's. Owner's reason: "users may not want an open source plugin to do this to
  their session" (intake Q9).
- The run boundary covers only what AMC's agents, scripts and tests write. Claude Code's and
  Codex's own files are outside it: Claude Code's transcripts, Codex's session files and
  Codex's `/tmp` use (owner's decision after intake:
  `docs/deliverables/d0003-public-ci-and-marketplace/supporting/decisions/20261205T223805Z-spec-candidate-c1-run-boundary-scope.md`).

### No carry-over

- Writers and builders follow the spec, the project's guide files, its linters and formatters,
  and its checks. Existing code is something to fit with, not a model to copy. A poor pattern
  they meet is added to the project's proposals list, not repeated (intake Q10).
- The run boundary limits writes; no carry-over limits reads. Agents in a run read nothing
  from other repos on the machine but as below; the subagent that checks the machine reads its
  tools, not other projects' files (intake Q11).
- Still read from outside the project: the user's own instruction files, which stay in force
  (intake Q11); the repo intake names, below; and the plugin's own files, which every hand-in
  gives (`docs/GLOSSARY.md` → "hand-in").
- Which other reads outside the project are allowed, such as Codex's session files the usage
  gate reads (the Claude addendum's RULE-30) and the host's memory (B85 → "What is still
  missing"), intake does not settle: left to phase agent-rules' plan.
- Intake asks once whether the project should resemble an existing repo. Only a repo named
  there is read, and the spec records it (intake Q11).

### Marketplace

- Built at release, own branch: at each release a script puts the Claude edition and the shared
  files in one folder and commits it to the package branch, which the marketplace file points
  at. A subagent at phase marketplace's plan confirms a marketplace can point at a branch; if
  not, it comes back to the user (intake Q12).
- Pointing at a branch, looked up offline 2026-12-05: Claude Code 2.1.337's marketplace schema
  takes a plugin source `{"source": "github", "repo": "<owner>/<repo>", "ref": "<branch>"}`,
  `ref` being "Git branch or tag to use", and `claude plugin validate <path>` validates a
  marketplace manifest. The plan's confirmation needs no network; phase marketplace's tests
  validate the marketplace file (risk report → `## 2. Live content and sandbox limits`).
- Phase marketplace builds and tests the release script on a local bare repo, offline, so the
  package branch is proved and nothing is pushed; its tests avoid git behaviour that differs
  between 2.43.0 and 2.56.1 (risk report → `## 2. Live content and sandbox limits`,
  `## 4. Missing tools`).
- Phase marketplace's plan re-runs the directory profile and writes the failures and warnings
  it then shows into the phase's tests, run on the package as built for the package branch; the
  phase adds `author` to the plugin manifest (risk report → `## 4. Missing tools`).
- Whether to add an icon is left to phase marketplace's plan: the intake does not settle it
  (B116 → "What is still missing"). Per the validator, `ICON_MISSING` is a warning, and an icon
  becomes the listing icon only at the plugin's first save or submission in the developer portal.
- The release re-check bumps CI's Claude Code pin (CI step "Install the CLIs", 2.1.333) to the
  version it checks with (risk report → `## 4. Missing tools`).
- Both routes: the repo gets the marketplace file pointing at the package branch, so AMC
  installs from it from the day it is released; the package passes the plugin directory's
  checks, and the owner submits it by hand at claude.ai/directory/manage after the release
  (intake Q13, Q14).

### Checks and merge

- `checks` are release 4's six commands, run on every brief's code and at each merge; no
  document checks (intake Q17).
- Each phase merges into main by local `git merge`; nothing pushed, no PR; the owner pushes
  when they choose (intake Q18).
