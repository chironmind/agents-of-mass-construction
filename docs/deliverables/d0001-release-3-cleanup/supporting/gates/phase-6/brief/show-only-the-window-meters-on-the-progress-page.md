---
type: log
summary: Pre-review gate of phase-6/brief/show-only-the-window-meters-on-the-progress-page: each round's checker notes, word for word (RULE-11).
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Disposition (orchestrator, 2026-11-29): G1-1 blocking, sent back. The orchestrator ran the note's search at HEAD: `git grep -n -E '[.]sum' -- claude/templates/progress.html` prints `:149`, `:374` (`p.plan.summary`) and `:608` (`s.spec.summary`), so the brief's `test` cannot pass after a correct build. The `read:` line holds every path under the task's `Must read:`.

I found one blocking note. The brief's `test` cannot pass as written; I checked the brief's other claims and found nothing else wrong.

Checks 1 to 3:
- **Check 1:** wave, title and `files` match row 3 of the plan.
- **Check 2:** `## New names` is `none`. Neither wave-1 sibling touches `progress.html`, `host-claude.md` or `test_host_layer.py`, so nothing is created twice.
- **Check 3:** no design folder exists, and the brief carries the plan's "Usage windows" section.

Search forms and removals:
- **S2 forms:** the brief's `u[.]tokens` finds only `progress.html:489`, the same line the plan's `\.tokens\b|"tokens"` finds. I found no line that one form finds and the other misses.
- **Removals:**
  - Every helper, constant and CSS rule the brief removes has no use in the code that stays: `ROLES`, `stageKey`, `byKey`, `roleKey`, `numCell`, `compact(`, `.sum`, `.num`, `.sm`, `.role`, `tr.grp`, `h3.minor` and `.grid.even`.
  - Its keeps are right: `.subj` (`progress.html:410`), `STAGES`, `num`, `.tablewrap` and `h3` (`:344`) are all still used.
  - `host-claude.md` has one hit, at line 46.

read: ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-6/wave-1/show-only-the-window-meters-on-the-progress-page.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-6/plan.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/spec.md, ~/Projects/amc/docs/GLOSSARY.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-6/wave-1/merge-the-duplicated-readers-in-the-common-checks.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-6/wave-1/take-usage-by-deliverable-and-the-token-report-out-of-the-claude-hosts-status.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md

notes:
G1-1 [blocking] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-6/wave-1/show-only-the-window-meters-on-the-progress-page.md:10 — The `test`'s `! git grep -n -E '…|[.]sum' -- claude/templates/progress.html` always fails. The `[.]sum` alternative matches `.summary` in code the brief keeps: `claude/templates/progress.html:374` (`p.plan.summary`) and `:608` (`s.spec.summary`). So `test` cannot exit 0 after a correct build, and the builder cannot satisfy it without breaking the page's plan summary and lede. Evidence: reproduced with `git grep -n -E '[.]sum' -- claude/templates/progress.html` at HEAD, which prints `:149` (the `.sum` CSS rule, to be removed), `:374` and `:608`. Origin: new in this work. The brief's own leftover check (Context, "Leftover check") does not list `.sum`, so the two disagree. — Replace `[.]sum` in the `test` with a pattern that matches only the removed code: `^[.]sum |"sum"` (the CSS rule at `:149` and the `el("p", "sum")` calls at `:504, :536`). Or drop it and rely on the `[Tt]oken` and `compact[(]` terms, which already catch those lines.

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 1 of 2, revision: draft
- Disposition (orchestrator, 2026-11-29): pass; G1-1 is resolved and no new note is raised. The fix writer's own report: the note's first suggestion, `^[.]sum |"sum"`, put a double quote inside the double-quoted `test` string, so it used `^[.]sum |const sum ` in the `test` and in the leftover check. Orchestrator evidence: `git grep -n -E '^[.]sum |const sum ' -- claude/templates/progress.html` at HEAD prints `:149`, `:504` and `:536` only.

G1-1 [blocking] resolved

The fix replaces `[.]sum` with `^[.]sum |const sum `. At HEAD, `git grep -n -E '^[.]sum |const sum ' -- claude/templates/progress.html` prints only these lines:
- `:149`, the `.sum` CSS rule, which the brief removes.
- `:504`, the `const sum` line in the `renderClaude` body, which the brief removes.
- `:536`, the `const sum` line in the `renderCodex` body, which the brief removes.

It no longer matches the lines the brief keeps: `:374` `p.plan.summary` and `:608` `s.spec.summary`. A grep of the full `test` pattern's hits for `summary` returned nothing. The Leftover check was updated to the same pattern, so the two now agree.

No new notes.

pass
