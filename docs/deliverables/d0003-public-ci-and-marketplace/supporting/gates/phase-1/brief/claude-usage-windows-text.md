---
type: log
summary: Pre-review gate of phase-1/brief/claude-usage-windows-text: each round's checker notes, word for word.
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Commands before the checker: `frontmatter` ok, `caps` ok; the spec has no `doc_checks`; the orchestrator also decoded the `test` value with `json.loads` and parsed it with `bash -n -c`: ok

read: docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-3/claude-usage-windows-text.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-1/plan.md, docs/deliverables/d0003-public-ci-and-marketplace/spec.md, docs/GLOSSARY.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-3/agents-follow-conventions.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-3/intake-resemble-question.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-3/codex-brief-step.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md

Checks 1 to 3 and 5 hold: the wave, title and `files` match the plan's `## Briefs` row; it creates nothing another wave-3 brief creates; `depends_on` covers `claude-usage-windows-unknown`, plus `test-temp-folder-in-project`, which the plan's wave 1 puts before it. The `host-claude.md`, `session.md`, `claude/AGENTS.md`, `claude/GLOSSARY.md`, `CLAUDE.md` and `docs/KNOWN-ISSUES.md` line citations match the files. The test has no `rm`.

notes:
G1-1 [blocking] docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-3/claude-usage-windows-text.md:10 — Trigger: the `test` is `python3 -c '…'` in shell single quotes, but the Python code holds apostrophes: `"Claude's 5-hour and weekly windows are unknown"` and `"user's status line"`. The first `'` ends the shell quote. The command then breaks, or runs a mangled script, so the proving test cannot run as written and the gate cannot use it. Evidence: code path (the shell quoting of the `test` value once YAML has decoded it). Origin: new in this work. — Change: avoid the apostrophe. Put the check in a heredoc or in double quotes with `\"` escapes, or match without it (`"5-hour and weekly windows are unknown"`, `"status line at this checkout"`). Check that the decoded command parses.

G1-2 [minor] docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-3/claude-usage-windows-text.md:10 — Check 7: the `in u` tests for `Claude's 5-hour and weekly windows are unknown` and `no longer` run on raw text, with no whitespace collapse. `host-claude.md` is hard-wrapped at about 100 columns, so a correct bullet that wraps inside either phrase fails. A false failure forces the builder to arrange line breaks around the test. Evidence: code path (`u` is the raw `## Usage` slice). Origin: new in this work. — Change: collapse first (`u=re.sub(r"\s+"," ",u)`) before the `in` tests.

G1-3 [minor] docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-3/claude-usage-windows-text.md:10 — Check 6: the Task and Context tell the builder to write items the `test` does not assert, so a minimal text that skips them passes. Not asserted:
- the notice's once-per-run wording and its naming of `amc_statusline.py`;
- that deleting the key and `amc-usage.json` removes it, and that AMC changes neither;
- that the notice reads only that one key and says nothing when it is missing;
- the usage gate bullet keeping `usage.default_lap_pct` (the test only asserts `default_spawn_pct` is gone);
- the `<check> budget` sentence "its own ledger and Codex's session files under `~/.codex/sessions/`";
- `session.md` step 3 keeping "it is idempotent" (the test only asserts "vendor split" is gone).
Evidence: code path (the `ok` list in `test`). Origin: new in this work. — Change: add whitespace-collapsed asserts for each, with the expected phrases taken from the plan's row 9 and the brief's Context.

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 1 of 2, revision: draft
- Commands before the checker: `frontmatter` ok, `caps` ok; the spec has no `doc_checks`; the decoded `test` parses with `bash -n -c` and holds no `rm`; the writers' stray check passed

G1-1 [blocking] resolved
G1-2 [minor] resolved
G1-3 [minor] resolved

G1-1: the new `test` has no apostrophes. The checks that held them now use "5-hour and weekly windows are unknown" and "status line at this checkout". The Python code sits in shell single quotes with newlines and double quotes inside. The gate reports that the decoded command parses.

G1-2: the test now collapses whitespace with `n=lambda s:re.sub(...)`. It applies this to the `## Usage` slice and to `session.md` before the `in` tests. The existing `session.md` text "it is" / "idempotent" is split across lines 59 and 60, so the collapse makes `it is idempotent` match.

G1-3: the test now asserts every item the note listed, and the brief lists the same strings for the builder. They are: "once per run", "amc_statusline.py", "deleting that", "AMC changes neither", "only that one key", "say nothing", "usage.default_lap_pct", "its own ledger and Codex", the session-files phrase, and "it is idempotent" kept. The phrases follow plan row 9 and the brief's Context.

No new notes on the changed lines.

## Round 3 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: lap 1 fix
- Commands before the checker: `frontmatter` ok, `caps` ok; the spec has no `doc_checks`; the decoded `test` parses with `bash -n -c` and holds no `rm`; the writers' stray check passed

L1-2 [blocking] resolved. The diff adds claude/tests/test_usage.py to this brief's leftover-check exceptions, for `AMC_CLAUDE_USAGE`, `amc-usage.json` and `amc_statusline.py`. That matches the plan's `### Lines that stay`. Row 2's labels are rightly left out, since this brief's leftover names don't include them. The `test` is unchanged. I raised no new note.

pass
