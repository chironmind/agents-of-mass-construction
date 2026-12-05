---
type: brief
summary: Rewrite the records left under this deliverable, docs/supporting/, d0001 and the backlog, replace the never-flag word and the two-word name leftovers and cut-off pieces in them, and prove the leak check passes on the whole repo.
phase: 1
wave: 5
model: sonnet
effort: medium
depends_on: [wave-1/build-the-leak-check, wave-2/add-the-leak-checks-rewrite-mode, wave-3/add-the-rewrites-labels-file-and-link-check, wave-4/clean-the-codex-plugin-records, wave-4/clean-the-d0001-records, wave-4/clean-the-codex-review-and-feedback-records, wave-4/clean-the-other-supporting-records-and-the-backlog, wave-4/clean-the-four-claude-edition-lines]
files: [docs/deliverables/d0002-release-4-open-source/supporting/, docs/deliverables/d0002-release-4-open-source/phase-1/, docs/supporting/, docs/deliverables/d0001-release-3-cleanup/, docs/BACKLOG.md]
test: "set -eo pipefail; D=docs/deliverables/d0002-release-4-open-source; P=\"$D/supporting/ $D/phase-1/ docs/supporting/ docs/deliverables/d0001-release-3-cleanup/ docs/BACKLOG.md\"; out=$(python3 tools/leak_check.py $P); echo \"$out\" | tail -1 | grep -E ', 0 hits; run-time names: read$'; out=$(python3 tools/leak_check.py); echo \"$out\" | tail -1 | grep -E ', 0 hits; run-time names: read$'; out=$(python3 tools/leak_check.py --rewrite $P); echo \"$out\" | grep -E '^links: [0-9]+ resolved before, [0-9]+ after, 0 broken$'; echo \"$out\" | tail -1 | grep -E ', 0 hits; run-time names: read$'; python3 -c 'import re,os,subprocess,sys; w=[l.split()[1] for l in open(os.path.expanduser(\"~/.config/amc/leak-check-private.txt\"),encoding=\"utf-8\") if l.startswith(\"never \")]; rx=re.compile(r\"(?<![A-Za-z0-9_])(?:\"+\"|\".join(map(re.escape,w))+r\")(?![A-Za-z0-9_])\",re.I); fs=[f for f in subprocess.check_output([\"git\",\"ls-files\",\"docs/deliverables/d0002-release-4-open-source\"],text=True).split(\"\\n\") if f]; n=sum(len(rx.findall(open(f,encoding=\"utf-8\").read())) for f in fs); print(\"never-flag matches:\",n); sys.exit(1 if n or not w else 0)'; python3 -c 'import os,re,subprocess,sys,getpass\nH=os.path.expanduser(\"~\")\nL=[l.split() for l in open(H+\"/.config/amc/leak-check-labels.txt\",encoding=\"utf-8\") if l.strip()]\nlab={n.lower():b for n,b in L}\nnv=[l.split()[1].lower() for l in open(H+\"/.config/amc/leak-check-private.txt\",encoding=\"utf-8\") if l.startswith(\"never \")]\nD=set(x.lower() for x in os.listdir(H+\"/Projects\") if os.path.isdir(H+\"/Projects/\"+x) and x[0] not in \"._\")|set(lab)\nls=sorted(set(lab.values()),key=len,reverse=True)\nalt=\"|\".join(map(re.escape,ls))\nPF=r\"(?:(?:>|#|//|\\*|\\||[+-]|\\d+[:→|.)\\t]?)[ \\t]*)*\"\nSP=r\"(?:[ \\t]+|[ \\t]*\\r?\\n[ \\t]*\"+PF+\")\"\nHY=r\"(?:[ \\t]+|[ \\t]*\\r?\\n[ \\t]*\"+PF+\"|-)\"\nB=r\"(?<![\\w-])\"; E=r\"(?![\\w-])\"\nR=[]\nfor n,b in lab.items():\n    ps=n.split(\"-\")\n    if len(ps)>1: R.append((\"b\",re.compile(B+HY.join(map(re.escape,ps))+E,re.I)))\n    for d in D:\n        if d.startswith(n+\"-\"):\n            t=[x for x in d[len(n)+1:].split(\"-\") if x]\n            if t: R.append((\"a\",re.compile(B+re.escape(b)+SP+HY.join(map(re.escape,t))+E,re.I)))\n    for d in D:\n        q=d.split(\"-\")\n        if len(q)==len(ps)+1 and q[:len(ps)]==ps: R.append((\"c\",re.compile(B+re.escape(b)+r\"\\(-\"+re.escape(q[-1])+r\"\\)\",re.I)))\ntl=set()\nfor d in D:\n    q=d.split(\"-\")\n    for i in range(1,len(q)): tl.add(\"-\".join(q[i:]))\nfor t in tl: R.append((\"c\",re.compile(B+\"(?:\"+alt+\")-\"+re.escape(t)+E,re.I)))\nP=set()\nfor n in set(lab)|{getpass.getuser().lower()}:\n    for k in (1,2,3):\n        p=n[:-k]\n        if len(p)>=5 and not p.endswith(\"-\") and p not in D and p not in nv and p not in {x.lower() for x in ls}: P.add(p)\nR.append((\"cut\",re.compile(r\"(?<![A-Za-z0-9])(?:\"+\"|\".join(map(re.escape,sorted(P,key=len,reverse=True)))+r\")(?![A-Za-z0-9_])\",re.I)))\nF=sys.argv[1:]\nfs=[f for f in subprocess.run([\"git\",\"-c\",\"core.quotepath=off\",\"ls-files\",\"-z\",\"--\"]+F,capture_output=True,text=True,errors=\"replace\").stdout.split(\"\\0\") if f]\nc={\"a\":[],\"b\":[],\"c\":[],\"cut\":[]}\nfor f in fs:\n    try: t=open(f,encoding=\"utf-8\",newline=\"\").read()\n    except Exception: continue\n    for k,r in R:\n        for m in r.finditer(t):\n            if k==\"cut\" and m.group(0).lower() in nv: continue\n            c[k].append(f+\":\"+str(t.count(\"\\n\",0,m.start())+1))\nprint(\", \".join(k+\": \"+str(len(v)) for k,v in c.items()))\nfor k,v in c.items():\n    for x in sorted(set(v)): print(k,x)\nsys.exit(1 if any(c.values()) else 0)' $P; python3 -c 'import os,re,subprocess as s,sys\ng=lambda *a:s.run((\"git\",\"-c\",\"core.quotepath=off\")+a,capture_output=True,text=True,errors=\"replace\",check=True).stdout\nR=tuple(sys.argv[1:])\nV=\"docs/supporting/v1.2-build/\"\nH=os.path.expanduser(\"~\")+\"/Projects/amc/\"\nb=g(\"merge-base\",\"main\",\"HEAD\").strip()\nA=set(g(\"ls-tree\",\"-r\",\"--name-only\",b).splitlines())\nfor p in list(A):\n    d=os.path.dirname(p)\n    while d:\n        A.add(d)\n        d=os.path.dirname(d)\ndef n(f,txt,base):\n    c=0\n    for t in re.findall(\"[]][(]([^) ]*)[)]\",txt):\n        q=t.split(\"#\")[0]\n        if base and q.startswith(H): p=q[len(H):]\n        elif not q or re.match(\"[A-Za-z][A-Za-z0-9+.-]*:\",q) or q[0] in \"/~<\": continue\n        else: p=os.path.join(os.path.dirname(f),q)\n        p=os.path.normpath(p)\n        c+=not p.startswith(\"..\") and (p in A if base else os.path.exists(p))\n    return c\nx={f:n(f,g(\"show\",b+\":\"+f),1) for f in g(\"ls-tree\",\"-r\",\"--name-only\",b,\"--\",*R).splitlines() if f.endswith(\".md\")}\nN={f for f in g(\"ls-files\",\"-c\",\"-o\",\"--exclude-standard\").splitlines() if os.path.exists(f)}\nmiss=[f for f in x if f not in N]\nnew=[f for f in N if f.startswith(V) and f.endswith(\".md\") and f not in A]\nok=len(miss)<=1 and all(f.startswith(V) for f in miss) and (not miss or len(new)==1)\nm={f:f for f in x}\nif ok and miss: m[miss[0]]=new[0]\ny={f:n(m[f],open(m[f],errors=\"replace\").read(),0) for f in x if ok}\nprint(\"links resolved: base\",sum(x.values()),\"now\",sum(y.values()),\"files\",len(x),\"missing\",len(miss))\nsys.exit(not(ok and all(y[f]>=x[f] for f in x)))\n' $P; T=\"$HOME/Projects/amc-probes/d0002-p1-w5\"; mkdir -p \"$T\"; for s in common/tests claude/tests tools; do TMPDIR=\"$T\" python3 -m unittest discover -s $s; done; python3 tools/backlog.py check; claude plugin validate claude"
status: merged
---

# Clean this deliverable's records and check the whole repo

## Task

Run the leak check's rewrite mode on this brief's files, replace the never-flag word in this
deliverable's `supporting/` records with its label, replace the leftovers of two-word names and the
cut-off pieces of the user name and of project names in this brief's files (the step below), then
run the leak check on the whole repo: exit 0 with `run-time names: read`. This is the phase's last brief and its whole-repo pass
(spec → `## Phases`, personal-data). Commit only the rewritten files and the 4 hand-edited lines
(the four-example-path step below); the other step below is run inline and is not saved as a file.

## Context

Design: the approved plan `docs/deliverables/d0002-release-4-open-source/phase-1/plan.md` →
`### Cleanup briefs (waves 4 and 5)` (this is its brief 9), `### Rewrite mode (briefs 2 and 3)`,
`### The leak check, `tools/leak_check.py` (brief 1)`.

- Tool, exactly as the plan fixes it, from the repo root. Scan: `python3 tools/leak_check.py [PATH ...]`,
  no PATH is every tracked file. Rewrite: `python3 tools/leak_check.py --rewrite PATH ...`, in place
  on each tracked file the scan flags, then a rescan. Options `--private-list FILE`, `--projects DIR`,
  `--labels FILE`; defaults `~/.config/amc/leak-check-private.txt`, `~/Projects`,
  `~/.config/amc/leak-check-labels.txt`. Exit 0 no hit, 1 hits, 2 setup error.
- Summary lines: scan `leak check: <n> files, <m> hits; run-time names: read` (or `…not checked (no
  private list)`); rewrite also `labels: <n> names, <k> added` and `links: <a> resolved before, <b>
  after, <c> broken`. Hit lines are `<path>:<line>: <class>`, never the matched text.
- A summary `run-time names: not checked` fails this brief even at exit 0.
- Rewrite paths, in this order of the plan's rule: the files above. Waves 4 already cleaned their areas
  (the Codex plugin, d0001, the review and feedback folders, the other `docs/supporting/` folders, the
  backlog), so on those the rewrite changes only what they missed, such as an always-flag short name
  the plan could not see. On this deliverable's `supporting/` and `phase-1/` and on
  `docs/supporting/amc-notes.md` it does the main work: 4 files and 9 lines at the plan's measure.
- The rewrite writes the labels file, outside the worktree: expected and allowed (`claude/agents/amc-builder.md`,
  rules 1 and 3). The private list must exist; if the rewrite exits 2 for its absence, stop and report
  a blocker only the user can clear.
- Never-flag step (rewrite rule 5 keeps the word in prose, the scan stays as it is; spec → `## Goals`,
  every record rewritten in place). Run it after the rewrite, as inline Python, over the tracked files
  under `docs/deliverables/d0002-release-4-open-source/supporting/`:
  - read each `never <word>` line of the private list and each word's label from the labels file
    (`<name> <label>` per line); a never-flag word with no label stops it, nothing written;
  - replace each whole word (not preceded or followed by `[A-Za-z0-9_]`), case ignored (the gate
    record's lower-case quotes), with its label, UTF-8 in and out;
  - print counts only: files changed, replacements. Never print a word, a line or a path of a match.
  The word is in 3 files of that folder at the plan's measure (the `decisions/` records on the private
  list and on the path form, `gates/spec/risks.md`).
- Leftover step (decisions `supporting/decisions/20261202T180652Z-build-phase-1-two-word-name-leftovers-scripted-fix-per-brief.md`
  and `…T183405Z-build-phase-1-wave-5-brief-name-leftover-step.md`). Run it after the rewrite and the never-flag
  step, over the tracked files of this brief's `files`. The builder writes or copies the script outside the repo,
  in `~/Projects/amc-probes/d0002-p1-w5-leftovers/` (`mkdir -p`); copy
  `~/Projects/amc-probes/wave-4-other-supporting-fix/fix.py` (all classes, compound-tail owners, `(-word)`) and take
  the line-prefix pattern of `~/Projects/amc-probes/wave-4-codex-review-fix-2/fix.py`. It reads names and labels from
  `~/.config/amc/leak-check-labels.txt` and the folder names of `~/Projects` at run time, names no project, a dry run
  first, writes only with `--apply`; a line-number or other line prefix (`1698\t`, `457→`, `457:`, table bar, diff
  marker, quote or comment mark, indentation) is allowed between the parts and kept. Replacements:
  - (a) a label, then the second word of the two-word name it replaced (a line break and a line prefix allowed
    between) → the label alone, the line break and prefix kept;
  - (b) a two-word name left whole (the parts of a hyphenated project folder name separated by a space or line
    break, any case) → that project's label;
  - (c) a label joined to the tail of a compound name → the label of the project the tail belongs to when exactly
    one folder owns it, else the label alone; a label followed by `(-<word>)` naming a second project → both labels;
  - (d) a cut-off piece (a piece of 5 or more characters of the user name or of a labeled project folder name, cut 1 to 3
    characters short, not followed by a word character; candidate C15, 4 places in
    `supporting/gates/phase-1/wave-4/clean-the-d0001-records.md`) → the user-name placeholder `user`, or that
    project's label. Never-flag words, the labels and whole names are not pieces.
  The report shows the script and each class's count with `file:line`. Printed: class, `file:line`, counts only.
  On the tree before this brief ran, the test's check finds (a) 9, (b) 25, (c) 10, all under this deliverable's
  `supporting/`, and (d) 4, all in the gate record named above.
- Four-example-path step (decision `supporting/decisions/20261202T200815Z-build-phase-1-four-example-path-hand-edits.md`).
  After the rewrite, 4 hits remain, all `home-path`, made-up example paths in review text that rule 2 does not rewrite.
  Hand-edit exactly these 4 lines, nothing else on them, under `docs/deliverables/d0002-release-4-open-source/supporting/`:
  - `gates/phase-1/wave-2/add-the-leak-checks-rewrite-mode.md` line 28: the placeholder `/home/user` with `.` straight
    after it becomes `/home/user` followed by the words "a full stop";
  - `reviews/phase-1/wave-2/add-the-leak-checks-rewrite-mode/lap-1.md` lines 52 and 60 and `.../lap-2.md` line 47: the
    synthetic user's home folder followed by `.` becomes `/home/<name>.` (the synthetic name written as `<name>`).
  Each sentence keeps its meaning. Print no matched text; check the 4 hits are these lines by `file:line` before editing.
- Any other hit outside this brief's files, or one the rewrite leaves (another user's home path, an email), and any
  of these 4 that is not on those lines: stop and report the path and line; hand-edit nothing beyond the steps above.
- Builder's output: read the summary lines; hit lines only through `| head`. Never put a name, a home
  path or a matched line in a report, a commit message or a file. Commit hashes in records stay.
- The whole-repo run scans `tools/`: its source and tests hold no hit (plan, brief 1).
- Checks (the spec's, as `AGENTS.md` → `## Commands` says): the three unittest suites with `TMPDIR` a
  folder under `~/Projects/amc-probes/`, then `python3 tools/backlog.py check` and
  `claude plugin validate claude`. The test makes `~/Projects/amc-probes/d0002-p1-w5` and does not
  remove it: remove it by hand after the test passes.
- The test, in this order: the paths scan and the whole-repo scan exit 0 with `0 hits; run-time names: read`
  (both fail on the unbuilt tree); the rewrite, run after them, exits 0 with `0 broken` links and no hit
  left (idempotent: it finds nothing to change, so it checks no link); the never-flag count over this
  deliverable's folder (read-only, the same whole-word, case-ignored match as the step) is 0; the leftover check
  (an inline `python3 -c` over the brief's files, read-only, run after the rewrite steps: it reads names and labels at run
  time, exits non-zero on any (a), (b) or (c) leftover and any cut-off piece (d), names no project, the user name or
  the home path, and holds no `rm`; it prints counts and `file:line` only, about 80 s) is 0 of each; the link
  comparison below; the checks pass.
- The link comparison, an inline `python3 -c` over the row's paths, read-only, as in
  `phase-1/wave-4/clean-the-codex-plugin-records.md` → Context check 3, and a link is a `](t)` target as brief 3
  defines it. Base is `git merge-base main HEAD`, read with `git ls-tree` and `git show` only; it is before this
  whole phase, so it differs in three ways:
  - (a) the records this phase adds under the row (new briefs, gate records, lap files, other new files) are
    allowed: only the `.md` files present at the base are compared;
  - (b) every base file must still exist now, except the plan's one rename (rule 6, `docs/supporting/v1.2-build/run1-<project>-proposals.md`),
    found as the one base path under `docs/supporting/v1.2-build/` missing now, paired with the one new path in
    that folder (path-set difference; the project name is never written); any other missing file, or no single pair, fails;
  - (c) per file, `now >= base` for every base file (the renamed one against its pair), and no total equality:
    this phase's records add links to files that existed at the base. At the base only, an absolute link into this
    repo (`<home>/Projects/amc/<path>`, `<home>` read at run time, never written) counts when `<path>` is in the base
    tree; now it must be a relative target that exists on disk, so a link changed to `~/…` fails.
  It prints `links resolved: base <n> now <m> files <k> missing <j>`; it fails on the unbuilt tree.
- Records written after this brief (its gate record, review laps, the closeout) are not this brief's; a
  hit there is the plan's later "Clean the records written after brief 9" brief.

## Tests that pin this behaviour

the brief's `test` pins it: the leftover check reads the real records and finds 0 of classes (a), (b), (c) and (d) after the
steps (4 cut-off pieces, 9 + 25 + 10 leftovers before; it fails on the unbuilt tree). No suite test reads the real records,
`docs/BACKLOG.md` or this deliverable's folder
(`git grep -n -e docs/supporting -e docs/deliverables -e BACKLOG -- common/tests claude/tests tools`);
`tools/test_leak_check.py` and `tools/test_leak_rewrite.py` stay unedited.

## New names

none
