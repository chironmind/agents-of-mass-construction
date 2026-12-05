---
type: log
summary: Pre-review gate of phase-6/wave-1/show-only-the-window-meters-on-the-progress-page: each round's checker notes, word for word (RULE-11).
---

## Round 1 (full)

- Checked: 87f46b74
- Send-backs: 0 of 2, revision: draft

read: docs/deliverables/d0001-release-3-cleanup/phase-6/wave-1/show-only-the-window-meters-on-the-progress-page.md, docs/deliverables/d0001-release-3-cleanup/phase-6/plan.md, docs/deliverables/d0001-release-3-cleanup/spec.md, docs/GLOSSARY.md, diff, claude/reference/host-claude.md, claude/templates/progress.html, claude/tests/test_host_layer.py

I found no contradiction, gap, glossary misuse or brief deviation in the change.

- Removed code: `renderClaude`, `renderCodex`, `ROLES`, `compact`, `numCell`, `stageKey`, `byKey`, `roleKey`, the `.sum` rule, `h3.minor` and `.grid.even` are gone, and no caller remains. The `.data` rules still in use (`.subj`, the base `th`/`td` rules) stay.
- Kept as the brief says: `STAGES`, `num`, `WINDOWS`, `.tablewrap`, `renderMeters` and `tick`.
- Page markup: the section heading reads "Usage windows" and the section holds only `#meters`.
- Host file: "Usage" matches the brief's replacement text. Line 46 and every `##` heading are unchanged.
- Test: the new assertions use literal expected strings, and the `Usage windows` and `u.tokens` checks would have failed before the task. No test was weakened.
- Leftover check: by my grep, the only hits are `claude/reference/host-claude.md:46` and the new absence-check line in `claude/tests/test_host_layer.py`.

pass
