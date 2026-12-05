---
type: brief
summary: Run the leak check's rewrite mode over d0001's records (175 files, 491 hit lines at 24b996a7) so the folder passes the leak check with every relative link still working.
phase: 1
wave: 4
model: sonnet
effort: medium
depends_on: [wave-3/add-the-rewrites-labels-file-and-link-check]
files: [docs/deliverables/d0001-release-3-cleanup/]
test: "set -eo pipefail; T=$HOME/Projects/amc-probes/b4-d0001; mkdir -p $T; export TMPDIR=$T; P=docs/deliverables/d0001-release-3-cleanup/; python3 tools/leak_check.py $P > $T/scan.txt; grep -q 'run-time names: read$' $T/scan.txt; python3 tools/leak_check.py --rewrite $P > $T/rewrite.txt; grep -Eq '^links: .* 0 broken$' $T/rewrite.txt; python3 -c 'import os,re,subprocess as s\ng=lambda *a:s.run((\"git\",\"-c\",\"core.quotepath=off\")+a,capture_output=True,text=True,errors=\"replace\",check=True).stdout\nR=\"docs/deliverables/d0001-release-3-cleanup/\"\nH=os.path.expanduser(\"~\")+\"/Projects/amc/\"\nb=g(\"merge-base\",\"main\",\"HEAD\").strip()\nA=set(g(\"ls-tree\",\"-r\",\"--name-only\",b).splitlines())\nfor p in list(A):\n    d=os.path.dirname(p)\n    while d:\n        A.add(d)\n        d=os.path.dirname(d)\ndef n(f,txt,base):\n    c=0\n    for t in re.findall(\"[]][(]([^) ]*)[)]\",txt):\n        q=t.split(\"#\")[0]\n        if base and q.startswith(H): p=q[len(H):]\n        elif not q or re.match(\"[A-Za-z][A-Za-z0-9+.-]*:\",q) or q[0] in \"/~<\": continue\n        else: p=os.path.join(os.path.dirname(f),q)\n        p=os.path.normpath(p)\n        c+=not p.startswith(\"..\") and (p in A if base else os.path.exists(p))\n    return c\nx={f:n(f,g(\"show\",b+\":\"+f),1) for f in g(\"ls-tree\",\"-r\",\"--name-only\",b,\"--\",R).splitlines() if f.endswith(\".md\")}\ny={f:n(f,open(f,errors=\"replace\").read(),0) for f in g(\"ls-files\",\"--\",R).splitlines() if f.endswith(\".md\")}\nprint(\"links resolved: base\",sum(x.values()),\"now\",sum(y.values()))\nraise SystemExit(not(set(x)==set(y) and sum(x.values())==sum(y.values()) and all(y[f]>=x[f] for f in x)))'; python3 -m unittest discover -s common/tests; python3 -m unittest discover -s claude/tests; python3 -m unittest discover -s tools; python3 tools/backlog.py check; claude plugin validate claude"
status: merged
---

# Clean the d0001 records

## Task

Run `python3 tools/leak_check.py --rewrite docs/deliverables/d0001-release-3-cleanup/` from the repo root,
and commit what it rewrote. If it exits 0 it is done. On exit 1 (a hit it cannot fix or a broken
link) or exit 2 (a labels-file or private-list error), rerun it once; any exit other than 0 after
that rerun means stop and report a path or line only. Edit nothing by hand except what this brief
names. After the last run of the test, remove its probe folder `~/Projects/amc-probes/b4-d0001` by hand.

## Context

- Design: the phase plan (`docs/deliverables/d0002-release-4-open-source/phase-1/plan.md`) →
  `### Cleanup briefs (waves 4 and 5)`, `### Rewrite mode (briefs 2 and 3)`, `### Placeholders and labels: the user's decision at the plan stop`.
  Spec: `docs/deliverables/d0002-release-4-open-source/spec.md` → `## Constraints`, `## Phases`, `## Checks`.
- The rewrite (briefs 2 and 3, merged): home path to `~`; the user name to `user`; `-home-<user name>-`
  to `-home-user-`; each project name and always-flag name to its label (`project-a`, …); a never-flag
  word in path form to its label (the word in prose stays); a file whose name holds a name is renamed
  with `git mv`; absolute links into this repo become relative links. It then rescans and prints the
  scan's summary. Exit 0 only with no hit left and no link broken.
- Size at `24b996a7`: 175 files and 491 hit lines in this folder; 149 of the 161 files holding the user
  name are gate records under `docs/deliverables/d0001-release-3-cleanup/supporting/gates/`, mostly
  `read: <home path>/…` lines.
- Read the summary lines (`labels:`, `links:`, `leak check:`); read hit lines only through `| head`.
  Never copy a hit's text, the home path, the user name or a project name into a file, a commit
  message or your report: paths repo-relative or from `~/`.
- The rewrite's one write outside the worktree, to the labels file (`~/.config/amc/leak-check-labels.txt`),
  is expected and allowed (`claude/agents/amc-builder.md`, rules 1 and 3 of the plugin). Parallel
  wave 4 briefs run the same rewrite; the file is locked and a label never changes.
- The private list `~/.config/amc/leak-check-private.txt` must exist. If the rewrite exits 2 for a
  missing or malformed list, stop and report: only the user can clear it.
- Commit hashes in records stay as written (spec → `## Constraints`). Nothing goes to GitHub; nothing
  is deleted; no file under `codex/` is touched.
- Backlog quotes cite files in this folder (`docs/BACKLOG.md` lines citing `supporting/intake.md`,
  among others). Another wave 4 brief owns the backlog. The plan expects no rename in this folder.
  If the rewrite output names a renamed file here, stop: report its old path (repo-relative, name
  withheld) and leave the rewrite's changes uncommitted.
- A hit the rewrite does not fix (another user's home path, an email) stays reported and exits 1:
  stop and report the path and line only. A path the rewrite output names outside this folder: stop
  and report the path.
- The test, with the plan's three checks, in this order (the scan runs before the rewrite, so the
  test fails on the unbuilt tree and the rewrite is an idempotent second step):
  1. `python3 tools/leak_check.py docs/deliverables/d0001-release-3-cleanup/` exits 0 and prints
     `run-time names: read` (`run-time names: not checked` fails it even at exit 0);
  2. the rewrite, run again, exits 0 and prints `links: … 0 broken`;
  3. the link comparison, an inline `python3 -c` in the test, read-only, run after 1 and 2 and before the suites: it reads the
     base (`git merge-base main HEAD`) with `git ls-tree` and `git show` only, no checkout. The row's tracked `.md` paths now must
     be exactly those at the base (`set(x)==set(y)`; no rename is expected here, so any path change fails); for every file the count
     of local links that resolve now must be at least its count at the base; and the totals must be equal. A link is a `](t)` target
     as brief 3 defines it (a target with a scheme, `#` only, a leading `/`, `~` or `<`, or a `:<line>` suffix is not counted; `#…`
     is dropped; resolved against the file's folder). At the base only, a link written as an absolute path into this repo
     (`<home>/Projects/amc/<path>`, `<home>` read at run time with `os.path.expanduser`, never written) counts when `<path>` is
     in the base tree; now it must be a relative target that exists on disk, so a link turned into `~/…` or left as a home path
     fails. The rewrite rerun in check 2 examines no link (brief 3 checks links only in files it would change or rename). It prints
     `links resolved: base <n> now <m>`;
  4. the spec's `checks` pass: the three unittest suites, `python3 tools/backlog.py check`,
     `claude plugin validate claude`, run with `TMPDIR` outside `/tmp` and outside this repo
     (`AGENTS.md` → `## Commands`); the test sets it to a folder under `~/Projects/amc-probes/`.
  The leftover search is the scan of check 1 (no PATH hit left in the folder).

## Tests that pin this behaviour

none. `git grep` of `common/tests`, `claude/tests` and `tools` finds only fixtures named
`docs/deliverables/d0001-fixture`; no test reads d0001's real records (plan → `### Facts checked for this plan`).

## New names

none
