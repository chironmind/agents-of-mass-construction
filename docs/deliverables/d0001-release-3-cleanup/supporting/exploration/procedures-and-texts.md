---
type: log
summary: Audit of AMC's procedure texts for release 3 (main 39b859f0) - reading weight, lines per premise, slop, the outside review checked, barriers, a floor estimate, intake/setup. Read-only.
---

> Written during intake on 2026-11-22, before the owner's answers. Where it differs from `../intake.md`, the intake record decides.

# Procedure texts: weight, premises, slop, barriers

Scope: `common/reference/**`, `host-claude.md`, `claude/agents/*`, `claude/skills/*`, `common/templates/*`,
the two project templates, both `defaults.json`: 2,853 lines (progress.html's 655 not counted).
**V** = verified (read or searched), **I** = inferred. T<n> = pass-2-texts, M1 = pass-1; each T cited was re-checked at HEAD.

## 1. Reading weight

Every command reads its SKILL file, `session.md` 247 and `host-claude.md` 377 (used by section; in practice
read whole). Glossaries = common 73 + claude 15 + the project's. Counts **V** (wc).

| Command | Adds | Lines |
|---|---|---|
| intake | intake.md 103, readiness → "The project's policy" 25, common glossary 73 | 846; first setup adds progress.html 655 (read whole to publish) and project templates 53 = 1,554 |
| spec / plan | stage-common 566, stage file 67/78, readiness 170 (triage needs all), glossaries 88, risk-questions frontmatter 7, review template ~60 | 1,605 / 1,606 |
| briefs / build | the same with briefs.md 68 / build.md 94 and their review template, no risk check | 1,590 / 1,612 |
| merge | stage-common, merge.md 114, readiness (gate triage), glossaries; no lap | 1,575 |
| pbbm | 15 + the stage it runs, one fresh context per stage (and per wave at a wave stop) | ~1,600 per context, ≥6,400 a phase |
| settings | settings.md 82; it does not run session → "Setup" | 719 (+53 if it writes the guide files) |

| Role | Agent file | Fixed text the hand-in adds | Project text it adds |
|---|---|---|---|
| writer | 63 | template 7-30, plugin glossaries 88 | inputs (spec ≤400, plan ≤300, brief ≤150, intake record), PROPOSALS; closeout: all lap and gate records, candidates, known issues, provenance, `git log` |
| builder | 69 | none | brief ≤150, touched files, spec checks |
| checker full, document | 83 | charter 386 + addendum 51, glossaries 88 | draft and inputs |
| checker full, change / recheck | 83 | none | brief, inputs, full diff, touched files / notes and diff |
| scout | 29 | questions 38, template 20, glossaries 88, whole `claude/AGENTS.md` 313 (T30, still true **V**) | spec, plan |
| designer | 51 | none | intake record |
| reviewer (Codex) | none | filled template ~45 | document, inputs, glossary |

## 2. Cost by premise (lines; section sizes **V**, sentence-to-premise attribution **I**)

a policy, triage, deferral, provenance · b several deliverables · c reviewer continuity, fallback · d usage
gate and token attribution · e progress page · f clear and plan-mode approval · g design · h risk check · i core.

| File (total) | a | b | c | d | e | f | g | h | i |
|---|---|---|---|---|---|---|---|---|---|
| session.md (247) | 54 | 20 | 1 | 7 | 19 | 11 | 1 | 0 | 134 |
| stage-common.md (566) | 77 | 0 | 18 | 17 | 22 | 10 | 3 | 42 | 377 |
| readiness.md (170) | 140 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 30 |
| settings.md (82) | 0 | 6 | 5 | 1 | 2 | 0 | 3 | 2 | 63 |
| risk-questions.md (38) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 38 | 0 |
| intake.md (103) | 8 | 21 | 0 | 2 | 2 | 0 | 11 | 0 | 59 |
| spec, plan, briefs (213) | 7 | 4 | 0 | 1 | 0 | 0 | 21 | 6 | 174 |
| build, merge (208) | 33 | 0 | 0 | 1 | 1 | 8 | 0 | 1 | 164 |
| host-claude.md (377) | 0 | 34 | 8 | 32 | 34 | 143 | 45 | 5 | 76 |
| agents (295) | 28 | 0 | 0 | 0 | 0 | 0 | 51 | 29 | 187 |
| skills (124) | 0 | 8 | 0 | 0 | 0 | 1 | 0 | 0 | 115 |
| templates (356 + 53) | 49 | 4 | 12 | 0 | 0 | 1 | 6 | 20 | 317 |
| defaults (21) | 0 | 0 | 1 | 2 | 0 | 0 | 1 | 1 | 16 |
| **Total (2,853)** | **396** | **97** | **45** | **63** | **80** | **174** | **142** | **144** | **1,712** |

Big pieces: (a) session → "Adoption check" 35, readiness.md, stage-common → "Review lap" 4-8 ~28, "Known issues" ~22; (f) host → "Clear" 86, "An approval with the clear" 38; (b) host → "Deliverable boundary" 21, intake steps 3-4 19; (c) stage-common → "Review lap" opening 12, step 1 5, templates 4 ×3.
About 25 lines of (i) are Codex- or maintainer-only (T20, T21, T27, T31) and go under any premise.

## 3. Slop

**No named incident** (introducing commit by `git log -S` **V**; "no incident" **I**):
- ea4325b6, 2026-11-15, "prepare repeated Codex deliverables": intake → "Before the first question" step 3
  (Resume / Revise current scope / Stop) and step 4's recovery, withdrawal and lock sentences; session →
  "The loop" 5 "Completion is not a permanent project lockout"; spec.md preamble and spec SKILL (revising a
  completed delivery). `deliverable-start` first ran today; recover never has.
- 306ae7fa, 2026-11-19 (T28): session → "Adoption check" 1 (recover an uncommitted policy file) and 3 (copy
  from the highest-numbered phase branch); merge → "Merge" (review-policy.md bytes differ: stop).
- 120df9ba, 2026-11-19: stage-common → "Review lap" 6 "A material release-risk decision that remains before the limit…".
- stage-common → "Review lap" opening (continuation) and step 1 (fallback): this host has neither (host →
  "Review lap": "Every lap is a fresh session", "No fallback reviewer"; T16, T18).
- host → "Clear" `Deliverable:` scope check; session → "Setup" "A changed index or mismatch against main stops mutation".
- stage-common → "Known issues", build → "Waves" 3: "older `known issue:` line too" (T12; no agent emits it).
- Counter-examples that name theirs: session → "Setup" 3 ("the vendor split, 2026-11-06"); designer →
  "save" (run 2, run 4); host → "Design" 6 ("plan lap 1, finding 5").

**Contradictions** (**V**):
1. RULE-36 heading "A minor finding is fixed or recorded as a known issue, at the agent's discretion" against
   stage-common → "Review lap" 7 "No automatic minor-fix dispatch … The owner alone schedules deferred work"
   and readiness → "Classify and record" "Record and defer … no fixer"; both against the owner's 2026-11-21 words (M1).
2. settings → "The questions": "two to four options", yet "Which to change" lists five ticks; one is the
   review fallback that host → "Review lap" says does not exist (T1).
3. settings → stops: "with none ticked, a phase runs through" against host → "Clear": every stage ends in a dialog.
4. session.md preamble "never reads whole documents, full diffs or source files" against host → "Progress
   page" → Publish "read the scratch copy whole" (655 lines of HTML).
5. intake step 4 "release this session's idle stage lock first and reacquire after success": the lock is
   taken only in session → "The loop" 4 and host → "Clear", never in intake. Dead; intake holds no lock.
6. stage-common → "Asking the user" 5 "At a wave stop: once … the stage has finished, the run ends" against
   build → "Waves"; stage-common → "Approval" "At a wave stop" bullet is never reached (T4).
7. session → "Asking the user" list omits RULE-13's usage stop, release-blocking decision and fresh-stage handoff (T24).
8. Leftovers: settings → "Finish" reads `docs/spec.md` (T10); stage-common → "Hand-in" misses
   `<deliverable-root>/supporting/` (T11); a "scheduled" state no triage row has (T8); host → "Progress page"
   "once `status` carries one" (T13); builder step 7's example path `docs/phase-1/…`.

**Eight worst patched sentences** (quotes **V**, choice **I**):
1. stage-common → "Setup" 4: "Read any `## Outcome` after the last lap's findings: reuse its saved fix and gate while their subject is unchanged, and when it records a follow-up lap due, run that lap next, not the fix again; a saved blocking fix alone does not finish the review while an authorized follow-up remains due."
2. stage-common → "Review lap": "Continued-lap metadata binds its native result identities, evidence hashes and preceding canonical lap; legacy standalone records stay readable."
3. stage-common → "Review lap" 6: "An owner review stop takes precedence; disclose any authorized correction subsequently checked locally as not re-reviewed."
4. stage-common → "Review lap" 8: "Only then is the effective review gate ready, even with disclosed deferred issues. Raw verdict and finding history are never overwritten by effective readiness."
5. stage-common → "Known issues": "An acceptance that is not a triage row still requires a committed unchanged record naming the issue and location and holding the actual owner answer."
6. intake step 3: "Resume/Stop leave the input in a project decision with `state: recorded`, not a pending revision. Revise appends an intake change when intake is open, otherwise follows RULE-16 for this unfinished deliverable."
7. build → "Markers", `fixing`: "reuse the saved fix, passing gate and actual coverage while unchanged."
8. settings → "Deliverable settings scope": "Host presentation settings stay in the host sidecar and cannot widen a workflow grant."

**Said in two or more files** (**V**; owner **I**):

| Instruction | Where | Owner |
|---|---|---|
| BLOCKING/MINOR definition (T22) | readiness → Classify; checker → Both; 3 templates; RULE-11, 12; 3 glossary rows | templates and checker; the rest cite |
| Deferral is not acceptance (T23) | ~16 places | readiness (moot under D1) |
| NOT RESOLVED never revokes acceptance (T26) | stage-common → Setup 4, Review lap 4; readiness → Act once; 3 templates | templates |
| Adoption re-check after a branch switch | session → The loop 7, and spec, plan, briefs, build, merge | session |
| Switch to phase branch, else blocker | briefs, build, merge → Inputs 1, same text | stage-common |
| Ask format | session and stage-common → Asking; host → Ask; intake → interview; settings | stage-common |
| Prior approval stays valid; unsolicited steering | session → Asking, stage-common → Commits | stage-common → Commits |
| Commit everything, clean tree | session → Finishing a stage 1; stage-common → Commits, Finishing, Stopping 4 | stage-common → Commits |
| Status-line install; progress page skipped when unavailable | session → Setup 3, Project setup 2; session, stage-common, host → Progress page | Setup 3; host |
| Intake record resume | session → Resume 2 (8 lines), stage-common → Setup 5, intake → interview | intake.md |

## 4. The outside review at HEAD

| Item | Verdict | Where (**V**) |
|---|---|---|
| Step 7: Adoption check (35) and intake's policy question go; review-policy.md record | correct (texts; scripts not checked) | session → "Adoption check" 34 + heading; intake → "The interview" 3; readiness → "The project's policy" |
| Policy name "in the three review templates, the checker and the builder" | partly | templates ×4, checker ×2; the builder only says "the project's review policy" |
| Stays: blocking test, "Never weaken, skip or delete a test", `fix evidence:`, evidence labels, accepted issues | correct | readiness → Classify, Accepted; builder 5 and report; checker → Both |
| "60 policy-deferred lines" | correct | 64 entries, 60 name the policy |
| Step 7 complete? | partly | also goes: session → Setup 4, Loop 4 and 7, Asking, Progress page; the re-check line in 5 stage files; review-admit's adoption precondition (stage-common → Review lap); merge → "Merge" bytes check; spec → Inputs policy line; `amc-issue-triage` |
| G1 | correct | quotes at CHARTER 106, 117, 127, 141, 150, 282, templates, checker, build, briefs, glossary 25/34/45; f035770 had "Every open minor finding is fixed". RULE-36's heading is the one line that permits fixing |
| G2 | correct | builder, checker, plan → Draft, review-change: nothing on orphans; review-document 4 "bloat" is for documents |
| G3 | correct | plan and briefs → Draft search pinning tests only; `cmd_diff` checks paths against `files` |
| G4 | partly | briefs → Draft: "`test` runs only what proves this task is done, not the whole suite"; checker → full, review-change 3, review-briefs 3 catch a test passing without the task. Uncovered: new names tested, independent oracle |
| G5, G6 | correct | no text mentions suppressions or CI; risk Q5 checks presence only |
| G7 | partly | stage-common → "Commits" requires the record; no script checks it (`amc_check.py` only checks the section has text) |

## 5. Barriers

Keep-list (text **V**; "genuine" **I**):

| Failure mode | Barrier |
|---|---|
| Weakening or skipping a test | builder 3, 5; checker → full; plan → Draft, briefs → Draft and "Plan corrections" (pinning tests); stage-common → gate 1 (session runs `test`, `checks`, `diff` itself) and Send-back 2 (commands cannot be accepted); merge → "Checks on the phase branch"; review-change 3, review-briefs 3 |
| Straying outside allowed files | builder 1, 3 (worktree, ancestor check, `files`); `<check> diff`; build → Waves 3; stage-common → Subagents (snapshot and stray), Risk check 4, Approval; host → Design 6; Hand-in; never write the plugin root |
| Unverified claims | build → Waves 3 (fixed report lines); `fix evidence:`; checker `read:` vs `Must read:`; evidence labels; scout "from evidence"; plan → Draft (look facts up, say how); verdict kept as given, "not re-reviewed" |
| Reviewing one's own work | RULE-3 reviewer and preflight; fresh subagent per fix; read-only checker; "never call your work reviewed", "Never decide that a given one needs no fix"; Review lap 8 "locally checked, not independently reviewed" |
| Guessing instead of asking | writer "Do not invent what the inputs leave open"; designer and plan gaps named, never invented; RULE-16 "never infer an answer"; Resume "never invent an answer" |
| Scope creep | builder 3 ("no deferred issue, hardening or redesign"); "Suggest no speculative edge cases"; recheck only changed lines, "no unrelated hardening"; phase N only; spec-change proposal; proposals never acted on; caps; lap limit |

**Hollowed** (**I**, from the tag rule **V**): only a note that stops the deliverable or next stage, breaks an essential constraint or regresses required behaviour is `[blocking]` (checker → Both; templates); the rest is MINOR and never sent to a fixer (stage-common → "Review lap" 5, "Open notes").
So these detect but do not stop: review-change 2 (correctness bugs outside required behaviour); "a test that would pass without the task" and unfaithful fakes (checker → full); a weakened test that pinned nothing required; document contradictions and glossary misuse; `candidate issue:` lines, which go straight to deferral.
The 60 lines include such defects, e.g. "Recovery decisions … do not bind answer to action".

**G2-G7 with no barrier today** (search **V**): G2, G3 (where no check fails on a dangling reference), G4's
oracle and new-names parts, G5, G6. G7 has a text but no check.

## 6. Floor

Suppose: minors always fixed, no policy; a fresh reviewer every lap, no fallback; deliverable folders kept,
start recovery, boundary and scope checks gone; (d)-(h) unchanged.

| File | Today | Floor | Main cuts |
|---|---|---|---|
| session.md | 247 | ~178 | Adoption check, Setup 4, policy lines, Setup's deliverable paragraphs |
| stage-common.md | 566 | ~480 | Review lap 4-8 to a few lines, Known issues to ~8, gate triage, continuation, fallback |
| readiness.md | 170 | ~25 | keep blocking test, regression evidence, "act once"; could fold into stage-common |
| settings.md | 82 | ~71 | fallback, "Deliverable settings scope" |
| stages (6) | 524 | ~460 | adoption lines ×5, intake steps 3-4, merge's provenance checks |
| host-claude.md | 377 | ~343 | Deliverable boundary, `Deliverable:` lines, two Review lap bullets |
| agents | 295 | ~270 | policy tags, deferral wording |
| templates (+ project) | 409 | ~350 | policy, continuation and carried-deferral paragraphs |
| skills, defaults | 145 | ~137 | boundary lines, `review_fallback` |
| **Total** | **2,853** | **~2,315 (−19%)** | build-stage reading ~1,612 → ~1,260 |

Rests on (**I**): section 2's attribution; one short sentence replacing each removed rule; accepted findings still get a decision record and a known-issues line.
Not counted: section 3's duplicates and Codex- or maintainer-only text (~80-120 more), or splitting files by when they are read. Largest premises left: (f) 174, (g)+(h) 286.

## 7. Intake and setup

Today (**V**, e76d5ff0, b5939fe9, 39b859f0): three commits before the first question; `settings: defaults` with the body "No question was asked"; two guide-file questions (the owner overrode the CLAUDE.md recommendation, so not idle);
then `deliverable-start` added an `AMC:DELIVERABLE` block to AGENTS.md that no procedure text mentions (only `amc_context.py`).

Unneeded or over-specified (**I** unless marked):
- Setup, first two paragraphs: context is resolved three times in one intake (here, intake step 3, after
  the start); the deliverable/project-wide list acts on nothing and uses Codex-only terms (**V**).
- Setup 2: intake reads the 73-line plugin glossary; no intake step uses a plugin term. Could not tell.
- Setup 3 and Project setup 2 run the same install (**V**). Setup 4: a check whose `FAIL` "does not stop
  the run", and at a new project can only say "not adopted" (**V**).
- Project setup 1 copies four defaults (not `send_backs`, `caps`, `roles`) into `amc.json`, freezing them
  against later releases; the file doubles as the "set up" marker (**V**). Step 3 reads 655 lines of HTML.
- Steps 4 and 5 make two commits that could be one. The "written before those markers" fallback exists
  because `project-claude.md` has no markers and `project-agents.md` has (**V**).
- The active deliverable is named in AGENTS.md, `docs/supporting/handoff.md`, `docs/deliverables.md` and
  the deliverable's `handoff.md`, besides `status` (**V**).
- intake step 2: a Codex preflight before an interview that runs no review; no Codex login blocks intake.
- Steps 3-4: five branches for unseen cases, 12 lines describing what the script checks, a dead lock
  sentence. Step 5 comes after step 4, which already needed the idea in a file (**V** order).
- A progress-page write after every answer (**V**): its value is the owner's call.

## 8. Could not tell

Whether the incomplete gate round answers an incident (B39 suggests one); whether project-a or project-p still need the pre-marker fallback and "The loop" 6's late host settings; whether the approval-brief writer earns its cost; whether intake needs the glossary.

## 9. Questions only the owner can answer

1. Minor findings: always fixed in the lap / orchestrator's choice with escalation (B9) / keep the policy?
2. The 60 deferred lines: fix or accept one by one / one bulk decision / leave as history?
3. Deliverables: keep folders and `deliverable-start`, drop recovery, boundary and scope checks / one `docs/` per project / keep all?
4. Continuation and fallback in common: drop / move to the Codex edition / keep?
5. Codex preflight: at intake / only before the first review lap?
6. Existing guide files at setup: ask per file / always append / never touch?
7. `amc.json`: write the defaults / only overrides and `progress_url`?
8. Active-deliverable pointer: keep all four / keep one (which)?
9. Progress page: as is / update at stage ends only / drop?
10. Stage end: plan-mode dialog as the approval (174 lines) / AskUserQuestion, then the user types `/clear`?
11. Design step and risk check (286 lines): keep both / off by default / drop one?
