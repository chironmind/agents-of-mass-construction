---
type: brief
summary: Cut the three guides and the two plugin proposals lists to instruction - drop history and said-twice text, write the release-record habit and the new Layout rows, point the proposals lists at the backlog.
phase: 7
wave: 3
model: sonnet
effort: medium
depends_on: [wave-1/split-the-shared-stage-procedures-by-when-they-are-read, wave-2/split-the-claude-host-file-by-when-it-is-read]
files: [AGENTS.md, claude/AGENTS.md, CLAUDE.md, common/PROPOSALS.md, claude/PROPOSALS.md]
test: "D=$HOME/Projects/amc-probes/cut-the-guides-to-instruction && mkdir -p \"$D\" && : the probe folder is outside the worktree && { f() { tr '\\n' ' ' < \"$1\" | tr -s ' ' | grep -qF -- \"$2\"; }; export TMPDIR=$D; ! git grep -n -E 'switched on 2026-11-22|B60 holds the two|charter sitting [(]B17[)]|cold build cache|charter-review/|proposal to trim the risk questions' -- AGENTS.md CLAUDE.md claude/AGENTS.md common/PROPOSALS.md claude/PROPOSALS.md && f AGENTS.md \"- A release's record, its PR description, lists what the release removed, by path: rules, steps, script parts, tests and texts.\" && f AGENTS.md 'before the switch (B11)' && ! f AGENTS.md '(B10, ' && ! f AGENTS.md 'the owner, 2026-11-22' && f AGENTS.md 'The PROPOSALS lists point to the backlog.' && f claude/AGENTS.md 'Paths below are from the repo root (the areas: `AGENTS.md` → \"Areas and who edits them\").' && f claude/AGENTS.md 'subagents, the gate, review laps, asking the user, commits' && grep -q '^[|] `common/reference/stage-documents.md` ' claude/AGENTS.md && grep -q '^[|] `claude/reference/host-claude-stops.md` ' claude/AGENTS.md && grep -q '^[|] `claude/reference/host-claude-intake.md` ' claude/AGENTS.md && grep -q '^[|] `claude/scripts/amc_statusline.py` ' claude/AGENTS.md && f claude/AGENTS.md '`claude/scripts/amc_host.py` | This host' && f claude/AGENTS.md 'usage`, `budget`, `codex-meta`, status' && f claude/AGENTS.md 'AGENTS.md` → \"Commands\"' && ! f claude/AGENTS.md 'From 2026-11-22 each change is a deliverable' && f claude/AGENTS.md 'AGENTS.md` → \"How changes are made\"' && f claude/AGENTS.md 'claude plugin validate claude' && f claude/AGENTS.md 'use the release on a project' && f claude/AGENTS.md 'docs/deliverables/<id>-<slug>/' && f claude/AGENTS.md 'replaced by `<review-dir>`' && ! f claude/AGENTS.md 'unittest discover -s common/tests' && ! f claude/AGENTS.md 'Existing ones' && ! f claude/AGENTS.md 'Claude edits only' && ! f claude/AGENTS.md 'GPG-signed' && f claude/AGENTS.md '## Verified tool facts' && f claude/AGENTS.md 'Checked 2026-11-17 with Codex CLI' && g() { f $1/PROPOSALS.md 'Ideas for the plugin are entries in `docs/BACKLOG.md`, with their priority. Agents never write here during a run on a project.' && ! f $1/PROPOSALS.md 'B17' && f $1/PROPOSALS.md 'type: proposals'; } && g common && g claude && f CLAUDE.md 'A change to the plugin is a deliverable (`AGENTS.md` → \"How changes are made\"); work done by hand that is not trivial is planned in plan mode.' && ! f CLAUDE.md 'PROPOSALS lists only point there' && ! f CLAUDE.md 'summary.md` first' && ! f CLAUDE.md 'loads the copy being changed' && f CLAUDE.md 'known gap B38' && f CLAUDE.md 'During a run, agents never write to the plugin' && python3 -m unittest discover -s common/tests && python3 -m unittest discover -s claude/tests && python3 -m unittest discover -s tools && claude plugin validate claude && python3 tools/backlog.py check; s=$?; rm -rf \"$D\"; [ $s -eq 0 ]; }"
status: merged
---

# Cut the guides to instruction

## Task

Cut `AGENTS.md`, `claude/AGENTS.md`, `CLAUDE.md`, `common/PROPOSALS.md` and `claude/PROPOSALS.md` to instruction: drop history and text said twice or stale, add the plan's one habit sentence and four Layout rows. Text only; change no other file.

## Context

Plan: `docs/deliverables/d0001-release-3-cleanup/phase-7/plan.md` → `## Waves`, "Wave 3", row 8. No earlier-wave brief changes these five files, so every line range below is as it stands now. Recheck each at your base: waves 1 and 2 add `common/reference/stage-documents.md`, `claude/reference/host-claude-stops.md` and `claude/reference/host-claude-intake.md`, which the new Layout rows name; confirm they exist. Do not read `docs/supporting/`.

Words in quotes are the plan's wording, word for word. Everywhere else, cut only what is named; keep the rest as it is, frontmatter included.

**`AGENTS.md`** (the history):
- `:50` drop the sentence "The Claude edition switched on 2026-11-22 (B8)."
- `:56` "(B10, B11)" becomes "(B11)".
- `:102-103` drop the parenthetical "(the owner, 2026-11-22; B60 holds the two made before this rule)".
- `:150-151` drop "; the proposals rule's wording changes at the maintainer's charter sitting (B17)"; the sentence ends "The PROPOSALS lists point to the backlog."
- `:165-166` drop the sentence "2026-11-20: project-a's cold build cache was dropped for this reason."
- `## Branches and releases` (`:106`, the bullet list to `:122`): add the bullet "- A release's record, its PR description, lists what the release removed, by path: rules, steps, script parts, tests and texts." Put it after the `release` bullet (`:108-109`).
- Keep `:99-100` (PROPOSALS note) and the `<!-- AMC:START -->` block (`:217-249`) as they are.

**`claude/AGENTS.md`** (said twice, or stale):
- `## Layout`, rows `:22-39`:
  - `:29` (the `stage-common.md` row) says "subagents, the gate, review laps, asking the user, commits" in place of its list ending "approval, asking the user".
  - Add rows for `common/reference/stage-documents.md` (read with `stage-common.md` by the spec, plan, briefs and merge stages: the risk check, approval, the spec-change proposal), `claude/reference/host-claude-stops.md` (the host file's part read at a stop and after its approval) and `claude/reference/host-claude-intake.md` (read at intake and by `amc:settings`: the design step, the progress page's creation), and `claude/scripts/amc_statusline.py` (the status line script; read it to say what it does). Put them beside the files they split from or sit with; `:27`'s `host-claude.md` row stays.
  - The `claude/scripts/amc_host.py` row (`:35`) stays word for word: `claude/tests/test_host_layer.py` reads this Layout section for `scripts/amc_host.py` and `` `codex-meta` ``.
- `:16-18` become: "Paths below are from the repo root (the areas: `AGENTS.md` → "Areas and who edits them")." (`:14`'s heading stays).
- `## Commands`: drop the four suite lines `:46-49`; in their place one pointer to `AGENTS.md` → "Commands". Keep `:50-52` (`claude plugin validate`, `plugin details`, the release `cd` line) and `:55-56`.
- `## How changes are made`: `:60-64` become one pointer to `AGENTS.md` → "How changes are made"; keep `:65-66` (the trial note). `:67-70` go. `:71-80` keep only the by-hand record rule (a deliverable's records go under `docs/deliverables/<id>-<slug>/`; by hand, the approved plan in both versions with the interview word for word and the Codex laps as prompt plus reply, scratch paths replaced by `<review-dir>`), without "Existing ones: ... `codex-plugin/`." (the folder list, T15). `:85-86` keep only "By-hand commits (the backlog, records, release steps) name their source." (drop the GPG sentence). Keep `:81-84`.
- `## Verified tool facts` (`:99-281`) stays whole, its run notes too; do not re-check or edit it (B30).
- `## After a run on a project` (`:283-288`): drop only the last sentence, "The proposal to trim the risk questions waits for that data." (row 2 trims the questions).

**`common/PROPOSALS.md:8-11`, `claude/PROPOSALS.md:8-11`** (C36): replace the paragraph in each with "Ideas for the plugin are entries in `docs/BACKLOG.md`, with their priority. Agents never write here during a run on a project." Keep frontmatter (`type: proposals`) and the `# Proposals` heading.

**`CLAUDE.md`**:
- `:16-20` become: "A change to the plugin is a deliverable (`AGENTS.md` → "How changes are made"); work done by hand that is not trivial is planned in plan mode." (a bullet).
- `:24` drop the first sentence "Ideas go into `docs/BACKLOG.md`; the PROPOSALS lists only point there."; the rest of that bullet (`:24-27`, from "During a run, agents never write to the plugin's folder") stays.
- `:28-30` keep the B38 note only: "A trial points the user's status line at this checkout until the next run from the release (known gap B38)." Drop "`claude --plugin-dir claude` loads the copy being changed, for a trial only. Its agents appear as `amc:amc-*`."
- `:13-15` (the backlog bullet) stays: phase `backlog-and-records` changes it. `:11-12`, `:21-23`, `:31-39` stay.

Last step, after the suites: the leftover search (S5) over these five files returns no line (`test` runs it); a hit outside them goes in your report as `unsettled:`.

## Tests that pin this behaviour

- `claude/tests/test_host_layer.py:216-226` (`test_the_removed_route_is_named_nowhere`): reads `claude/AGENTS.md` for removed-route words; no edit adds one.
- `claude/tests/test_host_layer.py:239-242`: after wave 2's brief it reads `claude/AGENTS.md`'s Layout section for `scripts/amc_host.py` and `` `codex-meta` ``; the `amc_host.py` row stays unchanged.
- `common/tests/test_amc_check.py:213` (`test_log_and_the_plugins_own_list_pass`): `common/PROPOSALS.md` frontmatter only (`type: proposals`, a `summary`).
- No test reads `AGENTS.md`, `CLAUDE.md` or `claude/PROPOSALS.md` text, nor `common/tests`, `tools` for them. Codex's, read-only, not in `files`: `codex/tests/test_shared_runtime.py:149` writes its own `common/PROPOSALS.md` fixture; it pins no text. `codex/scripts/amc_package.py:13` packages `common/PROPOSALS.md`, so its hash changes (plan, "Codex in step").

## New names

none
