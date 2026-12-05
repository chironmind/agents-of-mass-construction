---
type: log
summary: build-phase-2-wave-3-approved: the user's answer, word for word (RULE-1, RULE-18).
---

**Asked:** Build, phase 2: wave 3, the last wave, is merged into the phase branch (12 of 12 briefs). Continue to the phase's merge stage, or stop?

Readiness: Codex reviewed each of the seven changes once (1 lap of 5 each): raw verdict ready, no finding; effective readiness ready. Every fix came before its lap and was read in it, so nothing is unreviewed. Nothing is deferred or accepted, and the known issues list gained nothing.

The gates: every command passed for each change (the brief's test, the five checks, the diff check). Five checker notes, all minor, were fixed now by your standing word and each rechecked: the glossaries' readiness-policy row claimed more than the charter says; a stale docstring in the common tests; and three wording slips in common's reference texts (a tree line joined, a lower-case sentence start, a doubled word in two places). Three first checker rounds were incomplete (they read only the brief and the diff); fresh checkers reran them and read everything.

On the phase branch after the merges (e56e4168): all seven briefs' tests pass; the five checks pass (156, 64 and 32 tests; plugin validation passed with warnings; 61 backlog entries, 0 errors); the Codex suite passes (299 tests). Rule ids remain only where the plan keeps them: both charters, the host-layer test's two pins, the backlog's Touches lines and closed entries, the known issues list and the backlog test's fake data; in Codex's area only its addendum's keys. The demo words left are the ones the plan lists.

The approval brief's doubts, checked:
- "Each step names the charter rule it serves" went from session.md and stage-common.md. True, and in scope: the spec's rule-ids decision drops the rule lists, which would make the sentence false, and the brief says to drop a mention that only justifies.
- The readiness-policy glossary row says the charter's rule overrides the recorded policy, while this branch's procedures still describe deferral. True, and left: the row states the approved rule, and the spec's next phase, minors-fixed, removes the deferral machinery.
- The writer could not read the AMC notes. I wrote them: the incomplete checker reads and a fix builder's "placeholder" report.

One candidate issue, from the glossaries' builder: review_fallback in common/defaults.json and the old layout in session.md. Already scheduled: the spec's reviewer-and-deliverables phase removes both.

The approval brief, word for word:

APPROVAL BRIEF: d0001 phase 2 ("charter"), wave 3 (last), merged into `amc/d0001/phase-2` at e56e4168. Read-only; nothing written.
D = docs/deliverables/d0001-release-3-cleanup. Gate records = D/supporting/gates/phase-2/wave-3/<slug>.md. Review laps = D/supporting/reviews/phase-2/wave-3/<slug>/lap-1.md. Cited by section, not line, per RULE-2.

GOAL (D/phase-2/plan.md → `## Waves` → `### Wave 3`, lines 266-271)
- Briefs 6 to 12 ran in parallel with no shared file. They remove every `RULE-<n>` id from the plugin's live texts, say each in words, and bring both plugin glossaries and `docs/BACKLOG.md` in line with the approved lean charter.
- Left out (plan → `### Leftover checks`, `## Briefs` table): `claude/CHARTER.md` and `common/CHARTER.md` (lean ids, brief 5), `claude/tests/test_host_layer.py` (`ADDENDUM` and the old-wording `assertNotIn`), `docs/BACKLOG.md` (Touches lines, done or closed entries, B17), `tools/test_backlog.py`, `docs/KNOWN-ISSUES.md` line "this has not happened (RULE-20)", and Codex's files and `.codex/config.toml` (handoff 1).
- I re-ran `git grep -lE 'RULE-[0-9]+'` less records and Codex at e56e4168. It lists only: both charters, `test_host_layer.py`, `docs/BACKLOG.md`, `docs/KNOWN-ISSUES.md`, `tools/test_backlog.py`. This matches what stays. Nothing in the live areas still uses the old `RULE-16 correction` / `RULE-16 change` commit forms.

WORK AS BUILT (build commit -> merge commit; stat from the merge)
- Brief 6, reference texts: ca45034c, fix 13a8a90d -> e6843374/e56e4168. 12 files in `common/reference/**` and `common/PROPOSALS.md` (216+/232-). Heading `(RULE-…)` lists dropped, inline ids put into words. Three commit-message formats renamed and one sentence dropped (decisions below).
- Brief 7, common scripts/templates/tests: 8c8889b7, fix 9ec5ac24 -> 66f01ccf/2747581e. 18 files: schema, `amc_check.py` (86 lines), `amc_context.py`, `amc_review_policy.py`, 12 templates, fixture host, `test_amc_check.py` (95+/96-). Ids go, in words where the line means a rule. Fix G1-1 changed the `test_amc_check.py` docstring to "Tests for common/scripts/amc_check.py."
- Brief 8, checker/host/test: 011c3ee9 -> 2fea864b/aeeee706. `claude/agents/amc-checker.md`, `claude/reference/host-claude.md`, `claude/tests/test_host_layer.py` (53+/56-). The pinned bullet and its test move together to "Tag each note, under `release-readiness-v1`:". `ReviewLap.section` now matches `\n## {name}\n`. Kept: `ADDENDUM` and the old-wording `assertNotIn` (plan row 8).
- Brief 9, other agents/skills/templates: 5d1b580d -> dee54205/17296604. 16 files (builder, designer, scout, writer, 8 skills, `progress.html`, 2 project templates, `claude/PROPOSALS.md`; 75+/83-). Pinned strings are intact: `candidate issue:`, `commits:`, `AMC:START/END`, `$ARGUMENTS`.
- Brief 10, Claude scripts/tests: 8043606b -> b1a750af/bd92b852. 5 files (20+/21-): comments, docstrings and help text only. No code or test logic changed.
- Brief 11, plugin glossaries: bb687c3c, fix f111c306 -> 1afcc623/fb7dd2c2. `common/GLOSSARY.md` (123 lines) and `claude/GLOSSARY.md` (18). No ids, "demo project" row removed, and the rows that contradicted the lean charter reworded (deferral, reviewer and reviewer session, legacy paths, progress token use, deliverable context). No term renamed.
- Brief 12, backlog: 4151b511 -> c04c1480/5c020916. `docs/BACKLOG.md` (26 lines: open entries' prose, B30 title now ends `(T14)`), `docs/GLOSSARY.md` summary and "Codex handoff" row, `docs/PROPOSALS.md` summary. Touches lines, done or closed entries and B17 unchanged.

IMPORTANT DECISIONS INSIDE THE WORK
1. Renamed commit-message formats in the stage texts (brief 6; all in `common/reference/stage-common.md` and `stages/{briefs,build,merge}.md`):
   - `<stage>[ phase <N>]: RULE-16 correction: <what>` -> `small correction: <what>`
   - `RULE-16 change approved by user: <what>` -> `change approved by user: <what>`, including the `merge phase <N>:` form and the `<check> approve … --message` form
   - `briefs phase <N>: RULE-16 correction: add <test> to <slug>` -> `small correction:`
   - the glossary-add form "`RULE-16 correction: add <term> to docs/GLOSSARY.md`" -> `small correction:`
   - Both gate checkers found no script or test that matches the old strings (git grep, as above). They are text only, so old commits on earlier phases keep the old wording.
2. Dropped sentence: "Each step names the charter rule it serves." is deleted from `common/reference/stage-common.md`, at two sites in the diff, one of them after "(RULE-1, RULE-27)". The checker read this as the brief's "drop justifications". Steps no longer name a charter rule. No text or test pinned it. Not a spec decision, so the owner may want to see it.
3. Brief 6 also reworded the build text so the wave stop reads "`wave` in `stops`, after the merge that completes a wave, ask the user: continue, or stop" (it replaced a bare "(RULE-13)").
4. Readiness policy glossary row (`common/GLOSSARY.md`, "readiness policy"). The builder wrote "It permits no deferral". Checker G1-1 said the charter never mentions a policy and the row overstated it. The fix reads: "The project's recorded review policy, in `docs/supporting/review-policy.md`. The charter's rule overrides it: every finding is fixed unless the user's own recorded decision leaves it open." "when present" was dropped. This still says the charter overrides the policy, which is its own claim. The lap read it and found nothing.
5. Orchestrator checked the new glossary path wording (closeout, decision record, handoff note, candidate issue) against `common/reference/session.md` → `## Setup` and `amc_check.py context`. The rows match.

CHECKS RUN (gate records, each at the build or fix commit, all pass)
- Per brief: its own `test`, then `common/tests` 156 OK, `claude/tests` 64 OK, `tools` 32 OK, `claude plugin validate claude` (passes with warnings, exit 0), `backlog.py check` 61 entries 0 errors, `amc_check.py diff <brief> --base amc/d0001/phase-2` ok. Each brief's leftover `git grep` was empty or only what plan row 8 and row 12 keep.
- Not re-run by me: the suites, or the merged tree's suites after e56e4168. The review outcomes give each as at the reviewed revision only.

CHECKER NOTES AND FINDINGS (all minor, none blocking; all fixed by the owner's standing word; D/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md)
- Brief 6 (G1-1 to G1-3):
  - G1-1: `session.md` tree line `d0002-next-feature/...` joined two lines. Fixed, two-line form restored.
  - G1-2: `common/PROPOSALS.md:10` began a sentence with a lowercase "the". Fixed to "The charter's".
  - G1-3: doubled "change" in `stage-common.md` Known issues, and a trailing "question" at `stages/briefs.md:43-44` (found in round 2). Both fixed.
  - Fix commit 13a8a90d, reviewed in round 3 (recheck: all three resolved, nothing new) and in lap 1.
- Brief 7 G1-1: stale docstring line "and for the charter-citation rule" in `test_amc_check.py` (brief 1 left it). Fixed in 9ec5ac24, reviewed in round 2 and lap 1.
- Brief 11 G1-1: the readiness policy row (decision 4). Fixed in f111c306, reviewed in round 2 and lap 1.
- Briefs 8, 9, 10, 12: no note.
- Builder `unsettled:` lines: brief 12's B58 line begins lowercase "- the charter's new sentence…" (the brief's own wording; the checker raised no note; orchestrator disposed: not a defect). Brief 11's "effective readiness" kept in the outcome row (C18's `unsettled:`; the gate's checker found no conflict with the charter).
- Review findings: none in any of the seven lap-1 files (`## Open findings`: "None."; verdict ready, nothing open, deferred, accepted or not re-reviewed).
- Fix review: every fix (briefs 6, 7, 11) was reviewed by a gate recheck round and again inside lap 1, which read the whole change with the fix. Briefs 8, 9, 10, 12 had no fix.

LAPS: 1 of 5 used on each of the 7 changes, 4 left, no extra lap asked. Send-backs: 1 of 2 for briefs 6, 7, 11; 0 of 2 for the rest.

INCOMPLETE GATE ROUNDS (checker read less than its `Must read:`; each re-run as a fresh full round, then passed)
- Brief 6 round 1 (c35ed0a0), brief 9 round 1 (f7808e3d), brief 8 round 1 (90e555cb). Brief 6's round-1 notes stayed open until later rounds settled them. The other two raised none.
- Brief 6's fix builder first handed back only "placeholder" and gave its report when continued once. A recorded AMC note (6a82aac5) covers the incomplete reads and the placeholder report. I did not read `docs/supporting/amc-notes.md`.

CANDIDATE ISSUES AND DISPOSITION
- C18 (`D/supporting/issue-candidates.md` → `## C18`): `common/defaults.json` still has `"review_fallback": "usage-only"`, and `common/reference/session.md` → `## Setup` still describes the legacy layout (unindexed d0001, `legacy-d0001-handoff.md`). Disposition by the orchestrator: already-scheduled work, no fix now, no known-issues line. Spec phase `reviewer-and-deliverables` (`spec.md` → `## Phases`, `## Decisions`) takes both out. The ids in `session.md` are brief 6 (done). It is not accepted by the owner.
- No triage record and no `docs/KNOWN-ISSUES.md` change from any lap.

DEFERRED OR ACCEPTED
- Nothing accepted by the owner. Nothing policy-deferred. Every wave-3 finding was fixed. The only open item is C18: scheduled in a later phase of the spec, not fixed in this wave.

WHAT APPROVAL PERMITS NEXT
- Continue: the build moves to the phase's merge stage (`common/reference/stages/merge.md`). That merges `amc/d0001/phase-2` toward `main`, with the closeout's writer reading the plan's `### Leftover checks`, listing their commands and any hit beyond what stays. The plan names the stage as the next one after the last wave; I have not read `merge.md` and do not restate its steps.
- Stop: the work stays on `amc/d0001/phase-2` at e56e4168, resumable. The log records a stop via `wip: build phase 2: stopped …`, as at wave 2.
- Approval is the owner's own word. Nothing in this brief approves it.

doubt: Dropped "Each step names the charter rule it serves" (decision 2) went in as a citation removal, but it also removes a stated property of the stage texts. The owner has not been asked in an approved document.
doubt: The readiness policy row (decision 4) says "The charter's rule overrides it". The spec says release 2's machinery still reads the policy until phase `minors-fixed`, so "overrides" may over-state until then. The wave-3 lap and gate accepted it.
doubt: I could not read `docs/supporting/amc-notes.md` (the command was denied), so I did not confirm the notes' contents.
candidate issue: wave-3 checkers' incomplete reads — three of seven briefs' round-1 checkers read less than their `Must read:` and a fix builder returned only "placeholder" — D/supporting/gates/phase-2/wave-3/*.md — already recorded as an AMC note in 6a82aac5 — when the checker or builder prompts are next revised.

**Options:** Continue (Recommended) — Your answer is recorded word for word and the build stage ends. Then clear context and type /amc:pbbm: the merge stage writes the phase's closeout, gates and reviews it, runs the checks and the Codex suite on the phase branch, then asks you to merge phase 2 into main. | Stop — Nothing more starts. A handoff note is written and committed; /amc:pbbm asks this question again.

**Answer:** Continue (Recommended)
