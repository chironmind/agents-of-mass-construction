---
type: brief
summary: Rewrite the four common-procedure texts that tell a subagent to take absolute paths (stage-common Documents bullet, Hand-in, Pre-review gate step 2; build Waves step 2) to the repo-relative hand-in form of C18.
phase: 3
wave: 2
model: sonnet
effort: medium
depends_on: [wave-1/add-the-grep-leak-check]
files: [common/reference/stage-common.md, common/reference/stages/build.md]
test: "export TMPDIR=\"$HOME/Projects/amc-probes/d0002-p3-b3-tmp\" PYTHONDONTWRITEBYTECODE=1 && mkdir -p \"$TMPDIR\" && python3 -c 'import re,sys\ndef sec(p,a,b):\n    t=open(p).read(); i=t.index(a); return re.sub(r\"\\s+\",\" \",t[i:t.index(b,i+len(a))])\nsc=\"common/reference/stage-common.md\"\ndoc=sec(sc,\"- Documents:\",\"- Writers\")\nhand=sec(sc,\"## Hand-in\",\"## Usage gate\")\nfull=sec(sc,\"- `full`, for the subject\",\"- `recheck`, every other\")\nbld=sec(\"common/reference/stages/build.md\",\"2. **Build.**\",\"When a builder returns\")\nchecks=[\n(\"documents bullet keeps absolute\",not re.search(\"absolute\",doc)),\n(\"documents bullet form\",\"Hand-in\" in doc and \"form to the template\" in doc),\n(\"hand-in opening keeps by absolute path\",\"by absolute path\" not in hand and \"by path in the form below\" in hand),\n(\"hand-in worktree form\",\"`<worktree-root>/phase-<N>-<S>`\" in hand and \"`<worktree>/<path>`\" in hand),\n(\"hand-in home form\",\"as `~/…`\" in hand and \"(`../…`)\" in hand),\n(\"hand-in never absolute\",\"Never an absolute path.\" in hand),\n(\"hand-in keep paths out\",\"keep paths out of what it writes\" in hand and \"as the task gives it\" in hand),\n(\"hand-in file tool clause\",\"a file tool that asks for an absolute path gets the output of `pwd` (or the home folder for `~`) joined to it in that call only\" in hand),\n(\"hand-in keep-out list\",\"(document, record, report, final message, commit message, its `read:` line)\" in hand),\n(\"hand-in subagent starts at root\",\"starts at the project root\" in hand),\n(\"gate must read form\",\"`Must read:` line takes the\" in full and \"Hand-in\" in full and \"`<worktree>/<path>`\" in full),\n(\"gate read check\",\"`read:` check still matches because the checker is told to quote each path as given.\" in full),\n(\"build absolute\",\"absolute\" not in bld),\n(\"build form\",\"path from the project root, the worktree\" in bld and \"`<worktree-root>/phase-<N>-<S>`\" in bld),\n]\nbad=[m for m,c in checks if not c]\nprint(\"FAIL:\",bad) if bad else print(\"ok\")\nsys.exit(1 if bad else 0)\n' && python3 -m unittest discover -s common/tests && out=$(bash tools/leak-check.sh common/reference/stage-common.md common/reference/stages/build.md) && echo \"$out\" | tail -n 1 | grep -qx 'leak check: 0 hits; run-time names: read'"
status: merged
---

# give-repo-relative-paths-in-the-common-procedures

## Task

Change four places in `common/` so that no subagent's task asks for an absolute path and the
hand-in gives the form below: `common/reference/stage-common.md` (`## Subagents`, the Documents
bullet; `## Hand-in`; `## Pre-review gate`, step 2) and `common/reference/stages/build.md`
(`## Waves`, step 2 "Build"). Change nothing else; the Codex edition's files are not yours.

## Context

Requirement: the spec's `## Constraints`, C18. The form is the phase plan's `### C18: the hand-in's path
form` (and its "Brief 3" paragraph), settled in the plan, not for you to alter. Host-neutral text only:
`common/tests/test_common_layer.py:17-53` fails a shared file that names a host-only step or a model
alias. Later briefs (4, 5) change the agent files and `claude/reference/host-claude-intake.md` to match:
write the form once, in `## Hand-in`, and point to it elsewhere. `common/reference/session.md`'s
`<plugin-root>` and `<common-root>` stay as they are. "absolute" may stay where it is not a task's
instruction (the "Never an absolute path" sentence below holds it).

Edits, each from today's text (line numbers as of the phase branch's base):

1. `stage-common.md:51`, Documents bullet: replace "spawn the writer with absolute paths to the
   template," with `spawn the writer with paths in the "Hand-in" form to the template,`.
2. `stage-common.md:84`, `## Hand-in`: replace "by absolute path and, where only part of a file
   matters, line range" with "by path in the form below and, where only part of a file matters, line
   range". After the paragraph's last line (`search the folders you need".`) add a paragraph with
   exactly these words (line breaks free; the test collapses whitespace):
   > Path form: a file in the project by its path from the project root; a brief's worktree as
   > `<worktree-root>/phase-<N>-<S>`, a file in it as `<worktree>/<path>`; a file outside the project
   > under the home folder as `~/…`; one outside both by its path from the project root (`../…`).
   > Never an absolute path. A subagent starts at the project root, so a shell takes these as they are;
   > a file tool that asks for an absolute path gets the output of `pwd` (or the home folder for `~`)
   > joined to it in that call only. The task tells the subagent to keep paths out of what it writes
   > (document, record, report, final message, commit message, its `read:` line): it quotes each path
   > as the task gives it.
3. `stage-common.md:138`, `## Pre-review gate` step 2, the `full` bullet: after "the plugin glossary
   is given, not required." add: The `Must read:` line takes the "Hand-in" form for every path (a changed file as
   `<worktree>/<path>`). The session's `read:`
   check still matches because the checker is told to quote each path as given.
4. `build.md:45`, step 2: replace "Give it B's absolute path, the worktree's absolute path," with
   "Give it B's path from the project root, the worktree's path `<worktree-root>/phase-<N>-<S>`,"
   (`<worktree-root>` is `session.md` → `## Setup`, as step 1 already uses it).

The `test` collapses whitespace in each section, then checks exact strings, the file-tool clause, the
list of what the subagent keeps paths out of and the gate's `read:` sentence included: each removed phrase gone, each form
word present in its section, the common suite, and `bash tools/leak-check.sh` on both files (brief 1's
script, merged first: exit 0, last line `leak check: 0 hits; run-time names: read`). It makes
`$HOME/Projects/amc-probes/d0002-p3-b3-tmp` for `TMPDIR`; remove that folder by hand when done. The
Codex suite runs on the phase branch at merge: the session's step, not yours.

## Tests that pin this behaviour

none. `git grep -n -i absolute -- common/tests claude/tests tools` finds no test pinning "absolute path"
text or `## Hand-in`; `common/tests/test_common_layer.py:17-53` (host-neutral shared files) must pass
unchanged. No test under the Codex edition's folder was searched or read.

## New names

none
