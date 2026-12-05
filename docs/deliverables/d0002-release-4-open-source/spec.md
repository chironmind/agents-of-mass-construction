---
type: spec
summary: d0002, release 4 — remove personal data from AMC's tracked files behind a lasting leak check, and add the README, licence and other open-source files and CI, ready for a fresh public repo; a third phase replaces phase 1's leak check with a short grep script and takes d0002's new backlog entry, known issues and candidates C4 and C18.
status: approved
phases: [personal-data, open-source-files, leak-check-rework]
checks: ["python3 -m unittest discover -s common/tests", "python3 -m unittest discover -s claude/tests", "python3 -m unittest discover -s tools", "python3 tools/backlog.py check", "claude plugin validate claude", "bash tools/leak-check.sh"]
doc_checks: []
merge: local
---

# amc spec — d0002, release 4: open source

## Goals

- No personal data in any tracked file: the home path, the user name, any email other than a
  GitHub noreply address, and the other projects' names (intake Q1, Q5).
- Every record kept, rewritten in place, every link still working (intake Q3).
- A leak check that keeps personal data out after the cleanup, run in the checks and in CI
  (intake Q11).
- The open-source files at the repo root: a README covering both editions, the MIT licence, a
  code-owners file, `SECURITY.md`, `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, and issue and PR
  templates under `.github/` (intake Q4, Q8, Q9).
- CI on GitHub Actions on every PR and every push to main (intake Q10).
- The files ready for the release's by-hand GitHub steps, which publish them as the first
  commit of a fresh public repo (intake Q2, Q13).
- Phase 1's code, which the owner judged bad quality, replaced: the leak check becomes a short
  committed grep script with the same rules, in place of `tools/leak_check.py` (562 lines, rewrite
  mode included) and its tests `tools/test_leak_check.py` and `tools/test_leak_rewrite.py` (583
  lines); a line in the repo's `AGENTS.md` tells agents to keep paths and personal data out of
  what they write; the script runs in the checks and CI, with one small test file under `tools/`
  (`docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261203T051146Z-merge-phase-1-new-phase-3-for-phase-1-code-quality.md`;
  `docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261203T081239Z-spec-grep-script-one-test-file.md`).
- Everything new d0002 added to the backlog and known issues is taken: backlog B117 and the known
  issues C11, C12, C13 and C14 fixed; C6 covered by the `AGENTS.md` line, the check still passing
  the word in prose; each known issue's line removed
  (`docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261203T051651Z-merge-phase-1-phase-3-takes-new-backlog-and-known-issues.md`;
  `docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261203T051934Z-merge-phase-1-marketplace-stays-separate.md`;
  `docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261203T080835Z-spec-c6-agents-line-covers-it.md`).
- Codex's read-only sandbox probe is in `claude/AGENTS.md` → `## Verified tool facts`, candidate C4
  (`docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261203T053645Z-merge-phase-1-candidate-c4-phase-3-adds-sandbox-probe.md`).
- AMC's hand-in gives subagents repo-relative paths and tells them to keep paths out of what they
  write, candidate C18
  (`docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261203T054653Z-merge-phase-1-candidate-c18-phase-3-fixes-hand-in-paths.md`).

## Non-goals

- Rewriting git history. The old history, tags and PRs stay in the private repo (intake Q2).
- The GitHub steps: renaming the current repo and making it private, creating the public repo,
  pushing its first commit, the branch rules, re-cloning this checkout and the release checkout.
  They are the release's by-hand plan, after the last phase merges (intake Q12, Q13).
- Directory or marketplace readiness: self-contained plugin folders, each with its README,
  licence and manifest fields, passing Anthropic's directory validation and Codex's equivalent.
  A separate roadmap deliverable, item 2, priority Next (intake Q7, Q16), already recorded:
  `docs/ROADMAP.md` item 2, "Both plugins ready for the marketplace", and `docs/BACKLOG.md` →
  `## B116 · Both plugins ready for the marketplace`, priority Next. Phase 3 does not take it
  (`docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261203T051934Z-merge-phase-1-marketplace-stays-separate.md`).
- Any change to phase open-source-files: it stays as approved
  (`docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261203T051146Z-merge-phase-1-new-phase-3-for-phase-1-code-quality.md`).
- Any change to how the editions install (intake Q8).
- Dropping past records (intake Q3).

## Constraints

- Replacements (intake Q3): the home path becomes `~/…`; the user name a placeholder; each other
  project's name a neutral label. Intake names neither the placeholder nor the labels.
  This deliverable's own intake record is rewritten too.
- An other project is any project in `~/Projects` except `amc`, `amc-release` and `amc-probes`,
  short names included (intake Q5).
- Commit hashes in records stay as written; they point into the private repo (intake Q2).
- No committed file lists the user name or the other projects' names. The leak check's committed
  patterns catch any absolute home path and Claude's transcript folder names, but the placeholder
  users `user` and `private`, and emails other than GitHub noreply or at exactly `example.com`,
  `example.net`, `example.org` (reserved), `example.invalid` (test fixtures) or `example.inval`
  (six records' cut copies of them); run here, it also reads the user name, the `~/Projects` folder
  names and the private list (intake Q11;
  `docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261201T232058Z-spec-leak-check-private-list.md`).
  CI runs the committed patterns only.
- The private list (same decision record): a small file on this machine outside the repo, never
  tracked, in two parts: never-flag words and always-flag short names. The plan settles its path
  and format, and what the check does when the file is absent, with a test (from phase
  leak-check-rework, a case in the grep script's test file); no committed file names its contents.
- The leak check's run-time names (risk report → `## 4. Missing tools`), tested on synthetic names:
  - it reads folders only, not the files beside them in `~/Projects` (`AGENTS.md`, `CLAUDE.md`);
  - the names it matches: each folder name not starting with `.`, except `amc`, `amc-release`,
    `amc-probes` and the private list's never-flag words, plus every always-flag short name,
    whether or not a folder has it;
  - it matches each name ignoring case, as a whole word; from phase leak-check-rework, B117's forms
    (below) qualify this rule;
  - it never flags `ChironMind`, also a folder there: the licence and code-owners file need it
    (intake Q4, Q9);
  - a folder name that is an ordinary English word, capitalised, is in 120 tracked files at spec
    time, the charter and `claude/PROPOSALS.md` included, and those uses stay: that word is a
    never-flag word, so the check never flags it in prose;
  - it still flags a never-flag word as a path segment, the way agents quote folders: a whole-word,
    case-ignoring match directly after a `/` or directly before a `/` (`Projects/<word>`,
    `<word>/…`)
    (`docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261201T233339Z-spec-candidate-c1-path-form.md`);
  - acceptance examples, each a case in the leak check's tests (from phase leak-check-rework, the
    grep script's test file), on synthetic folders `Lantern` and
    `example-forge` with `Lantern` a never-flag word and `EXF` an always-flag short name no folder
    has:
    - stay, not flagged: `Lantern notes go to the backlog.` and `the Lantern section of the
      charter` (never-flag word in prose); `example-forged` and `EXFIL` (not whole words);
    - flagged: `example-forge's tests` (folder name); `the EXF report` (always-flag short name);
      `exf` (always-flag short name, case ignored); `notes in Projects/Lantern` and
      `see Lantern/notes` (never-flag word as a path segment, after and before a `/`).
- Claude edition lines naming an other project (intake Q5, Q14), each rewritten with its test
  still passing:
  - `claude/AGENTS.md` → `## Verified tool facts`, the bullet "The progress page in auto mode."
  - `claude/scripts/amc_host.py`, the comment above `LEARN_AFTER`
  - `claude/tests/test_host_layer.py`, the docstring of
    `SmallItems.test_each_phase_line_shows_its_plan_summary`
  - `claude/tests/test_usage.py`, in `BudgetCommand`, the test whose name and docstring hold the
    short name: both are rewritten
- Intake found the Codex edition and the charter already clean (intake Q14). The plugin code under
  `claude/`, `common/` and `tools/` holds no home path (checked at spec time).
- This deliverable's own documents (this spec, plans, briefs, closeouts, reviews) hold no personal
  data: they are in the public snapshot.
- Nothing goes to GitHub during the phases; each phase merges into main locally (intake Q15).
- Licence: MIT, `Copyright (c) 2026 ChironMind` (intake Q4).
- README slogan, exactly: "Builder of worlds, devourer of tokens" (intake Q6, Q8).
- README install as today: the Claude edition by cloning and loading its folder
  (`claude --plugin-dir <path>/claude`); the Codex edition by its package step and a local
  marketplace (intake Q8). The Claude edition's commands are its skills under `claude/skills/`:
  `/amc:intake`, `/amc:spec`, `/amc:plan`, `/amc:briefs`, `/amc:build`, `/amc:merge`,
  `/amc:pbbm`, `/amc:settings`.
- `claude plugin validate claude` counts a README and a LICENSE committed at the repository root
  for a plugin in a sub-folder: its `README_MISSING` and `LICENSE_MISSING` fixes say so (run at
  spec time on Claude Code 2.1.333). These directory problems do not fail the validation.
- Code owners: the owner, `@ChironMind`, for every path (intake Q4, Q9).
- CI must be a check outside PRs can be required to pass (intake Q10, Q12).
- This deliverable runs with the Claude edition, so none of its briefs lists a file under `codex/`
  (it may be read); any matching Codex change is Codex's own plan. This holds until one plan can
  give Codex its own briefs (backlog B61) (`AGENTS.md` → `## How changes are made`, "One plan per
  vendor, for now";
  `docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261201T232717Z-spec-codex-constraint-scoped.md`).
- Phase leak-check-rework (decision records as in `## Goals`):
  - the grep script flags what `tools/leak_check.py` flags: the committed patterns, the run-time
    names and the path-segment form above, the acceptance examples included. Like it, it reads the
    private list only when it exists (on this machine) and CI runs the committed patterns only. The
    prototype is `~/Projects/amc-probes/grep-leakcheck/leak.sh` (17 lines), which matched the Python
    check line for line on the repo at phase 1's merge stage; it reads file contents only, so the
    script also checks each tracked file's path, as `tools/leak_check.py` does;
  - the grep script's design, beyond the prototype (risk report → `## 2. Live content and sandbox
    limits`): it begins with `#!/bin/bash`; it keeps the run-time name list in memory (a pipe or
    process substitution), never in a file, so it writes nothing outside the repo and keeps no
    names on disk; it takes the folders root and the private list's path as optional arguments or
    variables, defaulting to the prototype's `~/Projects` and `~/.config/amc/leak-check-private.txt`,
    so its tests point it at made-up ones; when the folders root cannot be read, it skips the
    run-time names and says so in its output; it never passes silently on a path git does not
    track: it fails or says so in its output
    (`docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261203T122223Z-merge-phase-2-candidate-c19-phase-3-covers-untracked-paths.md`);
    the tracked path check is part of the brief that adds the script;
  - `tools/leak_check.py`, its rewrite mode and its two test files leave the repo;
  - the grep script's tests: one small test file under `tools/`, found by
    `python3 -m unittest discover -s tools`, so it runs in the checks and CI; it runs the script on
    made-up folders, and its cases are the acceptance examples above (flagged and not flagged),
    B117's forms below (two words, with a space and with a line break; a synthetic compound name
    holding `EXF`, flagged, beside `EXFIL`, still not flagged), the private list absent, and the folders root unreadable (run-time names skipped, said in
    the output); it calls the script with `bash` (risk report → `## 2. Live content and sandbox
    limits`)
    (`docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261203T081239Z-spec-grep-script-one-test-file.md`);
  - B117: the check flags an other project's name written as two words (a space or a line break
    between them) and a short name joined to the rest of a compound name; B117 is then done
    (`AGENTS.md` → `## Backlog`). Neither this spec nor B117 says what boundary marks a short name
    inside a compound name rather than the start of a longer word: phase leak-check-rework's plan
    defines it, as an exception to the whole-word rule above, and gives the synthetic compound
    the test file flags, with `EXFIL` still not flagged;
  - the five known issues' lines leave `docs/KNOWN-ISSUES.md`: C11, C12, C13 and C14 are fixed,
    being in rewrite mode, which leaves with `tools/leak_check.py`; C6, a never-flag word in plain
    prose passing the check, is not a change to the check: it keeps the path-form rule above and
    still passes the word in prose; the `AGENTS.md` line, which tells agents not to write other
    projects' names, covers it, and its line is removed
    (`docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261203T080835Z-spec-c6-agents-line-covers-it.md`);
  - C4: the fact that Codex's read-only sandbox, in which every review lap runs, can list
    `~/Projects` and read `~/.config` but cannot write there. Probed while planning phase 1, on one
    release only; recorded only in phase 1's plan and risk report;
  - C18, what must hold after the phase: no subagent writes an absolute path into anything it
    writes (a document, a record, a report or a reply the session copies into a record, the
    checker's `read:` line included), so gate, review and closeout records quote no home path; the
    hand-in gives each file in the project by repo-relative path, a brief's worktree included (it
    lives under `.git/`, `common/reference/stages/build.md` → `## Waves`, step 1); the
    session's check of the `read:` line against `Must read:`
    (`common/reference/stage-common.md` → `## Pre-review gate`, step 2) still matches: both give
    each path in the same form. Every text that tells a subagent to take absolute paths changes:
    - `common/reference/stage-common.md` → `## Subagents`, the Documents bullet, and `## Hand-in`;
    - `common/reference/stages/build.md` → `## Waves`, step 2 "Build" (the brief's and the
      worktree's paths);
    - `claude/agents/amc-writer.md`, `amc-checker.md` and `amc-scout.md` (their task lines),
      `amc-designer.md` (its task line and `## save`'s output folder) and `amc-builder.md` (its task
      line and step 1's file tools);
    - `claude/reference/host-claude-intake.md`, the designer's `create` and `save` tasks.

    These stay: `common/reference/session.md`'s `<plugin-root>` and `<common-root>`, and the
    `Plugin root:`, `Common root:` and `Host file:` lines of the plan-mode file in
    `claude/reference/host-claude.md` and `claude/reference/host-claude-stops.md`: the session's
    own entry point, not a subagent's task. Any matching Codex edition text is Codex's own change.
    Files outside the project (the plugin's charter and glossaries, under `~/Projects/amc-release`)
    are neither repo-relative nor in the decision record: phase leak-check-rework's plan settles how
    the hand-in gives them (`~/…` passes the leak check, an absolute home path does not) and how a
    subagent whose file tools take absolute paths (`claude/agents/amc-builder.md`, step 1) reaches
    a repo-relative one, under the rule above. A change to `common/` lands only when every suite passes, the Codex
    suite included (`AGENTS.md` → `## Areas and who edits them`).
  - the phase's own records (risk report → `## 5. Size and time`): the phase builds with the
    release's hand-in, under `~/Projects/amc-release`, which still gives subagents absolute paths
    (`common/reference/stage-common.md` → `## Subagents`, the Documents bullet, and `## Hand-in`),
    so a record written during the phase may quote a home path, which the leak check in `checks`
    flags. Until the release that runs AMC here carries C18's hand-in fix, every record committed in
    phase leak-check-rework's runs (gate, review, decision, closeout, handoff note), those written
    after the last brief included, is leak-checked before its commit by whoever commits it; a home
    path in it is written from `~/…`, with the edit noted in the record, as this spec change's
    gate record did
    (`docs/deliverables/d0002-release-4-open-source/supporting/gates/spec/revision-1.md` →
    `## Round 1 (full)`). The check is the
    one on the branch the record is committed to: `python3 tools/leak_check.py` until the grep
    script is on that branch, the grep script's command from then. This replaces a brief step
    cleaning such records before the merge, which cannot reach a record written after it; what
    still holds: the cleanup is never left to the merge stop, and each brief's test runs the grep
    script on the files the brief changes (`## Phases`). At spec time the leak check passes on the
    whole repo (3402 tracked files, 0 hits), phase personal-data's merge-stage records and this spec
    change's, written under the same hand-in, included.

## Phases

- personal-data — the leak check with its tests, and the rewrite of every tracked file it flags,
  records and the four Claude edition lines; ends with the leak check passing on the whole repo.
  At spec time 567 tracked files hold the user name or an other project's name: 385 under
  `docs/supporting/`, 177 under `docs/deliverables/`, `docs/BACKLOG.md` and the four Claude edition
  files. Its briefs split by area: the leak check and its tests; the records, by folder; the four
  Claude edition lines. A script the builder runs against the leak check's output rewrites the
  records, not edits by hand; each rewrite brief's test checks every relative link before and
  after (risk report → `## 5. Size and time`). Each cleanup brief's test runs the leak check on
  the files it cleaned and must pass there; the phase's last brief runs it on the whole repo and
  must pass
  (`docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261201T232219Z-spec-leak-check-start.md`).
- open-source-files — the README, the licence, the code-owners file, `SECURITY.md`,
  `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, the issue and PR templates, and the CI workflow running
  the four test suites, the backlog check, the plugin validation and the leak check. A stock runner
  has neither `claude` nor `codex`: the workflow installs them from npm at this machine's versions,
  `@anthropic-ai/claude-code@2.1.333` and `@openai/codex@0.172.0`, both published (checked at spec
  time; risk report → `## 4. Missing tools`).
- leak-check-rework — the leak check as a committed grep script in place of `tools/leak_check.py`
  and its tests, in `checks` and the CI workflow, with its one test file under `tools/`; the
  `AGENTS.md` line keeping paths and personal data out; B117's name forms; the five known issues'
  lines removed (C11 to C14 fixed, C6 covered by the `AGENTS.md` line); the sandbox fact in
  `claude/AGENTS.md` → `## Verified tool facts` (C4); the hand-in's repo-relative paths and no
  absolute path in what subagents write (C18). Builds after phase open-source-files has merged.
  Its briefs (risk report → `## 5. Size and time`): the grep script with its test file first, so
  the new command runs in every later brief's worktree; C18's text edits in their own briefs, split
  by file group: `common/`, the five agent files under `claude/agents/`, the intake host file; each
  brief's test runs the grep script on the files the brief changes and must pass there.

## Checks

- `python3 -m unittest discover -s common/tests` — the common root's scripts and shared layer.
- `python3 -m unittest discover -s claude/tests` — the Claude edition's host layer, usage and
  status line, including the two test files phase personal-data rewrites.
- `python3 -m unittest discover -s tools` — `tools/backlog.py`, and the leak check's tests: until
  phase leak-check-rework, `tools/leak_check.py`'s; from it, the grep script's test file.
- `python3 tools/backlog.py check` — `docs/BACKLOG.md` is valid.
- `claude plugin validate claude` — the Claude edition's manifest, skills and agents load.
- `bash tools/leak-check.sh` — the repo's tracked files hold no personal data (the leak check);
  `python3 tools/leak_check.py` until phase leak-check-rework's plan was approved.
- The leak check was not in `checks` during phase personal-data: there each cleanup brief's test
  ran it on its own files, and the phase's last brief on the whole repo. Its command joined
  `checks` at that phase's end, on every brief and merge of phase open-source-files and after
  (intake Q15;
  `docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261201T232219Z-spec-leak-check-start.md`);
  intake gave no command for it, so phase personal-data's closeout added it to `checks`, a small
  correction under RULE-16.
- The leak check's command changes in phase leak-check-rework only: `python3 tools/leak_check.py`
  stays in `checks` and CI through every brief and the merge of phase open-source-files. Phase
  leak-check-rework's plan names the grep script's command and proposes, in a spec change approved
  with that plan, that it replaces `python3 tools/leak_check.py` in `checks`; the plan orders the
  briefs so the new command runs in every brief's worktree (the brief that adds the script and its
  test file first).
  By that phase's merge the CI workflow runs the new command and not `tools/leak_check.py`, and
  `python3 -m unittest discover -s tools` runs `tools/backlog.py`'s tests and the grep script's
  test file
  (`docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261203T081239Z-spec-grep-script-one-test-file.md`;
  `docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261203T051146Z-merge-phase-1-new-phase-3-for-phase-1-code-quality.md`).
- The Codex suite stays out of `checks`: it runs on the phase branch before each merge question,
  not on every brief (intake Q15), and in CI from phase open-source-files (intake Q10).
- No document checks: intake names none.

## Decisions

- Personal data is the home path and user name, the email address, and the other projects'
  names (intake Q1).
- The email exists only in 11 raw session transcripts in one old commit, reached by one archive
  tag; it leaves public view with the old history (intake Q1, Q2).
- Old history leaves public view by a fresh public repo: the current repo is renamed and made
  private with all history, tags and PRs; a new public repo with the same name starts from one
  commit of the cleaned files (intake Q2).
- Every record stays, rewritten; none dropped (intake Q3).
- Licence MIT, holder ChironMind (intake Q4).
- Every other project's name goes, short names included, found against the folder names in
  `~/Projects` (intake Q5).
- The README covers both editions: what AMC is, the slogan, how a deliverable runs (one vendor
  builds, the other reviews), install and first run for each edition, the commands, the licence
  (intake Q6, Q8).
- Directory readiness for both vendors is not this release: a new roadmap deliverable right after
  it, item 2, priority Next, ahead of both editions in one plan (intake Q7, Q16).
- The repo also gets a security policy (report through GitHub's private vulnerability reporting,
  not a public issue), a contributing guide (issues and PRs welcome; the owner decides what goes
  in; AMC builds its own changes through its process), the Contributor Covenant as code of conduct,
  and bug report and feature request forms and a PR checklist under `.github/` (intake Q9).
- CI returns: GitHub Actions on every PR and every push to main (intake Q10).
- A lasting leak check in the checks and CI, not a one-time scan (intake Q11).
- Run on this machine, the leak check also reads the private list, outside the repo: words it
  never flags and short names it always flags; CI runs the committed patterns only
  (`docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261201T232058Z-spec-leak-check-private-list.md`).
- A never-flag word is still flagged as a path segment (after or before a `/`); the plain word in
  prose stays unflagged
  (`docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261201T233339Z-spec-candidate-c1-path-form.md`).
- The leak check starts on each cleanup brief's own files, then on the whole repo at phase
  personal-data's last brief; its command joins the checks at that phase's end, for phase
  open-source-files and after
  (`docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261201T232219Z-spec-leak-check-start.md`).
- Branch rules guard main and release only: no deletion or force-push for anyone; outside PRs
  need CI to pass and the owner's code-owner approval; the owner keeps direct pushes and local
  merges (intake Q12). No CodeQL: this supersedes intake Q12's CodeQL requirement
  (`docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261201T232241Z-spec-codeql-dropped.md`).
- No brief lists a file under `codex/` in this deliverable, until one plan can give Codex its own
  briefs (B61)
  (`docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261201T232717Z-spec-codex-constraint-scoped.md`).
- The GitHub steps are the release's by-hand plan, after the last phase merges; the phases build
  only files (intake Q13).
- Two phases: personal-data, then open-source-files; CI runs the leak check once the repo passes
  it (intake Q14). A third, leak-check-rework, follows them
  (`docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261203T051146Z-merge-phase-1-new-phase-3-for-phase-1-code-quality.md`).
- Each phase merges into main by a local git merge after the owner's approval at the merge stop
  (intake Q15).
- Phase 3 fixes the code phase 1 introduced, which the owner judged bad quality: the leak check
  becomes a grep script with the rules of `tools/leak_check.py`, which leaves with its tests; an
  `AGENTS.md` line keeps paths and personal data out; the script runs in the checks and CI. Phase
  open-source-files stays as approved
  (`docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261203T051146Z-merge-phase-1-new-phase-3-for-phase-1-code-quality.md`).
- Phase 3 takes everything new d0002 added to the backlog and known issues: B117 and C6, C11, C12,
  C13, C14
  (`docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261203T051651Z-merge-phase-1-phase-3-takes-new-backlog-and-known-issues.md`).
- C6 is taken by phase 3's `AGENTS.md` line, which tells agents not to write other projects'
  names: the check keeps the path-form rule and still passes a never-flag word in prose; C6's
  line in `docs/KNOWN-ISSUES.md` is removed
  (`docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261203T080835Z-spec-c6-agents-line-covers-it.md`).
- One small test file under `tools/`, run by the tools suite in the checks and CI, proves the
  grep script on made-up folders: the spec's flagged and not-flagged examples and names written as
  two words
  (`docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261203T081239Z-spec-grep-script-one-test-file.md`).
- Marketplace readiness (B116) stays its own deliverable, roadmap item 2; phase 3 does not take it
  (`docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261203T051934Z-merge-phase-1-marketplace-stays-separate.md`).
- Phase 3 adds the Codex read-only sandbox probe to `claude/AGENTS.md` → `## Verified tool facts`
  (candidate C4,
  `docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261203T053645Z-merge-phase-1-candidate-c4-phase-3-adds-sandbox-probe.md`).
- Phase 3 makes the hand-in give repo-relative paths and tell subagents to keep paths out of what
  they write (candidate C18,
  `docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261203T054653Z-merge-phase-1-candidate-c18-phase-3-fixes-hand-in-paths.md`).
- These five merge-stage decisions reach the spec through one `/amc:spec` change, right after
  phase 1's merge and before phase 2's plan
  (`docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261203T062850Z-merge-phase-1-spec-change-first-after-merge.md`).
