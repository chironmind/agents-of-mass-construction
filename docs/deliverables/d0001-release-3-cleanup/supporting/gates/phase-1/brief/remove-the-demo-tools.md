---
type: log
summary: Pre-review gate of phase-1/brief/remove-the-demo-tools: each round's checker notes, word for word (RULE-11).
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Disposition (orchestrator, 2026-11-23): one minor note, G1-1. It goes to a fresh writer and is fixed now, not deferred, by the owner's standing answer, `docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md`. Checked first: the draft's `test` starts `TMPDIR=~/Projects/amc-probes/brief-1 python3 -m unittest …` with no `mkdir -p` before it, and `ls -d ~/Projects/amc-probes/brief-1` finds no such folder. That Python then falls back to `/tmp` is the checker's statement, not checked by the session. No known-issues line is written.

I found one minor note. Both extra checks pass: the frontmatter matches the row, and the two briefs of the wave share no created name.

Extra check 1: the brief's `wave` (1), title and `files` list match brief 1's row in the plan's `## Briefs` table exactly.

Extra check 2: this brief's `## New names` is `none`. Brief 2 creates `POLICY_PATH`, `readiness_adoption`, a test and `codex-handoff-1.md`, and none of those appear in this brief. The two briefs also share no file.

Facts I checked against the repository at HEAD:
- Every line the brief names in `claude/AGENTS.md`, `AGENTS.md`, `claude/tests/test_host_layer.py:215` and the four `docs/BACKLOG.md` Touches lines (795, 798, 825, 909) is at the stated line.
- The grep over `docs` (less `docs/supporting`, `docs/deliverables` and `docs/deliverables.md`), `codex/` and the repository root finds no other line naming the demo tools. Nothing else in a test, skill or reference names them. The only other hits are `docs/BACKLOG.md:909` and the `docs/GLOSSARY.md` "demo tools" row, both of which the brief handles.
- The leftover grep with `-wF` does not match Codex's `amc_audit.py` or `test_restart_…`.

read: ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-1/wave-1/remove-the-demo-tools.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-1/plan.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/spec.md, ~/Projects/amc/docs/GLOSSARY.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-1/wave-1/write-codex-handoff-1-and-add-the-readiness-names-it-gives-codex.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md

notes:
G1-1 [minor] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-1/wave-1/remove-the-demo-tools.md:10 — Trigger: the builder runs the `test` command as written, `TMPDIR=~/Projects/amc-probes/brief-1 python3 -m unittest …`. The command never creates `brief-1`, and `ls` shows `~/Projects/amc-probes/brief-1` does not exist. Line 34 says only "removed after". Python's `tempfile` skips a `TMPDIR` that is not a directory and silently falls back to `/tmp`. The suite would then run in `/tmp`, which `AGENTS.md` → `## Commands`, the spec's `## Constraints` and RULE-22 forbid, and nothing would report it. Evidence: code path (`tempfile` candidate order) and `ls` (folder absent). The same plan's brief 2 shows the fix: its `test` starts with `mkdir -p $HOME/Projects/amc-probes/d0001-p1-b2 &&`. Origin: new in this work. — Change the `test` to `mkdir -p $HOME/Projects/amc-probes/brief-1 && TMPDIR=$HOME/Projects/amc-probes/brief-1 python3 -m unittest claude.tests.test_host_layer && …`. Also say at line 34 to create the folder first and remove it after the last suite and leftover check.

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 1 of 2, revision: draft
- Disposition (orchestrator, 2026-11-23): a fresh writer fixed G1-1. The checker finds it resolved and raises no new note: the gate passes. Nothing is deferred and no known-issues line is written.

The diff settles G1-1, and I have no new note. It changes only the `test` line and line 34.

- The `test` line now starts with `mkdir -p $HOME/Projects/amc-probes/brief-1 &&` and sets `TMPDIR=$HOME/Projects/amc-probes/brief-1`. That is the fix the note asked for.
- Line 34 now says to create the folder first. It gives the `mkdir -p` command and the reason: `tempfile` silently falls back to `/tmp` when `TMPDIR` is not a directory. It also says to remove the folder after the last suite and the leftover check.

pass
