---
type: plan
summary: Vendor split stage A - common/ (host-neutral core with the maintainer's decided behaviour), the Claude edition moved to claude/, and the handoff for Codex's stage B; the interview word for word.
status: approved
---

# Vendor split: common/, claude/, codex/

## Context

Codex built its own edition of AMC in `codex/`, copied from the Claude edition at `a66aa4df`
and now at 0.2.0 (merged to main in PR #232, `72394282`). Since the copy the two editions have
drifted: 26 behavioural differences in the stage procedures (6 from Claude's v1.5, 20 from Codex),
plus small ones in the shared contract. The maintainer wants the shared code in `common/`,
Claude-only things in `claude/` and Codex-only things in `codex/`. Each vendor owns its own
plugin: Claude never edits `codex/`, and Codex never edits `claude/`. Both may edit `common/`,
the repo root and `docs/`.

The maintainer decided every difference one by one (interview below). This plan is **stage A,
Claude's half**:
- build `common/` (host-neutral, with the decided behaviour);
- move the Claude edition into `claude/` and have it adopt the decided common behaviour;
- write a handoff for **stage B, Codex's half**: rewiring `codex/` onto `common/` and deleting
  its copies.

Both stages land on branch `vendor-split` and merge together. Under the common-change rule
(Q6), `common/` lands only when every suite passes.

## Decisions (full wording in the interview below)

| # | Topic | Winner | Where it lives |
|---|---|---|---|
| D1 | Review lap after a minor fix while laps remain | Codex | common |
| D2 | Lap `## Outcome`, decisions from all laps, adding-commit diff base, saved-fix reuse | Codex | common |
| D3 | Checker `Must read:` / `read:`, incomplete rounds | Claude | common |
| D4 | Code-change checker inputs (Draft 8 RULE-11) | Claude | common |
| D5 | Candidate issues; only an owner deferral makes a known issue (`decision:` field, `issues` check) | Codex | common |
| D6 | Approval brief, plus readiness/laps/re-review lead | Codex | common; the walkthrough option is Codex-only |
| D7 | One dialog per stop (approval and clear) | per vendor | common hook `<host>` → "Clear" |
| D8 | `docs/supporting/decisions/<id>.md` per answer | Codex | common |
| D9 | Handoff at every stage end | per vendor | — |
| D10 | Intake answers saved at once, committed at stage end | Codex | common |
| D11 | Interview guidance (independent constraints) | Codex | common |
| D12 | Reviewer preflight | per vendor | common: "verify the reviewer before the first stage's work" |
| D13 | Resume: keep/stop/stash, reuse, intake recovery, saved pending answers | Codex | common |
| D14 | Run lock: takeover after the user confirms old workers stopped | Codex | common |
| D15 | Wave stop context | per vendor | common: wave order and the continue/stop question |
| D16 | After a PR merge: `fetch` + `merge --ff-only origin/main` | Codex (minus the archive wrapper) | common |
| D17 | Settings: show current, ask which to change, commit only changes | Codex | common, plus host values per vendor |
| D18 | One-shot mode | Codex only | codex |
| D19 | `default_spawn_pct` | per vendor (Claude 0.75) | host defaults |
| D20 | Orchestrator context rules, `status --compact` | Codex | common |
| D21 | Denied paths (Claude) / archive wrapper (Codex) | per vendor | — |
| D22 | Design step | per vendor | common: approved design in `docs/design/` |
| D23 | Design save keeps the files its pages load | Claude only | claude |
| D24 | Spec revision through pbbm | per vendor | — |
| D25 | Scratch files in ignored `docs/supporting/temp/`; reviewer/model/effort per lap | Codex | common; execution records are Codex-only |
| D26 | Host transition command | Codex only | codex |
| E1 | Strict review-reply validation | Codex | common |
| E2 | Frontmatter types `agents`, `reference` | Codex | common |
| E3 | `<!-- AMC:START/END -->` markers in the project's AGENTS.md | both | per-host template |

## Target layout

```
AGENTS.md  CLAUDE.md          repo level (common): areas, ownership, the common gate, commands
.claude/settings.json         deny Edit/Write on codex/** (Q5)
docs/                         common; each vendor's records in its own docs/supporting/<work>/ (Q8)
common/   CHARTER.md (Draft 9)  GLOSSARY.md  PROPOSALS.md  defaults.json (shared keys)
          reference/{session,stage-common,settings,risk-questions}.md  reference/stages/*.md
          templates/ (shared)  schemas/review.schema.json  scripts/amc_check.py
          tests/  demo/rough-idea.md
claude/   .claude-plugin/plugin.json  skills/  agents/  AGENTS.md  CHARTER.md (addendum)
          GLOSSARY.md (host terms)  PROPOSALS.md  defaults.json (models, roles, design, usage)
          reference/host-claude.md  templates/{progress.html,project-claude.md,project-agents.md}
          scripts/{amc_host.py,amc_statusline.py}  demo/{restart.py,audit.py}  tests/
codex/    Codex's (Claude does not edit it)
```

**How the Claude edition reaches `common/`** (Claude Code docs, plugins-reference and loading):
- `--plugin-dir` loads a plugin in place, never copied.
- `${CLAUDE_PLUGIN_ROOT}` is substituted in SKILL.md text.
- Component paths (skills, agents) must stay inside the plugin root. A path the session merely
  reads may point outside it.
- So the plugin root is `claude/`. Each SKILL.md gains `Common root: ${CLAUDE_PLUGIN_ROOT}/../common`.
- The launch command becomes `claude --plugin-dir ~/Projects/amc/claude`.
- A marketplace install would copy only `claude/`, but marketplace distribution is not in v1.

**The common check script's host interface** keeps host code out of `common/`:
- `<check>` becomes `python3 <common-root>/scripts/amc_check.py --host <plugin-root>`.
- `--host` merges `<plugin-root>/defaults.json` over `common/defaults.json`.
- It loads `<plugin-root>/scripts/amc_host.py` when present. Every hook is optional, with a plain
  default:
  - `COMMAND_PREFIX` (`/amc:` or `$amc:`).
  - `register(subparsers)` for host commands.
  - `usage_status(root)` for `status`.
  - `effective_settings(root, settings)`. `load_settings` applies it unless it is called raw;
    transitions and grant-expiry tests use raw. This is where Codex's one-shot overlay goes
    (lap 1, finding 3).
  - `git(repo, argv, **kw)`. Every Git call in common uses it: `_git`, `_dirty`, `diff`,
    `snapshot`/`stray` and the `approve` commit. The default is plain `subprocess`. This is
    where Codex's archive-safe Git goes (lap 1, finding 4).
- The Claude edition's usage code moves there: `amc_check.py` lines ~834–1302 (transcript,
  status-line and Codex-session readers, `usage`, `budget`). The Claude host implements no
  settings or Git hook.
- The transcript patterns (`CHECK_CALL`, `STAGE_CALL`, `LOCK_TAKE`) and `demo/audit.py`'s
  classifier must accept `--host <path>` between `amc_check.py` and the subcommand. They keep the
  historical spellings, so stage token use stays attributed (lap 1, finding 2).

## Steps (stage A, Claude)

Commit messages name `docs/supporting/vendor-split/plan.md` and the step. Each step leaves the
`common/` and `claude/` suites passing. The Codex suite stays passing; its two interchange tests
skip from step 1 until stage B, because they skip when `../.claude-plugin` is missing.

**Step 0: records.**
- `docs/supporting/vendor-split/plan.md`: this plan, with the interview word for word.
- `review/plan-lap-<k>.md`: each Codex lap, prompt plus reply.

**Step 1: structure, no behaviour change.**
1. `.claude/settings.json`: deny `Edit` and `Write` on `codex/**` (Q5).
   - Check the rule syntax against the permissions docs.
   - Prove the rule with the same pattern in a throwaway repo under `~/Projects/amc-probes/`,
     deleted afterwards, so `codex/` is never touched.
2. `git mv` every file to its area as the layout above shows, so history follows.
   - The root PROPOSALS lines split two ways:
     - `common/PROPOSALS.md`: configurable values, risk-question trim;
     - `claude/PROPOSALS.md`: plugin eval suites, SessionStart hook.
   - The 2026-11-03 "Codex plugin in this repo" line is removed: this work does it.
3. Wiring:
   - SKILL.md `Common root:` lines.
   - `session.md` defines `<common-root>` and the new `<check>`.
   - Every reference to a shared file becomes `<common-root>/…`.
   - `host-claude.md` paths and its "Host-specific files" list.
   - The `restart.py` and `audit.py` paths, plus audit's read-classification regex, which must
     cover `common/` and `claude/`.
   - AGENTS.md/CLAUDE.md commands: the minimum now; rewritten in step 6.
4. `amc_check.py`:
   - The `--host` option.
   - The defaults split: `common/defaults.json` holds `send_backs`, `review_laps`, `caps`,
     `stops`, `risk_check`; `claude/defaults.json` holds `models`, `efforts`, `roles`,
     `design: ask`, `usage`.
   - The usage code moves to `claude/scripts/amc_host.py`.
   - `_stage` takes its prefix from the host.
   - The hooks above are wired: the settings hook and the Git hook, with plain defaults.
   - The transcript patterns and `demo/audit.py` regexes are updated for `--host`. Tests feed
     them the exact command lines the rewritten procedures emit, and the old spellings.
5. Tests:
   - `common/tests/test_amc_check.py`; the usage tests move to `claude/tests/test_usage.py`.
   - `claude/tests/test_host_layer.py` covers host headings, skill lines, and references
     resolving across `claude/` and `common/`.
   - New `common/tests/test_common_layer.py`: `common/reference/**` contains neither the
     existing Claude host tokens nor Codex host tokens (`amc_ask_user`, `app-server`, `$amc:`,
     `host-codex`, `amc_evidence`, `amc_git`, `claude -p`).
   - The RULE-citation test checks `common/` and `claude/` files against `common/CHARTER.md`.
6. Codex implementation review of step 1 (laps per D1).

**Step 2: Charter Draft 9, addendum, glossaries.** Only the maintainer changes the charter; I
draft it and the maintainer edits and approves the text before step 3.

`common/CHARTER.md` is host-neutral: "the host", "the reviewer, the other provider". Changes:

| Rule | Change |
|---|---|
| RULE-1 | Answers also go to a decision record (D8) |
| RULE-3 | Opposite-provider review, both directions; historical reviews keep their provider |
| RULE-5, RULE-34 | Design is optional and the approved design lives in `docs/design/`; how it is made is per host (D22) |
| RULE-11 | Draft 8, kept (D3, D4) |
| RULE-12 | D1 |
| RULE-13 | Adds candidate limitations (D5); host clear/stop forms move to the addendum |
| RULE-18, RULE-22 | `decisions/`, `issue-candidates.md`, ignored `temp/` (D5, D8, D25) |
| RULE-25 + new RULE-37 | Each vendor owns its edition; ownership (Q2, Q5); the common gate (Q6); root and docs common (Q8) |
| RULE-27, RULE-28 | The common sentence stays; the host mechanism moves to the addenda |
| RULE-30 | Both hosts' releases |
| RULE-31 | Each lap records the reviewer's model and effort (D25) |
| RULE-35 | Markers (E3); the pointer file moves to the addendum |
| RULE-36 | D5 |
| Not in v1 | Drop "Codex or any other host orchestrating or building"; "reviewers other than the opposite provider" |

- `claude/CHARTER.md` is the Claude addendum. It is keyed by existing RULE ids and adds no new
  ids: RULE-27 plan-mode clear, D7 one dialog, RULE-28 artifact page, RULE-34 Claude Design,
  RULE-35 the `CLAUDE.md` pointer.
- The glossaries split into `common/GLOSSARY.md` (host-neutral, plus D-terms: decision record,
  candidate issue, approval brief, follow-up lap, outcome) and `claude/GLOSSARY.md` (progress
  page, clear, designer, Codex as reviewer).
- The approval question (shown in chat, rule by rule) also asks whether "v1 is done when"
  applies to each edition.
- Commit with the question and answer in the body.

**Step 3: review loop (D1, D2, D25 metadata, E1).**
- `common/reference/stage-common.md`: "Codex lap" becomes a host-neutral "Review lap", from
  Codex's steps 1–8, keeping the D3/D4 gate text. Setup step 4: decisions from all laps, and
  reusing a saved fix while its outcome is unchanged.
- `stages/build.md` §5 and `fixing`.
- `amc_check review` gains `--reviewer`, `--reviewer-session` and `--meta`:
  - `--meta` is required for new laps;
  - old lap files with `codex_session` still read;
  - E1 makes reply validation strict.
- `<check> temp --label <x>`: a new common command that makes `docs/supporting/temp/<label>-<UTC>/`.
  It replaces `mktemp` in the common procedures (D25).
- The folder ignores itself (lap 1 finding 1, lap 2 finding 1). Before allocating, the command
  writes `docs/supporting/temp/.gitignore` containing `*` when it is missing. That ignores the
  folder and the file itself. No tracked file changes and nothing needs committing, so it holds
  on every entry path: intake, settings, any stage, a resumed approval, and existing projects
  with a committed `amc.json`.
- A project's own `.gitignore` rule, like Codex's committed one, is compatible.
- Regression test: in a repo with no rule, `<check> temp` then `git status --porcelain` shows
  nothing, and a snapshot/stray pair using the folder passes.
- Claude host "Review lap" writes the metadata from Codex's output. First probe which fields
  `codex exec --json` and the session file report (thread id, model, effort). Record only
  verified fields; if model or effort can't be verified, ask the maintainer.
- Tests ported from Codex's review-loop tests, plus the cases in
  `codex-plugin/review-followup/validation.md`, adapted.

**Step 4: known issues and decision records (D5, D8, E2).**
- Common "Known issues" and closeout/merge checks, following Codex's text.
- Templates: `known-issues.md` (sixth field `decision:`) and `closeout.md` (unresolved
  candidates block closeout). Codex's visual-evidence section stays Codex's.
- `<check> issues --base main`, ported from `issue_provenance` without the `amc_state` import.
- The Claude writer and builder report `candidate issue:`.
- Decision records under "Asking the user" and "Commits": the body file is saved as
  `docs/supporting/decisions/<id>.md`, in the same format and id scheme as Codex's records,
  read from its Ask action and a run-6 record.
- E2: `REQUIRED` gains `agents` and `reference`.

**Step 5: asking, approval, intake, resume, lock (D6, D7, D10, D11, D13, D14, D20).**
- D6: the approval brief writer goes in common "Approval". The Claude "Clear" approve form
  carries the brief in the plan-mode text. The walkthrough is a `<host>` → "Approval" option;
  Claude has none.
- D7: "An approval with the clear" moves from common `session.md` into `claude/reference/host-claude.md`.
- D10, D11: intake; the session still appends answers itself.
- The design save's stray check is in `claude/` host text (the Claude-only design step). It
  currently allows only `docs/design/` and the intake record. With D10 and D8, pending intake
  decision files would fail it. It becomes `<check> snapshot` before the save designer, then
  `<check> stray --since <snapshot> --allow docs/design/`, and still requires at least one
  file in `docs/design/` (lap 1, finding 5). It uses the trailing-slash prefix form that
  `_allowed` matches, never a shell glob (lap 2, finding 2). A test shows that a nested design
  asset passes and an unrelated designer write fails.
- D13: Resume. D14: Run lock.
- D20: the context rules, and `status --compact`, ported from `compact_status`.

**Step 6: settings, merge, setup, ownership docs (D16, D17, E3, Q5, Q6, Q8).**
- D17: common `settings.md`; the Claude host values (progress page, pointer file) go in the host file.
- D16: `merge.md` pr path.
- E3: markers in `claude/templates/project-agents.md`. Setup recognises the markers or the
  legacy `## Built with AMC` heading.
- Root `AGENTS.md` is rewritten as the repo-level guide: areas, ownership, the common gate,
  records, and the three suites' commands.
- `claude/AGENTS.md` takes the Claude edition guide from the current root AGENTS.md (verified
  tool facts, the after-run and release checklists).
- `CLAUDE.md` becomes a pointer.
- `docs/supporting/vendor-split/codex-handoff.md` is the stage B list below.
- Codex implementation review of steps 2–6.

## Stage B (Codex; handoff only, Claude does none of it)

- Choose how the installed Codex package reaches `common/`. Codex copies plugins into its own
  cache, so `../common` won't exist there.
- Implement the host interface: `codex/defaults.json` (its models and roles, `design: off`,
  `default_spawn_pct` 2) and `codex/scripts/amc_host.py`. The latter covers:
  - `COMMAND_PREFIX` `$amc:`;
  - its usage status;
  - the `dirty` and `issues` extras it needs;
  - `effective_settings` (the one-shot grant overlay, raw mode for transitions);
  - `git` (the archive-safe wrapper, so common `_dirty`, `diff`, `stray` and `approve` keep
    D21's exclusion).
  Codex's existing archive and grant-expiry regressions must pass through these hooks.
- Delete its copies of common files. Adopt D3 and D4 and all common text. Keep in `codex/` the
  D6 walkthrough, D9, D12, D15, D18, D19, D21, D22, D24, the D25 execution records, and D26.
- Its charter addendum, glossary, PROPOSALS (drop the "shared core after both demos" line),
  AGENTS.md and README.
- `transition` targets `claude/` and `common/` (with `--host`), and its two interchange tests
  run again.
- Its own Edit deny for `claude/`.
- The tool-free reviewer note in review templates and the brief template's model placeholder,
  through its host.
- Common changes it needs go in `common/`, which Claude reviews.

## Review, approval, merge

- Codex reviews this plan before the maintainer approves it (RULE-12, RULE-25, D1 laps).
- Codex reviews stage A's implementation after step 1 and after step 6.
- The maintainer approves the charter in step 2.
- Claude reviews Codex's stage B.
- `vendor-split` merges by PR only when all three suites pass and the maintainer approves.
- Nothing is pushed unless asked.

**Codex laps on this plan:**
- **Lap 1** (thread `01a1b11f-1b4a-7632-942d-7007bdb690d6`): not ready, 5 blocking, all fixed:
  1. the temp ignore rule for existing projects;
  2. `--host` broke stage attribution;
  3. no settings hook;
  4. no Git hook;
  5. the design-save stray check.

  A first attempt hung on stdin for 65 minutes and never started a session; it is not a lap.
- **Lap 2** (thread `01a1b128-4335-7aa1-b27f-c5cc49ca6a04`): not ready. Findings 2–5 of lap 1
  were resolved; finding 1 was not. Two blocking findings, both fixed:
  1. temp ignore missed the intake, settings and approval-resume paths; the temp folder now
     ignores itself;
  2. the unquoted `docs/design/**` glob is now `docs/design/`.

  (A first lap-2 attempt wrote its output to a stray file; it was stopped and deleted, then
  rerun.)
- **Lap 3** (thread `01a1b12f-0081-7232-b1de-210813e1f006`, focused on lap 2's findings):
  **ready**. Both were resolved, with no new findings.
- Step 0 writes each lap's prompt and reply from these Codex session files
  (`~/.codex/sessions/2026/11/06/rollout-*-<thread>.jsonl`).

## Verification

```
python3 -m unittest discover -s common/tests
python3 -m unittest discover -s claude/tests
python3 -m unittest discover -s codex/tests      # run only; 2 interchange skips until stage B
claude plugin validate claude
claude --plugin-dir claude plugin details amc    # 8 skills, 5 agents
git grep -n "codex exec\|amc_ask_user\|\$amc:" common/reference   # nothing
git diff --stat main -- codex/                   # empty: stage A never touches codex/
```

- Before step 1, test counts are 124 Claude edition and 199 Codex. After step 1, common plus
  claude equals 124 plus the new layer test.
- Path check: a headless `/amc:settings` in a throwaway repo under `~/Projects/amc-probes/`
  reads `common/reference/settings.md` through the skill's `Common root:` line (checked in its
  transcript). The repo is deleted afterwards.

## Not in this plan

- Demo runs: both editions need one after the merge, since no new behaviour on either side has
  been demoed.
- A release name or version bump: the maintainer names it at the PR.
- Anything inside `codex/`.

## Interview, word for word

### Before plan mode (2026-11-06)

Maintainer's request: "codex has built its plugin and now I think we should refactor to pull the common code into a common area and have a claude area for claude specific things (like claude design, artefacts...) and a codex specific area. Claude is only allowed to touch the common area and the claude area but not the codex area and codex can touch the codex area and the common area but not the claude area. Each vendor is responsible for their own plugin. Any questions befroe we kick off the refactor?"

**Q1. Start point.** Asked: "Starting point: Codex's 0.2 work is still uncommitted on branch codex-run5-fixes (43 modified + ~320 new files under codex/ and docs/supporting/codex-plugin/), and Claude's v1.5-build is not merged (main is still v1.4). Where should the refactor branch start?"
Options: "Commit both, merge, branch from main (Recommended)" — "Codex commits its own 0.2 work; v1.5 and the Codex edition are merged into main; the refactor branches from that main. The pending RULE-12 port then lands once, after the refactor." | "Branch from here after Codex commits" — "Codex commits its 0.2 work on codex-run5-fixes; the refactor branches from it; everything merges to main together at the end." | "Do the Claude RULE-12 port first" — "Finish the pending Claude port of the agreed RULE-12 review policy (Codex's claude-handoff.md) on v1.5 before restructuring anything."
Answer: "Commit both, merge, branch from main (Recommended)"

**Q2. Who moves.** Asked: "The refactor has to delete codex/'s copies of whatever becomes common, but under the new rule Claude may not touch codex/. Who does the one-time move?"
Options: "Staged: each vendor moves its own (Recommended)" — "Claude creates common/ and moves the Claude plugin into claude/; codex/ keeps working meanwhile (it is self-contained). Then Codex rewires codex/ onto common/ and deletes its copies. Ownership holds from day one; each step reviewed by the other vendor." | "Claude does it all, one-time exception" — "Claude restructures all three areas in one pass and Codex reviews. Faster, but Claude edits Codex's scripts, imports and tests that it doesn't own or run day to day." | "Codex does it all, one-time exception" — "Codex restructures all three areas in one pass and Claude reviews."
Answer: "Staged: each vendor moves its own (Recommended)"

**Q3. Common scope.** Asked: "What goes into common/ first? The editions diverged: templates are identical, amc_check.py differs in ~160 of ~1,400 lines, but session.md is almost fully rewritten in Codex (176 of 187 lines removed) and stage-common.md has ~300 changed lines."
Options: "Project contract first (Recommended)" — "What a project's records depend on, so a project can switch hosts: charter, glossary, templates, review schema, record layout and frontmatter, amc.json settings, amc_check's deterministic checks and their tests. Session/stage procedures, skills and agents stay per vendor and converge into common later, file by file." | "Contract + host-neutral stage procedures" — "Also rewrite session, stage-common and the stage procedures host-neutrally, with each vendor's host file filling in the actions. A merge project: every divergence needs your decision." | "Only charter, glossary, templates" — "Smallest start; scripts and tests stay duplicated for now."
Answer: "Contract + host-neutral stage procedures"

**Q4. Charter.** Asked: "Charter layout: there are two charters now — root Draft 8 (Claude edition; still lists 'Codex … orchestrating or building' under Not in v1) and codex/CHARTER.md 'Codex edition 0.2', adapted from Draft 7 (145 differing lines, e.g. RULE-1, 3, 12, 13). Only you change the charter. How should it be laid out?"
Options: "One common charter + vendor addenda (Recommended)" — "common/CHARTER.md written host-neutral ('the builder host', 'the opposite-provider reviewer'); claude/ and codex/ each add a short addendum for host-only rules (e.g. clear-context, progress page, Claude Design, one-shot grants). I draft from both, you edit and approve." | "Two charters, one per vendor" — "Each vendor area keeps its own charter; common/ has none. Common code then serves two authorities." | "One charter, differences inline" — "A single charter with 'In the Claude edition… / In the Codex edition…' clauses where they differ."
Answer: "One common charter + vendor addenda (Recommended)"

**Q5. Enforcement.** Asked: "How should the rule 'Claude never edits codex/, Codex never edits claude/' be enforced?"
Options: "Written rule + edit deny, reads allowed (Recommended)" — "Root AGENTS.md states who owns what; .claude/settings.json denies Edit/Write on codex/** (Bash isn't covered by the deny, so the written rule covers that); Codex sets up its own equivalent for claude/. Reading the other area stays allowed, which merging the procedures needs." | "Written rule only" — "AGENTS.md and the vendor guidance files state it; no tool enforcement." | "Also block reading the other area" — "Read deny too. A Read deny refuses any Bash command naming the path (run 4 fact), and it blocks Claude from reading Codex's procedures to merge them."
Answer: "Written rule + edit deny, reads allowed (Recommended)"

**Q6. Common gate.** Asked: "A change to common/ can break the other vendor's edition, and the vendor making the change isn't allowed to fix the other edition. What's the rule?"
Options: "Both suites pass, or it waits (Recommended)" — "A common/ change lands only when both editions' tests pass (running the other's tests is fine; editing them isn't). If the other edition must adapt, the changer writes a handoff note and the change waits until that vendor adapts on the same branch. The opposite vendor reviews, as now." | "Land it, other edition catches up" — "The common/ change lands with a handoff note; the other edition is marked out of date until its vendor adapts." | "Common changes also need your approval" — "Every common/ change goes to you for approval on top of the opposite-vendor review."
Answer: "Both suites pass, or it waits (Recommended)"

**Q7. Divergences.** Asked: "Where Claude's and Codex's stage procedures differ in behaviour, not just host wording (e.g. Codex's RULE-12 follow-up laps, one-shot grants, approval brief, known-issue provenance checks), how do you want to decide what goes into the common procedure?"
Options: "Table of differences, you decide (Recommended)" — "I list each behavioural difference with both versions and a recommendation; you decide row by row, in batches. Differences that are purely about the host (how to ask, subagents, the page, visuals) go straight to the vendor area without asking." | "Only agreed policy goes common" — "Only behaviour you've already agreed for both editions (e.g. the RULE-12 follow-up laps) goes into common; every other difference stays in its vendor area until someone raises it." | "Newer, more-tested version wins" — "Take whichever edition has the later demo evidence; ask only where both have evidence and conflict."
Answer: "Newer, more-tested version wins"

**Q8. Root files.** Asked: "Besides common/, claude/ and codex/, the repo has root-level files: AGENTS.md, CLAUDE.md, PROPOSALS.md, docs/supporting/ (records of how the plugin was decided) and demo/ (the rough idea plus restart.py and audit.py, which read Claude transcripts). Who owns them?"
Options: "Root and docs/ count as common (Recommended)" — "Both vendors may edit the root files and docs/; each vendor writes work records only in its own docs/supporting/<work>/ folders. The demo's rough idea goes to common/; the Claude-transcript tools go to claude/. Each vendor keeps its own PROPOSALS.md, plus one in common/ for shared ideas." | "Root changes only with your approval" — "Root AGENTS.md/CLAUDE.md change only with your explicit approval; docs/supporting/ splits into common/, claude/ and codex/ subfolders with the same ownership as the code." | "Move everything into the three areas" — "Nothing left at the root except a pointer AGENTS.md/CLAUDE.md; all records and the demo move under common/, claude/ or codex/."
Answer: "Root and docs/ count as common (Recommended)"

Then: Codex committed d0b614f4; the maintainer said "Please merge"; PR #232 merged (72394282, #231 marked merged); branch `vendor-split` from that main.

### In plan mode

**Q9. Merge rule.** Asked: "None of the 26 behavioural differences between the editions' stage procedures has live-demo evidence for its new version. Claude's 6 (v1.5: checker read accounting, approval combined with the clear, denied paths in hand-ins…) and Codex's 20 (follow-up review laps, known issues needing an owner decision, approval brief, decision records, handoff at every stage end, resume/lock changes…) are tested only in source and unit tests; only the old behaviour each replaced was demoed (run 4 Claude, run 6 Codex). How should the common procedures apply 'newer, more-tested wins'?"
Options: "Newer change wins, from both sides (Recommended)" — "Three-way merge from the fork point a66aa4df: every change that isn't host-specific, from either side, goes into common. About 13 Codex changes reach the Claude edition, and 3-4 Claude changes reach Codex. Host-specific ones (one-shot, controller relay, native visuals, evidence files, archive Git wrapper, host takeover) stay in codex/. Both editions then need a demo run." | "Codex's version wins wherever they differ" — "Run 6 is the later demo, so take Codex's text wherever the editions differ; Claude's v1.5 changes go in only where Codex has nothing at that point." | "Common starts from the fork point" — "common/ holds the shared base plus Draft 8/v1.5 and the agreed RULE-12 policy only; each other Codex change stays in codex/ until it is proposed for common later under the common-change rule."
Answer (free text): "Let's go through them one by one and I will decide which one wins, make sure you explain what the rule does and the differences between each, and why one may be better over the other"

**D1. Laps.** Asked: "D1 — Review lap after a minor fix (RULE-12). CLAUDE: once no blocking finding is open, laps stop; minor findings are fixed and only the checker rechecks them, never Codex again. CODEX: if laps remain (fewer than 5 used) and the fix changed the document/code, run another review lap on it — including fixes of minor checker notes; at the limit it stays checker-only and the approval question says those edits were not re-reviewed. WHY: you raised in run 6 that fixing minor issues can introduce major problems, and agreed this policy for both editions on 2026-11-05; in run 6, 11 of 13 subjects ended 'ready with edits' with their final fixes only checker-verified. COST: more laps (time and reviewer usage)."
Options: "Codex's version (Recommended)" — "Minor fixes get another review lap while laps remain; at the limit, checker-only and disclosed. Already agreed for both editions." | "Claude's version" — "No lap after a minor fix; the checker alone verifies it. Fewer laps, but fixes are never independently re-reviewed."
Answer: "Codex's version (Recommended)"

**D2. Outcomes.** Asked: "D2 — Lap outcomes and standing decisions (RULE-12, RULE-18, RULE-33). CLAUDE: on resume it reads your 'accept as is'/'leave unfixed' decisions only from the LAST lap file; the next lap's diff starts from the previous lap file's latest commit. CODEX: appends a dated '## Outcome' to the lap file (laps used/left, follow-up review due/complete/not performed, which fixes were re-reviewed vs only checked), committed before the next step; collects your decisions from ALL lap files of that subject; diffs from the commit that ADDED the previous lap file (a later append to it otherwise hides the fix from the next review); on resume reuses a saved fix instead of redoing it. WHY: these are the four fixes your RULE-12 handoff says to keep together with D1; without them D1 can lose an earlier acceptance or review the wrong diff. COST: one extra small commit per lap."
Options: "Codex's version (Recommended)" — "Outcome section per lap, decisions from all laps, diff from the lap file's adding commit, saved fixes reused. Goes with D1." | "Claude's version" — "Last lap file only, no outcome section. Simpler, but loses earlier decisions on resume and can mis-diff once D1 adds laps."
Answer: "Codex's version (Recommended)"

**D3. Checker.** Asked: "D3 — Checker read accounting (RULE-11). CLAUDE (v1.5): a 'full' checker round is told what it must read ('Must read:') and must reply with a 'read:' line; if it skipped a required file the round is recorded incomplete and redone by a fresh checker without asking you; a second incomplete round in a row comes to you. CODEX: no such check; the checker's pass is trusted. WHY: in run 4, 10 of 11 code-check rounds made 3 or fewer tool calls, and one passed a test fake that didn't copy urlopen's signature — the rerun you asked for caught it. COST: an occasional repeat round; not yet tested live."
Options: "Claude's version (Recommended)" — "Must read / read lines; a skimmed round is redone once automatically, then asked. Catches skimming like run 4's." | "Codex's version" — "No read accounting; fewer rounds, but a checker that skims can pass work."
Answer: "Claude's version (Recommended)"

**D4. Inputs.** Asked: "D4 — What the checker reads for a code change (RULE-11, charter Draft 8). CLAUDE: a code-change checker reads the brief, the brief's inputs, the project glossary, the whole diff and every file the change touches; the AMC charter is given only for documents. CODEX (still Draft 7): the checker always gets the AMC charter; the code-change inputs are not spelled out. WHY: the charter describes AMC's process, not the project's code — in run 4 a code checker read it in 1 of 11 rounds (run 3: 0 of 21) — and touched files show what a diff alone hides. COST: none beyond reading the touched files."
Options: "Claude's version (Recommended)" — "Code checks read brief, inputs, project glossary, whole diff and touched files; charter for documents only." | "Codex's version" — "Charter always given; code-change inputs unspecified."
Answer: "Claude's version (Recommended)"

**D5. Issues.** Asked: "D5 — Known issues need an owner decision (RULE-36). CLAUDE: a builder's or writer's 'known issue:' line is appended to docs/KNOWN-ISSUES.md automatically, and a writer may add one itself; 5 fields per line. CODEX: workers report 'candidate issue:', saved to docs/supporting/issue-candidates.md; you decide each one (fix in scope / defer with a reason / stop) — even in one-shot; only a deferral adds a KNOWN-ISSUES line, with a 6th field 'decision: <path>' linking your committed answer; a script checks the link and the checker confirms your answer really is a deferral; an unresolved candidate blocks closeout and merge. WHY: run 6 put a '__Contributors__' boilerplate limitation into KNOWN-ISSUES with no answer from you. COST: one more question per limitation an agent finds; this changes RULE-36's text ('any limitation an agent finds outside its task' is currently added without asking)."
Options: "Codex's version (Recommended)" — "Agents propose candidates; only your recorded deferral makes an accepted known issue, linked to your answer; unresolved candidates block merge." | "Claude's version" — "Agent-found limitations go straight onto the list; no extra questions, but entries can exist that you never accepted."
Answer: "Codex's version (Recommended)"

**D6. Approval.** Asked: "D6 — What an approval question contains (RULE-13, RULE-2). CLAUDE: the question gives the reviewer's last verdict, the fixes after it, open notes and risk mitigations; the document itself is shown on the progress page (the claude.ai artifact, readable on a phone). CODEX: a fresh read-only writer first prepares an 'approval brief' (goals, decisions, checks, mitigations, accepted limitations, review coverage, what approval permits) that is pasted into the question; it leads with readiness, laps used of the limit and whether the last fixes were re-reviewed; it adds a 'Walk through the document' option where a writer explains sections (that answer is not approval). WHY: in run 6 you asked whether you were expected to open spec.md in another terminal — Codex has no progress page. Claude's page already shows the document; the brief would add a summary inside the question itself. COST: one extra writer per approval. Note: Claude's approval is plan mode's clear dialog (D7), which has fixed choices, so a walkthrough option can't be added there."
Options: "Brief common, walkthrough Codex (Recommended)" — "The approval brief and the readiness/laps/re-review lead go into common for both editions; the walkthrough option stays Codex-only, since Claude's dialog can't offer it." | "Codex's version, all of it" — "Brief plus walkthrough in common; the Claude edition must find a way to offer the walkthrough." | "Claude's version" — "No brief; the document is on the progress page (Codex shows it its own way)."
Answer: "Brief common, walkthrough Codex (Recommended)"

**D7. Stops.** Asked: "D7 — One question at each stop (RULE-13, RULE-27). CLAUDE (v1.5): at the spec, plan, briefs and merge stops, the approval question IS plan mode's 'clear context' dialog: work is committed and the lock released first, you approve, and the fresh context records the approval and carries on; declining with text is a change request, asked again after the fix. CODEX: asks the approval normally, acts on it and commits, then the stage ends; its PBBM controller starts the next stage in a fresh thread, so no clear is needed. WHY: in run 4 every stop asked twice (the approval, then the clear). This is about how each host ends a stage, so it is host-specific. COST: none either way for the other edition."
Options: "Per vendor (Recommended)" — "Common says: ask the approval; a host that combines it with ending the stage does so through its own 'Clear' action. Claude keeps v1.5's single dialog; Codex keeps its own." | "Claude's version in common" — "Every host must combine approval with the context change; Codex would have to emulate plan mode's dialog." | "Codex's version in common" — "Approve, then end the stage; the Claude edition goes back to asking twice at each stop."
Answer: "Per vendor (Recommended)"

**D8. Records.** Asked: "D8 — Decision records (RULE-1, RULE-18). CLAUDE: each answer is recorded word for word in the body of the commit that acts on it (or a '## User decision' section of a lap/gate file). CODEX: also writes a committed docs/supporting/decisions/<id>.md per question (question, options, answer verbatim), records unsolicited steering, and treats an earlier approval as still valid within its scope (not asked again after a context change). WHY: a commit body can't be linked to from a file; D5's known-issue lines link to these records, and a 'why' question can be answered by reading files instead of git log. COST: more small files in docs/supporting/, and RULE-22's layout gains a decisions/ folder."
Options: "Codex's version (Recommended)" — "Commit body plus a linkable decisions/<id>.md per answer; needed if D5 goes Codex's way." | "Claude's version" — "Commit bodies and User decision sections only; D5's links would point to lap/gate sections instead."
Answer: "Codex's version (Recommended)"

**D9. Handoff.** Asked: "D9 — Handoff file at every stage end (RULE-18, RULE-27). CLAUDE: docs/supporting/handoff.md is written only when a run stops mid-stage (usage stop, your stop); a finished stage passes on through plan mode's clear, whose fresh context gets the plan text, plus `amc_check status`. CODEX: writes and commits handoff.md at the end of EVERY stage — a current-state index of at most 80 lines: stage/phase, evidence, remaining work, stop reason, next command — updated by the writer that finishes the stage. WHY: Codex starts each stage in a fresh thread with nothing carried over, so the handoff is how it knows where it stands. In Claude's edition the status check already gives stage, phase and next command, so the file adds little after a clean finish. COST: one more document per stage."
Options: "Per vendor (Recommended)" — "Common defines the handoff's format and the mid-stage stop; Codex also writes it at every stage end; Claude relies on status and plan mode's clear." | "Codex's version in common" — "Both editions write the handoff at every stage end; uniform, slightly redundant for Claude." | "Claude's version in common" — "Handoff only on a mid-stage stop; Codex would need another way to carry state between threads."
Answer: "Per vendor (Recommended)"

**D10. Intake.** Asked: "D10 — When intake answers are committed (RULE-1, RULE-5, RULE-27). CLAUDE: the intake record is committed before every question (8+ commits per intake). CODEX: each answer is written to docs/supporting/intake.md straight away, and everything is committed once — at intake end, at a stop, or before a non-interview question (e.g. a blocker); if a session dies mid-intake, resume finds the uncommitted answers on disk and commits them unchanged. WHY: in run 6 you said: \"slows things down a fair amout, we should be logging the questions and answers in a md file, there;s no need to commit at the end of every question, we can commit at the end of the stage\". COST: a crash leaves answers only on disk until resume commits them. (How each host writes the record — Claude's session itself, Codex's writer task — stays per vendor.)"
Options: "Codex's version (Recommended)" — "Save each answer to the file at once, commit at the end of intake (or before a non-interview question); resume recovers uncommitted answers. As you directed in run 6." | "Claude's version" — "Commit before every question; slower, but nothing is ever uncommitted."
Answer: "Codex's version (Recommended)"

**D11. Interview.** Asked: "D11 — Interview guidance (RULE-5). CODEX adds one paragraph: keep independent constraints independent (e.g. 'free/public sources' does not mean 'no AI', 'no local CLI' or 'no history'); ask only consequential choices, but never bundle unrelated decisions into one attractive option. CLAUDE: no such guidance. WHY: run 6's scope ended up different from the earlier demo because unrelated choices were bundled into one option. COST: one paragraph in the intake procedure."
Options: "Codex's version (Recommended)" — "Add the guidance to the common intake procedure." | "Claude's version" — "Leave it out; options may bundle related choices."
Answer: "Codex's version (Recommended)"

**D12. Preflight.** Asked: "D12 — Reviewer preflight (RULE-3). CLAUDE: at the start of every run, before project setup, it checks Codex (version and login), run alone in one Bash call because anything bundled with it could get the call refused (run 4). CODEX: project and evidence setup first, then a tiny real request to the Claude reviewer before the first question; a saved preflight is reused while host, package and route are unchanged, and its record is committed. WHY: Codex's preflight is a paid model call, so it reuses it; Claude's is a free version/login check — though in run 5 a login check passed and the real reviews then failed (ENOTFOUND). The mechanics are each host's own. COST: per host."
Options: "Per vendor (Recommended)" — "Common says: verify the reviewer before the first stage's work and stop if it is missing; each host file says how and whether a result is reused." | "Codex's approach for both" — "A real tiny review request, reused while unchanged; the Claude edition would make a paid Codex call to preflight." | "Claude's approach for both" — "Version/login check at every run start; Codex would check Claude Code's version and login only."
Answer: "Per vendor (Recommended)"

**D13. Resume.** Asked: "D13 — Resume after an interrupted run (RULE-33). CLAUDE: uncommitted work in the main checkout or a brief's worktree gets one question: keep, or stash. CODEX: keep / stop / stash; it reuses committed drafts, gate rounds, laps and test results whose checked revision is unchanged; intake files kept on disk are committed unchanged as 'intake: resume' (no writer, no gate — needed by D10); a saved answer to the question that was pending counts as the answer, not a new question. WHY: 'stop' lets you leave without choosing; the intake recovery is what makes D10 safe; reuse avoids redoing paid work. COST: a longer resume section."
Options: "Codex's version (Recommended)" — "Keep/stop/stash, reuse unchanged work, intake recovery, saved pending answers honoured." | "Claude's version" — "Keep or stash only; D10's uncommitted intake answers would go through a writer and gate on resume."
Answer: "Codex's version (Recommended)"

**D14. Lock.** Asked: "D14 — Run lock (RULE-33). CLAUDE: if another run holds the lock, you are shown who and asked: take it over, or stop; the lock is labelled with the command. CODEX: take over only after you confirm the old run's workers have stopped; never release another live stage's lock; the lock is labelled '<stage> <phase>'. WHY: taking over while the old run's subagents are still writing lets two runs change the project at once, which the run lock exists to prevent. COST: one sentence in the question."
Options: "Codex's version (Recommended)" — "Takeover only after you confirm the old workers stopped; stage/phase label." | "Claude's version" — "Take over or stop, no confirmation about old workers."
Answer: "Codex's version (Recommended)"

**D15. Waves.** Asked: "D15 — Wave stop in the build stage (RULE-9, RULE-13, RULE-27). CLAUDE: with 'wave' in your stops, 'continue' commits and ends the run, so the next wave starts in a fresh context after your clear. CODEX: in ordinary chat the next wave continues in the same context; under its controller each wave runs in its own fresh thread automatically and the controller asks the wave question. WHY: how a fresh context is made is the host's own (run 6's single build context reached 244k tokens per request, 40% of the run's input, so Codex added per-wave threads). COST: per host."
Options: "Per vendor (Recommended)" — "Common says: the next wave starts after the whole wave merged, and the wave stop asks continue or stop; each host file says how the next wave gets its context." | "Claude's version in common" — "Every wave stop ends the run; Codex's controller would follow the same rule." | "Codex's version in common" — "Continue in the same context; Claude would lose the fresh context per wave."
Answer: "Per vendor (Recommended)"

**D16. Merge.** Asked: "D16 — Updating main after a phase's PR merges (RULE-10). CLAUDE: `git switch main && git pull`. CODEX: `git switch main`, `git fetch origin`, `git merge --ff-only origin/main` (through its archive wrapper), and an open archive journal blocks completion. WHY: this machine has pull.rebase=true, so if local main has diverged, `git pull` rebases it silently; --ff-only fails loudly instead. The archive wrapper is Codex's own (D21). COST: none."
Options: "Fetch + ff-only common (Recommended)" — "Both editions fetch and fast-forward only, failing loudly on divergence; the archive wrapper/journal stays Codex-only." | "Claude's version" — "git pull, whatever the user's pull settings do." | "Codex's version, all of it" — "Fetch, ff-only and the archive-journal check in common."
Answer: "Fetch + ff-only common (Recommended)"

**D17. Settings.** Asked: "D17 — The settings command (RULE-4, RULE-12, RULE-31). CLAUDE: four fixed questions in order — stops (tick several), review laps (5/3/2), risk check, design — then project setup. CODEX: shows the current settings and asks which to change, from a wider set: send-back and review limits, document caps, stops, risk check, worker models and efforts, orchestrator/reviewer, execution mode; host-only values go in its own sidecar file; commits only what changed. WHY: the charter says the lap and send-back limits (RULE-12) and every role's model (RULE-31) are user settings, but Claude's command never asks about send-backs, caps or models. Claude's is shorter and predictable. COST: one extra 'which to change' question."
Options: "Codex's version (Recommended)" — "Common: show current settings, ask which to change from the full set, commit only changes; each host file lists its own host-only values." | "Claude's version" — "Four fixed questions; the other settings stay editable only by hand in amc.json."
Answer: "Codex's version (Recommended)"

**D18. One-shot.** Asked: "D18 — One-shot mode (RULE-13, RULE-33). CODEX: after spec approval you run `amc_manage.py authorize` in your own terminal; it records a grant tied to the spec's hash, the phases you name and local merges, which turns routine stops off for those phases; approvals and merges then say 'Authorized by one-shot grant …'; a spec change, host switch or finishing expires it. CLAUDE: no such mode — setting stops to none in settings gives no routine approvals, but every stage still ends with your clear (RULE-27), because Claude can't clear its own context. WHY: Codex's controller can run stages back to back; Claude cannot. COST: per host."
Options: "Codex only (Recommended)" — "One-shot stays in codex/ and its charter addendum; the common RULE-13 keeps the stops list as the shared rule." | "Common rule, Codex implements" — "One-shot becomes a common charter rule; the Claude edition states it can't offer it (each stage still needs a clear)."
Answer: "Codex only (Recommended)"

**D19. Usage.** Asked: "D19 — Usage gate's first-batch estimate (RULE-32). This setting (default_spawn_pct) is the share of a usage window the gate assumes for each worker of a role that has no measured history yet. CLAUDE (v1.5): 0.75%, measured from runs 3-4, where 2% made 9 writers 'need' 18% and stopped run 4's briefs stage at 79% weekly although real use per spawn was 0.17-0.73% (5-hour). CODEX: still 2% — and its workers run on Codex's own usage windows, which Claude's measurement doesn't cover. COST: none; it's a default."
Options: "Per vendor (Recommended)" — "Each edition keeps its own measured default (Claude 0.75, Codex 2 until Codex measures its own); the key stays shared." | "0.75 for both" — "Codex adopts Claude's measured figure for its own workers." | "2 for both" — "Claude goes back to the old, stricter default."
Answer: "Per vendor (Recommended)"

**D20. Context.** Asked: "D20 — How much the orchestrator reads (RULE-2, RULE-19). CODEX adds explicit rules: use `status --compact`, workers return bounded reports (aim under 30 lines: changed paths, commit/check results, actionable findings), raw logs stay in evidence files, read only the error excerpt needed for the next decision. CLAUDE: only the general rule (never read whole documents, diffs or source). WHY: run 6's build orchestrator reached 244k-token requests and 40% of the run's input; run 4 used 124.7M tokens in total. COST: the check script gains a --compact status."
Options: "Codex's version (Recommended)" — "Common: compact status, bounded worker reports, logs in files, error excerpts only." | "Claude's version" — "General rule only."
Answer: "Codex's version (Recommended)"

**D21. Archives.** Asked: "D21 — Archived old solutions in the demo repo (RULE-2, RULE-20, RULE-23). CLAUDE (v1.5): every subagent's task lists the project's denied paths with 'never name these in a command, not even to exclude them' — because Claude Code's Read deny rule refuses any command that names the path (run 4: 5 refusals of 'archive'). CODEX: an `exclude_archives` setting plus a Git wrapper (amc_git.py) for merge/switch/commit/worktree-remove that sets and restores skip-worktree flags, and a `dirty` check in place of `git status` — because run 6's merges refreshed 692 archive entries and a builder had to fix the flags by hand. WHY: each solves its own host's problem with the same archive folder. COST: per host."
Options: "Per vendor (Recommended)" — "Common steps refer to the host file's 'Project files' / archive actions; Claude keeps denied paths in hand-ins, Codex keeps its wrapper and dirty check." | "Codex's wrapper in common" — "Both editions route Git through the archive wrapper and use the dirty check; Claude still needs its denied-paths line."
Answer: "Per vendor (Recommended)"

**D22. Design.** Asked: "D22 — The design step (RULE-34, RULE-5). CLAUDE: when the project has a user interface, intake offers a Claude Design artifact (default 'ask'): a designer makes it, asks gap questions, you change it there or by asking, Done saves it to docs/design/ for the spec and builders. CODEX: no offer (default 'off'); it uses designs you supply in docs/design/ and optional native image generation and browser checks with recorded evidence (its $amc:visuals command); briefs cite the selected assets. WHY: each uses its own platform's design tools. COST: per host."
Options: "Per vendor (Recommended)" — "Common: an approved design lives in docs/design/, the spec records its choices, UI briefs use it; how it is made is each host's own (Claude Design / native visuals)." | "Claude's offer in common" — "Every edition offers a design artifact at intake; Codex would need an equivalent." | "Codex's approach in common" — "No intake offer; supplied designs and optional visuals only; the Claude edition drops its Claude Design offer."
Answer: "Per vendor (Recommended)"

**D23. Save.** Asked: "D23 — Saving a design keeps the files its pages load (RULE-34). CLAUDE only (v1.5): when the designer saves the approved design to docs/design/, it also saves the CSS, images and scripts the pages load by relative path, so the saved design renders on its own. CODEX: has no designer, so nothing to compare; its visual assets follow its own visuals procedure. WHY: run 4's saved design lost the files its pages referenced. COST: none for Codex."
Options: "Claude area only (Recommended)" — "It belongs to Claude's designer agent; common only says the saved design must be complete in docs/design/." | "Common rule" — "State in common that any saved design keeps every file its pages load; each host implements it."
Answer: "Claude area only (Recommended)"
(Checked afterwards: run 4's saved boards loaded `./support.js`, which the save did not keep — `v1.5-build/plan.md` step 5, `run4-report.md`:95.)

**D24. Revision.** Asked: "D24 — Changing the spec mid-phase (RULE-16, RULE-33). CODEX: `$amc:pbbm <the change>` runs the spec stage for a goals/non-goals/phases change, then the chain carries on. CLAUDE: only `/amc:spec <the change>` does this; pbbm takes no argument. WHY: one command for the user in Codex's continuous chain; in Claude each stage ends with a clear anyway, so a separate /amc:spec costs nothing extra. COST: per host (it's how each host's commands are wired)."
Options: "Per vendor (Recommended)" — "Common: a goals/non-goals/phases change goes back through the spec stage; each host's skills say which command starts it." | "Codex's version in common" — "Both editions' pbbm accept a spec change argument."
Answer: "Per vendor (Recommended)"

**D25. Evidence.** Asked: "D25 — Temporary files and execution records (RULE-17, RULE-18). CLAUDE: scratch files (commit bodies, review prompts, snapshots) are made with mktemp in /tmp; a lap file keeps the prompt and reply plus Codex's session id. CODEX: scratch files go in an ignored project folder docs/supporting/temp/ (via amc_evidence.py), which survives a crash and is archived before cleanup; each review lap and preflight also commits a record in docs/supporting/executions/ (inputs and their hashes, failed retries included), and each lap gets a lap-<k>.meta.json naming the reviewer, model, effort and session. WHY: in run 5 you asked for a docs/supporting/temp folder ('we could even call it temp and cleqr it out after') instead of a 'dump' folder; Codex's Claude reviewer runs tool-free on a bundle of files, so the hashes are how a review is reproduced. Recording which model and effort actually reviewed is host-neutral (RULE-31). COST: more files per lap."
Options: "Temp + lap meta common (Recommended)" — "Both editions keep scratch files in the project's ignored docs/supporting/temp/ and record reviewer/model/effort per lap; the bundle execution records stay Codex-only." | "Codex's version, all of it" — "Temp folder, lap metadata and execution records with hashes in common for both editions." | "Per vendor" — "Claude keeps mktemp and its lap files as they are; Codex keeps its evidence system."
Answer: "Temp + lap meta common (Recommended)"

**D26. Switch.** Asked: "D26 — Switching a project between editions (RULE-31, RULE-33). CODEX: `amc_manage.py transition claude|codex --target-root <edition>` switches a project at a clean stage boundary: it rebinds the role models (Claude aliases ⇄ GPT ids), updates the Codex sidecar and checks the target edition's status. It already handles both directions. CLAUDE: has nothing equivalent. WHY: a shared contract is what makes switching possible; today only Codex's script does it, and after the split its paths to the Claude edition (the repo root) must change — Codex's job in its stage. COST: a common script would need Codex's helper modules moved to common too."
Options: "Codex-only for now (Recommended)" — "The transition command stays in codex/ (it works both ways); Codex updates its paths for the new layout; revisit a common version after both editions' demos." | "Common script" — "Move transition into common/ so either edition can start a switch; its Codex helper modules move with it." | "Drop switching" — "Projects stay on the edition that started them; the transition command is retired."
Answer: "Codex-only for now (Recommended)"

**E1. Reply.** Asked: "E1 — Validating the reviewer's JSON reply (RULE-12, RULE-21). CLAUDE: checks the reply's fields with isinstance, so a boolean passes as a number (in Python True is an int) and a non-list 'findings' is not caught up front. CODEX: also requires 'resolved' and 'findings' to be lists and uses an exact int check, so true/false can't pass as a finding number or line. WHY: a malformed reply should fail loudly rather than be recorded. COST: none."
Options: "Codex's version (Recommended)" — "Stricter validation in the common check script." | "Claude's version" — "Keep the looser checks."
Answer: "Codex's version (Recommended)"

**E2. Types.** Asked: "E2 — Frontmatter types the check script accepts (RULE-19, RULE-22). CODEX adds 'agents' (the project's AMC-written AGENTS.md) and 'reference' (README and source/reference documents) to the allowed document types. CLAUDE: rejects them. WHY: run 6's document check failed on AGENTS.md (type: agents, written from AMC's own template), README.md and docs/sources.md (type: reference) — AMC rejected a file it wrote itself. COST: none."
Options: "Codex's version (Recommended)" — "Accept 'agents' and 'reference' in common." | "Claude's version" — "Keep the current list; AMC's own AGENTS.md keeps failing the document check."
Answer: "Codex's version (Recommended)"

**E3. Markers.** Asked: "E3 — The AMC section in a project's AGENTS.md (RULE-35). CODEX wraps it in <!-- AMC:START --> / <!-- AMC:END --> markers so a later setup or a host switch can find and replace exactly that section; CLAUDE finds it by its '## Built with AMC' heading and appends from there. The section's wording (which plugin, how to continue) is each host's own either way. WHY: with markers, either edition can replace the other's section when a project switches host, without touching the user's own text. COST: two comment lines in the project's AGENTS.md."
Options: "Markers in both (Recommended)" — "Both editions' project AGENTS.md templates use the AMC:START/END markers; wording stays per host." | "Per vendor" — "Codex uses markers, Claude keeps its heading-based section."
Answer: "Markers in both (Recommended)"
