---
type: spec
summary: d0003, the Claude edition ready for the marketplace (run boundaries, no carry-over, issue route, Claude reviewer fallback, package branch, marketplace file, release re-check) after public CI is fixed by hand; Codex's half goes out as Codex briefs.
status: draft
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

## Goals

- Public CI green on the public snapshot before phase 1 branches, by hand: B119 (Codex's
  test) and B122 (pushes start no run).
- A run writes nothing outside its project and nothing under `/tmp`, test runs included (B16).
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
    `gh workflow run CI --ref main` starts a run (`.github/workflows/ci.yml:3-7`).
- No Claude agent edits Codex's area; Codex's half of a phase is a Codex brief (intake Q3, Q4).
- A Codex brief sits beside its phase's briefs, outside the phase's briefs table: today the
  build stage builds every brief in the table with a Claude builder (intake Q4).
- Editions differ on main by at most one phase: Codex picks up a phase's Codex brief once that
  phase merges (intake Q4).
- The run boundary: nothing written outside the project, setup included; nothing under `/tmp`,
  Claude Code's scratchpad included (intake Q8, Q9).
- Every test run in a run, at the gate and the merge included, sets `TMPDIR` to the project's
  ignored temp folder (intake Q8). CI keeps its own `TMPDIR` (`.github/workflows/ci.yml:23-24`).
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
  set. Today `claude plugin validate claude --profile directory` exits 1 for the missing README
  and licence (B116 → "What is known").
- The Claude reviewer is a fresh subagent, never the agent that wrote or built the work
  (intake Q5).
- Only the Claude edition's addendum changes for the reviewer: the shared charter already says
  "prefer the other provider" (intake Q5).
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

- `python3 -m unittest discover -s common/tests`: the shared suite passes
  (`.github/workflows/ci.yml:27-29`).
- `python3 -m unittest discover -s claude/tests`: the Claude edition's suite passes
  (`.github/workflows/ci.yml:30-32`).
- `python3 -m unittest discover -s tools`: the tools suite passes (`.github/workflows/ci.yml:36-38`).
- `python3 tools/backlog.py check`: `docs/BACKLOG.md` is valid (`.github/workflows/ci.yml:39-41`).
- `claude plugin validate claude`: Claude Code accepts the Claude plugin folder as loaded in
  place (`.github/workflows/ci.yml:42-44`).
- `bash tools/leak-check.sh`: no personal data in tracked files (`.github/workflows/ci.yml:45-47`).
- `doc_checks`: none (intake Q17).
- These six run on every brief's code and at each merge (intake Q17).
- The Codex suite also runs on the phase branch before each merge question, and its result goes
  in that question (intake Q15, Q16). CI runs it too (`.github/workflows/ci.yml:33-35`); it is not
  in `checks`.
- The package is built only at release, so its build and its directory-profile validation are
  proved by phase marketplace's own tests, not by `checks` (intake Q15, Q16; Q17 chose the same
  option).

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

### Run boundaries

- Test temp files inside the project: every test run sets `TMPDIR` to the project's ignored
  temp folder. Phase agent-rules fixes AMC's own test that needs a folder outside any
  repository. In other projects, a test that needs an outside folder fails only in a run and is
  reported as a maintainer note (intake Q8).
- Setup's `statusLine` write to the user's Claude Code settings is dropped: nothing is ever
  written outside the project. The usage gate always reports Claude's windows as unknown and
  checks only Codex's. Owner's reason: "users may not want an open source plugin to do this to
  their session" (intake Q9).

### No carry-over

- Writers and builders follow the spec, the project's guide files, its linters and formatters,
  and its checks. Existing code is something to fit with, not a model to copy. A poor pattern
  they meet is added to the project's proposals list, not repeated (intake Q10).
- Agents in a run read nothing from other repos on the machine; the subagent that checks the
  machine reads its tools, not other projects' files. The user's own instruction files stay in force (intake Q11).
- Intake asks once whether the project should resemble an existing repo. Only a repo named
  there is read, and the spec records it (intake Q11).

### Marketplace

- Built at release, own branch: at each release a script puts the Claude edition and the shared
  files in one folder and commits it to the package branch, which the marketplace file points
  at. A subagent at phase marketplace's plan confirms a marketplace can point at a branch; if
  not, it comes back to the user (intake Q12).
- Both routes: the repo gets the marketplace file pointing at the package branch, so AMC
  installs from it from the day it is released; the package passes the plugin directory's
  checks, and the owner submits it by hand at claude.ai/directory/manage after the release
  (intake Q13, Q14).

### Checks and merge

- `checks` are release 4's six commands, run on every brief's code and at each merge; no
  document checks (intake Q17).
- Each phase merges into main by local `git merge`; nothing pushed, no PR; the owner pushes
  when they choose (intake Q18).
