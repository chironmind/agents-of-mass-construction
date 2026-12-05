---
type: brief
summary: Run the leak check's rewrite mode over 28 docs/supporting/ folders, risk-check-data.md and docs/BACKLOG.md, rename one file by the same rules, and show the leak check passing on them with the backlog still valid.
phase: 1
wave: 4
model: sonnet
effort: medium
depends_on: [wave-3/add-the-rewrites-labels-file-and-link-check]
files: [docs/supporting/amc-builds-amc/, docs/supporting/away-from-desk/, docs/supporting/backlog/, docs/supporting/claude-usage-feedback/, docs/supporting/codex-d0001-phase-3/, docs/supporting/codex-d0001-phase-7/, docs/supporting/codex-work-review/, docs/supporting/consistency-audit/, docs/supporting/demo-restart/, docs/supporting/lap-past-limit/, docs/supporting/launches-and-usage/, docs/supporting/one-policy/, docs/supporting/orchestrator-context/, docs/supporting/readiness-records/, docs/supporting/release-1/, docs/supporting/release-3/, docs/supporting/release-3-feedback/, docs/supporting/reviewer-route-removal/, docs/supporting/review-readiness/, docs/supporting/small-claude-items/, docs/supporting/status-and-bookkeeping/, docs/supporting/v1-build/, docs/supporting/v1.1-build/, docs/supporting/v1.2-build/, docs/supporting/v1.3-build/, docs/supporting/v1.4-build/, docs/supporting/v1.5-build/, docs/supporting/vendor-split/, docs/supporting/risk-check-data.md, docs/BACKLOG.md]
test: "P='docs/supporting/amc-builds-amc/ docs/supporting/away-from-desk/ docs/supporting/backlog/ docs/supporting/claude-usage-feedback/ docs/supporting/codex-d0001-phase-3/ docs/supporting/codex-d0001-phase-7/ docs/supporting/codex-work-review/ docs/supporting/consistency-audit/ docs/supporting/demo-restart/ docs/supporting/lap-past-limit/ docs/supporting/launches-and-usage/ docs/supporting/one-policy/ docs/supporting/orchestrator-context/ docs/supporting/readiness-records/ docs/supporting/release-1/ docs/supporting/release-3/ docs/supporting/release-3-feedback/ docs/supporting/reviewer-route-removal/ docs/supporting/review-readiness/ docs/supporting/small-claude-items/ docs/supporting/status-and-bookkeeping/ docs/supporting/v1-build/ docs/supporting/v1.1-build/ docs/supporting/v1.2-build/ docs/supporting/v1.3-build/ docs/supporting/v1.4-build/ docs/supporting/v1.5-build/ docs/supporting/vendor-split/ docs/supporting/risk-check-data.md docs/BACKLOG.md'; out=$(python3 tools/leak_check.py $P) && [[ $out == *'run-time names: read' ]] && out=$(python3 tools/leak_check.py --rewrite $P) && [[ $out == *' 0 broken'* ]] && [[ $out == *'run-time names: read' ]] && python3 -c 'import os,re,subprocess as s,sys\ng=lambda *a:s.run((\"git\",\"-c\",\"core.quotepath=off\")+a,capture_output=True,text=True,errors=\"replace\",check=True).stdout\nR=sys.argv[1:]\nV=\"docs/supporting/v1.2-build/\"\nH=os.path.expanduser(\"~\")+\"/Projects/amc/\"\nb=g(\"merge-base\",\"main\",\"HEAD\").strip()\nA=set(g(\"ls-tree\",\"-r\",\"--name-only\",b).splitlines())\nfor p in list(A):\n    d=os.path.dirname(p)\n    while d:\n        A.add(d)\n        d=os.path.dirname(d)\ndef n(f,txt,base):\n    c=0\n    for t in re.findall(\"[]][(]([^) ]*)[)]\",txt):\n        q=t.split(\"#\")[0]\n        if base and q.startswith(H): p=q[len(H):]\n        elif not q or re.match(\"[A-Za-z][A-Za-z0-9+.-]*:\",q) or q[0] in \"/~<\": continue\n        else: p=os.path.join(os.path.dirname(f),q)\n        p=os.path.normpath(p)\n        c+=not p.startswith(\"..\") and (p in A if base else os.path.exists(p))\n    return c\nx={f:n(f,g(\"show\",b+\":\"+f),1) for f in g(\"ls-tree\",\"-r\",\"--name-only\",b,\"--\",*R).splitlines() if f.endswith(\".md\")}\ny={f:n(f,open(f,errors=\"replace\").read(),0) for f in g(\"ls-files\",\"--\",*R).splitlines() if f.endswith(\".md\")}\na=set(x)-set(y)\nc=set(y)-set(x)\nok=len(a)==1==len(c) and all(p.startswith(V) for p in a|c)\nif ok: x[min(c)]=x.pop(min(a))\nprint(\"links resolved: base\",sum(x.values()),\"now\",sum(y.values()))\nraise SystemExit(not(ok and set(x)==set(y) and sum(x.values())==sum(y.values()) and all(y[f]>=x[f] for f in x)))' $P && python3 tools/backlog.py check && mkdir -p ~/Projects/amc-probes/wave-4-other-supporting && export TMPDIR=~/Projects/amc-probes/wave-4-other-supporting && python3 -m unittest discover -s common/tests && python3 -m unittest discover -s claude/tests && python3 -m unittest discover -s tools && claude plugin validate claude"
status: merged
---

# Clean the other supporting records and the backlog

## Task

Run `python3 tools/leak_check.py --rewrite <the paths in files>` so no file in those folders, in
`docs/supporting/risk-check-data.md` or in `docs/BACKLOG.md` holds personal data: the home path becomes
`~`, the user name becomes `user`, each other project's name its label. Every record stays,
rewritten in place; every relative link still works. Edit by hand only what this brief names.

## Context

- Design: the phase plan's `### Cleanup briefs (waves 4 and 5)` and `### Rewrite mode (briefs 2 and 3)`
  (`docs/deliverables/d0002-release-4-open-source/phase-1/plan.md`). Spec:
  `docs/deliverables/d0002-release-4-open-source/spec.md` → `## Constraints`, `## Phases`.
- Size at `24b996a7`: 123 files, 724 lines with a hit across these paths. The rewrite's rules, in
  order: markdown link into this repo's absolute path becomes relative; home path becomes `~`;
  `-home-<user name>-` becomes `-home-user-`; user name becomes `user`; each project name and
  always-flag name becomes its label; a never-flag word in path form becomes its label (in prose it
  stays); a tracked file whose name holds a name is renamed with `git mv`.
- Run the rewrite once on all the paths. It exits 0 only with no hit left and 0 broken links. A hit it
  does not rewrite (another user's home path, an email) stays reported with exit 1: stop and report
  the path, do not edit it by hand.
- Read the summary lines. Read hit lines only through `| head`; never print matched text.
- The rewrite writes one file outside the worktree, the labels file
  (`~/.config/amc/leak-check-labels.txt`). That write is expected and allowed
  (`claude/agents/amc-builder.md`, rules 1 and 3). Never write the labels file by hand.
- The private list (`~/.config/amc/leak-check-private.txt`) must exist: without it the rewrite exits 2
  and you stop and report a blocker only the user can clear.
- By-hand part: the rewrite renames `docs/supporting/v1.2-build/run1-<project>-proposals.md` (rule 6) and
  rewrites its two mentions in `docs/supporting/demo-restart/plan.md` (rule 5); both are in this
  brief's folders. Check both with the scan, not by name.
- `docs/BACKLOG.md`: 2 of its dated quotes under "Your words" (B78, B87) hold a hit and cite
  `docs/supporting/claude-usage-feedback/interview.md` and
  `docs/supporting/release-3-feedback/feedback.md`, both in this brief's folders; the rewrite changes
  each quote and its source alike. Run `python3 tools/backlog.py check` after the rewrite; it must pass.
- Commit hashes in records stay as written.
- Checks (spec → `## Checks`, the leak check is not among them in this phase): the four suites
  and `claude plugin validate claude`, run with `TMPDIR` outside `/tmp` and outside this repo (`AGENTS.md`
  → `## Commands`). The test makes `~/Projects/amc-probes/wave-4-other-supporting` and sets `TMPDIR` to it;
  after your last run remove that folder by hand, by itself; the test holds no removal.
- The test's order, as the plan fixes it (plan → `### Cleanup briefs`):
  1. a clean scan of these paths (`python3 tools/leak_check.py <paths>`: exit 0, last line ends
     `run-time names: read`; `not checked` fails); it fails at the base, so run the rewrite first;
  2. the rewrite again (idempotent): exit 0, `0 broken`. Run after the rewrite it finds nothing to change,
     so it checks no link (brief 3 checks links only in files it would change or rename); it is the
     plan's check and a preflight;
  3. the link comparison, an inline `python3 -c` in the test, read-only: over every tracked `.md` file in
     these paths (`docs/BACKLOG.md` included), the count of local links that resolve in the base tree
     (`git merge-base main HEAD`, read with `git ls-tree` and `git show` only) must equal the count that
     resolve now, and no `.md` file may resolve fewer than at the base. A link is a `](t)` target as brief 3
     defines it (a target with a scheme, `#` only, a leading `/`, `~` or `<`, or a `:<line>` suffix is not
     counted; `#…` dropped; resolved against the file's folder). At the base only, an absolute path into this
     repo (`<home>/Projects/amc/<path>`, `<home>` read at run time, never written) counts when `<path>` is in
     the base tree; now it must be a relative target that exists on disk, so a link changed to `~/…` fails.
     The `.md` paths at the base and now must differ by exactly one base path missing now and one new path
     now, both under `docs/supporting/v1.2-build/` (the rule-6 rename, found by the difference of the two
     path sets): that pair is compared as one file, every other file per file; any other path difference
     fails. It prints `links resolved: base <n> now <m>`;
  4. `python3 tools/backlog.py check`, then the three suites and the plugin validation.
- Files outside the list stay untouched: if the scan of another path flags a hit, that is brief 9's.

## Tests that pin this behaviour

none. No test reads these records or `docs/BACKLOG.md`; test files that name `docs/supporting/<folder>/plan.md`
only quote the path in a docstring, and the folders keep their names.

## New names

none
