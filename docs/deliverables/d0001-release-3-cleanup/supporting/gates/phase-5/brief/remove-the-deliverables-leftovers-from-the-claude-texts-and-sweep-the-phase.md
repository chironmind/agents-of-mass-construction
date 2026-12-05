---
type: log
summary: Pre-review gate of phase-5/brief/remove-the-deliverables-leftovers-from-the-claude-texts-and-sweep-the-phase: each round's checker notes, word for word (RULE-11).
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Disposition (orchestrator, 2026-11-25): G1-1 is blocking, as the checker tagged it, and goes to a fresh writer as send-back 1. G1-2 is minor, as tagged, and goes to the same writer: it is fixed now, not deferred, by the owner's standing answer, `docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md`. No severity is changed. Orchestrator evidence for G1-1: the `test` value (line 10) ends `… && git grep -n -E "$C2" -- codex; git grep -n -E "$S5" -- codex/scripts codex/tests; }; s=$?; rm -rf $P; test $s -eq 0`, so `s` is the last `git grep`'s status. The `read:` line holds every path under the task's `Must read:`. The `test` value parses as YAML and `bash -n` accepts it.

I found one blocking problem, in the brief's `test`, and one minor citation problem. The brief's claims about the Claude texts match the files. Its frontmatter `wave`, title and `files` match the plan row, and no other brief exists in wave 6. No design check applies.

I checked the brief's claims against `claude/reference/host-claude.md`, `claude/templates/progress.html`, `claude/templates/project-agents.md`, `claude/agents/amc-builder.md`, `claude/AGENTS.md`, `claude/tests/test_host_layer.py` and the project glossary. The line numbers, strings and stay-lines it names are correct: the only `fixed`-regex line in the scanned files is `host-claude.md:305`, and `docs/GLOSSARY.md:10, 21, 26, 27, 33` are the stay-lines.

read: ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-5/wave-6/remove-the-deliverables-leftovers-from-the-claude-texts-and-sweep-the-phase.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-5/plan.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/spec.md, ~/Projects/amc/docs/GLOSSARY.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md, ~/Projects/amc/claude/reference/host-claude.md, ~/Projects/amc/claude/templates/progress.html, ~/Projects/amc/claude/templates/project-agents.md, ~/Projects/amc/claude/agents/amc-builder.md, ~/Projects/amc/claude/AGENTS.md, ~/Projects/amc/claude/tests/test_host_layer.py, ~/Projects/amc/AGENTS.md

notes:
G1-1 [blocking] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-5/wave-6/remove-the-deliverables-leftovers-from-the-claude-texts-and-sweep-the-phase.md:10 — The `test` takes its exit status from the wrong command. The shape is `{ A && … && only … && git grep -n -E "$C2" -- codex; git grep -n -E "$S5" -- codex/scripts codex/tests; }; s=$?`. The `;` before the last `git grep` ends the `&&` chain, so `s` is the exit status of that last `git grep` alone. Trigger: any run of the test. Consequence, code path, not reproduced:
  - If the suites, `claude plugin validate`, `backlog.py check` or any `only` sweep check fails, the last `git grep` still runs and its status overrides the failure, so the test passes whenever Codex still has an S5 line in `codex/scripts` or `codex/tests`.
  - If Codex's change leaves no such line, the `git grep` exits 1 and the test fails even though every check passed.
  The test therefore does not prove the task (RULE-8, RULE-11). Origin: new in this work. To fix it, make the two print-only greps not decide the status, for example `{ git grep -n -E "$C2" -- codex; git grep -n -E "$S5" -- codex/scripts codex/tests; true; }` as the last element of the `&&` chain, or run them after `s=$?` is set. Then `s` is the status of the `&&` chain.
G1-2 [minor] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-5/wave-6/remove-the-deliverables-leftovers-from-the-claude-texts-and-sweep-the-phase.md:47 — The brief cites another document by line numbers instead of its section heading (RULE-2): "root `AGENTS.md:246-247`", plus `claude/skills/pbbm/SKILL.md:14-15` and `claude/AGENTS.md` lines. The root `AGENTS.md` lines move when row 5 deletes `:217-237`, and the brief's own "read the file; copy its wording" covers only that one citation. Consequence: the builder may read the wrong lines, though the brief tells it to re-find them. Evidence: code path, row 5 removes about 20 lines above them. Origin: new in this work, the same pattern as the plan's. Fix: cite the heading that holds the sentence, not line numbers.

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 1 of 2, revision: draft
- Disposition (orchestrator, 2026-11-25): pass. G1-1 and G1-2 are reported resolved and no new note is raised; no note of this subject is open. Commands: `frontmatter` and `caps` ok; the `test` value parses as YAML and `bash -n` accepts it.

I read the diff and the files named for G1-2. G1-1 and G1-2 are both resolved, and I found no new note.

G1-1: The fixed `test` has the two print-only greps in `&& { git grep -n -E "$C2" -- codex; git grep -n -E "$S5" -- codex/scripts codex/tests; true; }`. That block is the last element of the `&&` chain, inside the outer braces, so `s=$?` takes its status from the whole chain.

G1-2: The line-number citations are gone. `project-agents.md` now cites root `AGENTS.md` → "Built with AMC", and that heading exists at ~/Projects/amc/AGENTS.md:239. Its text holds the `<deliverable-root>` sentence at lines 246-247. `claude/AGENTS.md` is now cited by `## Layout` (line 14) and `## Verified tool facts` (line 99), and both headings exist. The `pbbm/SKILL.md` citation no longer carries line numbers, and that file still cites the heading at line 15.

G1-1 [blocking] resolved
G1-2 [minor] resolved
pass

## Round 3 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: blocker fix of lap 1
- Disposition (orchestrator, 2026-11-25): pass. Review finding L1-1 is reported resolved and no new note is raised; no note of this subject is open. Commands: `frontmatter` and `caps` ok; the `test` value parses as YAML and `bash -n` accepts it. The fix is reported as not re-reviewed until lap 2.

L1-1 [blocking] resolved

The diff replaces the content-based `NEW` exemption with a file-scoped one. The new filter `X` is `^(common/tests/test_deliverables\.py:|claude/tests/test_host_layer\.py:[0-9]+:.*assertNotIn\()`.
- It lets through every line of `common/tests/test_deliverables.py`. That covers row 1's filesystem assertions and the multiline `run('deliverable-recover', ...)` call.
- In `claude/tests/test_host_layer.py` it lets through only lines holding `assertNotIn(`.
- `grep -v -E "$X"` runs after the stay-line filter in `only()`, and the hit lines are `path:line:content`, so the anchors match.
- The diff also drops the `NEW` entries from the individual stay-lists. The S5 entry `common/tests/test_deliverables.py:` is no longer needed.

The file-wide exemption of the test file is covered by earlier checks:
- Rows 1, 3, 4 and 5 each end with a leftover step over their own files, and `common/tests/test_deliverables.py` is among them.
- Row 1 covers it with the S1 search.
- Row 3 covers it with its S2 and `Lifecycle` search.
- Row 4 covers it with its S3 search.
- Row 5 covers it with its S4 and S5 search.
- The plan's "Leftover check" allows each brief's new test lines that name a removed thing.
- Codex and non-test files stay unexempted, because `X` is anchored to those two paths.

I did not run the gate.

No new notes.

pass

## Round 4 (recheck)

- Checked: 7f78a9c2
- Send-backs: 0 of 2, revision: RULE-16 correction (C28, from wave 2's builder)

C28 is settled, and I raised no new note.

- **Non-failing group:** the two added greps sit inside the existing `{ git grep …; true; }` group. The group still ends in `true`, so they cannot change the test's exit status.
- **Validity:** the frontmatter loads with `yaml.safe_load`, and `bash -n -c` on the `test` returns 0. After YAML unescaping, the added pattern is `['"](layout|index_hash)['"]`. That is the same as the pattern you gave.
- **Pattern coverage:** run at the project root, the two patterns match the lines C28 names. These are `codex/scripts/amc_host.py:147,178`, `codex/scripts/amc_run.py:113`, `codex/scripts/amc_questions.py:142,152` and `codex/README.md:234`. They also list `codex/origin.json:3` and `codex/tests/test_deliverables.py:209`, which are only printed, never failed on.
- **Unchanged parts:** S1 to S5, C1 to C4 and the stay-lines are untouched.
- **Body wording:** the sweep sentence now reads "C2 and C4 are printed, with the `codex/` key reads of `layout` and `index_hash` and the README's `context [--boundary]` line", which is correct.
- **`status` line:** the diff from f9bfd31c also shows `status: draft` becoming `approved`. That comes from commit 4ad9c3b3 ("approved after review"), not from this correction.

read: diff

pass
