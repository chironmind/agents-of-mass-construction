---
type: plan
summary: Build plan for the AMC Claude Code plugin v1, from CHARTER.md, under RULE-25.
status: approved
---

# AMC v1 build plan

## Context

The repo was purged to `CHARTER.md`, `GLOSSARY.md` and `docs/supporting/charter-review/`
(five Codex laps, lap 5 "ready"). This plan builds the AMC Claude Code plugin v1 from that
charter. RULE-25: built with ordinary plan mode plus a Codex review of this plan (≤2 laps,
RULE-12), not with its own stages. The design interview below settled what the charter
leaves open. Outcome: a locally loaded plugin (`claude --plugin-dir ~/Projects/amc`) that
takes the demo project from a rough idea to a working app (done-criteria 1–3).

## Decisions (interview record at the end)

| # | Decision |
|---|---|
| P1 | One v1 plan. All six stages are built first, then the demo runs end to end. |
| P2 | The demo starts in a fresh repo. `~/Projects/project-t` is purged when the demo is built (confirm first: no backups). |
| P3 | Codex reviews this plan before the user approves it. |
| Q1 | One skill per stage: `/amc:intake`, `/amc:spec`, `/amc:plan`, `/amc:briefs`, `/amc:build`, `/amc:merge`. |
| Q2 | The orchestrator appends each intake Q&A to the record as soon as it is answered (a transcript, not a drafted document). |
| Q3 | Intake is fully adaptive: the orchestrator picks every question and stops when it judges the spec can be written. Because of Q8, it must always ask the merge style. |
| Q4 | Codex replies in JSON via `codex exec --output-schema`. A stdlib script validates the reply and renders it. |
| Q5 | Each lap commits the prompt and the rendered reply. The full exec log is not committed. |
| Q6 | Limits: plugin `defaults.json`, overridden by an optional, committed `amc.json` at the project root. |
| Q7 | Every written document has frontmatter: `type`, a one-line `summary`, `phase`/`wave` where they apply, and `status` on the spec, plans (draft, approved) and briefs (draft, approved, merged). Purpose: an agent decides relevance from the frontmatter alone (RULE-2). |
| Q8 | The merge style (local `git merge --no-ff` or a GitHub PR) is asked at intake. It is recorded in the spec frontmatter as `merge: local|pr`. |

## Plugin layout (repo root = plugin root)

```
.claude-plugin/plugin.json   name "amc"
defaults.json                send_backs 2, review_laps 2, caps 400/300/150/200, models, efforts
PARKED.md                    RULE-24, the plugin's own parked list
reference/orchestrator.md    shared procedures, each step citing its RULE id
skills/<stage>/SKILL.md      intake, spec, plan, briefs, build, merge
agents/amc-writer.md         drafts one document (Read/Write/Edit/Glob/Grep; no Bash)
agents/amc-builder.md        implements one brief (adds Bash; isolation: worktree)
templates/                   intake, spec, glossary, plan, brief, summary,
                             review-document, review-briefs, review-change
schemas/review.schema.json   Codex reply shape
scripts/amc_check.py         stdlib-only checks (RULE-21)
tests/test_amc_check.py      unittest
```

Every file in `skills/`, `agents/`, `reference/` and `templates/` cites the RULE ids it
serves (charter preamble). A unittest checks that each cited id exists in `CHARTER.md`.
Skills set `disable-model-invocation: true`, so stages run only when the user invokes them.
`${CLAUDE_PLUGIN_ROOT}` is substituted only in skill and agent text. It is not substituted
in files read later, and it is not an environment variable in Bash. So each `SKILL.md`
opens with `Plugin root: ${CLAUDE_PLUGIN_ROOT}`, and `reference/orchestrator.md` writes
`<plugin-root>`, which the orchestrator replaces with that resolved absolute path before
running any command. Agents get absolute paths in their task prompt.

## Frontmatter (Q7)

The parser is a strict, stdlib-only subset: `key: value` and `key: [a, b]` only.
- All documents: `type` (intake | spec | glossary | plan | brief | summary | review) and
  `summary`.
- spec: `status`, `phases: [...]`, `checks: [...]` (the commands of RULE-6), `merge`.
  `/amc:build` and `/amc:merge` read these fields without opening the body.
- plan: `phase`, `status`. summary: `phase`. review: `phase` (when per phase), `lap`,
  `verdict`.
- brief (RULE-8): `phase`, `wave`, `model` (an Agent-tool alias: sonnet | opus | haiku |
  fable), `effort` (low…max), `depends_on`, `files` (paths or fnmatch globs), `test`,
  `status`.

## `scripts/amc_check.py` (RULE-21: only checks that must give the same answer every time)

- `frontmatter <file>…`: required fields per `type`, valid enum values.
- `caps <docs-dir>`: line counts against the caps for each `type`, after `amc.json` overrides
  (RULE-19).
- `diff <brief> --base <phase-branch>`: `git diff --name-only base...HEAD` must stay within
  the brief's `files`.
- `review <reply.json> --prompt <f> --out <lap.md> …`: validates the reply against the
  schema (findings: severity BLOCKING|MINOR, file, line|null, problem, fix; resolved items
  on later laps; verdict ready | ready with edits | not ready). It writes the lap file:
  frontmatter, the prompt verbatim, and the reply rendered to Markdown without loss. It
  prints the blocking and minor counts.

## Shared procedures (`reference/orchestrator.md`), read at the start of every stage

- **Codex preflight (RULE-3):** `codex --version` and `codex login status`. On failure, stop
  and say so. Intake runs it first, before the user invests any answers.
- **Pre-review gate (RULE-9, 11):** for a document: `amc_check.py frontmatter` and `caps`,
  plus a whole read against itself, the charter, the plugin glossary and the project
  glossary. For a change: the brief's `test`, the spec's `checks`, `amc_check.py diff`, plus
  a whole read. The gate runs again in full after **every** revision: a send-back, a fix
  for a review finding, or a fix the user picked after the last lap. Nothing goes to review
  or merge without passing it.
- **Send-back (RULE-11, as amended in step 0):** if the gate fails, return the work to a
  fresh subagent with notes, up to `send_backs` times. After that the work never goes to
  review. It goes to the user as a blocker, with what failed and what each attempt
  changed. The user chooses one more attempt or stop.
- **Codex lap (RULE-12, 17, 18):** fill a review template and run
  `codex exec -s read-only -C <dir> --output-schema <plugin-root>/schemas/review.schema.json -o <tmp>.json - < prompt`
  (the user's own Codex model and effort config applies). Then run `amc_check.py review`,
  which writes `docs/supporting/reviews/<subject>/lap-N.md`. Blocking findings → fix
  through a fresh subagent, pre-review gate, next lap. When `review_laps` is reached, each
  open blocking finding → one plain question: accept, apply the proposed fix, or one more
  lap. Minor findings stay in the lap file for the summary. Every prompt asks Codex to
  check for secrets.
- **Asking the user (RULE-13):** use AskUserQuestion, one plain question, and only at the
  listed points.
- **Commits (RULE-15):** `<brief path>: …` for brief work. Otherwise
  `<stage>[ phase N]: …`. An approval commit says `approved by user`.
- **Changes (RULE-16):** a small correction is noted for the summary. Any other change →
  one plain question, recorded for the summary. Neither of those two starts a new lap.
  A change to goals, non-goals or phases goes back through `/amc:spec`, with its Codex
  review and the user's approval.
- **User-requested edits before approval (interpretation, see below):** a fresh writer gets
  the user's notes, the orchestrator does a whole read, and the document goes back to the
  user without a new lap unless the user asks for one.
- **Glossary (RULE-14)** and **supporting folder (RULE-23)** rules are restated for every
  subagent. Agents may add to `PARKED.md` (RULE-24).

## Stage skills

1. **intake (RULE-5):** needs a git repo; if there is none, ask the user (RULE-20). Codex
   preflight. Create `docs/supporting/intake.md` with frontmatter. Ask one AskUserQuestion
   at a time, each with options. Append each Q&A, numbered Qn, right after it's answered,
   replacing any secret with `[SECRET:<name>]`. The questions are adaptive, and the merge
   style is always asked. Commit `intake: record`.
2. **spec (RULE-6):** amc-writer drafts `docs/spec.md` and `docs/GLOSSARY.md` from the
   templates and the intake record. Each decision cites its Qn. Then the frontmatter and
   caps checks, the whole read, the Codex laps and the user's approval. Set
   `status: approved` and commit `spec: approved by user`. The spec review laps feed phase
   1's summary (RULE-10).
3. **plan (RULE-7):** a phase is complete once `docs/phase-N/summary.md` is on main (it
   arrives with the phase merge). The active phase is the first phase in `phases` that
   isn't complete. If the active phase already has an approved plan, the skill stops and
   names the active phase's next stage instead. Otherwise it creates `amc/phase-N` from
   main. amc-writer drafts `docs/phase-N/plan.md`,
   ending in a table with wave, title and files. Then the checks, laps and approval, and
   commit on the phase branch.
4. **briefs (RULE-8):** one amc-writer per table row, run in parallel, writes
   `docs/phase-N/wave-M/<slug>.md` with `status: draft`. Checks and send-backs per brief.
   Codex reviews the set together: each lap covers every brief, up to `review_laps`. The
   user approves from the plan's table. Set
   `approved` and commit.
5. **build (RULE-9):** wave by wave. A brief runs once all its `depends_on` have merged, and
   ready briefs run in parallel. Each runs as an amc-builder with the brief's `model` and
   `effort`, in its own worktree off the phase branch. The builder commits with the brief
   path. The orchestrator then runs, in the worktree, the brief's `test`, the spec's
   `checks`, `amc_check.py diff` and a whole read, with send-backs, then the Codex change
   laps. With no open blocking finding: `git merge --no-ff` into the phase branch, set the
   brief to `merged`, remove the worktree. The next wave starts when the whole wave has
   merged.
6. **merge (RULE-10):** needs every brief merged. amc-writer drafts
   `docs/phase-N/summary.md` from the briefs, the phase's lap files (plus the spec laps for
   phase 1), the RULE-16 changes and any extra laps with their reasons. Caps check. Run the
   `checks` on the phase branch. A failure becomes a fix brief added to the plan under
   RULE-16 and built under RULE-9. Once it merges, `/amc:merge` starts over: the summary is
   redrafted to include the fix brief, and the checks run again. The user is asked to
   approve only after the checks pass. The merge follows the spec's `merge` style: `local`
   is `git merge --no-ff` with the commit `merge phase N: approved by user`; `pr` opens a
   PR with `gh`, merges it after approval, then pulls main.

## Build order (branch `v1-build`, one commit per step; commit and push only when the user says)

0. Charter amendment, in its own commit marked as a maintainer change (user decision after
   lap 2). RULE-11's last sentence becomes: "After that, it never goes to review: it goes
   to the user as a blocker, with what failed and what each attempt changed, and the user
   chooses one more attempt or to stop." The header becomes "Draft 2, 2026-11-01".
1. Skeleton: `plugin.json`, `defaults.json`, `PARKED.md`. `GLOSSARY.md` gains `frontmatter`
   and `settings file`, and `status` is widened to spec and plans (Q7). The approved plan
   and its review laps go to `docs/supporting/v1-build/`.
2. `amc_check.py`, the schema and the tests. One real `codex exec --output-schema` call on a
   toy file, to prove Codex accepts the schema.
3. Templates, `reference/orchestrator.md` and both agents.
4. The intake and spec skills.
5. The plan and briefs skills.
6. The build skill. First, confirm with one test spawn which base and branch
   `isolation: worktree` uses. If it isn't the current HEAD (the phase branch), the
   orchestrator creates the worktree with `git worktree add` from the phase branch instead.
7. The merge skill.
8. The demo: confirm the project-t purge, create a fresh repo, run all six stages, then
   check done-criteria 1–3.

## Interpretations for review

- The intake record is a transcript appended by the orchestrator, not a document under
  RULE-2 (Q2).
- `PARKED.md` is the plugin's own list. Projects don't get one, because RULE-24 is about
  the plugin.
- Plans, briefs and summaries are committed on the phase branch. Intake and the spec go on
  main.
- The phase summary isn't Codex-reviewed, because RULE-10 doesn't say it is.
- `CHARTER.md` gets no frontmatter unless the maintainer adds it; only the maintainer
  changes the charter.

## Verification

- `python3 -m unittest discover -s tests` after every step.
- `claude plugin validate ~/Projects/amc` after every step. After steps 4–7, check that
  `claude --plugin-dir ~/Projects/amc` lists the skills added so far. After step 7, all six
  must be listed.
- Step 2's real Codex schema call. Step 6's worktree-base spawn.
- End to end: step 8, the demo through every stage, then done-criteria 1–3. Criterion 2 is
  a fresh session with no memory answering your unannounced "why" question.

## Interview record (2026-11-01, word for word)

**Before plan mode**
- Q: "Under RULE-25, AMC v1 is built with Claude Code plan mode plus a Codex review of the
  plan. What order should the build follow?" Options: One plan, stage by stage / One plan,
  demo at the end / A plan per increment. A: "One plan, demo at the end"
- Q: "~/Projects/project-t already exists. It's a one-file AI news script (digest.py,
  feeds.toml), not a git repo. Per RULE-26, the demo is an AI news reader in its own
  repository that goes 'from a rough idea' through intake. How does project-t relate to
  it?" A: "We'll purge project-t when the time comes to build the demo"
- Q: "When should Codex review the v1 plan, before or after you approve it?" A: "Codex
  first, then you (Recommended)"
- User: "Are you immediately planning? No intake session or were those 3 questions your
  intake ?" Q: "…How should we settle them before the v1 plan is written?" A: "Interview me
  now (Recommended)"

**Design interview**
- Q1 "How should the user drive AMC's six stages (intake, spec, plan, briefs, build,
  summary and merge)?" A: "One skill per stage (Recommended)"
- Q2 "RULE-5 says the intake record is word for word, with secrets replaced first. RULE-2
  says subagents write each document. Who writes the intake record?" A: "Orchestrator
  appends (Recommended)"
- Q3 "What does /amc:intake ask, and when does it stop? The spec needs goals, non-goals,
  constraints, phases, checks (test, lint and type commands) and decisions (RULE-6)."
  A: "Fully adaptive"
- Q4 "In what form does Codex return each review lap? RULE-21 names 'validating Codex's
  verdict' as a script's job." A: "JSON via --output-schema (Recommended)"
- Q5 "RULE-18 keeps raw review exchanges in docs/supporting/. RULE-17 keeps keys and tokens
  out of logs. The charter-review run logs had to be scrubbed of the home path and Codex
  session ids afterwards (commit 885c4e92). What does each review lap commit?" A: "Prompt +
  reply only (Recommended)"
- Q6 "RULE-12 and RULE-11 make the lap and send-back limits user-changeable, RULE-19 sets
  the length caps, and done-criterion 3 requires that 'no limit's setting was raised'.
  Where do these settings live?" A: "Committed project file (Recommended)"
- Q7 "The charter gives only briefs a status (draft, approved, merged). How is your
  approval of the spec, a plan and a phase merge recorded so it stays queryable?"
  A: "Everything document written needs front matter, the reason being that we don't want
  AI agents reading the entire markdown to determine whether or not it should read it,
  having front matter means it doesn't need to read the entire document to know whether or
  not it is relevant. If itbis relevant it can read the entire document, otherwise I skips
  the document without burning tokens and bloating it's context for no reason"
- Q7 follow-up "You said every written document gets frontmatter so agents can skip
  irrelevant ones without reading them whole. What fields go in it? (The brief's own RULE-8
  fields are kept in every case.)" A: "type, summary, phase, status (Recommended)"
- Q8 "RULE-10 ends each phase with your approval to merge the phase branch into main. How
  does /amc:merge do the merge once you approve?" A: "Ask per project at intake"

## Codex review of this plan

Laps are run from a scratch folder and committed to `docs/supporting/v1-build/review/` as
prompt + reply (Q5), with the scratch path replaced by `<review-dir>`, as in the charter
records.
- **Lap 1: "not ready", 6 blocking findings, all accepted.** (1) RULE-16's no-new-lap
  exemption covered goal/phase changes; (2) the next-phase rule could skip an unfinished
  phase; (3) checks weren't repeated after revisions; (4) the merge-failure path didn't
  loop back; (5) `${CLAUDE_PLUGIN_ROOT}` was used in a file where it isn't substituted;
  (6) step-1 verification checked for skills that don't exist yet. All five interpretations
  were judged consistent with the charter.
- **Lap 2 (final): "not ready".** All six lap-1 findings were RESOLVED. One new blocking
  finding: after the send-backs were used up, failing work could still reach review,
  against RULE-9. Under RULE-12 it went to the user, who chose to fix it: unready work
  never goes to review, and RULE-11 is amended (step 0). No third lap.

**Open-finding decision (word for word)**
- Q: "Codex lap 2 (the last default lap) left one blocking finding open. …What should
  happen?" A: "I thought I had changed that, unless we're talking about different things,
  but once the budget is elapsed, it should never go to review, it should go to the user
  explaining what was caught, how it was fixed and they should decide whether another lap
  is needed or not"
- Q: "…Which choices does that report give you?" A: "I'm confused with what you're saying,
  please be more concise and precise. What is it currently doing, what does codex suggest
  we should be doing, what do you think we should be doing?" Q: "…Should RULE-11 be
  amended to match your answer?" A: "[No preference]"
- Q: "After 2 failed fix attempts (RULE-11), the work goes to you and never to Codex. You
  see what failed and what each attempt changed. Which choices should you have, and should
  RULE-11 in CHARTER.md be amended to say this?" A: "One more attempt or stop; amend
  (Recommended)"

## Build notes

- **Step 6, 2026-11-01.** A test spawn using the Agent tool's `isolation: worktree` started
  from `main` (`885c4e92`), not from the current branch (`v1-build`). As step 6 provides,
  `/amc:build` therefore creates each worktree itself with `git worktree add` from the
  phase branch, and `amc-builder` has no `isolation` field. Send-backs and review fixes now
  continue in the same worktree.
- Worktrees live under `.git/amc-worktrees/`, so the project's `git status` stays clean.
  Brief branches are named `amc/brief/phase-<N>/<slug>`, because git refuses
  `amc/phase-<N>/<slug>` while the branch `amc/phase-<N>` exists. Both were tested in a
  throwaway repo.
- A session with the plugin loaded lists the agents as `amc:amc-writer` and
  `amc:amc-builder`, so the skills use those names.
