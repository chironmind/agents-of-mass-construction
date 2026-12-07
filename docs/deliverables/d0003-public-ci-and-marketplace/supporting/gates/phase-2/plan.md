---
type: log
summary: "Pre-review gate of phase-2/plan: each round's checker notes, word for word."
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft

notes:
G1-1 [blocking] docs/deliverables/d0003-public-ci-and-marketplace/phase-2/plan.md:33-36 (Design, "Who reviews") and :128-139 (row 5) — The plan makes a failed Codex preflight (`codex --version` or `codex login status`) a trigger for the Claude reviewer on every lap of the run. The shared procedure still stops the run on that failure. `common/reference/session.md` → "Reviewer preflight" (lines 62-68) says "If it fails, stop and tell the user that AMC v1 requires the reviewer and what failed. Do nothing else." That section runs at step 2 of "The loop" (session.md:168) and at intake step 2 (`common/reference/stages/intake.md:13`), before any lap. As built, the run stops at the preflight and never reaches the fallback. Reproduced by reading only (code path: session.md "The loop" step 2, then "Reviewer preflight"). Under `claude_reviewer: always`, a machine without Codex would stop the same way, though the setting makes Codex unnecessary. No row's files include `common/reference/session.md`, and no test pins that text (`git grep` of `common/tests`, `claude/tests`, `tools` and `codex/tests` for "preflight", "Reviewer preflight", "requires the reviewer" and "session.md" finds nothing). So the spec's "when Codex can't run … the Claude reviewer takes that lap instead of the run stopping" is not delivered for the preflight route. Origin: new in this work. Change: add `common/reference/session.md` to row 5's files, with the brief changing "Reviewer preflight" so a failed preflight stops the run only when the host's "Review lap" names no other reviewer. Say in "Who reviews" that under `always` the Codex preflight and `budget --codex-laps` are not run, and that `setting: always` is then the lap's reason. Name the precedence between the reasons. Codex's host also uses that section; no Codex test pins its text, so the edit is safe for the Codex suite.
G1-2 [minor] docs/deliverables/d0003-public-ci-and-marketplace/phase-2/plan.md:104-117 and :128-139 (rows 2, 3, 5) — Two role lists name the roles that the plan makes five. `common/reference/stage-common.md` → "Usage gate" (lines 123-124) lists the roles for `budget --role` as "design_writer, writer, checker, scout or builder". Row 3 adds `reviewer` to `BUDGET_ROLES` and row 5 edits that section, but the plan does not have the list updated. `common/reference/settings.md` → "The questions", "Roles" says "for each of `design_writer`, `writer`, `checker` and `scout`". The plan leaves that file unchanged and relies on the host's "Settings" naming `roles.reviewer`. That is workable, but the plan does not say so, and the two files then disagree on which roles exist. Code path: stage-common.md:123-124, settings.md Roles bullet, `common/scripts/amc_check.py:209`. Change: have row 5 say the reviewer's gate is the host's (not in stage-common's list) or add it to that list. State that `roles.reviewer` and `claude_reviewer` are asked through the host's "Settings" (question wording, options, default marked Recommended, and how `claude_reviewer` is written into `amc.json`), not through settings.md's Roles bullet.
G1-3 [minor] docs/deliverables/d0003-public-ci-and-marketplace/phase-2/plan.md:92-101, :125, :135, :165-168, :179-188 — Several markdown documents are cited by line number alone, with no section heading. These are `claude/GLOSSARY.md:10`, `AGENTS.md:10-12`, `claude/AGENTS.md:23`, `claude/AGENTS.md:36`, `claude/AGENTS.md:9`, `AGENTS.md:9`, `claude/CHARTER.md:17`, and the "lines 9-13" and "lines 14-18" of `claude/CHARTER.md`. The plan itself says an earlier wave shifts shared-file lines, and rows 4 and 5 share `claude/AGENTS.md`. Change: cite each by its section heading or table row (the "Codex" glossary row; `AGENTS.md`'s opening paragraph; `claude/AGENTS.md` → "Layout"; the addendum's RULE-2 and RULE-3, RULE-12 entries). Keep line numbers only for code.

Judgement on the writer's choices:
- `claude_reviewer` with `fallback` (default) and `always` fits intake Q5 and the spec's "A setting … chooses the Claude reviewer always". The new name is justified: `review_fallback` is pinned as an unknown `amc.json` key (`common/tests/test_amc_check.py:1415`; `codex/tests/test_review_migration.py:276-283`). The key sits in common `validate_settings`, so Codex's `amc.json` would also accept it. That is harmless, and the Codex brief says Codex neither reads nor offers it.
- "Codex cannot run" as a failed preflight or a non-zero `codex exec`, with an invalid reply staying a blocker, fits Q5 and charter RULE-3's "required: when none can run, stop". A native quota refusal exits non-zero, so it is covered. The preflight half only works once G1-1 is fixed. The plan names the incident for the usage-stop trigger (B86 and the 3-hour wait of 2026-11-29). It says honestly that "cannot run" has none and rests on the owner's choice in Q5, which is the spec's decision.
- The `Claude reviewer (<reason>):` summary prefix, with `reviewer: claude` and `claude_session:` already written by `common/scripts/amc_check.py` `render_lap` and `validate_meta` (REVIEWERS includes claude), fits "records it in the lap" with no common code change. I checked this against the code.
- The addendum wording fits the charter. RULE-3, RULE-12 matches common RULE-3 (fresh, independent, recorded, stop when none can review). The RULE-2 change is not in the spec's list, but it is justified: the addendum's RULE-2 enumerates the model per role, and common RULE-2 says the addendum names it. Without it the Opus reviewer is unnamed. It is a maintainer-only proposal and is not given to a brief, as required. The ADDENDUM-constant caveat in the plan is correct: `claude/tests/test_host_layer.py:217-222` is asserted by `test_the_addendum_carries_the_approved_wording`.

Candidate C6 is accurate. `_reviews` (`common/scripts/amc_check.py:1048-1057`) returns only `laps` and `verdict`. `claude/templates/progress.html:388-398` renders from that, so the panel does not show the reviewer, and the lap file's `reviewer:` field records it. A fix would touch common status code plus the page, and the spec does not require it. It is outside this plan's rows and is not a defect of the plan. The plan's own UI section already says the reviewer is not shown.

Other checks that passed:
- Scope is phase 2 only, and the Codex brief's coverage fits spec → "### Same-vendor reviewer" and intake Q3 (the `### Codex brief` heading matches what `common/reference/stages/briefs.md` reads).
- Test pins:
  - The "No fallback reviewer" strings are at `claude/tests/test_host_layer.py:220` and `:294`.
  - The roles and settings tests, the `BUDGET_ROLES` and `codex-meta` tests, the agent-glob tests (`SmallItems` requires the `/tmp` and scratchpad text in every agent) and the Layout test are all covered.
  - No test pins the progress page's "Codex reviews" label.
- Waves: `test_host_layer.py` in rows 1, 4 and 5 is split across waves 1, 2 and 3. Rows 4 and 5 share `host-claude.md` and `claude/AGENTS.md` across different waves. Wave 1 shares no file, and `claude/tests/test_settings.py` is new.
- The lookups I could check hold: the review prompt templates and common procedures are provider-neutral, subagent transcripts carry `effort` and `message.model` (spot-checked in a local transcript), `agentType` gives the role `reviewer`, and plan line citations into code (`amc_host.py`, `amc_check.py`) match the current files.
- The `ui: yes` section names the screen, content, layout and file. The plan is 260 lines against the 300 cap.

read: docs/deliverables/d0003-public-ci-and-marketplace/phase-2/plan.md, docs/GLOSSARY.md, docs/deliverables/d0003-public-ci-and-marketplace/spec.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-1/closeout.md, docs/BACKLOG.md lines 1411-1445, docs/deliverables/d0003-public-ci-and-marketplace/supporting/intake.md lines 10-57, docs/PROPOSALS.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 1 of 2, revision: draft

G1-1 [blocking] resolved. The plan's Design now has a "Preflight" bullet. It says `common/reference/session.md` → "Reviewer preflight" stops the run only when `<host>` → "Review lap" names no other reviewer for the failure. Otherwise it tells the user what failed and who takes the laps, and goes on. Row 5 names that edit, and the Briefs table adds `common/reference/session.md` to the review-lap-fallback row's files. "Who reviews" now states:
- Under `always`, the reason is `setting: always`, and the Codex preflight and `budget --codex-laps` are not run.
- Under `fallback`, the Claude reviewer takes a lap for the first of three reasons that holds, one reason per lap: a failed preflight, then a `stop:` from `budget --codex-laps 1`, then a non-zero `codex exec`.
I checked the plan against the current text. `common/reference/session.md` → "Reviewer preflight" does stop the run today, so the row-5 edit is needed. `codex/reference/host-codex.md` → "Review lap" says an authentication error is never a fallback trigger. Its preflight text says required reviewer failures stop before the interview. So Codex runs still stop as before, and the shared edit changes nothing for the Codex edition. I read no test pinning the "Reviewer preflight" wording; the plan's own test list says there is none.

G1-2 [minor] resolved. The Design's "Usage gate" bullet says the reviewer's gate is the lap's gate and is named by `<host>` → "Usage". It also says stage-common → "Usage gate"'s list of batch roles stays as it is. Row 5 repeats that the role list stays. The Design's "Settings" bullet says the questions are asked by `claude/reference/host-claude.md` → "Settings". That bullet gives the question wording, the options, the default marked ` (Recommended)`, and how the keys are written to `amc.json`. It also says settings.md's "Roles" bullet keeps the four shared roles. This matches the current text. `claude/reference/host-claude.md` → "Settings" says the host has no settings of its own, and stage-common's batch list is for batches. The review lap is not a batch, so the two lists no longer conflict.

G1-3 [minor] resolved. Every document citation I found now uses a section heading or table row. Examples: the "Codex" row of `claude/GLOSSARY.md`, the opening paragraph of `AGENTS.md`, `claude/AGENTS.md` → "Layout" (the `claude/agents/` row and the `claude/scripts/amc_host.py` row), and the RULE-2 and RULE-3, RULE-12 entries of `claude/CHARTER.md`. Only code, tests and `progress.html` keep line numbers (plan lines 240-241). The note at the top says so.

Reflow check: I compared every removed and added hunk. Nothing is lost; the changes are reflows plus the intended fixes for the three notes. The only dropped text is the line-number citations replaced by section names. The new trigger order, the Codex edition's stop behaviour and the `References` test constraint are consistent. Row 5 names only the "Review lap" section in both hosts, and `claude/reference/host-claude.md` and `codex/reference/host-codex.md` each have a `## Review lap` heading, so the `References` tests are satisfied.

New notes: none. I could not check against the spec's `### Same-vendor reviewer` text, since it is outside what I was told to read. The plan's quoted triggers match what the task describes.

read: diff, common/reference/session.md, common/reference/stages/intake.md, codex/reference/host-codex.md, common/reference/stage-common.md, claude/reference/host-claude.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-2/plan.md (grep for line-number citations only)

pass

## Round 3 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: risk mitigations

pass

I checked the diff against the risk report's mitigation and found no problems.

- Mitigation applied in full:
  - Row 4's brief now has a test that the agent's `tools` line has no `Edit` and that its text names `$P.json` as its only write.
  - Row 3's `claude-meta` tests now use a fixture copied in shape from a real `agent-<id>.jsonl`, with made-up ids, models and efforts.
  - Both additions cite the risk report section.
  - Nothing beyond the mitigation was added. The "Read-only by text" choice still keeps no session-side stray check.
- Lookup 6 matches the live files.
  - I checked this on the two newest `agent-<id>.jsonl` files under this repo's subagents folders, printing only key names and the model and effort values.
  - Claude Code is 2.1.337.
  - Line 1 is a `user` record. Line 0 is also a `user` record, so "line 1 is a `user` record" is true but not the file's first line.
  - `attachment` records, `api-request*` records and `data-flow-records` carry no `message.model`.
  - The first `assistant` record has `type`, `agentId` (equal to the file's id), `isSidechain: true`, `sessionId`, `version`, `effort`, `perTurnEffort` and `requestedModel`.
  - `effort` and `perTurnEffort` are equal, and `requestedModel` equals `message.model`. The values were `high` with `claude-opus-5-5` in one file and `medium` with `claude-sonnet-5-5` in the other.
  - `message` has `role`, `model`, `content` and `usage`.
  - The "2 to 6 later assistant records per file" figure did not hold for the two files I read, which had 19 and 2 assistant records. This is a count that changes as files grow, and the plan's claim is about the three newest files at the time it was written. I did not note it.
- No regression:
  - The diff adds text only and no existing test was removed.
  - The existing tests in rows 3 and 4 are still listed: `BudgetCommand`, `References` and `SmallItems`.
  - No brief gained a file, so same-wave briefs still share none.
  - The closing table is untouched, and the rows' files are unchanged, so it still matches.

read: git diff 288c608 for the plan and glossary (diff), `docs/deliverables/d0003-public-ci-and-marketplace/phase-2/risks.md` (`## 2. Live content and sandbox limits` only), two `agent-<id>.jsonl` files under `~/.claude/projects/` for this repo (key names and model and effort values only)

## Round 4 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: fix of lap 1

L1-1 [blocking] resolved.

Evidence:
- The `### Lines that stay` section now scopes each brief's check to the phrases its row removes. Rows 2-4 run no check.
- reviewer-wording (wave 1) checks "fallback reviewer" in `claude/GLOSSARY.md`, "no other reviewer" in `AGENTS.md`, and "Codex reviews" and "No Codex review laps" in `claude/templates/progress.html`. These match what row 1 and `## User interface` change.
- review-lap-fallback (wave 3) checks "fallback reviewer" and "no settings of its own", matching row 5.
- The wave-1 occurrences owned by wave 3 are named as allowed until it lands: `claude/reference/host-claude.md` line 79 ("No fallback reviewer…") and `claude/tests/test_host_layer.py:294`.
- I ran `git grep -n -i` over tracked files for each phrase, leaving out the ignored stale copy under `codex/.package/` and `docs/supporting/`. The live occurrences are:
  - "fallback reviewer": `claude/CHARTER.md:17`, `claude/GLOSSARY.md:10`, `claude/reference/host-claude.md:79`, `claude/tests/test_host_layer.py:220` and `:294`, and `codex/CHARTER.md:14`.
  - "no other reviewer": `AGENTS.md:11`.
  - "Codex reviews": `AGENTS.md:9`, `README.md:7` and `:15`, `claude/.claude-plugin/plugin.json`, `claude/AGENTS.md:9`, and `claude/templates/progress.html:196`.
  - "No Codex review laps": `claude/templates/progress.html:390`.
  - "no settings of its own": `claude/reference/host-claude.md:210`.
- Each of these is either removed by a row or listed as allowed:
  - `claude/CHARTER.md:17` and `claude/tests/test_host_layer.py:220` are covered by the maintainer's-edit bullet.
  - `codex/CHARTER.md:14` is covered by the Codex-edition bullet.
  - The "Codex reviews" occurrences in `README.md`, `claude/.claude-plugin/plugin.json`, `claude/AGENTS.md` and `AGENTS.md` are covered by the default-reviewer-summary bullet. The `AGENTS.md:9` match sits in the opening paragraph that bullet names.
- The two exceptions the writer narrowed hold up:
  - `codex/` is narrowed to `codex/CHARTER.md`, and no other file under `codex/` matches a listed phrase.
  - The four `SKILL.md` descriptions and "has Codex review" match none of the five listed phrases (no `SKILL.md` appeared in the grep), so dropping them is correct.
- The row text matches the table: row 1 is wave 1, row 5 is wave 3, and the table lists `claude/GLOSSARY.md`, `claude/templates/progress.html`, `AGENTS.md` and `claude/tests/test_host_layer.py` for wave 1.

Open point on row 5's copy of "names no other reviewer": no note.
- The phrase is the Design's Preflight wording at plan line 39. It means the host's "Review lap" names no other reviewer for a failure. That is a different sense from `AGENTS.md`'s removed sentence.
- Row 5 checks only "fallback reviewer" and "no settings of its own", so the phrase never causes a check hit. No global check runs after wave 3 that would hit it.

No new notes.

read: diff, docs/deliverables/d0003-public-ci-and-marketplace/phase-2/plan.md (lines 108-215 and the waves/table headings), git grep output of the five phrases
