---
type: brief
summary: Write G2 and G5 into the builder (step 3, a report line) and the checker (change bullet), and the writer's allows-new-terms glossary rule (T7); the existing AgentReplies tests in claude/tests/test_host_layer.py stay passing.
phase: 7
wave: 3
model: sonnet
effort: medium
depends_on: [wave-1/split-the-shared-stage-procedures-by-when-they-are-read, wave-2/split-the-claude-host-file-by-when-it-is-read]
files: [claude/agents/amc-builder.md, claude/agents/amc-checker.md, claude/agents/amc-writer.md, claude/tests/test_host_layer.py]
test: "D=$HOME/Projects/amc-probes/write-the-barrier-sentences-into-the-builder-and-checker-and-the-writers-glossary-rule && mkdir -p $D && export TMPDIR=$D && : the probe folder is outside the worktree && tr -s '[:space:]' ' ' < claude/agents/amc-builder.md | grep -Fq 'stop and report it. Prefer changing or removing code to adding it. Delete code your change leaves without a caller when it is in your `files`; name one outside them in `unsettled:`. A lint suppression you add (`noqa`, `type: ignore`, `allow(`, `@ts-ignore`, `eslint-disable`) needs its own reason, the brief' && tr -s '[:space:]' ' ' < claude/agents/amc-builder.md | grep -Fq 's or one on a `suppression:` line.' && awk '/^fix evidence:/{f=1;next} f&&/^suppression: <path:line> — <its reason>$/{g=1;next} f&&/^permission:/{exit !g}' claude/agents/amc-builder.md && tr -s '[:space:]' ' ' < claude/agents/amc-builder.md | grep -Fq 'One `suppression:` line per suppression you added whose reason the brief does not give; none otherwise.' && tr -s '[:space:]' ' ' < claude/agents/amc-checker.md | grep -Fq 'code the change leaves without a caller; a lint suppression the diff adds whose reason neither the brief nor the builder' && tr -s '[:space:]' ' ' < claude/agents/amc-checker.md | grep -Fq 's `suppression:` lines in your task give;' && tr -s '[:space:]' ' ' < claude/agents/amc-writer.md | grep -Fq 'for a term you introduce, when your task allows new terms' && tr -s '[:space:]' ' ' < claude/agents/amc-writer.md | grep -Fq 'If you introduce a term and your task allows new terms, add it to the project' && tr -s '[:space:]' ' ' < claude/agents/amc-writer.md | grep -Fq 's `docs/GLOSSARY.md`; otherwise name it in your final message.' && ! tr -s '[:space:]' ' ' < claude/agents/amc-writer.md | grep -Fq 'for a term you introduce, `docs/PROPOSALS.md`' && ! tr -s '[:space:]' ' ' < claude/agents/amc-writer.md | grep -Fq 'If you introduce a term, add it to the project' && python3 -m unittest discover -s common/tests && python3 -m unittest discover -s claude/tests && python3 -m unittest discover -s tools && claude plugin validate claude && python3 tools/backlog.py check; s=$?; rm -rf $D; exit $s"
status: merged
---

# Write the barrier sentences into the builder and checker, and the writer's glossary rule

## Task

Write gaps G2 and G5 into `claude/agents/amc-builder.md` and `claude/agents/amc-checker.md`, and
T7's glossary rule into `claude/agents/amc-writer.md`, with the sentences below word for word.
No new tests: the plan's `Test:` line for row 7 is each sentence present and the host-layer tests passing.

## Context

- Plan: `docs/deliverables/d0001-release-3-cleanup/phase-7/plan.md` → `### Wave 3`, row 7, and
  `## Approach` → "Barriers and habits" (G2, G5), "Checks". Spec:
  `docs/deliverables/d0001-release-3-cleanup/spec.md` → `## Decisions` → "Barriers". Gaps:
  `docs/deliverables/d0001-release-3-cleanup/supporting/intake.md` → `## Gaps in AMC's texts and checks, at release 2`
  (G2, G5). Text only; no script change. Codex's agents (`codex/agents/`) are Codex's: do not touch.
- Lines below are as the files stand now. Re-read each file; insert at the quoted text.
- `claude/agents/amc-builder.md`:
  - Step 3, lines 22-24, ends "If the task needs a file the brief does not allow, stop and report it." Directly after
    that, in the same paragraph, add: "Prefer changing or removing code to adding it. Delete code your change leaves
    without a caller when it is in your `files`; name one outside them in `unsettled:`. A lint suppression you add
    (`noqa`, `type: ignore`, `allow(`, `@ts-ignore`, `eslint-disable`) needs its own reason, the brief's or one on a
    `suppression:` line." The sentence "When your task gives notes or findings..." (lines 25-29) stays after it.
  - Report block, lines 46-54 (the fenced block): after the `fix evidence:` line (line 50) add the line
    `suppression: <path:line> — <its reason>`, before `permission:`.
  - Paragraph below the block, lines 55-56 ("One `fix evidence:` line per note ... One `permission:` line per such
    command; none when the brief names none."): add after that sentence: "One `suppression:` line per suppression you
    added whose reason the brief does not give; none otherwise."
- `claude/agents/amc-checker.md` → `## full`, the "- Note:" list, the "for a change:" bullet, lines 29-32, ends "or
  check weakened, skipped or removed so it no longer proves what it did;". Directly after that, in the same bullet, add:
  "code the change leaves without a caller; a lint suppression the diff adds whose reason neither the brief nor the
  builder's `suppression:` lines in your task give;". The next bullet, "a failed extra check.", stays.
- `claude/agents/amc-writer.md`:
  - Line 23 ("... plus `docs/GLOSSARY.md` for a term you introduce,"): "for a term you introduce" becomes "for a term
    you introduce, when your task allows new terms".
  - Lines 34-35 become: "Use every term as the glossaries define it. If you introduce a term and your task allows new
    terms, add it to the project's `docs/GLOSSARY.md`; otherwise name it in your final message." (The "Use every term"
    sentence is today's, kept.) Why: `common/reference/stage-common.md` → "Subagents" lets the stray check allow the
    glossary "when a task allows new terms"; the writer's own text allowed it always.
- `claude/tests/test_host_layer.py`, class `AgentReplies` (`:159-188` pin what this row changes; plan → `## Approach`
  → "Tests that pin what a row changes"). Add no test. After the agent edits, run it: the tests below stay passing. If one
  fails because the new text changes what it reads, change only its expected value to the plan's wording for this row
  and say so in the report. The `test` checks that the writer's old unconditional glossary sentences are gone.
- Keep passing (unchanged unless the new text makes one fail, as above): `test_the_builder_report_has_every_line_the_build_stage_reads` (the report's required lines
  from `build.md` keep their order: `suppression:` is not among them, `build.md`'s "**Report.**" span names none of
  it; row 6 adds its `suppression:` sentence to "Waves" 4, a different place), the candidate-issue test (builder and
  writer keep the four parts and the origin list), the checker severity test, `test_the_session_and_every_agent_keep_scratch_out_of_tmp`
  (every agent keeps its `/tmp` text), `test_record_paths_come_from_the_shared_context` (no agent line may hold a fixed
  record path such as `docs/spec.md`; `docs/GLOSSARY.md` is allowed), and the reference test (no new
  `` `x.md` → "y" `` pattern in these files).
- The `test` makes its `TMPDIR` folder under `~/Projects/amc-probes/`, outside the worktree, and removes it last, keeping
  the exit status. It checks each sentence with whitespace collapsed (apostrophes split a quoted search into two
  parts: `brief` + `s or one`, `builder` + `s` , `project` + `s`).
- Wave 3's other briefs build alongside: `write-the-barrier-sentences-into-the-stage-procedures-and-templates` (stage
  files, templates, `common/tests/test_common_layer.py`) and `cut-the-guides-to-instruction`. Do not edit their files.
- Not for this brief: the `build.md` sentence that passes `suppression:` lines to the checker (row 6).
- Leftover check, last: `git grep -n -E 'suppression:|without a caller|allows new terms' -- claude/agents` returns only
  the lines you wrote; a hit elsewhere goes in `unsettled:`.

## Tests that pin this behaviour

- `claude/tests/test_host_layer.py` `AgentReplies`: the builder report's lines and order against `build.md`; the
  candidate-issue parts in the builder and writer; the checker's severity tags and note format.
- `claude/tests/test_host_layer.py` `SmallItems.test_the_session_and_every_agent_keep_scratch_out_of_tmp`: each agent
  keeps its `/tmp` text.
- `claude/tests/test_host_layer.py` `Deliverables.test_record_paths_come_from_the_shared_context` and
  `References.test_every_section_reference_resolves`: agent lines hold no fixed record path or unresolved section
  reference.
- `codex/tests/test_host_layer.py` reads Codex's own agents: Codex's, not changed here; it does not read these files.
- `common/tests`, `tools`: none.

## New names

- The `suppression:` report line of the builder: `suppression: <path:line> — <its reason>`.
