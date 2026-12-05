---
type: log
summary: The maintainer report on demo run 2 (project-t, AMC v1.2), written by the run session on 2026-11-03, plus the measured usage - the evidence for the v1.3 plan.
---

# AMC report: demo run 2 (project-t), 2026-11-02

Plugin at `~/Projects/amc` commit `9ab0129e` (plugin.json version 0.1.0). Default settings
(`send_backs: 2`, `review_laps: 5`, `risk_check: spec-and-plans`). Project:
`~/Projects/project-t`, branch `amc/phase-1`. The project's maintainer log is
`~/Projects/project-t/docs/supporting/amc-notes.md` (7 entries, read it on that branch:
`git -C ~/Projects/project-t show amc/phase-1:docs/supporting/amc-notes.md`).

## 1. The pre-review checker gate does not converge (main problem)

Intake and spec went fine (spec: 1 send-back, Codex ready at lap 2). The phase 1 plan stage
never reached a Codex lap:

| Document | Checker rounds | Notes per round | Repeats |
|---|---|---|---|
| `docs/phase-1/plan.md` | 5 | 2, 3, 4, 7, then pass | none |
| `docs/phase-1/risks.md` | 6 | 4, 3, 2, 3, 1, 3 | none |

Every send-back fixed its notes; each fresh checker found new ones, often in detail the
previous fix had added (e.g. the batching mitigation for the engine timeout raised "how
does the timeout reach the runner"). The plan passed only in the round where the stage
agent told its checker to raise only problems that make the plan wrong, contradictory,
incomplete or unbuildable (see section 3).

Cost of the plan stage so far: 10.1M tokens (194k output): stage agents 7.4M, writers
1.3M, checkers 1.0M, scouts 0.4M. Most of it is re-dispatching a fresh stage agent for each
user-granted "one more attempt". Claude 5-hour window 17%, weekly 61%.

Root causes, from `agents/amc-checker.md` and `reference/stage-common.md`:
- **No severity.** The checker returns `pass` or notes; any contradiction or gap is a note
  and fails the gate. Codex findings have blocking/minor, and minor never starts a lap
  (RULE-12); the checker has no equivalent.
- **No memory, no narrowing.** Each check is a fresh agent told to read the whole draft,
  "never only what changed". Codex laps narrow to earlier findings plus the fix's diff from
  lap 3; checker re-checks never do.
- **`send_backs` counts rounds, not unresolved notes**, so it runs out on new notes rather
  than on unfixed ones.
- **Risk reports invite design work.** Mitigations (batch size, timeouts, runner
  signatures) are checked against the plan line by line, so each fix opens new gaps. The
  user never approves a risk report, yet its gate can block the plan indefinitely.
- **The blocked question offers only "one more attempt" or "stop".** There is no "accept
  with open notes" option, so the user had to answer with free text.

Suggested directions (for the maintainer to judge):
1. Give checker notes a blocking/minor split; only blocking notes fail the gate.
2. After a send-back, re-check only the earlier notes plus the fix's diff, as Codex laps
   from lap 3.
3. Count `send_backs` against notes still unresolved, not rounds.
4. Lighter gate for risk reports (accuracy of claims only), or let open notes pass to the
   writer that applies mitigations.
5. Add "accept with these notes open, recorded" to the blocked question.

## 2. Spec approve line named documents that have no status

`reference/stages/spec.md` "Review and approval" step 4 says to include `docs/GLOSSARY.md`
and `docs/PROPOSALS.md` in the approval commit. The stage agent put them in its `approve:`
line, and `amc_check.py approve` failed:
`FAIL .../docs/GLOSSARY.md: type 'glossary' has no status to approve (expected one of ['brief', 'plan', 'spec'])`.
It cost one extra stage-agent dispatch to approve `docs/spec.md` alone (commits `7307d15`,
`cbb3b8c` on `main`). The procedure should say the approve line names the spec only and the
other two are staged beforehand.

## 3. Gate inputs and scope drift between agents

- The risk-check scout gets the plugin's `AGENTS.md`, but step 5 lists only the questions
  file, spec and plan as the checker's inputs, so claims taken from `AGENTS.md` go
  unchecked.
- Checker inputs and instructions varied by stage agent: one narrowed the plan checker's
  scope (the round that passed); another added the risk template and expected tool
  versions as inputs. Both were disclosed in the reports.
- Orchestrator side: the narrowing followed a "session observation" the session added to
  the stage agent's prompt (meant only for how the report described the notes). The
  session withdrew it in the next dispatch. `reference/session.md` could state that a
  dispatch carries only the user's answers and facts, never guidance on how gates run.

## 4. How the run continued

The user accepted the risk report with its 3 open notes as a recorded exception (this is a
demo run, to see what else breaks), committed as `53c77af` on `amc/phase-1`. Then:

- Applying the 2 medium mitigations passed the gate after 2 send-backs.
- Codex lap 1: 3 blocking, fixed (gate passed after 1 send-back). Lap 2: 2 blocking.
  Codex converges as designed: 3, then 2 blocking.
- The lap 2 fix hit the checker loop again: 2, 2, then 1 new note (the open one is a real
  test-that-cannot-fail problem). The user granted another attempt.
- Plan stage total: 19.6M tokens (up from 10.1M). Codex plan laps: 86k and 133k tokens.

## 5. Usage gate read a missing window as "unknown" and carried on

After the Claude 5-hour window reset (23:30 UTC), two consecutive plan stage agents
reported that `amc_check.py budget` returned
`unknown: claude_five_hour (window absent from the snapshot)` for every batch (up to about
00:30 UTC), and went on, as stage-common.md "Usage gate" allows. Over the same stretch the
session's own reads disagreed: `~/.claude/amc-usage.json` held
`five_hour.used_percentage` 7 (written 00:22:21) and 8 (00:29:47), and the session's
`budget --role stage` and `budget --role writer` both returned `ok`. Cause not
established: possibly the snapshot is briefly written without `five_hour` (the session's
status line rewrites it often), or the stage agents read it differently. Either way the
gate ran blind for those batches without the user seeing it until the report.

A third stage agent traced it, from `~/Projects/project-t`: the result is
intermittent within one agent. `budget --role checker --count 1` printed
`unknown: claude_five_hour (window absent from the snapshot)` (exit 0) on the first two
checker batches and `ok` on the third; `budget --role design_writer --count 1` printed `ok`
once and `unknown` once; `budget --codex-laps 1` printed `ok` both times. So the snapshot
file itself flips between having and lacking `rate_limits.five_hour`: likely some status
line invocations get input without that window and overwrite the file. A fix might be to
merge into the existing snapshot rather than overwrite it, keeping the last known value of
each window until its `resets_at`.

## 6. A plan can carry an exception to the approved spec, with no route to fix the spec

Codex lap 2 led the plan to state an exception to the approved spec (`spec.md:69, 86, 88`)
and to three glossary rows: after a partial failure, the latest and index pages stay stale
until the next run. The plan stage's approval question says that if the user accepts it,
"the spec and glossary need matching wording, approved before any brief is written", and
that `approve` does not make that change. Nothing in the loop routes that work: after the
plan's approval, `status` moves to the briefs stage, whose procedure does not say to apply
a pending RULE-16 change to the spec first. The session has to carry it by hand.

## 8. RULE-16 spec change: no drafting procedure, and checkers reverse each other

The session passed the pending spec/glossary change to the briefs stage agent. It treated
it as a RULE-16 change needing approval (6 lines/rows: `spec.md:69, 86, 88` and three
glossary rows). No procedure says where such a proposal is drafted before approval, so the
writers edited scratch copies; the proposal is committed as
`docs/supporting/rule16-phase-1-proposal.diff` (`c8833e5`). The gate ran 3 checkers, with
2, 2 and 5 notes, and 2 of the third checker's 5 notes **reverse** earlier checkers: one
restores the word "earlier" that check 1 had removed, and one removes a clause check 2 had
added. With no memory between checkers (section 1), they can contradict each other, and
the user is asked to arbitrate wording on a 6-line change.

The user-granted fourth attempt fixed all 5 notes; check 4 raised 2 new ones, one on
citation text ("approved by the user 2026-11-03") that every earlier proposal carried and
no earlier checker flagged (`bee2cf1`). Also: the third checker's notes were not saved word
for word, so the next writer got them only as the user's question summarised them. Checker
notes from a failed gate should be committed verbatim, as Codex lap files are.

## 9. Design step (RULE-34): inputs too narrow, no way to revise

- The designer is given only the plan's User interface section, which leans on the plan's
  Approach section, so it left the index link labels, date/time format, time zone and page
  titles as placeholders and picked its own styling (`627c0f4`).
- The user answered the Done/Skip question with a change ("Id like this in dark mode").
  The Design step has no way to act on a change request; the stage agent invented a
  "revise" task for a fresh designer (`9007a56`). It then had to ask whether the pages are
  always dark or follow the system setting, because that changes the plan's styling
  default (`plan.md:72`). The procedures don't say whether a design that departs from the
  plan's defaults is a RULE-16 change.
- Every user reply to the design question that isn't Done or Skip costs a full stage-agent
  dispatch.
- On save, the designer wrote the design's 4 content files to
  `docs/phase-1/design/project/` and left out 21 files belonging to the Design type's
  editor (about 7 MB), which departs from its definition (`cf3278e`).

## 10. Briefs gate: same loop, per brief

9 briefs drafted; 6 passed the first check; engine-call, feed-fetch and pages took 2
send-backs each; pages still failed, with a different note each round (an empty-group
test, then os-call/injection detail on text the fix had not touched, then a wrong line
citation the fix itself added). The stage agent also fed every writer and checker the
plan's table as `plan.md:215-223` when it is at 213-221 (the row text was right). The usage
gate printed `unknown` 5 more times in this one stage agent (`budget --role writer --count
1|3`, `--role checker --count 3`), while `writer 9` and `checker 9` returned `ok`.

Outcome: the user had the pages brief's fourth note (a real gap: empty digest keeps the
skipped-sources footer) fixed and its checker round skipped (`94742c9`). Codex then
reviewed all 9 briefs: lap 1 not ready (2 blocking: an untested offline `http_get`, an
untested `run_cli` success case), lap 2 not ready (1 still open), lap 3 ready; approved
after review (`cb0cc7c`). Codex again converged; and its findings were about real test
gaps, not wording. The stage agent logged that the procedures don't say whether the
`send_backs` budget restarts for a gate after a Codex fix (it treated it as fresh).
Briefs stage cost: 21.3M tokens (275k output).

## 11. Build stage: worked, with four process gaps

All 9 briefs passed their gate and Codex review and merged into `amc/phase-1` (head
`a3867ba`): 136 tests, ruff, ruff format and mypy pass per the stage report. Codex took 1
lap per brief except seen-items-record (2 laps; 1 blocking finding, a record missing its
`seen` key was accepted). 8 minor findings fixed, none left. The checker loop was mild
here: seen-items-record used both send-backs (the second checker again raised a new note).
Gaps found:
- **Empty builder reports.** The wave 1 builder and the first seen-items-record builder
  handed back only the word "placeholder", so the stage agent could not tell how
  `uv lock`/`uv sync` ran. The plan's mitigation said that install runs outside the sandbox
  "with your permission"; the user was never asked, and `--frozen` runs worked in the
  sandbox anyway. Builder reports need a required shape the stage agent can check.
- **Directory entries in a brief's files list.** `amc_check.py diff` matches with fnmatch,
  so `tests/samples/fetch/` never matches its files; fixed by a RULE-16 correction to globs
  (`f152d42`). Either the brief template should require globs or the diff check should
  accept directories.
- **Stage-agent extra instructions can contradict a brief.** The stage agent told wave 1-2
  builders never to run the real `claude`/`codex` (safe), which stopped the engine-call
  builder from confirming the headless flags with `--help` as its brief asked; the stage
  agent checked them itself instead.
- **Usage gate `unknown`** 3 more times (builder 1, checker 3, checker 1).

## 12. Merge stage: closeout gate loops; citations drift; decisions not recorded

- The closeout (118 lines) failed its gate after 2 send-backs: 3 checkers, 5, 4 and 1
  notes, none repeated (`8422044`). Same loop as section 1.
- **Line-number citations drift.** The briefs stage added a `design:` line to the approved
  plan's frontmatter (`627c0f4`), moving the plan's spec exception from `plan.md:48-51` to
  49-52. The approved spec cites `plan.md:48-51` in three places and nothing corrected
  them. Any edit to an approved document can silently break line citations in others;
  citing section headings or anchors, or a check that re-validates citations, would avoid it.
- **User decisions live only in the session's prompts and commit bodies.** The plan's
  approval commit (`118619e`, made by `amc_check.py approve`) has an empty body, so the
  terms the user approved (the exception, defaults, mitigations) are recorded nowhere in
  the repo; the closeout writer had to attribute them to the session's account.
  `approve` could take the question and answer and write them into the commit body.
- **A `pr` merge publishes local `main`'s unpushed commits** (here 8, from intake Q20 and
  the spec stage) as part of the phase PR, which the procedures don't mention.

## 7. Plan stage end state

The plan passed: Codex lap 3 resolved both lap 2 findings and raised 1 new blocking one,
and lap 4 was ready with nothing open (4 of 5 laps). Checker rounds after laps 2 and 3:
2, 2, 1, 1, then pass; 1 send-back after lap 3 on text the fix had not touched. Final plan:
220 lines, 9 briefs in 4 waves.

## Usage, measured 2026-11-03

`python3 scripts/amc_check.py usage --root ~/Projects/project-t`, whole output except the
Codex rows, which are the lap sessions listed in each lap file:

```
window: 2026-11-02T19:24:46+00:00 to 2026-11-03T04:49:26+00:00

stage           role      model                            calls         input   cache_write    cache_read        output         total
briefs phase 1  checker   claude-sonnet-5-5                   81           172       884,585     1,420,552        60,383     2,365,692
briefs phase 1  designer  claude-opus-5-5                     25            50       117,985     1,144,172        17,151     1,279,358
briefs phase 1  stage     claude-opus-5-5                    250           642       745,251    19,551,311       157,537    20,454,741
briefs phase 1  writer    claude-opus-5-5                     20            40        87,873       301,436        25,204       414,553
briefs phase 1  writer    claude-sonnet-5-5                   82           164       489,667     1,095,017        58,046     1,642,894
build phase 1   builder   claude-opus-5-5                     67           134       202,429     2,466,326        68,146     2,737,035
build phase 1   builder   claude-sonnet-5-5                   64           128       173,122       719,915        41,119       934,284
build phase 1   checker   claude-sonnet-5-5                   59           124       382,426       665,500        19,232     1,067,282
build phase 1   stage     claude-opus-5-5                    107           252       187,642    14,024,679        68,731    14,281,304
merge phase 1   checker   claude-sonnet-5-5                   44            88       228,805     1,600,184        40,248     1,869,325
merge phase 1   stage     claude-opus-5-5                     90           212       270,038     5,550,350        54,575     5,875,175
merge phase 1   writer    claude-sonnet-5-5                   25            50       143,240       657,801        19,189       820,280
plan phase 1    checker   claude-sonnet-5-5                   71           142       750,791     1,053,756       104,075     1,908,764
plan phase 1    scout     claude-sonnet-5-5                   24            48       112,999       300,908        16,709       430,664
plan phase 1    stage     claude-opus-5-5                    254           620       665,845    17,910,462       141,592    18,718,519
plan phase 1    writer    claude-opus-5-5                    112           224       569,406     2,793,907       171,953     3,535,490
session         session   claude-opus-5-5                    215           496       299,200    39,321,918       160,915    39,782,529
spec            checker   claude-sonnet-5-5                   23            48       171,050       259,279        17,899       448,276
spec            scout     claude-sonnet-5-5                   12            24        44,159       122,391         7,264       173,838
spec            stage     claude-opus-5-5                     64           160       163,588     4,554,464        29,048     4,747,260
spec            writer    claude-opus-5-5                     23            46        91,395       399,514        23,710       514,665

total           builder                                      131           262       375,551     3,186,241       109,265     3,671,319
total           checker                                      278           574     2,417,657     4,999,271       241,837     7,659,339
total           designer                                      25            50       117,985     1,144,172        17,151     1,279,358
total           scout                                         36            72       157,158       423,299        23,973       604,502
total           session                                      215           496       299,200    39,321,918       160,915    39,782,529
total           stage                                        765         1,886     2,032,364    61,591,266       451,483    64,076,999
total           writer                                       262           524     1,381,581     5,247,675       298,102     6,927,882
TOTAL                                                      1,712         3,864     6,781,496   115,913,842     1,302,726   124,001,928

```
