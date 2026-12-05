---
type: plan
summary: Phase 3 (minors-fixed) - the deferral machinery leaves common's scripts, tests and texts and the Claude edition's agents, templates and guide, and release 3's review rule and lap rule (every finding fixed, a lap for every fix) are written back in, in 10 briefs over 4 waves with a Codex handoff before the script removal and one after it.
phase: 3
status: approved
ui: no
---

# Phase 3 plan: minors-fixed

## Approach

D = `docs/deliverables/d0001-release-3-cleanup`. Line numbers are at `1ed9fae8` (this branch's
base), found with `git grep -n` and `sed -n`, rechecked at `b40c6f09`, whose code is the base's
(`git diff --stat 1ed9fae8 b40c6f09 -- codex common claude tools` is empty); a brief rechecks them before editing.

- **What goes.** The deferral machinery (`docs/GLOSSARY.md` → "deferral machinery"): the adoption record's check,
  triage records with their dispositions, the `readiness` command and its code, the effective-readiness fields in
  `status`, and every text that lets a finding or a note be deferred without the user's own decision on it.
- **Inputs.** The exploration reports in `D/supporting/exploration/` (spec → `## Decisions`,
  "Inputs"), written at `39b859f0`; each claim used here was rechecked at HEAD with `git grep -n`
  or `sed -n`. Every deferral site they name is in a row, row 7's list or S1's kept lines:
  `core-check-scripts.md` → `## 2. The outside plan, checked at HEAD`, `## 3. What the audit
  missed`, `## 6. Tests`; `procedures-and-texts.md` → `## 4. The outside review at HEAD`.
- **What comes back.** The review rule and the lap rule as `common/CHARTER.md` → `## Review` words
  them, in words with no rule ids. Every finding and checker note, minor included, is fixed. It stays
  open only by the user's recorded decision, which adds a known-issues line. Every fix passes its gate
  and gets another lap while laps remain. From the third lap, a lap reads only the earlier findings
  and the fix's diff. After the limit, minor fixes get the checks only and are reported as not
  re-reviewed, and the user is asked once about the blockers left. A bookkeeping change causes no lap.
- **Model wording.** A brief's text model is the file as it was before the readiness feature:
  `git show f7e6c6cb^:<path>`. `f7e6c6cb` added `readiness.md`, the triage texts and `amc_readiness.py`;
  `git show --stat f7e6c6cb` lists the 39 files it touched. The model is adapted, never copied back: no rule ids,
  today's paths (`<deliverable-root>/supporting/…`), "a change to an approved document" for RULE-16. Every later
  change unrelated to deferral is kept: the regression and evidence lines the builder, writer and checker gained,
  the candidate issue's five parts. Where the model and the charter differ, the charter's words hold.
- **Fixed between rows** (each row writes to these, so no row waits on another's wording):
  - Severity: a finding or note is blocking when it stops the deliverable or its next stage
    (the next agent unable to act included), breaks a constraint of the spec, or breaks
    behaviour that worked; any other is minor (charter `## Review`). No policy name anywhere.
  - `stage-common.md` → "Review lap" keeps steps 1 to 8, numbered as now. Step 8 says when the review
    is done and what `## Outcome` holds: each affected finding id with its fix commit and gate round
    or later lap, or the user's decision and known-issues line; the laps used and left; the reviewed
    and fixed commits; `follow-up review: due`, `complete` or `not performed: lap limit reached`.
  - The closeout entry's fields: `Built`, `Why`, `Findings that changed something`,
    `Findings the user chose to leave unfixed` (charter, closeout and merge rule).
  - Known issues: one line per issue the user decided to leave open, `- YYYY-MM-DD — <issue> — <where>
    — <why not now> — <worth fixing when> — decision: <path>`, the path a decision record. A candidate
    issue is fixed within scope or put to the user: fix it, leave it open with a reason, or stop.
  - "Triage" leaves every text this phase touches, and the glossary rows "readiness policy"
    and "triage" go. The orchestrator sends findings to a fixer, never grades them for deferral.
  - Headings stay: `stage-common.md` keeps every `##` heading. Codex's texts cite "Approval" and
    "Changes to approved documents" (`host-codex.md`); Claude's and common's cite the rest.
- **What stays, outside this phase.** The Codex-only review code (`docs/GLOSSARY.md`) is phase
  `reviewer-and-deliverables`' work: `common/scripts/amc_review_policy.py`, `amc_check.py`'s
  `import amc_review_policy` (`:65`) and its selection-receipt and `policy_config` check (`:1002-1015`), and
  `stage-common.md` → "Review lap"'s first paragraph but its lap-3 scope sentence (row 1), and step 1, the fallback
  route. The candidate-issue format keeps its five parts, origin included: it is the user's evidence, not deferral.
  `AGENTS.md` → "Built with AMC", the AMC section release 2 wrote here, stays; its known-issues line (`:258-259`)
  describes the list as release 2 left it, and the list is phase `backlog-and-records`' work. `docs/BACKLOG.md`
  stays, Touches naming `readiness.md` included: `check` no longer reads Touches. The record folder name
  `claude-review-readiness/` (`claude/AGENTS.md:78`) stays.
- **No brief changes** `docs/supporting/review-policy.md`, `docs/deliverables.md`, `docs/supporting/handoff.md`,
  `docs/KNOWN-ISSUES.md` or D, except `D/phase-3/codex-handoff-{1,2}.md` (rows 7, 9) and the stage records.
  Release 2 reads them while it runs, and the closeout gate runs its own `issues` check (spec → `## Constraints`).
- **Codex in step** (spec → `## Constraints`, the sequential-handoff rule). Row 8's removal breaks Codex's calls
  (`git grep -n -w` over `codex/`): `check.readiness_adoption` at `codex/scripts/amc_policy_adoption.py:38, 136`,
  `amc_run.py:814, 824`, `test_review_sessions.py:174`; `check.POLICY_PATH` at `amc_policy_adoption.py:15`;
  `check.review_readiness` at `amc_review_session.py:547`; `check._review_hash` at `test_review_readiness.py:38`.
  `review-admit`'s refusal "No review policy" is pinned in `test_iteration.py:607` for both hosts and
  `test_review_sessions.py:203`. So row 8 waits for Codex's committed change from row 7's handoff 1. Codex's fixtures
  that commit an adoption record (S4's) outlive it, as `review-admit` refuses a project with none until row 8
  (`amc_check.py:1393-1395`; `test_iteration.py:607-610`); handoff 2 (row 9) removes them after row 8. One handoff
  cannot: before row 8 they are needed, and row 8 before any handoff fails its Codex suite run. Each handoff's
  change starts once the waves before it have merged, no Claude brief is building and `git status` is clean; the
  next wave starts once it is committed on `amc/d0001/phase-3`, meets its handoff's end and `git status` is clean.
  Wave 1's and wave 2's texts (session text and `readiness.md` in wave 2) touch nothing Codex's tests read: the
  cross-file references Codex's suite resolves are only `stage-common.md` → "Approval" and "Changes to approved
  documents" (a regex scan of `codex/` for `` `<file>.md` → "<heading>" ``); no Codex test names `readiness.md`;
  `amc_package.py` gathers `common/reference` by `rglob`, so a deleted file is not a missing input.
- **Tests that pin what a row changes**, found by `grep -rn` over `common/tests`, `claude/tests`, `tools` and
  `codex/tests` for each file and name a row changes, are in its files. Three are read but not edited, and their pins stay true:
  - `common/tests/test_deliverables.py` → `ScopedProcedures` counts the paths `` `<deliverable-root>/supporting/phase-<N>-spec-change.md` ``:
    ≥1 in `stage-common.md`, ≥2 in `stages/plan.md`. Rows 1 and 2 keep them.
  - The reference tests resolve every `` `<file>.md` → "<heading>" `` in the claude and
    common texts: `claude/tests/test_host_layer.py` → `References` (>40 found, 150 now) and
    `common/tests/test_common_layer.py` → `References` (>30, 73 now). Rows 1 to 6 remove 16
    `readiness.md` and "Adoption check" references and add none to a removed heading.
  - `claude/tests/test_host_layer.py:117-128` requires "legacy" on any line of the Claude
    agents and templates with a fixed `docs/supporting/…` record path.
- **Leftover check.** Each brief's last step, after its suites: its searches over its own files
  return only the lines below. Row 10 also runs the phase's searches over the whole tree once
  every other row and both Codex changes are in. A hit outside its files goes in `unsettled:`.
  - S1, `git grep -n -i -E "readiness|review-policy|triage|polic|defer|adoption" -- common claude tools AGENTS.md
    CLAUDE.md docs/templates docs/GLOSSARY.md`: 530 lines in 33 files now. 37 lines stay:
    `common/scripts/amc_review_policy.py` (all 10); `amc_check.py`'s import and receipt check (6);
    `common/tests/test_amc_check.py`'s `policy_config` (`:925`) and the user's own "Defer" answers in the decision
    fixtures (`:1054-1103`) (8); `stage-common.md`'s "recorded fallback policy" and "unknown-reading policy"
    (`:275, 277`); `AGENTS.md:32, 117, 258, 259`; `CLAUDE.md:32`; `claude/reference/host-claude.md:57, 110` (deferred
    tools); `claude/AGENTS.md:78, 180`; `docs/GLOSSARY.md`'s "Codex-only review code" and "deferral machinery" rows.
    Also any `assertNotIn` of a removed name a row adds, and row 8's new class `MachineryGone`; no other line.
  - S2, `git grep -n -w -E "<each name row 8 removes>" -- common claude tools AGENTS.md
    CLAUDE.md`: nothing. Over `codex/` only names Codex still takes from the script count,
    `git grep -n -E "\b(check|amc_core)\.(<names>)\b|from amc_core import .*\b(<names>)\b"
    -- codex`: 8 lines now (S3's), nothing after Codex's first change. Codex reaches the script only
    through `codex/scripts/amc_core.py` (`check` `:7-18`, `__getattr__` `:22-23`); no S2 name is
    in a `from amc_core import` now (`git grep`); Codex's own `POLICY` is not a hit.
  - S3, `git grep -n -E "check\.(readiness_adoption|review_readiness|POLICY_PATH|_review_hash)\b"
    -- codex`: 8 lines in 5 files now, 0 after Codex's first change.
  - S4, `git grep -n -E "review-policy\.md|\.adopt\(\)|def adopt\(self\)|release-readiness-v1|amc-review-policy" -- codex`:
    39 lines in 11 files now, 16 in 8 (row 7's kept fixtures) after Codex's first change, 0 after its second.
- **Checks.** Every brief runs the spec's `checks` with `TMPDIR` in its own folder,
  `~/Projects/amc-probes/<its title's kebab-case name>/` (no two builders share one), removed after (`AGENTS.md` →
  `## Commands`); its `test` states the folder is outside the worktree (`.git/amc-worktrees/`), so a sandbox
  refusal shows at the first run, not at the gate. Row 8's test also runs
  `python3 -m unittest discover -s codex/tests`; it may run Codex's tests, never edit them. Before the merge
  question, the session runs the Codex suite on the phase branch.
- **Size.** Each row is one builder's task; its brief fits 150 lines. The script removal is two
  rows (risk report → `## 6. Size and time`): row 8 deletes about 350 lines of `amc_check.py`
  (the ranges below) and `test_readiness.py` (499 lines) and runs the Codex suite; row 10 edits
  the page and runs S1 to S4. Row 1 names the model's ranges: no search of its 679 lines.

## Waves

### Wave 1

Rows 1 to 5 in parallel; they share no file. Each holds only texts and the tests that pin them,
writes to the wording "Fixed between rows" sets, and deletes no heading another text cites.

1. **Restore the review rule in stage-common** (`common/reference/stage-common.md`). "Model"
   lines are in `git show f7e6c6cb^:common/reference/stage-common.md`, found with
   `grep -n -E '^## |^[0-9]+\. '` and their ends with `sed -n`:
   - preamble `:8-11` goes; "Setup" step 4's triage (`:26-27`); "Subagents":
     `docs/KNOWN-ISSUES.md` only for a task naming the user's decision record (`:65`);
   - "Pre-review gate": the revisions (`:120`), the recheck's notes (`:145`, excluding only
     notes the user accepted), step 5 (`:176-180`: no blocking note open and the commands
     passed, the gate passes) and "Open notes" (`:182-186`). From the model (`:172-179`): open
     minor notes go word for word to the next reviser, its recheck and the approval question.
   - "Review lap": the first paragraph's "From lap 3, keep the unresolved-blocker/fix scope …" (`:257-258`, no
     test pins it) becomes the lap rule's scope: from lap 3, a lap reads only the earlier findings and the fix's
     diff, with the affected-boundary evidence it needs; the rest of that paragraph stays. `review-admit` admits lap
     k when k is the next number and, past the limit, the previous lap holds the user's answer (`:265-272`). Step
     1's standing decisions without triage (`:283-284`). Steps 4 to 8 (`:305-339`) restored from the model's steps
     4 to 8 (`:293-302`, `:303-306`, `:307-314`, `:315-332`, `:333-346`). Step 6 keeps today's single question
     about the blockers left, not its release-risk sentence (`:317-318`, readiness work with no incident:
     `procedures-and-texts.md` → `## 3. Slop`): accepted gives a known-issues line, "fixed with no further review"
     is reported as not re-reviewed in the outcome, one more lap is recorded as now.
   - "Approval": the brief's and question's limitation lines (`:358`, `:371-377`, "leads with"
     the laps used and whether the latest fixes were reviewed);
   - "Known issues" (`:491-518`): the model's section (`:604-639`), adapted.
2. **Remove deferral from the stage files**:
   - `stages/intake.md`: policy question (`:55-59`), Finish's "selected policy adoption" (`:98`);
   - `stages/spec.md`: `:14-18` and the policy choice in the draft's inputs (`:36`);
   - "Adoption check" in `stages/plan.md:10-11`, `stages/briefs.md:9-10`, `stages/merge.md:10-11`;
   - `stages/briefs.md:60-63`: the minor fix of the model, "a fix", not "selected blocker fix";
   - `stages/merge.md`: Inputs and Closeout (`:16, 29, 36-55`) to the decision-record and
     closeout-field wording above, the approval (`:80`), "Merge"'s review-policy conflict (`:98-101`);
   - `settings.md:78` "Settings are project-wide".
3. **Remove deferral from the agents and the build stage**:
   - `claude/agents/amc-builder.md`: `:9-10` policy, `:26` "no deferred issue", `:63` "for
     the orchestrator's triage"; `amc-checker.md`: `:8-11` policy and the `readiness.md`
     reference, `:51-56` tags by the severity above; `amc-writer.md`: `:11`, `:47-52` (the
     user's decision only; the standings: accepted or scheduled by the user, or resolved);
   - `common/reference/stages/build.md`: "Adoption check" (`:10-11`), the `fixing` marker (`:28-31`), the Report's
     "(a send-back, selected blocker-fix builder's too)" (`:54`) with its backticked line names unchanged, and steps
     5-6 (`:69-75`: every finding fixed, merge once "Review lap" step 8 says the review is done);
   - `claude/templates/project-agents.md:28-29`: the list holds what the user decided to leave
     open, each with its decision record;
   - `claude/tests/test_host_layer.py`: rename `test_the_checker_tags_each_note_under_the_one_policy` (`:179-183`)
     to `test_the_checker_tags_each_note_by_severity` and re-pin it to the new tag line, with
     `assertNotIn("release-readiness-v1", …)`; reword `AgentReplies`' docstring (`:149-150`). The new name, docstring
     and assertions hold no S1 term but that `assertNotIn`. `:155-164`, `:166-177` (build Report, candidate issue parts) keep passing.
4. **Remove deferral from the templates**:
   - `common/templates/review-document.md`, `review-briefs.md`, `review-change.md`: "Project policy" and the policy
     severity paragraph go for the severity above; the lap-2 and lap-3 paragraphs go for the model's, the lap-3 one
     being every open finding plus the fix's diff; the verdict paragraph goes for the model's;
   - `closeout.md`: the fields above and the known-issues placeholder;
   - `known-issues.md`, the whole template (summary line, `:8`, `:9-16`): the model's wording,
     `decision: <the decision record's path>`, "the user's decision" for "explicit deferral", no
     rule id, the candidates file as `<deliverable-root>/supporting/issue-candidates.md`;
   - `common/tests/test_common_layer.py` → `OnePolicy` (`:65-73`) goes: it pins only `readiness.md` and the policy line;
   - `common/tests/test_amc_check.py:188-193, 1094-1100` and `codex/tests/test_iteration.py:250-256`
     read `known-issues.md` and keep passing (frontmatter valid, template lines skipped by `issues`).
5. **Remove deferral from the glossary and the Claude guide**:
   - `common/GLOSSARY.md` (`charter.md` → `## 6. Glossary (V unless marked)`): the rows "readiness
     policy" (`:44`) and "triage" (`:45`) go; "outcome" (`:38`) without triage and effective
     readiness, to the outcome above; "candidate issue" (`:12`) "awaiting the orchestrator";
   - `claude/AGENTS.md:81-86`: review feedback on the plugin's own work follows the review
     rule above, every finding fixed and only the maintainer's recorded decision leaving one
     open; raw replies, ids, lap limits and review stops stay as they are.

### Wave 2

Rows 6 and 7 in parallel, after wave 1 has merged; they share no file. Row 6 needs wave 1, which
removes every other reference to the headings it deletes. Row 7's handoff describes the common texts
as waves 1 and 2 leave them. Then Codex works from handoff 1 (Approach → "Codex in step"); wave 3 follows.

6. **Remove the adoption check and readiness.md**:
   - `common/reference/session.md`: `:30` "policy", the tree's `review-policy.md` line (`:48`), "Setup" step 4
     (`:65-71`), "Project setup" `:83-86`, "Progress page" `:134` and "Asking the user" `:141-142` (review policy),
     `## Adoption check` (`:181-214`) whole, "The loop" step 4's adoption sentences and step 7's re-run (`:221-226`,
     `:241-244`). "The loop" keeps its eight steps and their numbers: `host-claude.md:243, 268` and the stage files
     cite steps 4, 5, 7 and 8. Step 4 keeps acting on a carried approval.
   - `git rm common/reference/readiness.md`. After wave 1 it and `session.md` are the only
     files whose references cite each other's removed headings.
7. **Write Codex handoff 1** (`D/phase-3/codex-handoff-1.md`, `type: log`):
   - the start condition above, and one checkable end: Codex's change is complete when S3
     returns nothing, S4 only the fixtures kept below, and the Codex suite passes at Codex's commit,
     before row 8 lands; its tests then pin none of row 8's removed behaviours, so they pass once it lands;
   - what row 8 removes from common, by name and behaviour: `review-admit` admits with no adoption
     record; `status` keeps per subject only `laps` and `verdict`, holds no stage for open findings;
     compact has no `unsettled`; no `readiness` command; `issues` takes no triage record as a line's
     provenance; the S2 names are gone. Codex's calls and pins listed in Approach are to be stopped;
   - Codex's own deferral machinery, for Codex's plan to judge and remove in step:
     `amc_policy_adoption.py` and `test_review_readiness.py` whole; `amc_run.py`'s adoption check and
     prompt (`:38-40, 84, 218-228, 285-304, 357, 378-382, 392, 403-409, 668-669, 675-678, 680, 789,
     813-824, 855, 857, 872, 887-890, 894-898`), `amc_host.py:106`, `amc_review_session.py:542-551`,
     `amc_sites.py:115, 159`, `test_runtime.py:280-282`, `test_review_sessions.py:172, 174-176, 203`,
     `test_iteration.py:597, 607-608`, `host-codex.md` → "Review readiness", `:289`; agents as row 3
     does Claude's (no policy, triage or selected fix; reply formats kept): `amc-builder.md:8-9, 12,
     49, 51`, `amc-checker.md:7-9, 48-51, 55-58, 66, 73-74`, `amc-writer.md:9-11, 26-27, 37`;
   - what stays: `docs/supporting/review-policy.md` (release 2 reads it), `review_policy`'s `select`, `receipt`,
     `policy_hash`, `_Core` and `Lifecycle` (phase `reviewer-and-deliverables`); until handoff 2 (row 9), the
     fixture adoption records `review-admit` needs until row 8 lands: S4's 16 lines in 8 files outside the files and
     lines this handoff removes; not deferral, S1's and `provenance`'s other hits: routing, usage, host, plugin,
     evidence policy; question, decision, evidence provenance; asset, hook, deliverable adoption; proposals; the
     chain's deferred mode (`amc_run.py:595, 647, 656`, `test_pbbm.py:203`); the user's own deferrals
     (`README.md:215`, `test_iteration.py:242-262`);
   - `git grep -n -E` searches over `codex/`, lines and files now (the brief re-measures at its
     base): S3 (8, 5) must reach 0, S4 (39, 11) 16 in 8; the rest 0 but the stays above or a line
     Codex's plan names with why: `release-readiness-v1` (14, 5; 4 stay); `readiness\.md` (3, 3);
     `amc-review-policy|amc-review-triage|amc-issue-triage` (6, 4; 2 stay);
     `No review policy` (2, 2); `policy-deferred|policy deferral|[Dd]eferred under` (2, 2);
     `triage` (13, 6); `gate_complete|effective_verdict|deferred_findings` (10, 4);
   - Codex writes only in `codex/` and its own `docs/supporting/<work>/` folders.

### Wave 3

Rows 8 and 9 in parallel, after Codex's first change; they share no file. Row 8 runs the Codex suite. Then
Codex works from handoff 2 (Approach → "Codex in step"); wave 4 follows.

8. **Remove the readiness code from the check script**:
   - `common/scripts/amc_check.py`: the readiness block `:450-698`; `review_readiness`/`cmd_readiness`
     (`:770-787`); the `readiness` usage lines `:20-21`, parser `:1917-1919` and dispatch entry `:1967`;
     `issue_provenance`'s triage branch `:749-754`; `review_admission`'s adoption check and docstring
     (`:1386-1395`); `_reviews`' readiness part (`:1415-1441`, leaving `{"laps", "verdict"}`); `_phase`'s wave
     filter, keeping `"/wave-" not in s` (`:1492-1493`), and `effective_verdict` (`:1508`); `_stage`'s hold
     (`:1523-1537`); `compact_status`'s `unsettled` (`:1684-1689`); every name left without a caller:
     `_review_hash`, `_bound_review_record`, `_saved_review_text`, `_UNBOUND`.
   - S2 names: `POLICY_PATH POLICY ROW NEEDS ORIGINS _UNBOUND readiness_adoption readiness_triage
     readiness_known_issue readiness_effective review_readiness cmd_readiness _review_hash
     _bound_review_record _saved_review_text gate_complete effective_verdict deferred_findings
     accepted_findings resolved_findings not_re_reviewed POLICY_RECORD LapNeedsThePolicy`, the prefix
     `_readiness_`, and `'unsettled'`/`r.unsettled` (not the builder's `unsettled:` line).
   - Tests:
     - `git rm common/tests/test_readiness.py`: every test in it pins removed code;
     - `test_amc_check.py`: `POLICY_RECORD` (`:296-297`), `GitRepo.adopt` (`:315-318`) and its
       calls (`:339, 766, 884, 903, 914`), `LapNeedsThePolicy` (`:860-905`) and
       `test_review_hash_is_the_same_before_and_after_a_dated_appendix` (`:957-971`) go;
     - `test_deliverables.py:175-186` goes;
     - `claude/tests/test_host_layer.py:166-177` reads `amc_check.ORIGINS` (`:458`, in the block):
       it compares with the five origins written out; the `importlib` import (`:11`, `:167-169`) goes;
     - new tests, expected values written out, not read from the code: `review-admit` with no
       `docs/supporting/review-policy.md` returns `{"subject": "spec", "lap": 1, "limit": 5}`; with a committed
       release-2 adoption record, an approved spec and lap 1 `ready with edits` with one MINOR open, `status` gives
       `reviews.spec == {"laps": 1, "verdict": "ready with edits"}` and `stage == "plan"`; `readiness` exits 2; an
       `issues` line linking a triage-shaped record under `supporting/reviews/` reports "owner answer must be in a
       project or deliverable decisions directory". They go in one new class `MachineryGone(GitRepo)` of `test_amc_check.py`.
9. **Write Codex handoff 2** (`D/phase-3/codex-handoff-2.md`, `type: log`), as row 7 writes handoff 1: the start
   condition; one checkable end, S4 returns nothing and the Codex suite passes at Codex's commit; why: after row 8
   `review-admit` needs no adoption record, so the fixtures row 7 keeps go, each test keeping its other steps:
   `test_runtime.py:45-50` (`adopt`), its 9 calls in 7 files, `test_deliverables.py:20`'s `review-policy.md` check,
   `amc_review_session.py:584-587` (at HEAD, re-measured at the base); Codex writes only in `codex/` and its own
   `docs/supporting/<work>/` folders.

### Wave 4

Row 10 alone, after Codex's second change: it and row 8 both hold `claude/tests/test_host_layer.py`,
and its sweep needs every other row and both Codex changes in. It runs S1 to S3 over the whole tree, and S4.

10. **Update the progress page and sweep the phase**:
    - `claude/templates/progress.html:234-245`: `verdictText` shows the raw verdict only, and
      `verdictClass` reads `r.verdict`; `renderKnown`'s empty-list text (`:581`) says an issue
      the user decided to leave open goes in `docs/KNOWN-ISSUES.md`. No test pins these lines;
      `claude/tests/test_host_layer.py:130-138, 245-252` read the page and keep passing.

## Briefs

| Wave | Title | Files |
|---|---|---|
| 1 | Restore the review rule in stage-common | common/reference/stage-common.md |
| 1 | Remove deferral from the stage files | common/reference/stages/intake.md, common/reference/stages/spec.md, common/reference/stages/plan.md, common/reference/stages/briefs.md, common/reference/stages/merge.md, common/reference/settings.md |
| 1 | Remove deferral from the agents and the build stage | claude/agents/amc-builder.md, claude/agents/amc-checker.md, claude/agents/amc-writer.md, common/reference/stages/build.md, claude/templates/project-agents.md, claude/tests/test_host_layer.py |
| 1 | Remove deferral from the templates | common/templates/review-document.md, common/templates/review-briefs.md, common/templates/review-change.md, common/templates/closeout.md, common/templates/known-issues.md, common/tests/test_common_layer.py, common/tests/test_amc_check.py |
| 1 | Remove deferral from the glossary and the Claude guide | common/GLOSSARY.md, claude/AGENTS.md |
| 2 | Remove the adoption check and readiness.md | common/reference/session.md, common/reference/readiness.md |
| 2 | Write Codex handoff 1 | docs/deliverables/d0001-release-3-cleanup/phase-3/codex-handoff-1.md |
| 3 | Remove the readiness code from the check script | common/scripts/amc_check.py, common/tests/test_amc_check.py, common/tests/test_readiness.py, common/tests/test_deliverables.py, claude/tests/test_host_layer.py |
| 3 | Write Codex handoff 2 | docs/deliverables/d0001-release-3-cleanup/phase-3/codex-handoff-2.md |
| 4 | Update the progress page and sweep the phase | claude/templates/progress.html, claude/tests/test_host_layer.py |
