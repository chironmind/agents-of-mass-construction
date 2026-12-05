---
type: brief
summary: Brief 4 of d0002 phase 3 (C18) - the five claude/agents files drop "absolute" from their task lines, gain one Paths sentence (the repo-relative form and the rule), and a test pins it.
phase: 3
wave: 2
model: sonnet
effort: medium
depends_on: [wave-1/add-the-grep-leak-check]
files: [claude/agents/amc-builder.md, claude/agents/amc-checker.md, claude/agents/amc-designer.md, claude/agents/amc-scout.md, claude/agents/amc-writer.md, claude/tests/test_host_layer.py]
test: "S='Paths: a file in the project is given by its path from the project root, one under the home folder as `~/…`, one outside both as `../…`; a file tool that asks for an absolute path gets the output of `pwd` (or the home folder for `~`) joined to it in that call only; never write an absolute path into anything you write, and quote each path as your task gives it.'\nset -e\nn() { tr '\\n' ' ' < \"$1\" | tr -s ' '; }\nfor a in builder checker designer scout writer; do\n  f=claude/agents/amc-$a.md\n  n $f | grep -qF \"$S\" || { echo \"no Paths sentence in $f\"; exit 1; }\n  [ \"$(n $f | grep -o absolute | wc -l)\" = 2 ] || { echo \"stray absolute in $f\"; exit 1; }\n  case $a in builder) M=' 1. Work only inside your worktree';; checker|designer) M='## ';; scout) M=' - Inspect; never';; writer) M=' - Start from the template';; esac\n  t=$(n $f); pre=${t%%\"$S\"*}\n  case \"$pre\" in *'Your task'*) ;; *) echo \"Paths sentence before the opening paragraph in $f\"; exit 1;; esac\n  case \"$pre\" in *\"$M\"*) echo \"Paths sentence not right after the opening paragraph in $f\"; exit 1;; esac\ndone\nn claude/agents/amc-builder.md | grep -qF \"Your task gives the brief's path, your worktree's path, the phase branch\" || { echo builder task; exit 1; }\nn claude/agents/amc-builder.md | grep -qF 'give file tools paths under it, joined as the Paths sentence says.' || { echo builder step 1; exit 1; }\nn claude/agents/amc-checker.md | grep -qF 'and gives paths.' || { echo checker task; exit 1; }\nn claude/agents/amc-checker.md | grep -qF 'read: <every path you read, as your task gave it, comma-separated; diff for the diff>' || { echo checker read; exit 1; }\nn claude/agents/amc-designer.md | grep -qF 'or `save` and gives paths.' || { echo designer save task; exit 1; }\nn claude/agents/amc-designer.md | grep -qF \"Your task gives the design's URL and the output folder.\" || { echo designer save; exit 1; }\nn claude/agents/amc-scout.md | grep -qF 'Your task gives paths for the questions file' || { echo scout task; exit 1; }\nn claude/agents/amc-writer.md | grep -qF 'Your task gives paths for the template' || { echo writer task; exit 1; }\ngrep -qF 'the output of `pwd`' claude/tests/test_host_layer.py || { echo test lacks the form; exit 1; }\nT=\"$HOME/Projects/amc-probes/d0002-p3-brief4-run\"; mkdir -p \"$T\"\nk=test_the_agents_give_repo_relative_paths\nout=$(TMPDIR=\"$T\" PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s claude/tests -k $k 2>&1) || { echo \"$out\"; exit 1; }\necho \"$out\" | grep -q '^Ran 1 test' || { echo \"the new test is missing\"; exit 1; }\ni=0\nfor m in \"builder|gives absolute paths\" \"builder|absolute paths under it\" \"builder|worktree's absolute path\" \"designer|absolute output folder\" \"checker|every path you read, comma-separated\" \"scout|gives absolute paths\" \"writer|gives absolute paths\"; do\n  i=$((i+1)); D=\"$T/mut$i\"; mkdir -p \"$D/tests\" \"$D/agents\"\n  cp claude/tests/test_host_layer.py \"$D/tests/\"; cp claude/agents/*.md \"$D/agents/\"\n  printf '\\n%s\\n' \"${m#*|}\" >> \"$D/agents/amc-${m%%|*}.md\"\n  if TMPDIR=\"$T\" PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s \"$D/tests\" -k $k >/dev/null 2>&1; then echo \"the new test passes with '${m#*|}' restored in amc-${m%%|*}.md\"; exit 1; fi\ndone\nfor m in \"builder|the output of \\`pwd\\`|X\" \"checker|as your task gave it, |\"; do\n  i=$((i+1)); D=\"$T/mut$i\"; mkdir -p \"$D/tests\" \"$D/agents\"\n  cp claude/tests/test_host_layer.py \"$D/tests/\"; cp claude/agents/*.md \"$D/agents/\"\n  a=${m%%|*}; r=${m#*|}; old=${r%%|*}; new=${r#*|}\n  python3 -c 'import sys,re;p=sys.argv[1];t=open(p).read();o=sys.argv[2];q=r\"\\s+\".join(map(re.escape,o.split()))+(r\"\\s*\" if o!=o.rstrip() else \"\");assert re.search(q,t);open(p,\"w\").write(re.sub(q,lambda m:sys.argv[3],t,count=1))' \"$D/agents/amc-$a.md\" \"$old\" \"$new\"\n  if TMPDIR=\"$T\" PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s \"$D/tests\" -k $k >/dev/null 2>&1; then echo \"the new test passes with '$old' removed from amc-$a.md\"; exit 1; fi\ndone\nTMPDIR=\"$T\" PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s claude/tests\nout=$(bash tools/leak-check.sh claude/agents/amc-builder.md claude/agents/amc-checker.md claude/agents/amc-designer.md claude/agents/amc-scout.md claude/agents/amc-writer.md claude/tests/test_host_layer.py)\necho \"$out\" | tail -n 1 | grep -qx 'leak check: 0 hits; run-time names: read' || { echo \"$out\"; exit 1; }"
status: merged
---

# Give repo-relative paths in the agent files

## Task

In each of the five Claude agent files, replace the words that ask for absolute paths with the
repo-relative form, add one `Paths` sentence, and add one test that pins both.

## Context

Plan: `docs/deliverables/d0002-release-4-open-source/phase-3/plan.md` → `### C18: the hand-in's
path form (briefs 3, 4, 5)` (the form, and the Brief 4 paragraph) and `### Facts looked up
(2026-12-03)`, F6 and F7. Requirement: spec → `## Constraints`, C18. A subagent starts at the
project root, so Bash takes repo-relative paths as they are; only a file tool that insists on an
absolute path needs `pwd` joined, in that call only. Brief 3 changes the hand-in in `common/`
(wave 2, in parallel); brief 5 (wave 3) changes `claude/reference/host-claude-intake.md` and adds
its own test in `claude/tests/test_host_layer.py`. Touch neither, and no other test there.

**The sentence.** Add exactly this one, as its own paragraph right after each file's opening
paragraph (builder: before step 1; checker and designer: before the first `##` heading; scout and
writer: before the first bullet). Line wrapping is free; the words are not:

> Paths: a file in the project is given by its path from the project root, one under the home folder as `~/…`, one outside both as `../…`; a file tool that asks for an absolute path gets the output of `pwd` (or the home folder for `~`) joined to it in that call only; never write an absolute path into anything you write, and quote each path as your task gives it.

**Edits in each file** (current text by path; no other line changes):
- `claude/agents/amc-builder.md:8` "your worktree's absolute path" → "your worktree's path"
  (the task line then reads "Your task gives the brief's path, your worktree's path, the phase
  branch, and the spec's checks"); `:12` "give file tools absolute paths under it" → "give file
  tools paths under it, joined as the Paths sentence says".
- `claude/agents/amc-checker.md:8` "and gives absolute paths." → "and gives paths."; `:70` the
  `read:` line becomes `read: <every path you read, as your task gave it, comma-separated; diff
  for the diff>` (the gate matches it against `Must read:`, which gives the same form).
- `claude/agents/amc-designer.md:7` "or `save` and gives absolute paths." → "or `save` and
  gives paths."; `:31` "the absolute output folder" → "the output folder" (brief 5 has the host
  file give `<deliverable-root>/design/`; write no folder path here).
- `claude/agents/amc-scout.md:8` and `claude/agents/amc-writer.md:7` "gives absolute paths for
  the" → "gives paths for the".
After the edits each file holds the word "absolute" only inside the sentence (twice). Keep every
other line, the `/tmp` lines and the phrases `claude/tests/test_host_layer.py:156-192` and
`:265-274` pin included (F7).

**The test.** In `AgentReplies` of `claude/tests/test_host_layer.py`, after
`test_candidate_issues_keep_their_four_parts_and_carry_the_evidence`, add
`test_the_agents_give_repo_relative_paths`: for each of the five agent files (use `self.agent(name)`),
assert "the output of `pwd`" is in the text and none of these removed phrases is: "gives absolute
paths", "absolute paths under it", "worktree's absolute path", "absolute output folder"; for the
checker also assert the new `read:` line text and that "every path you read, comma-separated" is
gone. Add nothing else to the file (brief 5 adds its own method elsewhere).

**The check.** `test` checks the Paths sentence per file, by position too (before the first `## `
heading for checker and designer, before step 1 for the builder, before the first bullet for scout
and writer, and after the opening paragraph). It runs the new method against copies of the agent
files under `d0002-p3-brief4-run`, each with one removed phrase put back (or the `pwd` form or the
checker's new `read:` text taken out), and requires every copy to fail: an empty method passes
none of them. It then runs `bash tools/leak-check.sh` on the six files (brief 1 adds it): the last
line must be `leak check: 0 hits; run-time names: read`. Try patterns by hand under `bash -c` or
`/usr/bin/grep`. Run suites with `TMPDIR` under `~/Projects/amc-probes/` and
`PYTHONDONTWRITEBYTECODE=1`; remove the folder the test makes (`d0002-p3-brief4-run`) by hand
after, never inside `test`. Write no absolute path into anything you write.

## Tests that pin this behaviour

none that pin the old "absolute" text (plan F7). `claude/tests/test_host_layer.py:156-192`
(`AgentReplies`) and `:265-274` (the `/tmp` line in every agent file) must keep passing: they pin
phrases these edits leave in place.

## New names

- `AgentReplies.test_the_agents_give_repo_relative_paths` in `claude/tests/test_host_layer.py`:
  pins the Paths form and the removed phrases in the five agent files.
