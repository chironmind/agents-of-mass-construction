---
type: log
summary: Pre-review gate of phase-3/wave-3/add-the-agents-line-and-the-sandbox-fact: each round's checker notes, word for word.
---

## Round 1 (full)

- Checked: a43c3bb7
- Send-backs: 0 of 2, revision: draft

I checked the change against the brief, the plan's brief 6 paragraph and F5, and found nothing to note.

- **Commands block:** `bash tools/leak-check.sh` follows the `backlog.py check` line, with a `#` comment like the others. The unittest line's `# the backlog check` comment is left as the brief says.
- **Line after the block:** the paragraph is word for word the brief's text, with only the first word capitalised.
- **`tools/` row:** it reads "the backlog check (`backlog.py`) and its tests, and the leak check (`leak-check.sh`) and its test".
- **`docs/KNOWN-ISSUES.md`:** only the C6 entry and its blank-line separator are removed. Six entries remain: four from 2026-11 and the two from 2026-12-03.
- **`claude/AGENTS.md`:** the block is headed exactly "Checked 2026-12-03 with Codex CLI 0.172.0 (d0002 phase 3 plan):". It sits after the 2026-11-19 block and before `## After a run on a project`. It has one bullet, which matches F5 and the brief's wording, including the not-re-probed lap and the phase 1 first-probe sentence.
- **Nothing else changed:** the diff touches only these three files, and none is under the Codex edition.
- **Would the brief's test fail on undo?** Yes. Undoing any one edit trips a specific assertion: the command in the block, the line after the block, the `tools/` row, the block heading, the F5 phrases, the C6 decision citation, or the entry count of 6.
- **Pinned tests:** the new block holds none of the words `claude/tests/test_host_layer.py` bars from `claude/AGENTS.md`, and the Layout section is untouched.
- **Glossary:** the new text uses "leak check" and "personal data" as `docs/GLOSSARY.md` defines them.

read: docs/deliverables/d0002-release-4-open-source/phase-3/wave-3/add-the-agents-line-and-the-sandbox-fact.md, docs/deliverables/d0002-release-4-open-source/phase-3/plan.md (lines 37-41, 184-199), claude/tests/test_host_layer.py (lines 223-232, 244-249), docs/GLOSSARY.md, diff, AGENTS.md, claude/AGENTS.md, docs/KNOWN-ISSUES.md

pass
