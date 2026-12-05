---
type: brief
summary: Run the leak check's rewrite mode over docs/supporting/codex-plugin/ so the folder holds no personal data, every record kept and every relative link still working.
phase: 1
wave: 4
model: sonnet
effort: medium
depends_on: [wave-1/build-the-leak-check, wave-2/add-the-leak-checks-rewrite-mode, wave-3/add-the-rewrites-labels-file-and-link-check]
files: [docs/supporting/codex-plugin/]
test: "out=$(python3 tools/leak_check.py docs/supporting/codex-plugin) && printf '%s\\n' \"$out\" | tail -n 1 | grep -q -E ', 0 hits; run-time names: read$' && out=$(python3 tools/leak_check.py --rewrite docs/supporting/codex-plugin) && printf '%s\\n' \"$out\" | grep -q -E '^links: [0-9]+ resolved before, [0-9]+ after, 0 broken$' && python3 -c 'import os,re,subprocess as s\ng=lambda *a:s.run((\"git\",\"-c\",\"core.quotepath=off\")+a,capture_output=True,text=True,errors=\"replace\",check=True).stdout\nR=\"docs/supporting/codex-plugin/\"\nH=os.path.expanduser(\"~\")+\"/Projects/amc/\"\nb=g(\"merge-base\",\"main\",\"HEAD\").strip()\nA=set(g(\"ls-tree\",\"-r\",\"--name-only\",b).splitlines())\nfor p in list(A):\n    d=os.path.dirname(p)\n    while d:\n        A.add(d)\n        d=os.path.dirname(d)\ndef n(f,txt,base):\n    c=0\n    for t in re.findall(\"[]][(]([^) ]*)[)]\",txt):\n        q=t.split(\"#\")[0]\n        if base and q.startswith(H): p=q[len(H):]\n        elif not q or re.match(\"[A-Za-z][A-Za-z0-9+.-]*:\",q) or q[0] in \"/~<\": continue\n        else: p=os.path.join(os.path.dirname(f),q)\n        p=os.path.normpath(p)\n        c+=not p.startswith(\"..\") and (p in A if base else os.path.exists(p))\n    return c\nx={f:n(f,g(\"show\",b+\":\"+f),1) for f in g(\"ls-tree\",\"-r\",\"--name-only\",b,\"--\",R).splitlines() if f.endswith(\".md\")}\ny={f:n(f,open(f,errors=\"replace\").read(),0) for f in g(\"ls-files\",\"--\",R).splitlines() if f.endswith(\".md\")}\nprint(\"links resolved: base\",sum(x.values()),\"now\",sum(y.values()))\nraise SystemExit(not(set(x)==set(y) and sum(x.values())==sum(y.values()) and all(y[f]>=x[f] for f in x)))' && mkdir -p ~/Projects/amc-probes/wave-4-codex-plugin && export TMPDIR=~/Projects/amc-probes/wave-4-codex-plugin && python3 -m unittest discover -s common/tests && python3 -m unittest discover -s claude/tests && python3 -m unittest discover -s tools && python3 tools/backlog.py check && claude plugin validate claude"
status: merged
---

# Clean the codex-plugin records

## Task

Run `python3 tools/leak_check.py --rewrite docs/supporting/codex-plugin` from the repo root, so
that no tracked file under `docs/supporting/codex-plugin/` holds personal data and no link in it
breaks. Edit by hand nothing the plan does not name; the plan names no hand edit for this folder.

## Context

- Design: `docs/deliverables/d0002-release-4-open-source/phase-1/plan.md` → `### Cleanup briefs (waves 4 and 5)`;
  the tool it runs: same file → `### Rewrite mode (briefs 2 and 3)` and `### The leak check, tools/leak_check.py (brief 1)`.
  Goal: spec → `## Goals` (every record kept, rewritten in place, every link working);
  spec → `## Constraints` (commit hashes in records stay as written).
- The folder holds 336 tracked files at the base; 110 of them hold a hit, on 1239 lines (plan →
  `### Cleanup briefs`, table, at `24b996a7`). Hit lines are mostly the home path, as absolute paths.
  `git ls-files` also lists JSON, shell and Python files here: the rewrite handles every tracked file; leave none unscanned.
- The rewrite needs the private list `~/.config/amc/leak-check-private.txt` and writes the labels file
  `~/.config/amc/leak-check-labels.txt` (plan → `### Rewrite mode`). If the private list is missing the
  rewrite exits 2: stop and report that blocker; only the user can clear it.
- The rewrite's one write outside the worktree, to the labels file, is expected and allowed
  (`claude/agents/amc-builder.md` in the plugin, rules 1 and 3). Other wave 4 briefs run in parallel and
  write the same file; the rewrite's lock keeps one file.
- Read the summary lines. Read hit lines only through `| head`: there are about 1239. Never write a matched
  text, the home path, the user name or a project name into a record, a commit message, your report
  or any file you add: the scan's output is withheld by design; keep it so.
- A hit the rewrite does not fix (another user's home path, an email) stays and the rewrite exits 1: stop,
  report the path and line from the scan output, change nothing by hand.
- Do not change a file outside `docs/supporting/codex-plugin/`. A hit or a broken link whose fix lies
  elsewhere: stop and report the path. Commit hashes stay as written. Never touch `codex/`.
- The test's checks, as the plan fixes them (plan → `### Cleanup briefs`), in order:
  1. `python3 tools/leak_check.py docs/supporting/codex-plugin` exits 0 and its last line ends `0 hits; run-time names: read`
     (a `run-time names: not checked` summary fails even at exit 0);
  2. `python3 tools/leak_check.py --rewrite docs/supporting/codex-plugin` exits 0 and prints `links: <a> resolved before, <b> after, 0 broken`.
     Run after the rewrite it finds nothing to change, so it checks no link (brief 3 checks links only in files it would
     change or rename); it is kept as the plan's check and as a preflight that the tool still runs clean;
  3. the link comparison, an inline `python3 -c` in the test, read-only and run after 1 and 2: over every tracked `.md` file
     in the folder, the count of local links that resolve in the base tree (`git merge-base main HEAD`, read with `git ls-tree`
     and `git show` only, no checkout) must equal the count that resolve in the working tree now, and no `.md` file may resolve
     fewer links than at the base. The set of tracked `.md` paths now must equal the set at the base, so the per-file check
     covers every file; this row expects no rename, so any path change fails. A link is a `](t)` target as brief 3 defines it (a target with a scheme, `#` only, a leading `/`, `~`
     or `<`, or a `:<line>` suffix is not counted; `#…` is dropped; resolved against the file's folder). At the base only,
     a link written as an absolute path into this repo (`<home>/Projects/amc/<path>`, `<home>` read at run time with
     `os.path.expanduser`, never written) counts when `<path>` is in the base tree; now it must be a relative target that
     exists on disk, so a link changed to `~/…` counts as not resolving and fails. It prints `links resolved: base <n> now <m>`;
     at the base both are 85 (counted with the same rule);
  4. the spec's `checks` (spec → `## Checks`) pass: the three unittest suites, `python3 tools/backlog.py check`
     and `claude plugin validate claude`. The suites run with `TMPDIR` set as `AGENTS.md` → `## Commands` says
     (the test makes `~/Projects/amc-probes/wave-4-codex-plugin`, outside this repo and `/tmp`); after your last run
     remove that folder by hand, by itself; the test holds no removal.
  Check 1 fails at the base (the folder holds hits) and passes only after your rewrite; run the rewrite first, then the test.
- The leak check is not in the spec's `checks` in this phase (spec → `## Checks`): you run it on your files only.
- After the rewrite, `git status` shows only files under this folder changed. Commit as the run's procedure says.

## Tests that pin this behaviour

none. `git grep -n -e codex-plugin -- common/tests claude/tests tools` returns no line, and no test reads
`docs/supporting/` records (plan → `### Facts checked for this plan`).

## New names

none
