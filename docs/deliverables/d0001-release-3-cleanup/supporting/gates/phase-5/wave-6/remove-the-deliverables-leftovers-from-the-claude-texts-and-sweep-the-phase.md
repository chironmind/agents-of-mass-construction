---
type: log
summary: Pre-review gate of phase-5/wave-6/remove-the-deliverables-leftovers-from-the-claude-texts-and-sweep-the-phase: each round's checker notes, word for word (RULE-11).
---

## Round 1 (full)

- Checked: 521cfd8c
- Send-backs: 0 of 2, revision: draft

read: docs/deliverables/d0001-release-3-cleanup/phase-5/wave-6/remove-the-deliverables-leftovers-from-the-claude-texts-and-sweep-the-phase.md, docs/deliverables/d0001-release-3-cleanup/phase-5/plan.md, docs/deliverables/d0001-release-3-cleanup/phase-5/codex-handoff-1.md, AGENTS.md, docs/GLOSSARY.md, diff, claude/AGENTS.md, claude/agents/amc-builder.md, claude/reference/host-claude.md, claude/templates/progress.html, claude/templates/project-agents.md, claude/tests/test_host_layer.py

I found no new notes. I checked the diff against the brief line by line. I did not rerun any suite or sweep; the gate already ran them.

- host-claude.md: matches the brief.
  - The progress-page sentence, both clear forms and the `Deliverable:` paragraph are as specified.
  - "Deliverable boundary" keeps only the three items the brief lists, and the `next_deliverable` paragraph is unchanged.
  - The legacy-layout clause and the "deliverable boundary hook" mention are gone. No `##` heading changed, so `pbbm/SKILL.md`'s citation of "Deliverable boundary" still resolves.
- progress.html: `renderDeliverables` matches the brief.
  - It uses `const dv = obj(s.deliverable)`, and `scope` and the panel show when `dv` is set.
  - The rows still come from `s.deliverables`, `more` is unchanged, and the blockers loop is gone.
  - The ids `scope`, `next-more` and `deliverables-panel` and the `fill("deliverables", rows)` call are kept.
  - No other `indexed` or `start_blockers` remains in the page.
- project-agents.md: its wording matches root `AGENTS.md` → "Built with AMC".
- amc-builder.md: the example path is `docs/deliverables/d0001-news/phase-1/wave-2/fetch-feeds.md`, and the section is still one sentence.
- claude/AGENTS.md: the layout row and the two branch lines match the brief. The added `<id>` in the first branch name is consistent with the second line and is not a defect.
- test_host_layer.py:
  - Every line the brief names is changed as specified.
  - The `legacy` allowance is replaced by `self.fail`, which is stricter, so nothing is weakened.
  - The progress-page test gains the two `assertNotIn` checks.
  - `"the deliverable boundary hook"` leaves the host-files list.
  - `:190` (`assertNotIn("legacy", text)`) and `names the active deliverable` are kept.
- Builder's rename of the boundary-hook test: accepted. The `assertNotIn("def deliverable_boundary", ...)` line is unchanged, so the test still proves the same thing. The rename was needed because `X` exempts only `assertNotIn(` lines and the old `def` line matched S2.
- Builder's `unsettled` (`codex/origin.json:3`): accepted. The `"layout": "shared common runtime plus Codex host"` line is a descriptive key in Codex's own file, not a deliverable layout. This change cannot touch it, and I cannot check Codex's plan without reading outside my inputs.

pass
