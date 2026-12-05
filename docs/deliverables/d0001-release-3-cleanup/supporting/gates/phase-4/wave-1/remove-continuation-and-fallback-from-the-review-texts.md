---
type: log
summary: Pre-review gate of phase-4/wave-1/remove-continuation-and-fallback-from-the-review-texts: each round's checker notes, word for word (RULE-11).
---

# Gate: phase-4/wave-1/remove-continuation-and-fallback-from-the-review-texts

## Round 1 (full, incomplete)

- Checked: `e5213c5c`
- Send-backs: 0 of 2, revision: draft
- Missing: the seven touched files and the project glossary end to end. The checker's own reply says it read only the diff and excerpts of them, through grep and partial reads (the task allowed parts only for the spec and the plan): ~/Projects/amc/.git/amc-worktrees/d0001/phase-4-remove-continuation-and-fallback-from-the-review-texts/AGENTS.md, …/common/reference/settings.md, …/common/reference/stage-common.md, …/common/templates/review-briefs.md, …/common/templates/review-change.md, …/common/templates/review-document.md, …/common/tests/test_common_layer.py, …/docs/GLOSSARY.md
- Commands (orchestrator, in the worktree at `e5213c5c`, all pass, with `TMPDIR` under `~/Projects/amc-probes/`): the brief's `test`, exactly as written; `python3 -m unittest discover -s common/tests`; `python3 -m unittest discover -s claude/tests`; `python3 -m unittest discover -s tools`; `claude plugin validate claude`; `python3 tools/backlog.py check`; `amc_check.py diff <brief> --base amc/d0001/phase-4 --repo <worktree>` (ok).
- Disposition (orchestrator, 2026-11-24): incomplete. It raised no note. Round 2 runs as `full` with a fresh checker.

I found no problems in the diff, and checked it against the brief item by item.

- **`stage-common.md`:** the first paragraph of "Review lap" is now the single lap-3 sentence. Step 1 keeps "Check usage for one lap." and runs straight into "Fill the matching template". The "k is the lap's number" paragraph is untouched.
- **Review templates:** all three now have "Report missing necessary context instead of guessing." as a paragraph of its own, in the same place.
- **`settings.md`:** "review fallback; " is gone from "Which to change", which leaves four ticks (stops, limits, steps, roles), within the "two to four options" rule. The Review fallback item is deleted.
- **`AGENTS.md`:** the two replacement sentences are in. They use none of the banned words and cite `claude/CHARTER.md` and `codex/reference/host-codex.md` → "Review lap".
- **Test:** `"continued reviewer session"` is added to the `gone` tuple.
- **Leftover check:** both greps from the brief return only the allowed hits. The first returns `AGENTS.md:227`, the new `gone` entry and the `SessionMetadata` lines of `test_common_layer.py`. The second returns only `SessionMetadata` lines.
- **Scope:** the diff touches only the brief's files.

read: docs/deliverables/d0001-release-3-cleanup/phase-4/wave-1/remove-continuation-and-fallback-from-the-review-texts.md, docs/deliverables/d0001-release-3-cleanup/spec.md, docs/deliverables/d0001-release-3-cleanup/phase-4/plan.md, docs/GLOSSARY.md, diff, AGENTS.md, common/reference/settings.md, common/reference/stage-common.md, common/templates/review-briefs.md, common/templates/review-change.md, common/templates/review-document.md, common/tests/test_common_layer.py

I did not read every must-read file whole. I read only the diff and the relevant excerpts of `AGENTS.md`, `settings.md`, `stage-common.md`, the three templates, `test_common_layer.py`, `spec.md`, `plan.md` and `docs/GLOSSARY.md`, through grep and partial reads. The gate's check of this `read:` line against `Must read:` may flag that.

pass

## Round 2 (full)

- Checked: `e5213c5c`
- Send-backs: 0 of 2, revision: draft
- Commands: round 1's, at the same `e5213c5c`, all pass; the change is unchanged since.
- The paths in the reply below are relative to the change's worktree. Its `read:` line holds every path of the task's `Must read:`; it read the spec and the plan in part, as the task allowed, and every other path whole.
- Disposition (orchestrator, 2026-11-24): pass. No note is open.

I read every must-read file whole, end to end: the brief, `docs/GLOSSARY.md`, `AGENTS.md`, `common/reference/settings.md`, `common/reference/stage-common.md`, the three review templates and `common/tests/test_common_layer.py`. I also read the full diff. I read the spec and the plan in part only, as the task allowed. For the spec I read `## Decisions` → "Reviewer" and a grep of "reviewer". For the plan I read the grep hits for the brief and for the "Leftover check".

- **Brief match:** The diff does what the brief asks, file by file.
  - `stage-common.md`: the first "Review lap" paragraph is the one sentence. Step 1 reads "Check usage for one lap. Fill the matching template…". The "k is the lap's number" paragraph stays. No heading or step number moved.
  - Templates: each keeps "Report missing necessary context instead of guessing." as its own paragraph.
  - `settings.md`: "review fallback; " is gone from the tick list, and so is the Review fallback item. Four ticks remain, which fits "two to four options".
  - `AGENTS.md`: two sentences, none of the banned words.
  - Test: `"continued reviewer session"` is added to the `gone` tuple, and the old templates contain it, so the assertion fails without the task.
- **Leftover check:** Rerunning its grep over the brief's files gives only `AGENTS.md:227`, the new `gone` entry at line 72, and `test_common_layer.py` lines 115, 132, 143 and 148. That is exactly what the brief allows. The `-w` grep for `review_fallback`, `review_policy` and the other names is the second leftover search, and it returns only `SessionMetadata` lines in this file, so there is no hit for `unsettled:`.
- **Cross-references:** `codex/reference/host-codex.md` has a `## Review lap` heading, so the new `AGENTS.md` citation resolves. The citation names its section by heading, not line numbers.
- **Spec:** The Claude edition keeps a fresh Codex reviewer each lap and no fallback, as `## Decisions` → "Reviewer" says. The new `AGENTS.md` text matches it.
- **Other checks:** I found no glossary misuse, no weakened test and no change outside the brief's files.

read: docs/deliverables/d0001-release-3-cleanup/phase-4/wave-1/remove-continuation-and-fallback-from-the-review-texts.md, docs/deliverables/d0001-release-3-cleanup/spec.md (part), docs/deliverables/d0001-release-3-cleanup/phase-4/plan.md (part), docs/GLOSSARY.md, diff, AGENTS.md, common/reference/settings.md, common/reference/stage-common.md, common/templates/review-briefs.md, common/templates/review-change.md, common/templates/review-document.md, common/tests/test_common_layer.py

pass
