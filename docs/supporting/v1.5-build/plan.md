---
type: plan
summary: v1.5 from demo run 4 - one question at each stop (plan mode's dialog is the approval, the merge goes straight on), the phone path, the Codex preflight alone, denied paths named to subagents, code checkers that read their inputs and prove it, a measured usage default, and the design save's support file.
---

# AMC v1.5 plan: run 4 fixes

## Context

Demo run 4 (AMC v1.4 on project-t, 2026-11-04/05) merged all three phases, the first run to
do so since run 1: 124.7M context tokens against run 3's 153.7M for two phases
(`docs/supporting/v1.5-build/run4-report.md`, committed `3968dcc8`). Eight problems came out
of it: four the maintainer raised during the run and five lines in project-t's
`docs/supporting/amc-notes.md` (two describe the same checker problem). This plan fixes the
ones that change behaviour. It changes the Claude edition only; the fixes that also apply to
the Codex edition go to `codex/PROPOSALS.md` (interview Q4).

Maintainer, word for word:
- "I got asked a question between intake and spec that should have cleared the context and
  kicked of the spec agent, however it asked me to do clear and AMC:spec after, so the
  question serves no real purpose" — then: "Ok you're right, it's not in the phone, but yes
  it's visible in the cli".
- "Also when we approve a plan in pbbm we still get asked to clear right afterwards
  shouldnt that all be one command".
- On the preflight denial: the run's session asked; the maintainer pasted it here ("we
  encountered an issue"), then "that worked anything we need to do for next time?".
- On the skimming checker: pasted the session's "The checker ran only a partial check,
  skipping the charter, glossaries and inputs, and the procedure has no step for redoing a
  passed round, so this needs your decision."

Branch `v1.5-build` from `codex-plugin` at `3968dcc8`, which holds run 4's report and risk
rows (PR #231 is open). Its PR goes to `main` once #231 has merged.

Not changed, with the reason:
- Builders' bare "placeholder" (note 3): `stages/build.md` → step 3 already continues the
  builder once; run 4 recovered the one case that way (RULE-20: handled where it happened).
- Empty "apply risk mitigations" commits: by design, a milestone commit whose content a gate
  round committed (`stage-common.md` → "Commits").

## Facts (run 4 transcripts, Claude Code 2.1.318)

- `Yes, clear context …` starts a fresh session whose first message is "Implement the
  following plan:" with the plan file's text; it loaded the `amc:amc-*` agents and carried on
  10 times out of 10. The old session's transcript ends at plan mode: the answer never reaches
  it (`64f1d238…`).
- A plain approval returns "User has approved your plan" to the same session (3 times).
- Through Remote Control the approval offers only approve or reject (maintainer).
- `Read(archive/**)` refused every Bash command naming `archive`, one with
  `--exclude-dir=archive` too (run 3), and the refusal does not name the rule (5 refusals in
  run 4).
- Six stops asked the approval and then opened plan mode: the spec, plans 1-3, merges 1-2.
- Code checkers: 11 full rounds in run 4, 10 with at most 3 tool calls, 8 of those passed,
  1 read the charter; documents: 22, glossary read in 19.
- Usage per spawn, from the runs' `amc-usage-log.jsonl` with `_estimate`: weekly 0.03-0.2%,
  5-hour 0.17-0.73% (design writers, run 4); a Codex lap 0.08-0.09% weekly. The first batch of
  a role has no history and uses `default_spawn_pct` 2: 9 writers needed 18% at 79% weekly
  and stopped briefs 1. The whole run moved the weekly window 77% to 83%.

## Charter Draft 8 (the maintainer's approval of this plan approves this text)

- **RULE-11**, first sentence: "Before a draft's or change's first review lap, a checker
  subagent reads all of it against its inputs, this charter and the glossaries; a change,
  against its brief, the brief's inputs and the project's glossary."
- **RULE-27**, appended: "At a stop that ends its stage, that approval is the stop's own
  answer; when it clears context, an approved merge is done at the start of the next stage's
  context."
- Header: "Draft 8, <date of approval>".

## Step 0: records (RULE-18, RULE-25)

`docs/supporting/v1.5-build/plan.md` (this plan, with the interview), the Codex laps on it
in `docs/supporting/v1.5-build/review/` (prompt and reply, scratch paths as `<review-dir>`).

## Step 1: one question at each stop (maintainer points 1-2; RULE-13, RULE-27, RULE-33)

Where a stop's approval is its stage's last act (the spec, plan and briefs stops) and at the
merge stop, plan mode's dialog asks the approval. A wave stop, mid-stage, keeps today's
question.

- `reference/host-claude.md` → "Clear": a second form, **Approve and clear**, for a stop.
  Step 1's line becomes: "In the terminal pick `Yes, clear context …` to approve and go on
  to `<next command>` in a fresh context; through Remote Control, which lacks that option,
  approve, then type `/clear` and `<next command>`." The plan file:
  ```
  # Approve: <the stop's question, with everything "Approval" lists>
  Approval: <stage>[ phase <N>]; documents: <paths>; message: <the approve or merge commit subject>
  Next: <the next command once the approval is committed: /amc:pbbm, or none after the last phase's merge>
  Resume: <the stop's own command: /amc:spec for the spec, otherwise the command that ran the stage>
  Plugin root / Host file / On approval: as the clear form; then session.md → "An approval
  from plan mode". If this fails before the approval is committed, tell the user to type
  the Resume command.
  ```
  Answers: `Yes, clear context …` → the fresh context. A plain `Yes` → this session, same
  section, then: type `/clear`, then `<next command>`. `No, keep planning` with text → the
  user's words are the change request. No text, plan mode declined or not loaded, or no clear
  option in the settings → today's question ("Ask"), then the clear form. Every path that
  acts in this session after the dialog (plain `Yes`, change request, today's question)
  first takes the run lock (`session.md` → "Run lock") and releases it when it ends.
- `reference/session.md`: new section **An approval from plan mode**, run by "The loop"
  after step 4 (lock taken) when the context began with an AMC plan headed `# Approve:`, and
  by the same session after a plain `Yes`. Write `B` with what the session received, word
  for word (RULE-1): `Question:` the plan's question; `Options: plan mode's approval dialog
  (its labels do not reach the session)`; `Answer:` the opening line of this context's first
  message, `Implement the following plan:`, or the tool result, `User has approved your
  plan`. Then act as `stage-common.md` → "Approval" → "On the approve answer" (a plan stop
  applies the spec-change proposal first) or `stages/merge.md` → "Merge". A fresh context then
  goes on with step 5: after a merge that is the next phase's plan stage, in this context
  (Draft 8), or "every phase is done". After a plain `Yes` the old session merges, then asks
  for the clear (Draft 8 applies only when the approval clears context).
- `reference/stage-common.md` → "Approval" and "Asking the user" step 5: at such a stop, after
  steps 1-2 (commit, page with `--question` and `--awaiting`), release the lock and use
  `<host>` → "Clear" (approve form) instead of step 3. The change-request path is today's
  "Edits the user asks for", then the same approve form again.
- `reference/stages/merge.md` → "Approval": the question goes in the approve form; `No` with
  text, or without, is "Stopping", with the text in the handoff.
- `reference/session.md` → "Finishing a stage": a stop's stage ends with the approve form;
  after it, nothing is left to do in that session.
- Recovery: if the fresh context fails before recording, the document is still unapproved;
  the plan file's Resume command reruns the stage, which resumes at the approval
  (`stage-common.md` → "Setup" step 4) and asks again.

## Step 2: the preflight and denied paths (maintainer point 3; RULE-2, RULE-3, RULE-23)

- `reference/session.md` → "Codex preflight": run it as one Bash call with nothing else in it.
- `reference/host-claude.md` → "Project files": the paths in `.claude/settings.json`
  `permissions.deny` are off limits; the session reads, lists and searches none of them.
- `reference/stage-common.md` → "Hand-in": every task names those paths as not to be read,
  with: "never name them in a command, not even to exclude them; search the folders you
  need".

## Step 3: code checkers read their inputs (notes 4-5; RULE-11 Draft 8)

- `agents/amc-checker.md` → `full`: a "Read first" list: a document: all of it, its inputs,
  `CHARTER.md`, both glossaries; a change: the brief, its inputs, the project's
  `docs/GLOSSARY.md`, all of the diff and the files it touches. The reply ends with
  `read: <every path read, comma-separated>` on its own line before `pass` or `notes:`.
- `reference/stage-common.md` → "Pre-review gate" step 2: a change's `full` task gives the
  worktree, brief, phase branch, the brief's inputs and the project glossary as what it must
  read; the plugin glossary is still given (RULE-14), not required; no charter. Every `full`
  task lists its required paths under `Must read:`. New step 2a: a `full` reply whose `read:`
  lacks a path under its task's `Must read:` (never an optional one) is recorded word for word as `## Round <r> (full, incomplete)` with a `- Missing: <paths>`
  line, committed as `<stage>[ phase <N>]: gate <r> on <subject>, incomplete`, and never
  stands at resume (`stage-common.md` → "Setup" step 4: an incomplete round is run again).
  Its notes stay open. The next round is `full`, by a fresh checker, without asking; its task
  also gives the incomplete round's notes word for word with their ids, and its reply settles
  each first (`resolved` or `open`), as a recheck's does (`agents/amc-checker.md`), before any
  new note. A second incomplete round in a row: ask the user (a blocker).
- `GLOSSARY.md` → **checker**: "the first check reads all of it against its inputs, the
  charter and the glossaries (a change: its brief, the brief's inputs and the project's
  glossary)".

## Step 4: the usage default (note 2; RULE-32)

`defaults.json` `default_spawn_pct` 2 → 0.75 (above the highest measured 5-hour figure,
0.733). The gate stays strict (interview Q3). `tests/test_amc_check.py`
`test_stop_when_the_batch_does_not_fit` moves to the new default: 85% five-hour, 2 writers
fit (85 + 1.5 + 3 = 89.5), 3 do not, `needs 2.25% + reserve 3%, max 90%`.

## Step 5: the design save (note 1; RULE-34)

`agents/amc-designer.md` → `save` step 2: also keep each file the kept pages load by a
relative path (run 4: `support.js`), and nothing else of the editor's.

## Step 6: facts, proposals, charter, housekeeping (RULE-24, RULE-30)

- `AGENTS.md` → "Verified tool facts", a 2026-11-05 block from run 4: the clear's fresh
  session and its first message; the old session never gets the answer; Remote Control lacks
  the option; a `Read` deny refuses Bash commands naming the path, exclusions included, without
  naming the rule. "Existing ones" gains `v1.5-build/`.
- `codex/PROPOSALS.md`: one line each for the fixes that apply there (preflight alone;
  a guard for `archive/`, which Claude's deny rule does not give Codex; the checker `read:`
  line; the usage default; the design save).
- `CHARTER.md` Draft 8 as above. `docs/supporting/v1.5-build/handoff.md`.

## Verification

- `python3 -m unittest discover -s tests` (the cite test covers every changed file);
  `claude plugin validate .`; `claude --plugin-dir . plugin details amc`.
- `git grep -n "default_spawn_pct"` shows only the new value; every new section is named
  where it is called from.
- The next real run exercises Step 1; it needs nothing new from Claude Code (Facts).

## Known risks

- `No, keep planning` with text is not yet seen in a transcript; without text, or if its
  result lacks the words, today's question is the fallback.
- The approval record holds what the session received, not the dialog's label: plan mode
  does not pass the label on.
- 0.75 rests on two runs on one machine; the gate's own measure replaces it after a role's
  first batch.

## Interview record (2026-11-05, word for word)

**Q1 (Merge stop).** "v1.5, merge stop: today you approve the merge, AMC merges, then plan mode asks you to clear. In v1.5 plan mode's dialog becomes the approval. Picking "Yes, clear context" starts a fresh context, which does the merge. What happens right after the merge?"
- Options: "Go straight on (Recommended)" — "The same fresh context goes on to the next phase's plan: one click per phase end. It only ran the merge commands, so it carries almost nothing. RULE-27's wording gets a line saying the merge runs at the start of the next stage's context. That's a charter change, Draft 8." | "Clear again" — "After the merge, plan mode asks for another clear before the next plan. No charter change, but two clicks again, minutes apart." | "Keep merge as is" — "Fold only the spec and plan stops; the merge keeps its own question, then the clear."
- Answer: "Go straight on (Recommended)"

**Q2 (Code checks).** "v1.5, checkers on code: RULE-11 says a full check reads the work "against its inputs, this charter and the glossaries". Build-stage checkers mostly skipped the charter and glossaries: 1 of 11 read the charter in run 4, 0 of 21 in run 3. Several passed after 2 tool calls. The only code-relevant rules (testing, matching the brief) are already spelled out in the checker's list. What should a code check read?"
- Options: "Brief, inputs, project glossary (Recommended)" — "Change RULE-11 for code only (Draft 8): the brief, its inputs, the project glossary and the whole diff. Documents keep the charter and both glossaries. In both cases the checker lists what it read, and a full round missing a required input is redone once without asking you." | "Keep RULE-11 as is" — "Code checks still read the charter and both glossaries; same 'list what you read' check and one redo. Costs roughly 10k more tokens of reading per round."
- Answer: "Brief, inputs, project glossary (Recommended)"

**Q3 (Usage gate).** "v1.5, usage gate: the first batch of each role is estimated at 2% per subagent, since there's no history yet. That's why 9 brief writers "needed" 18% and stopped briefs 1. Runs 3-4 measured 0.03-0.2% of the weekly window and 0.17-0.73% of the 5-hour window per subagent. All of run 4 used about 6% of the weekly window. What should change?"
- Options: "Lower the default (Recommended)" — "default_spawn_pct goes from 2 to 0.75, just above the highest measured 5-hour figure. The gate stays strict, as RULE-32 says: no going past a stop." | "Lower it, and allow going past" — "As above, plus at a stop you may choose to go past it for one batch, as you did in run 4. RULE-32 changes (Draft 8)." | "Keep as is" — "No change; you answer a stop when it happens."
- Answer: "Lower the default (Recommended)"

**Q4 (Codex copy).** "v1.5: apply these fixes to the Codex edition under codex/ too? It was copied from v1.4 and hasn't had its own demo yet. Some fixes are Claude-only: plan mode's clear and the archive deny rule."
- Options: "Claude edition only (Recommended)" — "Change the root plugin only, and add the fixes that apply to the Codex edition as entries in codex/PROPOSALS.md, for after its demo (shared code comes after both demos)." | "Both editions" — "Apply each fix that applies in codex/ too, in the same release."
- Answer: "Claude edition only (Recommended)"

Earlier in the session (2026-11-04), on where the maintainer answered the stage-end approvals:
- "At the end of intake (19:55), plan mode asked you to approve going on to /amc:spec. Where did you answer it, and did it offer "Yes, clear context …" option?" Options: "Phone/web, no clear option" — "I answered through Remote Control (phone or claude.ai), and it only offered approve or reject." | "Terminal, no clear option" — "I answered in the terminal, and there was no "Yes, clear context" option." | "Option shown, picked Yes" — ""Yes, clear context" was there, but I picked a plain Yes." | "Not sure" — "I don't remember what the approval screen offered." Answer: "Phone/web, no clear option".
- "At the end of spec (20:24), the plan-mode approval for going on to /amc:pbbm: where did you answer it, and did it offer "Yes, clear context …"?" Options: "Phone/web, no clear option" — "Answered through Remote Control again, with only approve or reject." | "Terminal, no clear option" — "Answered in the terminal, and there was no "Yes, clear context" option there either." | "Option shown, picked Yes" — "The clear option was there, but a plain Yes got picked." | "Not sure" — "I don't remember which screen or which options." Answer: "Phone/web, no clear option".

## Codex review of this plan

(laps recorded in `docs/supporting/v1.5-build/review/`)

- Lap 1 (Codex session `01a1a9d5-05ff-7af1-bacd-d0629825dbc9`): not ready, 7 blocking,
  1 minor; checked against the files. Fixed: the record holds what the session received,
  word for word, not inferred labels (1); every same-session path after the dialog takes the
  lock (3); an incomplete checker round is recorded, never stands, and is rerun (4); Draft 8
  applies the merge rule only when the approval clears context (5); the budget test moves to
  0.75 (6); the plan file names the stop's own command for recovery (7); the glossary's
  checker entry (8). Not changed: (2) an interruption inside `amc_check.py approve`,
  between writing statuses and committing, is the same today, and has not happened (RULE-20).
- Lap 2 (Codex session `01a1a9dd-8075-75d2-a690-628dae818412`): not ready; lap 1's eight
  resolved (2 withdrawn under RULE-20); 2 new blocking, 1 minor, all fixed: the approve
  form's Next is the command after the approval, `/amc:pbbm` (1); the retry round carries the
  incomplete round's notes and settles them first (2); the code checker is still given the
  plugin glossary (RULE-14), only not required to read it (3).
- Lap 3 (Codex session `01a1a9e4-7bc6-7451-8fde-2ac0765819e9`): not ready; lap 2's three
  resolved; 1 new blocking, fixed: step 2a compares `read:` only with the task's `Must read:`
  paths, so the optional plugin glossary never makes a round incomplete (1).
- Lap 4 (Codex session `01a1a9e5-ee8b-70c2-8409-44a21f5b78c6`): ready; lap 3's finding
  resolved, no new findings.

Commits cite this plan and step. Nothing is pushed and no PR is opened until the maintainer
asks.

## Later decisions (2026-11-05, word for word)

- During step 1: after `No, keep planning`, Claude Code stays in plan mode, where AMC cannot
  write or commit, so a change request cannot be applied in that session.
  - Asked: "v1.5, a change request at a stop: when you pick "No, keep planning" in plan mode's approval and type what to change, Claude Code stays in plan mode, and AMC can't write or commit there. The plan assumed the change could be applied right away. How should a change request work?"
  - Options: "Second dialog (Recommended)" — "AMC turns your text into a short "Change request" plan in the same dialog. Approving it, with or without clear, applies the change (fresh writer, gate, commit with your words), then asks the stop's approval again. "No" with no text: type /clear and the stage's command to be asked again. Works on the phone too." | "Leave plan mode" — "AMC tells you to press Shift+Tab to leave plan mode, then applies your text in this session. One fewer dialog, but terminal only: switching modes may not be possible through Remote Control." | "Ask the old way" — ""No" (with or without text) makes AMC tell you to type /clear and the stage's command; the resumed stage asks with today's question, where you request changes."
  - Answer: "Second dialog (Recommended)"
  - Done: step 1's change-request path is a `# Change request:` plan; at the merge stop, whose
    options are merge or stop, a `No` changes nothing and the user types `/clear` and the
    stage's command when ready (all work is committed before the dialog, so "Stopping" has
    nothing to save).
