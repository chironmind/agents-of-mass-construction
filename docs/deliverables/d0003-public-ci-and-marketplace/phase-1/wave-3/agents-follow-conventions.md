---
type: brief
summary: Builder, writer and scout follow the project's conventions over existing code, read and run nothing outside the project but allowed tools; the builder gets its test temp folder from its task and reports poor patterns as `proposal:` lines; build.md routes them to docs/PROPOSALS.md.
phase: 1
wave: 3
model: sonnet
effort: medium
depends_on: [wave-1/test-temp-folder-in-project, wave-2/run-boundary-procedures, wave-2/progress-page-codex-meter]
files: [claude/agents/amc-builder.md, claude/agents/amc-writer.md, claude/agents/amc-scout.md, common/reference/stages/build.md, claude/tests/test_host_layer.py]
test: "T=\"$(python3 common/scripts/amc_check.py temp --label brief-test)\" && export TMPDIR=\"$T\" && [ \"$(python3 -m unittest -v claude.tests.test_host_layer.AgentConventions 2>&1 | grep -c 'AgentConventions.*ok$')\" -ge 5 ] && python3 -m unittest claude.tests.test_host_layer.AgentReplies claude.tests.test_host_layer.SmallItems claude.tests.test_host_layer.References && python3 -c 'import re\nn=lambda p:re.sub(r\"\\s+\",\" \",open(p).read())\nb=n(\"claude/agents/amc-builder.md\");w=n(\"claude/agents/amc-writer.md\");s=n(\"claude/agents/amc-scout.md\");d=n(\"common/reference/stages/build.md\")\nO=\"Read or run nothing outside the project except installed tools\"\nC=\"guide files, linters, formatters and checks\"\nF=\"to fit with, not a model to copy\"\nP=\"proposal: <path:line> — <the pattern> — <what the conventions say instead>\"\nfor x in (b,w,s):assert O in x,O\nfor x in (b,w):assert C in x and F in x,(C,F)\nfor k in (\"`TMPDIR` is the test temp folder your task gives\",\"for every command that writes temporary files\",\"none otherwise\",P,\"One `proposal:` line per\"):assert k in b,k\nassert \"make a folder under `docs/supporting/temp/`\" not in b\nr=open(\"claude/agents/amc-builder.md\").read()\nm=re.search(r\"```\\n(commits:.*?)```\",r,re.S).group(1)\nq=[m.index(\"\\n\"+k) for k in (\"test:\",\"checks:\",\"permission:\",\"unsettled:\",\"proposal:\",\"candidate issue:\")]\nassert m.startswith(\"commits:\") and q==sorted(q),q\nassert re.search(r\"poor pattern.{0,200}`docs/PROPOSALS.md`\",w)\nfor k in (\"runs no suite or build\",\"reads the tools on the machine\",\"never reads files of other projects\",\"answered from briefs and records\"):assert k in s,k\nh,t=d.split(\"Without them\",1)\nassert \"proposal:\" not in h\nfor k in (\"`proposal:`\",\"`docs/PROPOSALS.md`\",\"- YYYY-MM-DD — idea — why it is not planned\",\"with the candidates file commit\"):assert k in t,k\n'"
status: approved
---

# agents-follow-conventions

## Task

Plan row 6 (`docs/deliverables/d0003-public-ci-and-marketplace/phase-1/plan.md` → `### Rows`, 6).
Text only, in the agent files and `build.md`; the new tests come first and fail before the text.

1. `claude/agents/amc-builder.md`
   - Step 1: replace the hand-made folder under `docs/supporting/temp/` ("For scratch, make a folder
     … remove it before you commit") with: `TMPDIR` is the test temp folder the task gives; set it
     for every command that writes temporary files (a compiler, a test run). Keep the `/tmp` line and
     "the scratchpad directory Claude Code names" (SmallItems pins both). Do not say the folder is
     git-ignored in the worktree.
   - Step 3: add the rule: follow the spec, the project's guide files, linters, formatters and
     checks; existing code is something to fit with, not a model to copy. A poor pattern in existing
     code is not copied and not fixed: it goes on a new report line, one per pattern, none otherwise:
     `proposal: <path:line> — <the pattern> — <what the conventions say instead>`.
   - Report block (the fenced block at the end): add the `proposal:` line between `unsettled:` and
     `candidate issue:`, and keep `commits:`, `test:`, `checks:`, `permission:`,
     `unsettled:` in their order (AgentReplies pins the order of the build stage's required lines);
     the closing prose gets one sentence for it, like the others ("One `proposal:` line per …").
   - New rule for builder, writer and scout (one sentence each): read or run nothing outside the
     project except installed tools, the files and tool build the task gives, and the user's own
     instruction files.
2. `claude/agents/amc-writer.md`: the same conventions rule (follow the spec, guide files, linters,
   formatters and checks; existing code to fit with, not copy); a poor pattern goes as one line to
   `docs/PROPOSALS.md` in its existing format (`- YYYY-MM-DD — idea — why it is not planned`). The
   outside-the-project sentence as above.
3. `claude/agents/amc-scout.md`: the "Inspect" bullet says it reads the tools on the machine, never reads files of other
   projects, and runs no suite or build (nothing that writes temporary files); question 5 is
   answered from briefs and records. The outside-the-project sentence as above.
4. `common/reference/stages/build.md` → "Waves" step 3, the **Report.** paragraph: after the
   "Without them … (a blocker) before the gate." sentences, add that each `proposal:` line goes to
   `docs/PROPOSALS.md` (the format `- YYYY-MM-DD — idea — why it is not planned`), committed with
   the candidates file commit (`build phase <N>: candidate issues from <S>`). Write it after
   "Without them" so it is not a required line: `test_the_builder_report_has_every_line_the_build_stage_reads`
   takes the required lines from the text before "Without them". Keep build.md host-neutral
   (common/tests/test_common_layer.py:17-23 forbids `.claude/`, `CLAUDE.md`, `/amc:`, `claude.ai`).
   Wave 2's run-boundary-procedures already edits step 2 (**Build.**): leave that text as it is.

Delete anything these edits leave without a caller. Then run `checks` from the spec, and the
leftover check (`docs/GLOSSARY.md` → "leftover check") over `common claude codex tools docs
AGENTS.md CLAUDE.md`, which may return only the lines in "Lines that stay" below.

## Context

- Existing text: builder step 1 and 3 and its report block (claude/agents/amc-builder.md); writer
  bullets (claude/agents/amc-writer.md); scout "Inspect" bullet (claude/agents/amc-scout.md);
  build.md → "Waves" step 3 **Report.** paragraph. Find them by heading and phrase; lines move.
- The builder's task giving the test temp folder is the orchestrator's job in build.md → "Waves" step 2
  (wave 2's brief). This brief only makes the builder use what its task gives.
- `<check> temp --label <x>` prints a test temp folder (common/scripts/amc_check.py `cmd_temp`).
- Codex's builder needs no new line in step: `proposal:` is not a required line. Do not touch codex/.
- Tests in claude/tests/test_host_layer.py to keep passing: `AgentReplies` (:170-204: report lines
  in the order build.md names them, candidate-issue wording, `pwd` sentence, no "absolute" phrases) and
  `SmallItems.test_the_session_and_every_agent_keep_scratch_out_of_tmp` (:285-294: `/tmp` and "the
  scratchpad directory Claude Code names" in every agent file). The `ReferenceResolution` style test at
  :55-71 resolves every `<file>` → "<heading>" in agent and common files: any citation you add must
  resolve.
- New tests: a class `AgentConventions` in claude/tests/test_host_layer.py after `AgentReplies`
  (at least 5 tests, one per bullet below; the brief's `test` counts its `... ok` lines), using its
  whitespace-collapsing `agent()` helper pattern. Each fails before the change. The phrases are fixed
  here (from the plan's row 6 and the Task); write them exactly and assert each in the file named:
  - builder: `` `TMPDIR` is the test temp folder your task gives``; "for every command that writes
    temporary files"; "guide files, linters, formatters and checks" (after "follow the spec, the
    project's"); "to fit with, not a model to copy"; "none otherwise"; the line `proposal: <path:line>
    — <the pattern> — <what the conventions say instead>`; "One `proposal:` line per"; not "make a
    folder under `docs/supporting/temp/`";
  - builder report block: `commits:`, `test:`, `checks:`, `permission:`, `unsettled:`, `proposal:`,
    `candidate issue:` in that order; no `proposal:` in build.md before "Without them";
  - build.md after "Without them": `proposal:`, `docs/PROPOSALS.md`, `- YYYY-MM-DD — idea — why it is
    not planned`, "with the candidates file commit";
  - writer: the conventions rule ("guide files, linters, formatters and checks", "to fit with, not a
    model to copy") and a "poor pattern" sentence followed within 200 characters by `docs/PROPOSALS.md`
    (the file is named elsewhere in the writer already, so assert this sentence);
  - scout: "runs no suite or build", "reads the tools on the machine", "never reads files of other
    projects", "answered from briefs and records";
  - all three agents: "Read or run nothing outside the project except installed tools" (continue
    "…, the files and tool build your task gives, and the user's own instruction files.").
- Update `SmallItems` only if its assertions need it (they should not).

### Lines that stay

The leftover check returns only: no new ones from this row. Rows 1 and 9's names are other briefs'
(`plan.md` → `### Lines that stay`); this brief's text names none of them.

## Tests that pin this behaviour

- claude/tests/test_host_layer.py:170-179: builder report lines match build.md's required lines in order.
- claude/tests/test_host_layer.py:181-191: builder and writer keep the candidate-issue wording (four parts, evidence, origins).
- claude/tests/test_host_layer.py:193-204: every agent gives repo-relative paths (`pwd` sentence; no "absolute" phrases).
- claude/tests/test_host_layer.py:55-71 (`References`): every `<file>` → "<heading>" citation in agent and common files resolves.
- claude/tests/test_host_layer.py:285-294: every agent file keeps the `/tmp` line and the scratchpad phrase.
- No other test file pins agent text (`git grep` of the agent names over `claude/tests common/tests
  tools codex`: only test_host_layer.py, and test_usage.py uses the names as data).

## New names

- `AgentConventions` (class, claude/tests/test_host_layer.py): asserts the conventions, `proposal:` line, outside-the-project and scout rules in the three agent files and build.md.
- A `proposal:` report line in the builder's final message: one per poor pattern found in existing code.
