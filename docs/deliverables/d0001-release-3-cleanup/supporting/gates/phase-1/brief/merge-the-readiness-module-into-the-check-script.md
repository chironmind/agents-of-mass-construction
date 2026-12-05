---
type: log
summary: Pre-review gate of phase-1/brief/merge-the-readiness-module-into-the-check-script: each round's checker notes, word for word (RULE-11).
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Disposition (orchestrator, 2026-11-23): two minor notes, G1-1 and G1-2. Both go to a fresh writer and are fixed now, neither deferred, by the owner's standing answer, `docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md`. The session has not checked them against the code; the writer reads the lines each names. One more thing goes to the same writer, from the session's own reading of the draft's frontmatter and not from the checker: the `test` field reads `export TMPDIR=~/Projects/amc-probes/<new dir> && …`, a placeholder a shell cannot run as written (the angle brackets are redirects), with no `mkdir -p` before it. The writer gives it a real folder name, created first, as the other briefs' tests do; the recheck is given this too. No known-issues line is written.

Two minor notes on the brief. Extra check 1 passes (wave 5, title and the seven `files` match the plan's row 5 of the table). Extra check 2 has nothing to compare, since the brief has no wave mate.

I also checked these claims by `git grep` and `sed` of the working tree and they hold:
- The five `Lifecycle(_Core(), …)` calls plus `set_host`'s `module.core = _Core()` are the only `_Core()` uses that stay.
- No `ROW`, `NEEDS`, `POLICY` or `ORIGINS` name collides at the top level of `amc_check.py`.
- `KNOWN_ISSUES` has the same value in both files.
- `amc_check.py` already imports `hashlib`, `re` and `json`.
- The only test hits for `amc_readiness` are in `claude/tests/test_host_layer.py`.
- The Touches re-points work with `tools/backlog.py`'s `_check_touches`: B20, B21 and B22 are open and read the current file, while B3 and B4 are read at the parent of their first commit.
- The leftover-check allowed list matches the current hits in the non-record files.

The tree is at the pre-brief-1 state (for example `OLDER` is still there), so I could not check the brief's claims about briefs 1 to 6 against code.

read: ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-1/wave-5/merge-the-readiness-module-into-the-check-script.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-1/plan.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/spec.md, ~/Projects/amc/docs/GLOSSARY.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md

notes:
G1-1 [minor] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-1/wave-5/merge-the-readiness-module-into-the-check-script.md:66-69 — Trigger: the builder drops `sys.path.insert` and `import amc_readiness` from `test_candidate_issues_keep_their_four_parts…`, as the brief says. Consequence: `import sys` at `claude/tests/test_host_layer.py:12` is then unused, because line 168 is the file's only use of `sys.`. The brief does not name that import, so a builder following it literally leaves orphaned code. This is the G2 habit of deleting code a change leaves without a caller, and the checker is meant to note it. Evidence: code path. `grep -n "sys\." claude/tests/test_host_layer.py` finds only line 168. The file also has no `amc_check` import today, so the `importlib.util` branch is the one that applies. Origin: new in this work. Change: add "and remove `import sys` if nothing else in the file uses it" to that bullet, and say the `importlib.util` loader is the one to use because the file imports no `amc_check`.
G1-2 [minor] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-1/wave-5/merge-the-readiness-module-into-the-check-script.md:86 — Trigger: the brief cites `docs/KNOWN-ISSUES.md:22, 28, 32` by line number, and the leftover-check paragraph at line 102-103 repeats it as "three location lines". RULE-2 says a citation into another document uses its section heading, not line numbers. Consequence: if that file's lines shift, the builder cannot tell which lines "stay". Evidence: code path. `git grep -n amc_readiness -- docs/KNOWN-ISSUES.md` currently hits exactly lines 22, 28 and 32, so the numbers are right today but fragile. Origin: new in this work. Change: identify them by their content instead, for example "the three `docs/KNOWN-ISSUES.md` lines whose location is `common/scripts/amc_readiness.py` (Implementation L1-4 and the two R3 L1-3 lines)". The plan already names them that way.

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 1 of 2, revision: draft
- Disposition (orchestrator, 2026-11-23): a fresh writer fixed G1-1, G1-2 and the session's own observation of round 1, which the recheck was given as O1-1. The checker finds all three resolved and raises no new note: the gate passes. Nothing is deferred and no known-issues line is written.

All three given notes are resolved by the diff, and the diff raises no new note on a changed line.

- G1-1: the host-layer bullet now removes `import sys` if nothing else uses it, and names the `importlib.util` loader because the file imports no `amc_check`.
- G1-2: the KNOWN-ISSUES lines are now identified by their content, and the leftover check says the same.
- O1-1: the `test` field now runs `mkdir -p $HOME/Projects/amc-probes/d0001-p1-b7` before the `TMPDIR` export. The brief's text names that folder and tells the builder to remove it after the last suite and the leftover check.

notes:
G1-1 [minor] resolved
G1-2 [minor] resolved
O1-1 [minor] resolved

## Round 3 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: RULE-16 small correction
- Commands (orchestrator, in the main checkout, both pass): `amc_check.py frontmatter <the brief>` (ok); `amc_check.py caps docs/deliverables/d0001-release-3-cleanup` (ok). The spec's `doc_checks` is empty.
- Diff given to the checker: `git diff 381f82c9 -- docs/deliverables/d0001-release-3-cleanup/phase-1/wave-5/merge-the-readiness-module-into-the-check-script.md` (`381f82c9` is round 2's commit). It shows the correction (`785bdf4e`) and `status: draft` to `status: approved`, which is the owner's approval of the brief set.
- The note, D2, is the session's own, given to the checker word for word: the brief's `## Task` moves "every function and constant" of `common/scripts/amc_readiness.py` into `common/scripts/amc_check.py`, and its `## Context` and `## New names` list them by name ("Constants keep their names: `POLICY_PATH`, `POLICY`, `ROW`, `NEEDS`, `ORIGINS`"). Brief 6 ("Merge the committed checks into one", merged after this brief was approved) added one more module-level constant to `amc_readiness.py`: `_UNBOUND = object()` (line 52), the sentinel default of `_review(core, src, path, digest=_UNBOUND)`, which keeps a triage review ref with a null `sha256` refused with "Triage review identity changed". The brief's lists do not name it, so a builder working from them could leave it behind or rename it, and a checker would find a moved name the brief does not list.
- Disposition (orchestrator, 2026-11-23): found by the session while checking the wave 4 approval brief writer's doubt against this brief (`supporting/issue-candidates.md`). A fresh writer added `_UNBOUND` to the brief's two lists of constants (`785bdf4e`, "RULE-16 correction"); it reported no other mismatch between the brief's lists and the module's names. The checker finds D2 resolved, no collision in `amc_check.py`, every name of the module covered and every listed name still there, and raises no note: the gate passes. The checker read the module as a listing of its names, not whole; the session's own listing of its module-level names and functions agrees with it.

D2 [blocking-or-original tag kept] resolved. Both the "Constants keep their names" bullet (Context) and the constants entry (New names) now name `_UNBOUND`. The bullet states what it is (`_UNBOUND = object()`, added by brief 6, the default of `_review`'s `digest`), that it moves with `_review` (which becomes `_readiness_review`), that it keeps its name, and that the default stays the sentinel so a null `sha256` is still refused. This matches amc_readiness.py lines 52 and 55.

Meaning kept: the `KNOWN_ISSUES` sentence and the collision sentence are unchanged. Every function and constant still moves, constants keep their names, private helpers take `_readiness_`, and no behaviour changes.

Collision: `grep _UNBOUND common/scripts/amc_check.py` has no hit.

Coverage of amc_readiness.py as it stands:
- Constants `POLICY_PATH`, `POLICY`, `ROW`, `NEEDS`, `ORIGINS`, `_UNBOUND` are listed. `KNOWN_ISSUES` is handled by the existing sentence.
- Private helpers `_saved`, `_block`, `_review`, `_line_in`, `_listed`, `_in_history`, `_answered` are listed.
- Public `policy`, `triage`, `known_issue`, `effective` are listed.
- Every listed name still exists in the module.

The diff has no other change. The one other line is `status: draft` → `status: approved`, the owner's approval, which is not part of this revision. The frontmatter is intact.

No new note.

read: diff, ~/Projects/amc/common/scripts/amc_readiness.py (as a name listing by grep), ~/Projects/amc/common/scripts/amc_check.py (grep for _UNBOUND), the brief (grep for the public names)

pass
