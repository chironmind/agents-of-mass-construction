---
type: log
summary: Pre-review gate of phase-2/brief/write-the-lean-charter-and-its-claude-addendum: each round's checker notes, word for word (RULE-11).
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Disposition (orchestrator, 2026-11-23): one blocking note, G1-1, kept blocking: the brief's own check cannot pass after a correct move. It goes to a fresh writer and is fixed now (send-back 1 of 2). Checked first: `grep -nE 'deliverables\.md +' common/CHARTER.md` hits line 234, inside the indexed tree the brief moves into `session.md`, and the plan's row for that move (`phase-2/plan.md` → `## Approach`) gives the same three searches, "each no hit". The plan's row changes with the brief, as a RULE-16 small correction committed alone and rechecked by the plan's gate. No known-issues line is written.

One new blocking note; the draft otherwise holds up. Both extra checks pass: wave 2, title and `files` match the plan's row, and the brief is alone in its wave so nothing it creates can collide.

I also checked these cited facts against the tree. They hold:
- `ADDENDUM` at lines 187-192 and the test at 224-227 of `claude/tests/test_host_layer.py`.
- The `_md_keys` charter form in `tools/backlog.py`.
- `session.md` → `## Setup`, "Asking the user" and its "One plain question per call" bullet.
- `defaults.json` `caps`.
- `settings.md` "Document caps" and "Risk check".
- `claude/AGENTS.md` → "At each new Claude Code or Codex release".
- `host-claude.md` "Design" and "Models".
- No test other than the two named ones reads the charters.
- The whole-word `demo` hits outside the charter files all match the plan's "Brief 5's whole-word hits" list plus Codex's lines.
- `tried on` has no hit in the guides yet, but wave-1 brief 3 adds it and is in `depends_on`.

read: ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-2/write-the-lean-charter-and-its-claude-addendum.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/plan.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/spec.md, ~/Projects/amc/docs/GLOSSARY.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md

notes:
G1-1 [blocking] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-2/write-the-lean-charter-and-its-claude-addendum.md:35 — The third move check, `git grep -nE "deliverables\.md +"` over `common/reference` and `claude/reference` "each no hit", cannot pass once the move is done. The brief says to run it after the move. The tree it must add to `session.md` has the line `deliverables.md` followed by spaces and "identity, layout and active-deliverable index" (old `common/CHARTER.md` line 234). That line matches the regex. Evidence: code path. The search returns nothing in `common/reference` and `claude/reference` today, and the move itself adds a hit. The other two searches (`wave-1/`, `<brief>.md`) do pass, because the indexed tree writes `wave-N` and has no `<brief>.md`; those two catch the legacy tree. Origin: new in this work, and the plan's Moves table carries the same wording. The builder will either fail its own check or alter the approved tree to dodge the regex. — Change the third check so it catches only the legacy tree and spares the indexed `deliverables.md` line. For example, drop it, since the first two already catch the legacy tree. Or point it at a legacy-only string such as `legacy-d0001-handoff` or `spec.md` directly under `docs/`. Or say that a hit on the indexed tree's own `deliverables.md` line is expected. Keep the plan's table row consistent with whichever you choose.

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 1 of 2, revision: draft
- Disposition (orchestrator, 2026-11-23): a fresh writer fixed the open notes. The checker finds each resolved and raises no new note: the gate passes. Nothing is deferred and no known-issues line is written.

pass

G1-1 [blocking] resolved. The third check is now `git grep -nE "^  spec\.md$"`.
- It matches only the legacy tree's line 205 of `common/CHARTER.md`, `  spec.md` with nothing after it.
- The indexed tree's lines don't match it. `spec.md, risks.md, design/` is at line 243 with a different indent and trailing text. The `deliverables.md` line (234) is no longer a target.
- The `git grep` over `common/CHARTER.md`, `common/reference` and `claude/reference` returns only `common/CHARTER.md:205`. It finds nothing in the two reference folders today, so a correct move leaves it empty there, and a copy of the legacy tree would trip it.
- The brief and the plan's Moves row (commit 2ad41b56) now carry the same wording.

read: diff

## Round 3 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: blocker fix of lap 1
- Disposition (orchestrator, 2026-11-23): a fresh writer fixed L1-5 of review lap 1 (`supporting/reviews/phase-2/briefs/lap-1.md`, triage in `triage.md` beside it) and proved the new `test` shape with stand-ins for each step. The checker finds it resolved and raises no new note: the gate passes. Review coverage: not re-reviewed until lap 2. No known-issues line is written.

The diff adds `s=$?` straight after the validation chain, then runs the `rm -rf`, then `exit $s`. A failing suite or backlog check now gives a non-zero exit, because the `&&` chain short-circuits and `$?` is captured before the cleanup. The diff changes only the `test:` line, so nothing else needed checking. I read the shell logic and did not run the suites.

L1-5 [blocking] resolved

pass
