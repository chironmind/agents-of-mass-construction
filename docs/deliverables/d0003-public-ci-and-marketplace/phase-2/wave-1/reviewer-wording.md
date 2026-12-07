---
type: brief
summary: Word the Claude reviewer into claude/GLOSSARY.md, AGENTS.md's opening paragraph and the progress page's reviews panel, with a new test class pinning the wording.
phase: 2
wave: 1
model: sonnet
effort: low
depends_on: []
files: [claude/GLOSSARY.md, claude/templates/progress.html, AGENTS.md, claude/tests/test_host_layer.py]
test: "PYTHONPATH=claude/tests python3 -m unittest test_host_layer.ReviewerWording"
status: approved
---

# reviewer-wording

## Task

Four text edits and one test class. The Claude reviewer takes a lap when Codex cannot run or the usage gate stops it, or every lap when `claude_reviewer` is `always`. Say so in the Claude glossary, the repo's `AGENTS.md` and the progress page's reviews panel. Add `ReviewerWording` to `claude/tests/test_host_layer.py`.

## Context

Plan: `docs/deliverables/d0003-public-ci-and-marketplace/phase-2/plan.md` → `### Rows` (row 1), `## User interface`, `### Lines that stay`. Spec: `docs/deliverables/d0003-public-ci-and-marketplace/spec.md` → `## Decisions` → `### Same-vendor reviewer`. Wording is exact: use the strings below. The term "Claude reviewer" is already in `docs/GLOSSARY.md`: no new term. Edit nothing else; `claude/CHARTER.md` and the `ADDENDUM` constant already hold the maintainer's wording.

1. `claude/GLOSSARY.md` line 10, the "Codex" row. Replace its meaning with: `The reviewer in this edition by default: each lap is a fresh read-only Codex session on a document, brief set or change; the Claude reviewer takes a lap when Codex cannot run or the usage gate stops it, or every lap when `claude_reviewer` is `always`.`
2. `claude/GLOSSARY.md`: new row directly above the "**clear**" row (line 9), as the plan places it: `| **Claude reviewer** | The subagent (`amc:amc-reviewer`) that reviews a lap in Codex's place: fresh for each lap, never the orchestrator or an agent that wrote, built or checked the work, on `roles.reviewer` (Opus at xhigh by default); the chat and the lap's summary say why it took the lap. |`
3. `AGENTS.md` lines 10-11 (opening paragraph): "session and no other reviewer (`claude/CHARTER.md`)" becomes "session, or with the Claude reviewer when Codex cannot run, the usage gate stops it or the settings choose it (`claude/CHARTER.md`)". Re-wrap lines as the file does. Leave line 9's "Codex reviews" (the default reviewer's summary).
4. `claude/templates/progress.html` line 196: heading `Codex reviews` becomes `Reviews`. Line 390: `No Codex review laps yet.` becomes `No review laps yet.`. Nothing else on the page changes (no layout, no new control; the status's `reviews` carries no reviewer).
5. `claude/tests/test_host_layer.py`: add `class ReviewerWording(unittest.TestCase)` after `ReviewLap` (it ends at the Layout test, about line 325, before `DesignerFilesInProject`). Do not edit `ReviewLap` or `ADDENDUM`; its "No fallback reviewer" assertion (line 297) pins host-claude.md, which wave 3 changes. Paths: `CLAUDE` is `claude/`, repo root is `CLAUDE.parent`. Collapse whitespace with `re.sub(r"\s+", " ", text)` before substring checks. Assert, with the expected strings copied from items 1-4 of this Context (the plan), not from the edited files:
   - the glossary's "Codex" row contains the item-1 text; a "**Claude reviewer**" row exists with the item-2 text, and it comes before the "**clear**" row;
   - "fallback reviewer" is absent from `claude/GLOSSARY.md`;
   - repo-root `AGENTS.md` contains the item-3 replacement and not "no other reviewer";
   - `progress.html` contains `<h2 id="h-rev">Reviews</h2>` and `"No review laps yet."`, and contains neither "Codex reviews" nor "No Codex review laps".

Leftover check (run after the edits, `git grep -n -i "fallback reviewer\|no other reviewer\|Codex reviews\|No Codex review" -- . ':!docs' ':!archive'`). It may return only:
- `codex/CHARTER.md`'s fallback reviewer, the Codex edition's own;
- "Codex reviews" as the default reviewer's summary: `README.md`, `claude/.claude-plugin/plugin.json`, the opening paragraphs of `claude/AGENTS.md` and `AGENTS.md`;
- until review-lap-fallback (wave 3) lands: `claude/reference/host-claude.md` → "Review lap"'s bullet "No fallback reviewer…" (line 79) and "No fallback reviewer" in `ReviewLap`'s list in `claude/tests/test_host_layer.py` (line 297);
- the new class's own assertions that a removed phrase is gone.

Run the `test` command, then `python3 -m unittest discover -s claude/tests` once: it must stay green (`test_the_removed_route_is_named_nowhere` reads the glossary and `AGENTS.md`).

## Tests that pin this behaviour

- `claude/tests/test_host_layer.py:132-155`, `:380-387`: read `progress.html` for other strings; none pins the reviews panel's labels, so they stay green.
- `claude/tests/test_host_layer.py:283-325` (`ReviewLap`): pins host-claude.md, not these files; untouched.
- No test pins the glossary's "Codex" row or `AGENTS.md`'s "no other reviewer". `codex/tests/test_sites.py:148` writes its own template string, unaffected. No pinning test is missing from `files`.

## New names

- `ReviewerWording` (class, `claude/tests/test_host_layer.py`): asserts the glossary rows, `AGENTS.md`'s opening sentence and the progress page's two labels carry the new wording and no removed phrase.
