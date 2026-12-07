---
type: log
summary: Pre-review gate of phase-2/brief/reviewer-agent: each round's checker notes, word for word.
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Commands before the checker: `frontmatter` ok; `caps` ok; the spec has no `doc_checks`; the orchestrator also decoded the `test` value with `json.loads` and parsed it with `bash -n -c`: ok

read: docs/deliverables/d0003-public-ci-and-marketplace/phase-2/wave-2/reviewer-agent.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-2/plan.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-2/risks.md, docs/deliverables/d0003-public-ci-and-marketplace/spec.md, docs/GLOSSARY.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md, common/CHARTER.md, claude/CHARTER.md, claude/agents/amc-scout.md, claude/agents/amc-checker.md, claude/tests/test_host_layer.py, claude/reference/host-claude.md, claude/AGENTS.md

Checks 1, 2, 3, 6 and 9 hold. The frontmatter matches the plan's table row. Nothing is created twice. `depends_on` covers the shared test file. The `tools` line and the single-write assertions are carried. The command has no `rm`, and it names `ReviewerAgent` by dotted name, so it fails while the class is missing.

notes:
G1-1 [minor] docs/deliverables/d0003-public-ci-and-marketplace/phase-2/wave-2/reviewer-agent.md:78 — The check that "`host-claude.md` 'Subagent' section contains `amc:amc-reviewer` and `reviewer`" always passes once `amc:amc-reviewer` is present, because "reviewer" is a substring of it. A builder who adds the agent to the type list but skips the `<role>` list (host-claude.md lines 43-44, which the Context calls "line 43") would still pass. Evidence: code path, the substring test; today's section has no "reviewer". Check 7 applies. — Assert the collapsed Subagent section contains the backticked role "`reviewer`" in the `<role>` list as well as `amc:amc-reviewer`. Correct "Line 43" to lines 43-44.

G1-2 [minor] docs/deliverables/d0003-public-ci-and-marketplace/phase-2/wave-2/reviewer-agent.md:76 — "its last non-empty line is `reply: <path>`" is ambiguous and probably impossible. The agent file's own last line will be the instruction "End with exactly one line `reply: <path>` … and nothing after", not a literal `reply: <path>` line. A builder may write a literal line to satisfy the test, or the test cannot pass as written. Evidence: code path, the Task bullet at lines 55-56 against this assertion. — Assert that the collapsed text ends with the instruction sentence. Name the exact sentence the builder writes.

G1-3 [minor] docs/deliverables/d0003-public-ci-and-marketplace/phase-2/wave-2/reviewer-agent.md:64-90 — The `test` does not assert several items the Task and Context tell the builder to write, so a minimal or generic file would pass. The items are: the task's four paths (filled prompt, directory under review, reply path, schema); "the prompt is your authority, read what it lists, nothing else"; never `cd` into the directory; the reply is one JSON object with keys `verdict`, `resolved`, `findings`; and the description saying it reviews one lap and returns a reply file. Only `git -C <dir>`, the schema path, the single write and the `/tmp` lines are asserted. Check 7 applies. — Add assertions for each of those, or for the sentences the Context fixes.

G1-4 [minor] docs/deliverables/d0003-public-ci-and-marketplace/phase-2/wave-2/reviewer-agent.md:72-74 — "the words `Edit` and `NotebookEdit` do not appear as tools" is not testable as written. It does not say whether the check covers the whole text or only the `tools` line, and a capitalised "Edit" at the start of a sentence in the body would trip a whole-text check. The same file legitimately says "edit … nothing" in lowercase. Evidence: code path. — State the scope exactly: the `tools` line, with the whole-text check covering only `NotebookEdit` and a case-sensitive `Edit` token.

G1-5 [minor] docs/deliverables/d0003-public-ci-and-marketplace/phase-2/wave-2/reviewer-agent.md:92-99 — `## Tests that pin this behaviour` omits `ReviewLap.test_the_removed_route_is_named_nowhere`. It scans every file under `claude/agents` and fails on the words `codex-review`, `codex-qualify`, `reviewer_cwd` and similar, so it pins the new agent file's text. It is not in the `test` command either. Check 5 applies. Evidence: `claude/tests/test_host_layer.py:300-310`. — List it, and add `test_host_layer.ReviewLap.test_the_removed_route_is_named_nowhere` to the `test` command or say why it is excluded. Say the agent file must not use those words.

G1-6 [minor] docs/deliverables/d0003-public-ci-and-marketplace/phase-2/wave-2/reviewer-agent.md:80-83 — Extending the `SmallItems` subset and the `AgentReplies` name list is not in the plan's row 4, which says the glob tests "then cover the new file". The brief does not say it is a choice the plan left open. The `AgentReplies` extension fits the plan's design, since that list is named and not a glob. The `SmallItems` subset assertion is already covered by the glob loop. Check 10 applies. — Say that the plan leaves this open and the brief chooses it. State whether it fits the design: `AgentReplies` yes, `SmallItems` redundant but harmless.

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: minor fix of lap 1
- Commands before the checker: `frontmatter` ok; `caps` ok; the `test` value decoded with `json.loads` and parsed with `bash -n -c`: ok
- Diff: `git diff 5977927 -- docs/deliverables/d0003-public-ci-and-marketplace/phase-2/wave-2/reviewer-agent.md`; notes given: G1-1 to G1-6

Recheck r=2, subject phase-2/brief/reviewer-agent. Every open note is settled by the diff, and I found no new note on a changed line.

- G1-1: the Subagent check now requires the backticked `reviewer` in the `<role>` list, and "Line 43" is corrected to lines 43-44 (matches `claude/reference/host-claude.md`).
- G1-2: the brief names the exact closing sentence, and the test asserts the collapsed text ends with it.
- G1-3: the test now also asserts the four paths, "never `cd`", the prompt-is-authority sentence, the keys `verdict`, `resolved`, `findings`, and the description phrases "reviews one lap" and "reply file".
- G1-4: the scope is stated. The no-`Edit` check is on the `tools` line. The whole text is checked only for `NotebookEdit` and `\bEdit\b`, which does not match inside `NotebookEdit`.
- G1-5: `ReviewLap.test_the_removed_route_is_named_nowhere` is in the `test` command and in "Tests that pin this behaviour". The banned words are listed, and the citation `claude/tests/test_host_layer.py:300-310` matches the test.
- G1-6: the brief says the plan's row 4 leaves the extension open and the brief chooses it. It says it fits the design for `AgentReplies` and is redundant but harmless for `SmallItems`.

G1-1 [minor] resolved
G1-2 [minor] resolved
G1-3 [minor] resolved
G1-4 [minor] resolved
G1-5 [minor] resolved
G1-6 [minor] resolved

pass
