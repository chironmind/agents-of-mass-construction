---
type: log
summary: "Pre-review gate of phase-3/wave-2/give-repo-relative-paths-in-the-common-procedures: each round's checker notes, word for word."
---

## Round 1 (full)

- Checked: 353a89b5
- Send-backs: 0 of 2, revision: draft
- Commands before the checker, in the worktree: the brief's `test` (whole; it holds no removal), the spec's six `checks` and `amc_check.py diff` against `amc/d0002/phase-3`, all ok (whole repo: `leak check: 0 hits; run-time names: read`); suites ran with `TMPDIR` under `~/Projects/amc-probes/` and `PYTHONDONTWRITEBYTECODE=1`.

read: docs/deliverables/d0002-release-4-open-source/phase-3/wave-2/give-repo-relative-paths-in-the-common-procedures.md, docs/deliverables/d0002-release-4-open-source/spec.md, docs/deliverables/d0002-release-4-open-source/phase-3/plan.md, common/tests/test_common_layer.py, docs/GLOSSARY.md, diff, common/reference/stage-common.md, common/reference/stages/build.md

pass

I found no new notes.

- Behaviour: all four edits match the brief and the plan's form, word for word where the brief fixes the words.
  - The Documents bullet now points to the "Hand-in" form.
  - `## Hand-in` has the new opening phrase and the new path-form paragraph.
  - The `full` bullet of Pre-review gate step 2 has the `Must read:` and `read:` sentences.
  - Build step 2 gives B's path from the project root and `<worktree-root>/phase-<N>-<S>`.
- Form written once: it lives only in `## Hand-in`. The other three places point to it or use its `<worktree-root>/phase-<N>-<S>` form.
- Host-neutral: the new text names no host-only step and no model alias. `~/…` and `../…` are not in `HOST_ONLY`.
- Nothing else changed: the diff touches only those two files and only those four places.
- The brief's test would fail if the change were undone: it checks that the old phrases ("absolute" in the Documents bullet, "by absolute path" in `## Hand-in`, "absolute" in build step 2) are gone. It also checks each new exact string, including the file-tool clause, the keep-paths-out list and the gate's `read:` sentence. Reverting any edit fails at least one check.
