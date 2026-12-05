---
type: plan
summary: Phase 7 (procedures) - stage-common.md and host-claude.md split by when they are read into stage-documents.md, host-claude-stops.md and host-claude-intake.md, text moved (B29); the risk questions trimmed to six (B32); B27's live text fixes; setup steps for older projects out; the barrier sentences G2-G6, both habits and G3's and G5's backlog entries; the guides cut to instruction; one Codex handoff last; 9 briefs over 4 waves.
phase: 7
status: approved
ui: no
---

# Phase 7 plan: procedures

## Approach
D = `docs/deliverables/d0001-release-3-cleanup`; under `common/reference/`: SC `stage-common.md`, SD `stage-documents.md`
(new), SE `session.md`, ST `stages/`; under `claude/reference/`: HC `host-claude.md`, HS `host-claude-stops.md` (new), HI
`host-claude-intake.md` (new); CX `codex/reference/host-codex.md`; tests TH `claude/tests/test_host_layer.py`, TL
`common/tests/test_common_layer.py`, TD `common/tests/test_deliverables.py`. Lines are at `39f7a348`, this branch's base
and HEAD (`git merge-base main HEAD`), by `grep -n`, `cat -n`, `git grep -n`; a brief rechecks them at its own base.

- **The phase line's items** (spec → `## Phases`, `procedures`; `## Decisions` → "Backlog entries in release 3",
  "Barriers", "Kept as they are", "Demo logic removed", "No compatibility with earlier releases"): B29, rows 1, 4; B32,
  row 2; barriers and habits, rows 3, 6-8; older-project setup steps (intake Q27), rows 4, 5; HC's demo example, row 4.
  - B27 at HEAD: live T5, T6, T12, T20, T21 (row 5; T21's host sentence, row 4), T13, T31 (row 4; its Layout line, row
    8), T7 (row 7), T15 (row 8). Moot: T10 (`common/reference/settings.md:67` reads `<deliverable-root>/spec.md`), T27
    (`readiness.md` gone), T28 (`git grep -n review-policy -- common/reference`: none), T29 (`git grep -n -E 'raw
    history|claim a deferred' -- common/templates`: none).
  - Kept: SE → "Project setup" 5's marker fallbacks (`claude/templates/project-claude.md` has no `AMC:START`: today's
    pointer file needs them); SE → "Setup" 3's install repair (names the vendor split; serves a trial, B38). Guides:
    `practices-and-guides.md` → `## 6. Guides` re-checked at HEAD; backlog-tool lines wait for phase 8's tool change.
- **B29, what is read when** (B29's source → "Reading weight"; text moved, behaviour unchanged). Every entry point names
  HC on its `Host file:` line (8 `SKILL.md`, TH `:84`); SE → "The loop" 7 reads SC and the stage file. Common names 12
  `<host>` actions (`git grep -o`), Approval 7 times. A build wave reads SE, SC, HC, `build.md` and three glossaries,
  101,970 characters (Python `len`), and never uses: SC → "Risk check" 2,364, "Approval" 4,018 and the spec-change
  bullet of "Changes to approved documents" 1,961 (spec, plan, briefs, merge); HC → "Approval" 859, Clear's approve form
  about 2,700, "An approval with the clear" 2,671 (a stop and the context acting on it), "Design" 3,115 (intake),
  Progress page Create and Publish 958 (setup). Moved out: about 18,700 (18%; intake Q14's "a quarter" was release 2's).
  - Kept: SC → "Changes to approved documents" (CX `:93`, `codex/reference/visuals.md:28` cite it); in HC every action
    heading TH `:47-49` lists but "Host-specific files" (T31), as `<host>` resolves to HC (TH `:31-33`), "Approval" and
    "Design" as pointers; HC → "Deliverable boundary" (`claude/skills/pbbm/SKILL.md`). The new files are this plan's
    names: SD, read with SC by spec, plan, briefs, merge; HS, at a stop and after it; HI, by intake and `amc:settings`.
- **B32** (spec as `D/supporting/phase-7-spec-change.md` changes it: two dropped, two merged, no new version check):
  B32 → "What is known", "Keep Q1, merge Q2 and Q4, keep Q3 and Q6, drop Q5, Q7 and Q8", but Q5 stays and also checks
  tool versions against CI's ("For the owner"); Q9 as is. Six remain, renumbered: Safeguards, Live content and sandbox
  limits, Secrets, Missing tools, Size and time, Tool facts. `docs/supporting/risk-check-data.md` (12 reports, one
  project) applied Q5 in none, Q7 in 2, Q8 in 2 (runs 4-6). No text names a question by number (`git grep -n -E
  'question [0-9]|Q[1-9]\b'` over common's, Claude's and Codex's texts); the frontmatter stays (no re-check against
  newer releases: B30).
- **Barriers and habits** (Decisions → "Barriers", split as `supporting/intake.md` → "Gaps in AMC's texts and checks, at
  release 2" gives it; intake Q20 "Sentences now, scripts later (Recommended)"); texts in the rows:

  | Gap | Where (file → section) | Row |
  |---|---|---|
  | G2 delete what a change orphans; prefer changing or removing | `claude/agents/amc-builder.md` step 3; `amc-checker.md` → "full"; ST `plan.md` → "Draft"; `common/templates/review-change.md` item 5 | 7; 7; 6; 6 |
  | G3 files naming what a row deletes or renames | ST `plan.md` → "Draft" | 6 |
  | G4 `test` runs `## New names`' tests, independent expected values | `common/templates/brief.md` `test`; ST `briefs.md` → "Draft" | 6 |
  | G5 each added lint suppression has its own reason | builder step 3 and report; checker → "full"; ST `build.md` → "Waves" 4 gives the checker the builder's `suppression:` lines | 7; 7; 6 |
  | G6 formatter's check mode, what CI runs | ST `spec.md` → "Draft" | 6 |
  | Habit: a plan names the incident a new guard, recovery path or fallback answers | ST `plan.md` → "Draft" | 6 |
  | Habit: a release record lists what it removed (`docs/GLOSSARY.md` → "release": AMC's own) | `AGENTS.md` → "Branches and releases" | 8 |
  | G3's and G5's script parts as backlog entries B63, B64 (G7's is phase `backlog-and-records`'s) | `docs/BACKLOG.md` | 3 |

  G5 needs `build.md`'s sentence: a change's checker gets no builder report (SC → "Pre-review gate" 2).
- **For the owner at the plan stop.** No open question: the owner answered both on 2026-11-29.
  - G6 (Decisions → "Barriers"), "Keep it, with versions (Recommended)"
    (`D/supporting/decisions/20261129T165238Z-plan-phase-7-missing-tools-question-stays-with-versions.md`): risk
    question 5 ("Missing tools") stays, as row 2's question 4, and also checks tool versions against CI's. The spec
    changes are in `D/supporting/phase-7-spec-change.md`, applied on this plan's approval.
  - The worktree (`D/phase-7/risks.md` → `## 7. Shared resources`), "Close it first"
    (`D/supporting/decisions/20261129T170206Z-plan-phase-7-second-worktree-closed-first.md`): phase 6's rule; before
    Codex starts, `fix/codex-review-approval-handoff` is merged or `~/Projects/amc-review-handoff` removed, by the owner
    or Codex outside this run, not by this phase's briefs. Row 9's handoff states the start condition ("Codex in step");
    while that worktree is listed, Codex does not start, and says so.
  - Told: the B32 data; B29's 18%; Codex's one failure (row 1's) until its change; "Verified
    tool facts" kept whole (row 8); G3's and G5's entries added here ("built in phase `procedures`"), Later; `render_lap`'s
    no-metadata path (candidate C37), an old record shape Decisions → "No compatibility with earlier releases" removes, is
    not removed in this phase: the plan of phase `backlog-and-records` takes it, by the owner's answer of 2026-11-29
    (`D/supporting/decisions/20261129T143935Z-plan-phase-7-lap-metadata-removal-goes-to-last-phase.md`), after a Codex
    handoff that stops Codex's tests calling it; the candidate entry carries it to that plan's writer.
- **No brief changes** `docs/supporting/review-policy.md`, `docs/deliverables.md`, `docs/supporting/handoff.md`,
  `docs/KNOWN-ISSUES.md`, or D but row 9's handoff and the stage records: release 2 reads them (spec → `## Constraints`).
  `docs/BACKLOG.md` changes by row 3 only; B27, B29 and B32 leave it in phase `backlog-and-records`.
- **Codex in step** (spec → `## Constraints`). Rows 1-8 change texts only, no name Codex calls, and precede the one
  handoff, after every Claude brief (row 9). Codex's references (`git grep -n`):

  | Codex now | Row | Codex's part |
  |---|---|---|
  | CX `:37` `stage-common.md` → "Approval", "for the inline brief and read-only walkthrough" | 1 moves it to SD; 5 drops SD's walkthrough sentence | repoint to `stage-documents.md`; the walkthrough in its own text |
  | Codex-only terms row 5 drops from common: `codex/README.md:14, 202`, CX `:328, 443, 505`, `visuals.md:132`, `codex/skills/visuals/SKILL.md:43` | 5 | define them in its own glossary or host file if still needed |
  | `codex/agents/amc-builder.md`, `amc-checker.md`, `amc-writer.md` | 6, 7 | G2, G5 (the `suppression:` lines `build.md` 4 passes on), T7 |
  | its host file, `codex/AGENTS.md`, `codex/README.md` | 4, 8 | split by when read, cut to instruction: its plan's judgement |
  | `codex/skills/intake/SKILL.md:18, 33`: its intake follows the session procedure, intake routing before its stage guard | 5 (C35) | check its intake's lock against the reworded `intake.md` step 4 |
  | `common/PROPOSALS.md` in its package (`codex/scripts/amc_package.py:13`, `SHARED_FILES`; `claude/PROPOSALS.md` is not: `HOST_FILES` come from Codex's root) | 8 | none: text only; the package's hash changes |
  | unmerged `fix/codex-review-approval-handoff` (worktree `~/Projects/amc-review-handoff`, 2 commits ahead of `main`, 973 behind) adds two 16-line insertions to CX | 9 | before editing, run `git diff main...fix/codex-review-approval-handoff -- codex/reference/host-codex.md`; keep those paragraphs intact when splitting or cutting CX; report any it must move in `unsettled:` |

  CX `:93`, `:301`, `visuals.md:28` cite sections that stay. From row 1's merge to Codex's commit, only
  `codex/tests/test_host_layer.py` → `References.test_every_section_reference_resolves` fails, on CX `:37` (`git grep -n
  -E 'stage-common|risk-questions|stages/|session\.md' -- codex/tests`: a `resolve` fixture only). SD ships:
  `codex/scripts/amc_package.py:14` copies `common/reference/` whole. Codex starts when waves 1 to 3 have merged (`grep -L
  '^status: merged' D/phase-7/wave-{1,2,3}/*.md` prints nothing), none builds (`git branch --list 'amc/d0001/brief/*'`
  empty), `git worktree list` shows only the main checkout and `git status` is clean. No Claude brief follows Codex's change.
- **Tests that pin what a row changes** (`grep -rlF` over `common/tests claude/tests tools codex/tests`, each moved
  heading, removed phrase and pinned string): row 1, TD (`:19-27`, SC names the spec-change path), TL (`:87-101`), TH
  (`:53-69`); row 4, TH (`:45-50, 100-106, 108-119, 135, 239-242, 259-268`); row 6, TL (`:64-69`); row 7, TH
  (`:159-188`). Read, kept passing: row 2, `common/tests/test_amc_check.py:165-189` (frontmatter only;
  `risk-check-data` in no test); row 5, none (its phrases, `intake.md`'s clause too, are in no test; TH `:160-161` reads
  `build.md` from "**Report.**" to "Without them", before T12's text; `test_amc_check.py:572-580` reads the schema's
  keys); row 6, that TH span; row 8, TH `:216-226` and, after row 4, the Layout's `claude/scripts/amc_host.py` row,
  which row 8 keeps word for word; the PROPOSALS files, frontmatter only (`test_amc_check.py:213`).
- **Leftover check.** Each brief's last step, after its suites: its searches over its own files return only the lines
  below; a hit outside its files goes in `unsettled:`. Row 9 runs S1 to S5 over A in its `test`. A = `common claude tools
  AGENTS.md CLAUDE.md docs/templates docs/GLOSSARY.md`; all `git grep -n -E`; counts at `39f7a348`.
  - S1 (row 1), ``stage-common\.md`? → "(Approval|Risk check)"|risk check \(`stage-common\.md`\)``: 13; after, none.
  - S2 (rows 4, 5), ``known issue:` line|execution store|executions/|attempt index|execution grants?|host sidecar|
    workflow grant|saved result may be reused|walkthrough|started before the list|drafted before it existed|set up
    before the host``, with `':!*.py'`: 14 in 7; after, none.
  - S3 (row 4), ``once `status` carries one|the demo.s `archive|settings: clear option|## Host-specific files|set up
    before it existed``: 6 in 2; after, `common/scripts/amc_check.py:533` (a docstring).
  - S4 (row 2), `\*\*(Missing tools|Shared resources|Terms and licences|Sandbox limits)\.\*\*`: 4 in 1; after, only
    `common/reference/risk-questions.md`'s question 4 line, `**Missing tools.**`.
  - S5 (row 8), `switched on 2026-11-22|B60 holds the two|charter sitting \(B17\)|cold build cache|charter-review/|
    proposal to trim the risk questions`: 8 in 4; after, none.
- **Checks.** Each brief runs the spec's `checks` with `TMPDIR` in `~/Projects/amc-probes/<its kebab-case title>/`
  (`AGENTS.md` → `## Commands`); its `test` is valid bash joined with `&&`, says the folder is outside the worktree, and
  removes it last keeping the exit status. Row 1 also runs `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s
  codex/tests` for its expected failure. Text-equality checks (rows 1 (b), 4) and the Codex failure count (row 1 (d))
  run only in the brief's `test`, not a suite: row 5 edits SD → "Approval", Codex's commit ends the failure.
  No row adds a guard, recovery path or fallback.
- **Size.** One area per brief (spec → `## Constraints`), but row 1 spans common and Claude: split, TH `:53-69` fails
  at either merge, on HC's six `` `stage-common.md` → "Approval" `` (`:146, 160, 224, 260, 265, 274`; TH's pattern over
  HC) or on an SD not yet there. Row 1, the largest, moves about 110 lines, repoints about 25.

## Waves
### Wave 1
Rows 1, 2 and 3 in parallel, sharing no file: row 1 is common's procedures, HC and three tests; row 2 two files, row 3 one.
1. **Split the shared stage procedures by when they are read** (B29, common):
   - SD, new: `# AMC document stages`, then "Read with `stage-common.md` by the spec, plan, briefs and merge stages,
     which draft, gate and approve documents. `<plugin-root>`, `<common-root>`, `<check>`, `<host>`, N and `<stage>[
     phase <N>]` are as `stage-common.md` says." Then, word for word from SC: `## Risk check` (`:208-242`), `##
     Approval` (`:340-392`), `## Spec-change proposal` (`:465-487`, without the lead "**Spec-change proposal** (a
     plan).", its sub-list kept). In moved text a quoted section that stays in SC becomes `stage-common.md` → "<name>"
     ("Subagents", "Asking the user", "Commits", "Pre-review gate", "Stopping"); "the point above" (`:472`) becomes
     `stage-common.md` → "Changes to approved documents".
   - SC: the three go; in the bullet's place, `- A plan's spec-change proposal: \`stage-documents.md\` → "Spec-change
     proposal".`; "Approval" quoted at `:179` and `:411` becomes `stage-documents.md` → "Approval".
   - To SD (each `stage-common.md` → "Approval", "Risk check" or, for the proposal, "Changes to approved documents"):
     SE `:207`; ST `spec.md:46, 55`; `plan.md:39-40, 53-54, 55, 69, 74`; `briefs.md:62`; `merge.md:78`; HC `:146, 160,
     189, 224, 258-260, 266, 274`; HC `:5` lists `stage-documents.md`. `spec.md:8`, `plan.md:3`, `briefs.md:3`,
     `merge.md:3`: "Follow `<common-root>/reference/stage-common.md` and `<common-root>/reference/stage-documents.md`
     throughout." `build.md:3` and `briefs.md:42` stay on SC. TD `:22`: `('stage-documents.md', 1)` for SC's entry.
   - Tests, expected values from `39f7a348`: (a) SD's `^## ` headings are exactly those three; SC lacks the first two,
     keeps "Changes to approved documents"; (b) each moved section, every `` `stage-common.md` → `` and
     `` `stage-documents.md` → `` removed and whitespace collapsed, equals its `39f7a348` text, but the proposal's lead
     and "the point above"; (c) the `Follow` line of the four files names both, `build.md`'s only SC; (d) the Codex
     suite prints one `FAIL:`/`ERROR:` line, `test_every_section_reference_resolves`, with `` host-codex.md:
     `<common-root>/reference/stage-common.md` → "Approval": no such heading ``.
2. **Trim the risk questions** (B32, with question 5 kept by the owner's answer, "For the owner"):
   - `common/reference/risk-questions.md`, frontmatter and opening unchanged: 1 Safeguards (Q1 as is); 2 "**Live content
     and sandbox limits.** Do any tests or reviews need live network access or real third-party content, and will any
     step need something an agent sandbox may block: GPU devices, network access, writing outside the repository, a
     long-running server, a browser, a fixed port? Reviews run read-only (the host file's "Review lap")."; 3 Secrets
     (Q3); 4 Missing tools (Q5, its text plus "Where the project has CI, do this machine's versions of the tools its
     checks run match those its CI files pin or install?" before "Never install anything."); 5 Size and time (Q6); 6
     Tool facts (Q9). Shared resources, Terms and licences go.
   - `docs/supporting/risk-check-data.md`, after its Q1-Q9 legend (`:12-14`): "From release 3 (B32) a report asks six:
     1 Safeguards (Q1), 2 Live content and sandbox limits (Q2, Q4), 3 Secrets (Q3), 4 Missing tools (Q5), 5 Size and
     time (Q6), 6 Tool facts (Q9); its row gives question 2's level under Q2 and Q4, `—` under Q7 and Q8, and these
     columns in `Applied`." `:8-9`, "The maintainer chose ... is in `PROPOSALS.md`." → "Release 3 (B32) trimmed the
     nine risk questions to six."; `:9-10`'s "After a run on any project" sentence stays.
   - Test: the bold names of the `^[0-9]+\. ` items, in order, are those six; question 4 holds the CI sentence above,
     word for word, before "Never install anything."; `amc.parse_frontmatter` of the file equals its value at
     `39f7a348`; `RisksReport` passes; the legend note and the B32 record present, no `PROPOSALS.md`.
3. **Add the barrier backlog entries** (`docs/templates/backlog-entry.md`'s form): B63 "The diff check reports a deleted
   path still named elsewhere" (G3), B64 "The gate lists every added lint suppression for the checker" (G5). Priority
   Later, Status open, Date 2026-11-22, Source `D/supporting/intake.md (Q20, gaps G3, G5)` written out, Area common,
   Plan none, `—` twice; Your words `2026-11-22 · <that path> · option you chose`, `> Sentences now, scripts later
   (Recommended)` (`tools/backlog.py`'s `holds_entries` and `_collapse`: no entries there, the quote found); What is
   known, the gap's "Proposed" text and its sentence's row; What is still missing `nothing` (the template's word; G3's
   and G5's text leave no choice or fact open); Touches `common/scripts/amc_check.py → cmd_diff`. Test:
   `python3 tools/backlog.py check` passes and `list` names B63 and B64.

### Wave 2
Rows 4 (Claude host, TH) and 5 (common texts) in parallel, after wave 1: they need row 1's HC references and SD.
4. **Split the Claude host file by when it is read** (B29, Claude; T13, T31, T21's host sentence, demo, older projects):
   - HS, new, `# AMC host: Claude Code, at a stop`, read "at the spec, plan, briefs and merge stops and in the context
     that acts on their approval": `## Approval` (HC `:142-150` to "use "Ask"."), `## Approve form` (Clear's approve
     form: `:185-203`, the approve halves of `:206-226`, `:233-237`; steps 1, 2 and 4 of `host-claude.md` → "Clear"
     apply), `## An approval with the clear` (`:239-276`). Its plan-file "On approval:" names `<plugin
     root>/reference/host-claude-stops.md` → "An approval with the clear" for "the host file's".
   - HI, new, `# AMC host: Claude Code, at intake and setup`: `## Design` (`:290-330`), `## Create the progress page`
     (`:95-106`). HC keeps one pointer line each in "Approval" (to HS, and "A wave stop and every other question use
     "Ask"."), "Clear" (to HS → "Approve form"), "Design" and "Progress page" (to HI).
   - Removed: `:91` "(with its source revision, once `status` carries one)" (T13); `:150-151` "This host offers no
     walkthrough option: ... whole document." (T21); `:339-340` "Added to a project ... `settings: clear option`."; `:343`
     "(the demo's `archive/**`)"; "Host-specific files" `:357-366` (T31; row 8 adds its missing Layout line).
   - TH: `:47-49` drops "Host-specific files"; `:100-106` asserts over HC → "Clear" with HS → "Approve form" (the same
     counts, 2 and 2, the change-request pin, "changes nothing and stops"); `:110` adds HS and HI; `:239-242` reads
     `claude/AGENTS.md`'s Layout section for `scripts/amc_host.py` and `` `codex-meta` ``.
   - Tests: each moved section, qualifiers stripped, equals its `39f7a348` text (approve form: each sentence in HS); S3.
5. **Remove the leftovers and older-project steps from the shared texts** (B27 T5, T6, T12, T20, T21; intake Q27; C35):
   - T12: SC `:495-496` "(an older `known issue:` line is one too)" and ST `build.md:58-59` "(an older `known issue:`
     line too)" go. T21: SE `:65` reads "(its preflight)"; SD → "Approval" loses "A host may offer a walkthrough ... not
     an approval.". T20: SE `:29` loses "private execution store"; SE `:44` reads `amc-notes.md, temp/` and "project
     notes, private scratch"; `common/reference/settings.md:74-77` reads "Settings are project-wide. Starting another
     deliverable does not copy them. Resolve the active intake/spec through `context`; record setup choices as project
     decisions."; `common/GLOSSARY.md:70` ends "prior approvals never authorize its scope.".
   - T5, `common/GLOSSARY.md:44`: "The independent agent that reviews the builder's documents and code, the other
     provider by preference: Codex in the Claude edition, Claude in the Codex edition." (charter: "Prefer the other
     provider"). T6, `common/schemas/review.schema.json:32`: `"description": "The requirement, trigger, impact, evidence
     and reason for severity, as the prompt asks."`.
   - Older projects: SE `:178-180` ends at `"Resume".`; SC `:520-522` goes; ST `spec.md:56-57` lists
     `docs/KNOWN-ISSUES.md` with the other documents, without "when it exists (a spec drafted before it existed has
     none)" (its "Draft" 1 creates it).
   - C35, ST `intake.md:26-29`, "It takes" to "after success." → "It takes the run lock itself and fails "Project run
     lock is held" while any run holds it. A session holding it from `session.md` → "The loop" step 4, sent here by step
     5's exception, releases it first and takes it again after success." Not deleted: such a session, perhaps Codex's
     intake ("Codex in step"), holds it; no take added.
   - Test: S2 finds none in its files; the two glossary texts, the schema description, the intake sentence; `json.load`.

### Wave 3
Rows 6 (stage files, templates, TL), 7 (agents, TH) and 8 (guides) in parallel, after wave 2: row 6 shares stage files
with rows 1 and 5, row 7 TH with row 4; row 8 names their new files.
6. **Write the barrier sentences into the stage procedures and templates**:
   - ST `plan.md` → "Draft", after the test-search bullet: "- for each name, file or section a row deletes or renames,
     it searches the project (`git grep`) and puts every file that names it in that row's files;" "- a row prefers
     changing or removing code to adding it, and has its brief delete the code the change leaves without a caller;" "- a
     row that adds a guard, a recovery path or a fallback names the incident it answers: what happened, and where;".
   - ST `briefs.md:24`: "- `test` runs only what proves this task is done, not the whole suite: the tests `## New names`
     lists among them, each expected value from a source independent of the code under test (the spec, a measurement,
     a value worked out by hand), never from running that code;". `common/templates/brief.md:10`: `test: "<the command
     that proves it is done: it runs the tests ## New names lists, with expected values from a source independent of
     the code under test>"`.
   - ST `spec.md` → "Draft" 2, after the `checks` bullet: "- `checks` runs a formatter in its check mode (such as
     `--check`), never one that rewrites files, and covers what the project's CI runs (its CI files, such as
     `.github/workflows/`); a CI command intake did not give is named in its final message;".
   - ST `build.md` → "Waves" 4: "The checker's task also gives the builder's `suppression:` lines, word for word."
   - `common/templates/review-change.md`, after item 4: "5. Code the change leaves without a caller, or adds where
     changing or removing existing code would do."
   - Test: each quoted sentence is in its file (whitespace collapsed); TL passes.
7. **Write the barrier sentences into the builder and checker, and the writer's glossary rule** (G2, G5, T7):
   - `amc-builder.md` step 3, after "stop and report it.": "Prefer changing or removing code to adding it. Delete code
     your change leaves without a caller when it is in your `files`; name one outside them in `unsettled:`. A lint
     suppression you add (`noqa`, `type: ignore`, `allow(`, `@ts-ignore`, `eslint-disable`) needs its own reason, the
     brief's or one on a `suppression:` line." Report block, after `fix evidence:`: `suppression: <path:line> — <its
     reason>`; below it, "One `suppression:` line per suppression you added whose reason the brief does not give; none
     otherwise."
   - `amc-checker.md` → "full", the change bullet gains: "code the change leaves without a caller; a lint suppression
     the diff adds whose reason neither the brief nor the builder's `suppression:` lines in your task give;".
   - `amc-writer.md:23`: "for a term you introduce, when your task allows new terms"; `:34-35`: "If you introduce a term
     and your task allows new terms, add it to the project's `docs/GLOSSARY.md`; otherwise name it in your final
     message." (SC → "Subagents": the stray check allows the glossary "when a task allows new terms").
   - Test: each sentence present; TH passes (the report's required lines keep their order).
8. **Cut the guides to instruction**:
   - `AGENTS.md` (history): drops `:50` "The Claude edition switched on 2026-11-22 (B8).", `:56` "B10, ", `:103` "(the
     owner, 2026-11-22; B60 holds the two made before this rule)", `:151` "; the proposals rule's wording ... (B17)",
     `:166` "2026-11-20: project-a's cold build cache was dropped for this reason."; "Branches and releases" gains "- A
     release's record, its PR description, lists what the release removed, by path: rules, steps, script parts, tests
     and texts."
   - `claude/AGENTS.md` (said twice, or stale): Layout: SC's row "subagents, the gate, review laps, asking the user,
     commits", new rows SD, HS, HI and `claude/scripts/amc_statusline.py` (T31), the `amc_host.py` row unchanged;
     `:16-18` → "Paths below are from the repo root (the areas: `AGENTS.md` → "Areas and who edits them")."; the suites
     (`:46-49`) and `:60-64` → one pointer each to `AGENTS.md` → "Commands", "How changes are made"; `:67-70` go; `:71-80` keep the
     by-hand record rule, not the folder list (T15); `:85-86` keep "By-hand commits ... name their source."; `:288`'s
     last sentence goes (row 2). "Verified tool facts" stays whole: the list each release re-checks and the scout reads,
     its run notes kept (Decisions → "Demo logic removed"); re-checking it is B30.
   - `common/PROPOSALS.md:8-11`, `claude/PROPOSALS.md:8-11` (C36) → "Ideas for the plugin are entries in
     `docs/BACKLOG.md`, with their priority. Agents never write here during a run on a project."; frontmatter kept.
   - `CLAUDE.md`: `:16-20` → "A change to the plugin is a deliverable (`AGENTS.md` → "How changes are made"); work done
     by hand that is not trivial is planned in plan mode."; `:24`'s first sentence goes; `:28-30` → the B38 note only;
     `:13-15` waits for phase `backlog-and-records`. Test: S5; the habit sentence, four Layout rows, the PROPOSALS one.

### Wave 4
Row 9 alone, after waves 1 to 3, so the handoff describes common as they leave it; then Codex ("Codex in step").
9. **Write Codex handoff 1 and sweep the phase** (`D/phase-7/codex-handoff-1.md`, `type: log`, phase 6's shape), counts
   re-measured at its base: the start condition with its commands, run by Codex before it writes (one failing: it does
   not start, and says so), writing only in `codex/` and its own `docs/supporting/<work>/` folders; one checkable end,
   at Codex's commit: the Codex suite passes, `git status --porcelain` is empty, `git diff --stat <start>..HEAD --
   common claude tools` is empty; what rows 1, 2, 5, 6 and 8 changed in common, by section; the table's Codex parts,
   CX `:37` first; what Codex hands back in `unsettled:` (a differing count or line, a part it cannot finish, a failure
   needing a change outside `codex/`: a blocker for the owner, spec → `## Constraints`). Its `test` runs S1 to S5 over
   A, fails on any line the plan does not keep, and checks the handoff names CX `:37` and holds the command
   `git diff main...fix/codex-review-approval-handoff -- codex/reference/host-codex.md`.

## Briefs
| Wave | Title | Files |
|---|---|---|
| 1 | Split the shared stage procedures by when they are read | common/reference/stage-common.md, common/reference/stage-documents.md, common/reference/session.md, common/reference/stages/spec.md, common/reference/stages/plan.md, common/reference/stages/briefs.md, common/reference/stages/merge.md, claude/reference/host-claude.md, common/tests/test_deliverables.py, common/tests/test_common_layer.py, claude/tests/test_host_layer.py |
| 1 | Trim the risk questions | common/reference/risk-questions.md, docs/supporting/risk-check-data.md |
| 1 | Add the barrier backlog entries | docs/BACKLOG.md |
| 2 | Split the Claude host file by when it is read | claude/reference/host-claude.md, claude/reference/host-claude-stops.md, claude/reference/host-claude-intake.md, claude/tests/test_host_layer.py |
| 2 | Remove the leftovers and older-project steps from the shared texts | common/reference/stage-common.md, common/reference/stage-documents.md, common/reference/session.md, common/reference/settings.md, common/reference/stages/build.md, common/reference/stages/spec.md, common/GLOSSARY.md, common/schemas/review.schema.json, common/reference/stages/intake.md |
| 3 | Write the barrier sentences into the stage procedures and templates | common/reference/stages/plan.md, common/reference/stages/briefs.md, common/reference/stages/spec.md, common/reference/stages/build.md, common/templates/brief.md, common/templates/review-change.md, common/tests/test_common_layer.py |
| 3 | Write the barrier sentences into the builder and checker, and the writer's glossary rule | claude/agents/amc-builder.md, claude/agents/amc-checker.md, claude/agents/amc-writer.md, claude/tests/test_host_layer.py |
| 3 | Cut the guides to instruction | AGENTS.md, claude/AGENTS.md, CLAUDE.md, common/PROPOSALS.md, claude/PROPOSALS.md |
| 4 | Write Codex handoff 1 and sweep the phase | docs/deliverables/d0001-release-3-cleanup/phase-7/codex-handoff-1.md |
