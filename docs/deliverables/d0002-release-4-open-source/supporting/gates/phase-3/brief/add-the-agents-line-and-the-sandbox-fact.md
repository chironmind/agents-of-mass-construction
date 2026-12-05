---
type: log
summary: Pre-review gate of phase-3/brief/add-the-agents-line-and-the-sandbox-fact: each round's checker notes, word for word.
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Commands before the checker: `frontmatter` ok, `caps` ok; the spec has no `doc_checks`; the orchestrator also decoded the `test` value with `json.loads`, parsed it with `bash -n -c` and found no `rm` in it, and the leak check on the staged draft found 0 hits

I found one minor note on the test's pinning and none blocking. Items 1, 2 and 6 to 9 hold, and so does 10's judgement of the writer's readings.

- **Wave, title, files, dependencies (1, 2, 7):** The `wave`, title and `files` match the plan row. `depends_on` is right: brief 1 adds the script, and brief 2 leaves 6 entries in `docs/KNOWN-ISSUES.md`. Brief 5 shares no file with this brief, and there is nothing in `## New names` to collide. `model` and `effort` are fine for three text edits. The pinning tests it names (`claude/tests/test_host_layer.py:223-232` and `:244-249`) are accurate, and the new block holds none of the banned words.
- **`test` (4, 5):** I decoded it with `json.loads`, and it parses under `bash -n`. Expected values come from the plan: the `AGENTS.md` line word for word, the `tools/` row, the F5 pieces, and a count of 5 entries (6 after brief 2, minus the C6 line). Today `docs/KNOWN-ISSUES.md` has 10 `- 20` entries and still cites the C6 decision once. The C6 line, the `tools/` row string and the heading are all absent today, so each check fails before the build. Nothing relies on `git diff` or `git status`. There is no `rm`, and scratch is under `$HOME/Projects/amc-probes/`.
- **Text agrees across briefs (6):** The brief's 6-to-5 count matches brief 2's note that brief 6 takes 6 to 5.
- **Writer's readings (10):** All four are consistent with the plan and the spec. Leaving the stale `# the backlog check` comment alone is within the plan's scope.
- **Scratch file:** While decoding `test` I wrote `~/Projects/amc-probes/dec6.sh`. I can't remove it, so delete it by hand.

read: ./docs/deliverables/d0002-release-4-open-source/phase-3/wave-3/add-the-agents-line-and-the-sandbox-fact.md, ./docs/deliverables/d0002-release-4-open-source/phase-3/plan.md, ./docs/deliverables/d0002-release-4-open-source/spec.md, ./docs/GLOSSARY.md, ./docs/deliverables/d0002-release-4-open-source/phase-3/wave-3/give-repo-relative-paths-in-the-intake-host-file.md, ./docs/deliverables/d0002-release-4-open-source/phase-3/wave-2/remove-the-python-leak-check.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md

notes:
G1-1 [minor] ./docs/deliverables/d0002-release-4-open-source/phase-3/wave-3/add-the-agents-line-and-the-sandbox-fact.md:10 — In the `claude/AGENTS.md` check, `v` is the whole `## Verified tool facts` section. The test pins the heading text only without its `:` (`h` has none), and it never pins the bold label `**Codex's sandbox.**`. It never pins that the block comes after the 2026-11-19 block, and the bullet check `'\n- ' in v[v.index(h):]` is satisfied by any later bullet. So a block placed at the start of the section, a heading with no colon, or a heading with no bullet beneath it would pass, though Context item 4 fixes all of these. Evidence: code path in the decoded test. Origin: new in this work. — Change: assert `v.index(h) > v.index('Checked 2026-11-19')`, assert `h + ':'`, and assert that the text between `h` and the next blank-line-separated block starts with `\n\n- **Codex's sandbox.**`.

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: fix of lap 1
- Commands before the checker: `frontmatter` ok, `caps` ok; the spec has no `doc_checks`; the orchestrator also decoded the `test` value with `json.loads`, parsed it with `bash -n -c` and found no `rm` in it, and the leak check on the brief found 0 hits

G2 recheck of the agents-line brief. G1-1 is resolved and I have no new notes. I read the diff and `./claude/AGENTS.md` and did not run the `test` value. I checked the layout and quoting by reading the decoded text.

G1-1 [minor] resolved. The diff adds two assertions after `assert h in v, 'heading line'`:
- `assert v.index(h) > v.index('Checked 2026-11-19'), 'block after the 2026-11-19 block'` pins the order. A block placed at the start of the section now fails.
- `assert v[v.index(h):].startswith(h + ":\n\n- **Codex's sandbox.**"), 'heading, colon, bullet'` pins the colon, the blank line and the bold label together with the first bullet. A heading with no colon, no bullet beneath it, or a different label now fails.
- The old check `'\n- ' in v[v.index(h):]` is removed.
- The new `startswith` matches the layout of the existing blocks in `./claude/AGENTS.md` → `## Verified tool facts`: a `Checked …` line ending in a colon, a blank line, then `- **Label.**` bullets. Examples are the 2026-11-02 and 2026-11-03 blocks.
- The plan names the block as "Checked 2026-12-03 with Codex CLI …", and the pinned `h` ends in `(d0002 phase 3 plan)`. Appending `:` is consistent with the other blocks.

The `Codex's` quoting is fine. The `test` is a double-quoted YAML scalar, so the `\"`, `\n` and `\\n` escapes decode to a Python double-quoted string inside a `<<'PY'` heredoc. The apostrophe is literal there, as the existing piece `(a command in Codex's sandbox…` already shows.

Both new checks fail before the build. At that point `h` is absent, so `assert h in v` fails first, and the later checks cannot pass without the block. On a correct build, with the block after 2026-11-19 and a colon-ended heading followed by the sandbox bullet, both pass.

read: diff, ./claude/AGENTS.md, ./docs/deliverables/d0002-release-4-open-source/phase-3/plan.md

pass

## Round 3 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: small correction (the counts after wave 1's newline-path known issues line, candidate C27)
- Commands before the checker: `frontmatter` ok, `caps` ok; the spec has no `doc_checks`; the orchestrator also decoded the `test` value with `json.loads`, and the leak check on the brief found 0 hits

read: docs/deliverables/d0002-release-4-open-source/phase-3/wave-3/add-the-agents-line-and-the-sandbox-fact.md (diff), docs/KNOWN-ISSUES.md, docs/deliverables/d0002-release-4-open-source/phase-3/wave-2/remove-the-python-leak-check.md (`## Context` bullet on `docs/KNOWN-ISSUES.md`, plus a grep of the brief itself for other counts)

I checked each number by hand:
- **Entries today:** `docs/KNOWN-ISSUES.md` has 11 `- 20` entries, matching the wave 2 brief's "11 entries today".
- **After wave 2:** that brief deletes four entries (C11 to C14, the 2026-12-02 rewrite-mode lines) and says 7 stay. 11 minus 4 is 7, so "leaving 7 entries" in this brief is right.
- **After this brief:** the C6 entry (the 2026-12-02 line "a new record that names your ordinary-word project folder…") goes, leaving 6. These are the four 2026-11 entries (Phone, Progress page, B37, B38) and the two 2026-12-03 entries (SECURITY.md and the newline-path one). Those are the entries the brief says stay.
- **The `test`:** its `== 6` count of `^- 20` lines passes on a correct build after wave 2. The `SECURITY.md and the code of conduct` and `B38: The user status line` assertions still match their lines (26 and 14).
- **C6 absence checks:** the C6 decision file name and "names your ordinary-word project folder" appear only on line 16, so removing that entry satisfies both absence assertions.
- **Other counts:** no other count in the brief depends on the known issues file, and the diff changes nothing else. The only other change is `status: approved`.

pass
