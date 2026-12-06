---
type: brief
summary: The designer authors, reads (out_dir) and publishes Artifact files in a project folder `<check> temp --label design` that intake gives it, not in the scratchpad; a call that asks the user ends in `unavailable:`.
phase: 1
wave: 4
model: sonnet
effort: medium
depends_on: [wave-1/test-temp-folder-in-project, wave-3/agents-follow-conventions, wave-3/claude-usage-windows-text]
files: [claude/agents/amc-designer.md, claude/reference/host-claude-intake.md, claude/reference/host-claude.md, claude/tests/test_host_layer.py]
test: "T=\"$(python3 common/scripts/amc_check.py temp --label brief-test)\" && TMPDIR=\"$T\" python3 -m unittest discover -s claude/tests -p test_host_layer.py -v -k DesignerFilesInProject -k SmallItems -k test_the_intake_host_file_hands_the_designer_repo_relative_paths > \"$T/out.txt\" 2>&1; r=$?; cat \"$T/out.txt\"; [ \"$r\" = 0 ] && [ \"$(grep -c 'test_host_layer.DesignerFilesInProject.test_.*[.][.][.] ok$' \"$T/out.txt\")\" = 3 ]"
status: approved
---

# designer-files-in-project

## Task

Move the designer's Artifact files from the scratchpad into a project folder its task gives, and
make a call that asks the user end the run instead of being answered or routed around. Test first:
the new class below must fail before the change and pass after. The `test` also requires the class
by name: it runs verbose and passes only if the run exits 0 and exactly 3 lines of the form
`test_x (test_host_layer.DesignerFilesInProject.test_x) ... ok` appear (the `-k` selections of
existing tests would otherwise pass without the class).

## Context

Plan: `docs/deliverables/d0003-public-ci-and-marketplace/phase-1/plan.md` → `### Rows` 10, `### Open`,
`### Lines that stay`. Spec: `docs/deliverables/d0003-public-ci-and-marketplace/spec.md` →
`## Decisions` → `### Run boundaries`. No design input. Do not run an Artifact tool or publish anything:
the Artifact behaviour is documented, unprobed (`### Open`); write it as the plan words it.
Line numbers below are today's; wave-3's agents-follow-conventions edits `claude/tests/test_host_layer.py`
first and shifts them: find each place there by class or test name (`SmallItems`,
`test_the_intake_host_file_hands_the_designer_repo_relative_paths`), never by number.

1. `claude/agents/amc-designer.md`:
   - `## create` (:14-24), `## revise` (:26-32), `## save` (:34-46): each gets the sentence
     "Your task also gives a project folder (`<check> temp --label design`), made by intake." The
     designer authors its files there, `read`s into it (`out_dir` = that folder) and publishes from it.
   - `## save` step 3 (:42-43): replace "into the default `out_dir`: saving elsewhere asks the user
     first, and you cannot answer" with "into `out_dir` set to the given folder". Step 4 still
     copies with Bash from it into the output folder.
   - `## All tasks` second bullet (:52-55): starts "Write only in the project folder your task gives
     and in the output folder"; nothing under `/tmp`, the scratchpad directory Claude Code names
     included (the C6 test needs `` `/tmp` `` and "the scratchpad directory Claude Code names" in the
     file); nothing elsewhere in the project; never in the plugin's folder. Delete "Write only in the
     scratchpad directory" and any "default `out_dir`" wording.
   - New bullet in `## All tasks` containing "neither answer it nor route around it": a call that asks
     the user (a permission prompt, a save outside `out_dir`); if it is refused or fails, end with
     `unavailable: <the call and its message>`. Reuse the existing `unavailable:` ending of `create`/`revise`.
2. `claude/reference/host-claude-intake.md` → `## Design`:
   - Step 2 (:25-26), 3 (:27-29), 5 (:35-36) and 6 (:37-43): each designer's task also gives a folder,
     written `"$(<check> temp --label design)"`, made for that designer. Step 6 already makes
     `S0` from `<check> temp --label design-save`; keep it, and keep "the URL and the output folder
     `<deliverable-root>/design/`" verbatim (test_host_layer.py:129).
   - Intro (:7-19): its last-line rule (`url:` or `unavailable:`) and the `**Unavailable:**` record
     already cover the refused-call ending; add the sentence "An `unavailable:` may be a refused call
     and is recorded as any other." after the `**Unavailable:**` sentence.
3. `claude/reference/host-claude.md` → `## Scratch` (:21-29): delete the sentence "Each agent's file
   says what it may write; only the designer uses the scratchpad, for its Artifact files." and put in
   its place: "No agent uses the scratchpad; each agent's file says what it may write." Keep the rest.
   (wave-3's claude-usage-windows-text also edits this file, in "Usage": do not touch that section.)
4. `claude/tests/test_host_layer.py`:
   - New class `DesignerFilesInProject(unittest.TestCase)` (before `SmallItems`, :267) with exactly
     these three methods, each WITHOUT a docstring (a docstring moves the `... ok` onto its own line
     and the `test` counts those lines; use `#` comments). Text read is collapsed with
     `re.sub(r"\s+", " ", …)` before `assertIn`/`assertNotIn`; a section is sliced from its heading to
     the next `\n## ` heading, a step from `\n<n>. ` to the next `\n<n+1>. `, so text elsewhere
     cannot satisfy an assert. Expected strings are those quoted in items 1-3 (the plan's row 10),
     not read from the edited files:
     - `test_designer_file_gives_a_project_folder_and_ends_refused_calls`: in each of `## create`,
       `## revise`, `## save` the sentence "Your task also gives a project folder (`<check> temp
       --label design`)"; in `## save` "into `out_dir` set to the given folder"; in `## All tasks`
       "Write only in the project folder your task gives and in the output folder", "neither answer it
       nor route around it" and "`unavailable: <the call and its message>`"; the whole file lacks
       "Write only in the scratchpad" and "default `out_dir`".
     - `test_intake_design_steps_give_each_designer_a_folder`: in `## Design` (to `## Create the
       progress page`) steps 2, 3, 5 and 6 each contain `"$(<check> temp --label design)"`; the
       section contains "An `unavailable:` may be a refused call and is recorded as any other."
     - `test_scratch_names_no_agent_scratchpad`: `HOST`, from `\n## Scratch\n` to `\n## Ask\n`,
       contains "No agent uses the scratchpad" and lacks "only the designer uses the scratchpad".
   - `SmallItems` docstring (:271-274): drop ", except the designer's Artifact files" from C6.
   - Keep :125-130 passing, :193-204 (the "`the output of `pwd``" line stays in the designer file),
     and :285-294 (the `/tmp` and scratchpad-names line stays).
5. Leftover check (`docs/GLOSSARY.md` → "leftover check") over `common claude codex tools docs AGENTS.md
   CLAUDE.md` for `only the designer uses the scratchpad`, `Write only in the scratchpad`, `default
   \`out_dir\``: returns nothing in files this brief owns, except the three literals item 4 requires in
   `assertNotIn` in the new `DesignerFilesInProject` class of `claude/tests/test_host_layer.py`: the plan's
   `### Lines that stay` rule "A row's own tests asserting a removed name is gone keep that name" keeps
   them. Exempt nothing wider: any other hit, in that file or another, fails the check. Also run the spec's
   `checks` (frontmatter `checks` of `spec.md`) after the proving test.
6. Run boundary: set `TMPDIR` to the test temp folder (`<check> temp --label brief-test`, with
   `--root <worktree>` in a worktree); write nothing under `/tmp`.

## Tests that pin this behaviour

- `claude/tests/test_host_layer.py:125-130`: the intake host file's designer hand-in, incl. "the URL and the output folder `<deliverable-root>/design/`" (stays true).
- `claude/tests/test_host_layer.py:193-204`: every agent file, designer included, carries the `pwd` paths line (stays true).
- `claude/tests/test_host_layer.py:271-294`: C6, every agent and the host file name `/tmp` and the scratchpad; docstring edited by this brief.
- No pinning test in `common/tests`, `claude/tests/test_usage.py` or `tools` (`git grep -i "designer\|scratchpad"`: only `claude/tests/test_usage.py:269`, an unrelated usage fixture); none under `codex/`.

## New names

- `DesignerFilesInProject` (class, `claude/tests/test_host_layer.py`): asserts the designer's folder, `out_dir` and `unavailable:` wording, the intake host file's folder in its steps, and the "Scratch" sentence change. Its methods: `test_designer_file_gives_a_project_folder_and_ends_refused_calls`, `test_intake_design_steps_give_each_designer_a_folder`, `test_scratch_names_no_agent_scratchpad`.
