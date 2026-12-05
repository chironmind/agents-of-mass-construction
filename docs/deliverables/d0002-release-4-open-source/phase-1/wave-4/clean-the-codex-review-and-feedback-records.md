---
type: brief
summary: Run the leak check's rewrite mode over three record folders (codex-usage-feedback, vendor-split-codex, claude-reviewer-continuity), then prove the leak check passes on them and the spec's checks pass.
phase: 1
wave: 4
model: sonnet
effort: medium
depends_on: [wave-1/build-the-leak-check, wave-2/add-the-leak-checks-rewrite-mode, wave-3/add-the-rewrites-labels-file-and-link-check]
files: [docs/supporting/codex-usage-feedback/, docs/supporting/vendor-split-codex/, docs/supporting/claude-reviewer-continuity/]
test: "set -e; P='docs/supporting/codex-usage-feedback docs/supporting/vendor-split-codex docs/supporting/claude-reviewer-continuity'; s=$(python3 tools/leak_check.py $P); echo \"$s\" | tail -n 1 | grep -Eq '^leak check: [0-9]+ files, 0 hits; run-time names: read$'; r=$(python3 tools/leak_check.py --rewrite $P); echo \"$r\" | grep -Eq '^links: [0-9]+ resolved before, [0-9]+ after, 0 broken$'; python3 -c 'import os,re,subprocess as s\ng=lambda *a:s.run((\"git\",\"-c\",\"core.quotepath=off\")+a,capture_output=True,text=True,errors=\"replace\",check=True).stdout\nR=(\"docs/supporting/codex-usage-feedback/\",\"docs/supporting/vendor-split-codex/\",\"docs/supporting/claude-reviewer-continuity/\")\nH=os.path.expanduser(\"~\")+\"/Projects/amc/\"\nb=g(\"merge-base\",\"main\",\"HEAD\").strip()\nA=set(g(\"ls-tree\",\"-r\",\"--name-only\",b).splitlines())\nfor p in list(A):\n    d=os.path.dirname(p)\n    while d:\n        A.add(d)\n        d=os.path.dirname(d)\ndef n(f,txt,base):\n    c=0\n    for t in re.findall(\"[]][(]([^) ]*)[)]\",txt):\n        q=t.split(\"#\")[0]\n        if base and q.startswith(H): p=q[len(H):]\n        elif not q or re.match(\"[A-Za-z][A-Za-z0-9+.-]*:\",q) or q[0] in \"/~<\": continue\n        else: p=os.path.join(os.path.dirname(f),q)\n        p=os.path.normpath(p)\n        c+=not p.startswith(\"..\") and (p in A if base else os.path.exists(p))\n    return c\nx={f:n(f,g(\"show\",b+\":\"+f),1) for f in g(\"ls-tree\",\"-r\",\"--name-only\",b,\"--\",*R).splitlines() if f.endswith(\".md\")}\ny={f:n(f,open(f,errors=\"replace\").read(),0) for f in g(\"ls-files\",\"--\",*R).splitlines() if f.endswith(\".md\")}\nprint(\"links resolved: base\",sum(x.values()),\"now\",sum(y.values()))\nraise SystemExit(not(set(x)==set(y) and sum(x.values())==sum(y.values()) and all(y[f]>=x[f] for f in x)))'; d=$HOME/Projects/amc-probes/brief-4-codex-review-feedback; mkdir -p \"$d\"; TMPDIR=$d python3 -m unittest discover -s common/tests; TMPDIR=$d python3 -m unittest discover -s claude/tests; TMPDIR=$d python3 -m unittest discover -s tools; python3 tools/backlog.py check; claude plugin validate claude"
status: merged
---

# Clean the codex review and feedback records

## Task

Run `python3 tools/leak_check.py --rewrite` over the three record folders in `files`, so none holds
personal data and every relative link in them still resolves. No other edit by hand.

## Context

- Design: the approved plan, `docs/deliverables/d0002-release-4-open-source/phase-1/plan.md` →
  `### Cleanup briefs (waves 4 and 5)` (this is its brief 6), with `### Rewrite mode (briefs 2 and 3)`
  for the tool and `### Facts checked for this plan` for the measurements. Spec:
  `docs/deliverables/d0002-release-4-open-source/spec.md` → `## Goals`, `## Constraints`, `## Phases`.
- Area at `24b996a7`: 152 files with a hit, 449 lines with a hit, across the three folders. Commit
  hashes in records stay as written (spec → `## Constraints`). Nothing is deleted; every record stays,
  rewritten in place.
- Command, from the repo root, the three folders as PATHs:
  `python3 tools/leak_check.py --rewrite docs/supporting/codex-usage-feedback docs/supporting/vendor-split-codex docs/supporting/claude-reviewer-continuity`.
  It rewrites the home path to `~`, the user name to `user`, each other project's name to its label,
  the transcript folder name to `-home-user-`, relinks absolute markdown links into this repo as
  relative ones, renames any tracked file whose name holds a name (`git mv`), checks links before
  and after, then rescans and prints the scan's summary.
- The rewrite needs the private list (`~/.config/amc/leak-check-private.txt`, written by the owner)
  and writes the labels file (`~/.config/amc/leak-check-labels.txt`) on its first run. That one
  write outside the worktree is expected and allowed (`claude/agents/amc-builder.md`, rules 1 and 3).
  The four other wave 4 builders run in parallel and write it too; the tool keeps one file under a lock.
  If the private list is missing the rewrite exits 2: stop and report, a blocker only the owner can clear.
- Read the summary lines (`leak check: …`, `links: …`, `labels: …`). Read hit lines only through
  `| head`: do not read whole outputs or records. Never write a hit line, a matched text, a project
  name, the user name or the home path into any file, commit message or report; refer to paths
  repo-relative or from `~/`.
- A hit the rewrite does not fix (another user's home path, an email) stays and gives exit 1; a link
  it would break gives exit 1 with nothing written. In either case stop and report the path and
  line only, do not hand-edit it. A hit outside the three folders: report the path, change nothing.
- The folders hold the placeholders `user` and `private`, the owner's GitHub noreply address,
  `example.invalid` and its cut copy `example.inval`: the scan leaves them alone; so does the rewrite.
- No test reads these records. After the run, leave the worktree with only these folders changed.
- The test runs the suites with `TMPDIR` set to `~/Projects/amc-probes/brief-4-codex-review-feedback`
  (`AGENTS.md` → `## Commands`); the test holds no removal: remove that folder by hand after your last run.
- The test's parts, in order, from the plan: (1) the read-only scan of the three folders exits 0 and prints
  `run-time names: read` (a `not checked (no private list)` summary fails even at exit 0); it fails on the
  unbuilt tree, where hits exist, and passes only after your rewrite; (2) the rewrite, run again as an
  idempotent check, exits 0 and prints `links: … 0 broken`; (3) the link comparison, below; (4) the spec's `checks` pass. The scan comes first
  because the rewrite changes the files it checks.
- Link comparison, check 3 of the test, an inline `python3 -c` after the scan and the rewrite rerun, read-only. The rerun checks no
  link (brief 3 checks links only in files it would change or rename), so this compares the completed files with the base tree
  (`git merge-base main HEAD`, read with `git ls-tree` and `git show` only, no checkout). Over the tracked `.md` files in the three
  folders: the set of paths must equal the base set (no rename is expected here, so any path change fails); no file may resolve fewer
  links than at the base; and the totals must be equal. A link is a `](t)` target as brief 3 defines it (a target with a scheme, `#` only,
  a leading `/`, `~` or `<` is not counted; `#…` is dropped; resolved against the file's folder). At the base only, a link written as an
  absolute path into this repo (`<home>/Projects/amc/<path>`, `<home>` read at run time with `os.path.expanduser`, never written) counts
  when `<path>` is in the base tree; now it must be a relative target that exists on disk, so a link turned into `~/…` or left as a home
  path counts as not resolving and fails. It prints `links resolved: base <n> now <m>`.

## Tests that pin this behaviour

none (`git grep` of the three folder names over `common/tests`, `claude/tests` and `tools` finds
nothing; the plan's `### Facts checked for this plan` says no test reads the real records)

## New names

none
