---
type: log
summary: Pre-review gate of phase-7/brief/write-the-barrier-sentences-into-the-builder-and-checker-and-the-writers-glossary-rule: each round's checker notes, word for word (RULE-11).
---

## Round 1 (full, incomplete)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Missing: docs/GLOSSARY.md, docs/deliverables/d0001-release-3-cleanup/phase-7/wave-3/cut-the-guides-to-instruction.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md (the reply says it did not read the project glossary, the two charters and the two plugin glossaries; the cut-the-guides brief is not on its `read:` line, though the reply says that brief creates no names)
- Disposition (orchestrator, 2026-11-29): the round is incomplete, so nothing is sent back from it and round 2 runs as `full` with a fresh checker, which is given G1-1 and G1-2 word for word to settle first. Both stay open until a later round settles them. Orchestrator evidence, kept for that round: the draft's `test` line (`:10`) names no test method and no `AgentReplies`, and `## New names` (`:93-94`) gives the three methods by description only; the plan's row 7 reads "Test: each sentence present; TH passes (the report's required lines keep their order)", and its "Tests that pin what a row changes" gives `row 7, TH (:159-188)` as why the test file is in the row. The gate's commands passed (`frontmatter`, `caps`; the spec's `doc_checks` is empty).

read: ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-7/wave-3/write-the-barrier-sentences-into-the-builder-and-checker-and-the-writers-glossary-rule.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-7/plan.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-7/wave-3/write-the-barrier-sentences-into-the-stage-procedures-and-templates.md, ~/Projects/amc/claude/agents/amc-builder.md, ~/Projects/amc/claude/agents/amc-checker.md, ~/Projects/amc/claude/agents/amc-writer.md, ~/Projects/amc/claude/tests/test_host_layer.py, ~/Projects/amc/AGENTS.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/spec.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/supporting/intake.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-7/wave-1/split-the-shared-stage-procedures-by-when-they-are-read.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-7/wave-2/split-the-claude-host-file-by-when-it-is-read.md

Not read: `docs/GLOSSARY.md`, `risks.md`, the two charters and the two plugin glossaries. The brief does not rest on them, and I found no term in it used against a glossary. My reading of the checks:

1. Wave, title and `files` match row 7 of the plan's table.
2. No clash with the other barrier brief. That brief creates `BarrierSentences` in `common/tests/test_common_layer.py`. This one adds methods to `AgentReplies` in `claude/tests/test_host_layer.py`. The cut-the-guides brief creates no names.
3. Frontmatter and `test`:
   - `depends_on` lists waves 1 and 2 (the two briefs that change `claude/tests/test_host_layer.py`), as the plan says. `model` and `effort` are valid.
   - `test` has all five spec checks, `TMPDIR` under `~/Projects/amc-probes/<kebab title>/`, the outside-the-worktree note as a `:` command, `&&` joins, and `rm -rf` last keeping the status.
   - Each `grep -F` splits correctly at the apostrophes. The `awk` check puts `suppression:` between `fix evidence:` and `permission:`. It fails on a missing or misplaced line, so it fails on no correct build.
   - Pinning tests: I found none beyond those the brief lists. They are the `AgentReplies` tests, the `/tmp` test, the record-paths test and the reference test, all in `claude/tests/test_host_layer.py`. `codex/tests` and `common/tests` read none of these agent files.
   - Line ranges: the builder at 22-24, 25-29, 46-54 and 55-56, the checker at 29-32, the writer at 23 and 34-35, and `AgentReplies` at 152-188 are all right in this checkout. Waves 1 and 2 leave `AgentReplies` and its `agent` helper alone, and the brief also gives them by name.
   - The sentences match the plan word for word, and none is missing.

Readings in point 4:
- a. The plan says "below it" for the "One `suppression:` line" sentence, after the report-block line. Placing it in the paragraph under the block is a fair reading. After the `permission:` sentence, though, is the writer's own choice: the plan does not fix that position. It also puts the sentence out of the block's line order, which is harmless.
- b. The plan gives only the anchor "stop and report it.". Placing the sentences before "When your task gives notes or findings..." in the same paragraph is the writer's reading and is consistent with the plan.
- c. The plan's row 7 does not say to add tests. Its `Test:` is "each sentence present; TH passes", and `claude/tests/test_host_layer.py` is in the row's files. Three added methods are therefore supported. The plan gives no pin beyond each sentence and the kept tests, so the brief's pins are the writer's.

notes:
G1-1 [minor] write-the-barrier-sentences-into-the-builder-and-checker-and-the-writers-glossary-rule.md:10 — The `test` greps each sentence but nothing in it runs or requires the three new `AgentReplies` methods, or the old unconditional writer sentence being gone. It would pass if the builder added the sentences and wrote no tests. Trigger: the builder skips or empties the tests. Consequence: the Task's "Pin each in `claude/tests/test_host_layer.py`" is unproven by `test`. Evidence: code path, the `tr`/`grep -F`/`awk` chain plus the whole-suite `unittest discover` runs, which pass without new methods. Origin: new in this work. — Add a check to `test`, for example a `grep -c 'suppression:' claude/tests/test_host_layer.py` with a minimum, or run the three methods by name once they are named.
G1-2 [minor] write-the-barrier-sentences-into-the-builder-and-checker-and-the-writers-glossary-rule.md:93 — `## New names` lists the three test methods only by description, with no method names. A reviewer or the `test` cannot name them. Evidence: code path, the section's text. Origin: new in this work. — Give each method a name (for example `test_the_builder_reports_each_suppression_and_deletes_what_it_orphans`) and use the names in the Task and in `test`.

## Round 2 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Disposition (orchestrator, 2026-11-29): no blocking note and no new note. G1-1 and G1-2, from the incomplete round 1, stay open; they are minor, as tagged, and are fixed now, not deferred: the owner's standing answer, `docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md`. They go to a fresh writer as send-back 1. No severity is changed. The fix follows the approved plan, not the notes' suggestion of naming the three methods: the reply's 4(a) quotes the plan's row 7, "Test: each sentence present; TH passes (the report's required lines keep their order)", and "row 7, TH (:159-188)" under "Tests that pin what a row changes", and says the plan does not have row 7 add tests; its 4(c) says no existing test at `:159-188` fails once the new text is in. Its 4(b) judges that the three methods do not widen the row and leaves the call to the orchestrator. The orchestrator's call, the same as for the wave's other barrier brief (`gates/phase-7/brief/write-the-barrier-sentences-into-the-stage-procedures-and-templates.md`, round 1): a brief does not add tests its row's `Test:` line does not have. So the fix writer is told to take the three new `AgentReplies` methods out of the brief (the Task's "Pin each in `claude/tests/test_host_layer.py`", the Context and `## New names`, which keeps the `suppression:` report line), to keep the test file in `files` for the existing tests the plan names, and to add to the `test` the one check G1-1 names that the plan's "each sentence present" needs: that the writer's old unconditional glossary sentence is gone. That settles G1-1's first half and G1-2 by removing the requirement. The gate's commands passed (`frontmatter`, `caps`). The `read:` line holds every path under the task's `Must read:`.

Both given notes are still open. I raise no new note.

**Extra check 1, row match.** `wave` 3, the title and `files` match row 7.

**Extra check 2, overlap.** No overlap among the three wave-3 briefs. This brief creates three test methods in `AgentReplies` and the `suppression:` report line. The stage-procedures brief creates `BarrierSentences` in `common/tests/test_common_layer.py`. The guides brief creates nothing. The `build.md` sentence in the stage-procedures brief only cites `suppression:` lines.

**Extra check 3.**
- **`depends_on`:** `wave-1/split-the-shared-stage-procedures-by-when-they-are-read` and `wave-2/split-the-claude-host-file-by-when-it-is-read` both exist.
- **`model` and `effort`:** `sonnet` and `medium`, both valid.
- **`test` shape:** it meets the plan's "Checks" point. It uses the probe folder under `~/Projects/amc-probes/<title>`, joins with `&&`, and removes the folder last keeping the exit status.
- **`test` on a correct build:** I see no place where it would fail. It would pass without the three new test methods, which is G1-1.
- **Tests that pin this behaviour:** the list is complete. A grep of the test folders finds the three agent names only in `claude/tests/test_host_layer.py` and `claude/tests/test_usage.py`. `test_usage.py` uses them only as sample labels.
- **Path and line facts:** all match this checkout.
  - Builder step 3 is at lines 22-24, followed by the notes sentence at 25-29.
  - The report block is at lines 46-54, with `fix evidence:` at line 50. The paragraph below it is at lines 55-56.
  - The checker's `for a change:` bullet is at lines 29-32.
  - Writer line 23 and lines 34-35 are as quoted.
  - `AgentReplies` is at `:152-188`. The brief also gives it by name, so the reference holds after waves 1 and 2.
- **Sentences:** every sentence the builder writes is the plan's, word for word, and none of row 7's is missing.

**Extra check 4.**
- **(a)** The plan does not have row 7 add tests. It says "Test: each sentence present; TH passes (the report's required lines keep their order)". It lists "row 7, TH (:159-188)" among the tests that pin what a row changes. So the existing tests are kept passing and are to change only where the new text makes one fail.
- **(b)** The plan names no new methods. The three methods are the brief's own means of showing "each sentence present". They stay within the row's `files`, which include `claude/tests/test_host_layer.py`, and within the plan's test line. I judge that they do not widen the row, so I raise no note. This is a judgement call you may want to confirm.
- **(c)** No existing test at `:159-188` fails.
  - The builder-report test filters the lines to those `build.md` requires. `suppression:` is not among them, so the order holds.
  - The candidate-issue test reads the same four parts and the origin list.
  - The checker severity test's strings are untouched. The new text adds no "legacy" or "release-readiness-v1".

**Extra check 5.**
- **Step 3 insertion:** the plan says "after 'stop and report it.'". The brief matches.
- **"One `suppression:` line…" sentence:** the plan says only "below it", meaning below the report block, so the brief's paragraph placement is supported. "After the `permission:` sentence" is the brief's own choice. The plan does not contradict it, and `test` does not check that order.

read: ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-7/wave-3/write-the-barrier-sentences-into-the-builder-and-checker-and-the-writers-glossary-rule.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-7/plan.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/spec.md, ~/Projects/amc/docs/GLOSSARY.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-7/wave-3/write-the-barrier-sentences-into-the-stage-procedures-and-templates.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-7/wave-3/cut-the-guides-to-instruction.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md, ~/Projects/amc/AGENTS.md (`## Commands` only), ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/supporting/intake.md (lines 322-425 only), ~/Projects/amc/claude/agents/amc-builder.md, ~/Projects/amc/claude/agents/amc-checker.md, ~/Projects/amc/claude/agents/amc-writer.md, ~/Projects/amc/claude/tests/test_host_layer.py (lines 120-209 only)

notes:
G1-1 [minor] open — The `test` (line 10) still greps only the agent files. Nothing in it runs or requires the three new `AgentReplies` methods, so it passes if the builder adds the sentences and writes no tests. Evidence: code path, the `tr`/`grep -F`/`awk` chain and the whole-suite `unittest discover` runs, which pass without new methods. Origin: new in this work. Fix: once the methods are named (G1-2), run them by name in `test`, or add a `grep -c` over `claude/tests/test_host_layer.py` with a minimum.
G1-2 [minor] open — `## New names` (lines 93-94) still lists the three methods by description only, so neither a reviewer nor the `test` can name them. Evidence: code path, the section's text. Origin: new in this work. Fix: give each method a name, for example `test_the_builder_reports_each_suppression_and_deletes_what_it_orphans`, and use the names in the Task, the Context and `test`.

## Round 3 (recheck)

- Checked: this commit
- Send-backs: 1 of 2, revision: draft
- Disposition (orchestrator, 2026-11-29): pass; G1-1 and G1-2 are resolved, as round 2's disposition set out, and no new note is raised: the brief no longer has the builder add the three `AgentReplies` methods, `## New names` keeps only the `suppression:` report line, and the `test` now fails while the writer agent's old unconditional glossary wording is still there. The checker says it did not read the plan's lines 99-106, one of the pieces of evidence its task named; the orchestrator had read them for round 1's disposition: "row 7, TH (`:159-188`)" under "Tests that pin what a row changes". The fix writer's own report, kept here: the two forbidden strings each match exactly once in today's `claude/agents/amc-writer.md` (`grep -Fc`, whitespace collapsed); the summary no longer speaks of new tests; the brief is 86 lines. The gate's commands passed (`frontmatter`, `caps`), and the orchestrator decoded the `test` value with Python's `json.loads` and ran `bash -n -c` on the result: both pass. The writer's stray check passed.

read: docs/deliverables/d0001-release-3-cleanup/phase-7/wave-3/write-the-barrier-sentences-into-the-builder-and-checker-and-the-writers-glossary-rule.md (diff and grep), claude/agents/amc-writer.md, docs/deliverables/d0001-release-3-cleanup/phase-7/plan.md

I read the diff in full, including the long `test` line on both sides. I did not read `plan.md` lines 99-106; the confirmation of the plan's `Test:` line below rests on line 249.

- G1-1 [minor] resolved. The brief no longer asks for the three `AgentReplies` methods. The Task now says "No new tests". The Context line for `claude/tests/test_host_layer.py` says to add no test, to run the existing ones after the agent edits, and to change only an expected value, to the plan's wording, if one fails. That agrees with plan row 7's `Test:` line, "each sentence present; TH passes". The `grep -n -i -E 'three|Pin each|methods'` on the brief returned nothing. The `test` checks each sentence the brief still requires. Its two new negated greps add the "old wording is gone" check from round 1.
- G1-2 [minor] resolved. The `## New names` section keeps only the `suppression:` report line. No removed method is referred to anywhere.

The two strings the `test` now forbids, ``for a term you introduce, `docs/PROPOSALS.md` `` and `If you introduce a term, add it to the project`, are in today's `claude/agents/amc-writer.md` once each after whitespace collapse (lines 23-24 and 34-35). Neither is in the plan's new wording at lines 246-248.

The changed `test` line as bash: each new `! tr … | grep -Fq …` is inside the `&&` chain, so the old wording still being there fails the `test`. The backtick sits inside a single-quoted string, so it is literal. The probe folder is still removed last with the exit status kept.

pass
