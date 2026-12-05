---
type: brief
summary: Run the leak check's rewrite on the four Claude edition files, rename the one test the rewrite misses (`_` joins the short name to the rest of the test's name), and show the leak check and the spec's checks pass.
phase: 1
wave: 4
model: sonnet
effort: medium
depends_on: [wave-1/build-the-leak-check, wave-2/add-the-leak-checks-rewrite-mode, wave-3/add-the-rewrites-labels-file-and-link-check]
files: [claude/AGENTS.md, claude/scripts/amc_host.py, claude/tests/test_host_layer.py, claude/tests/test_usage.py]
test: "set -eo pipefail; cd $(git rev-parse --show-toplevel); F='claude/AGENTS.md claude/scripts/amc_host.py claude/tests/test_host_layer.py claude/tests/test_usage.py'; python3 tools/leak_check.py $F | grep -F '4 files, 0 hits; run-time names: read' >/dev/null; python3 tools/leak_check.py --rewrite $F | grep -E 'links: .* 0 broken' >/dev/null; python3 -c 'import os,re,subprocess as s\ng=lambda *a:s.run((\"git\",\"-c\",\"core.quotepath=off\")+a,capture_output=True,text=True,errors=\"replace\",check=True).stdout\nR=(\"claude/AGENTS.md\",\"claude/scripts/amc_host.py\",\"claude/tests/test_host_layer.py\",\"claude/tests/test_usage.py\")\nH=os.path.expanduser(\"~\")+\"/Projects/amc/\"\nb=g(\"merge-base\",\"main\",\"HEAD\").strip()\nA=set(g(\"ls-tree\",\"-r\",\"--name-only\",b).splitlines())\nfor p in list(A):\n    d=os.path.dirname(p)\n    while d:\n        A.add(d)\n        d=os.path.dirname(d)\ndef n(f,txt,base):\n    c=0\n    for t in re.findall(\"[]][(]([^) ]*)[)]\",txt):\n        q=t.split(\"#\")[0]\n        if base and q.startswith(H): p=q[len(H):]\n        elif not q or re.match(\"[A-Za-z][A-Za-z0-9+.-]*:\",q) or q[0] in \"/~<\": continue\n        else: p=os.path.join(os.path.dirname(f),q)\n        p=os.path.normpath(p)\n        c+=not p.startswith(\"..\") and (p in A if base else os.path.exists(p))\n    return c\nx={f:n(f,g(\"show\",b+\":\"+f),1) for f in g(\"ls-tree\",\"-r\",\"--name-only\",b,\"--\",*R).splitlines() if f.endswith(\".md\")}\ny={f:n(f,open(f,errors=\"replace\").read(),0) for f in g(\"ls-files\",\"--\",*R).splitlines() if f.endswith(\".md\")}\nprint(\"links resolved: base\",sum(x.values()),\"now\",sum(y.values()))\nraise SystemExit(not(set(x)==set(y) and sum(x.values())==sum(y.values()) and all(y[f]>=x[f] for f in x)))'; test -z $(git grep -l -E 'test_a_[a-z]+_writer_pair' -- claude); git grep -q -F test_a_writer_pair_of_four_points_no_longer_refuses_26 -- claude/tests/test_usage.py; mkdir -p $HOME/Projects/amc-probes/wave4-claude-lines; export TMPDIR=$HOME/Projects/amc-probes/wave4-claude-lines; python3 -m unittest discover -s common/tests; python3 -m unittest discover -s claude/tests; python3 -m unittest discover -s tools; python3 tools/backlog.py check; claude plugin validate claude"
status: merged
---

# Clean the four Claude edition lines

## Task

Run `python3 tools/leak_check.py --rewrite claude/AGENTS.md claude/scripts/amc_host.py
claude/tests/test_host_layer.py claude/tests/test_usage.py` from the repo root. Then rename by
hand the one test the rewrite misses because `_` joins the short name to the rest of the test's name
(below), and show the leak check and the
spec's checks pass. Edit nothing else by hand.

## Context

Design: the approved plan, `docs/deliverables/d0002-release-4-open-source/phase-1/plan.md` →
`### Cleanup briefs (waves 4 and 5)`, the paragraph on brief 8. The rewrite's rules and options are
`### Rewrite mode (briefs 2 and 3)` there; the user's decision on the placeholder and labels is
`### Placeholders and labels: the user's decision at the plan stop`. The requirement is the spec's,
`docs/deliverables/d0002-release-4-open-source/spec.md` → `## Constraints`, "Claude edition lines
naming an other project".

- The four lines, at the plan's base commit, each naming an other project by its short name:
  - `claude/AGENTS.md:244`, the bullet "The progress page in auto mode." in `## Verified tool facts`;
  - `claude/scripts/amc_host.py:48`, the comment above `LEARN_AFTER`;
  - `claude/tests/test_host_layer.py:257`, the docstring of
    `SmallItems.test_each_phase_line_shows_its_plan_summary`; the test keeps its name;
  - `claude/tests/test_usage.py:456-457`, in `BudgetCommand`, a test whose name holds the short
    name in lower case and whose docstring holds it in upper case.
- The rewrite replaces every whole-word form of the name, in any case, with its label, so it rewrites
  the upper-case text in the four files and the docstrings but misses the short name in the test's
  `def` line: `_` joins it to the rest of the test's name, so it is not a whole word. Rename that test
  by hand to `test_a_writer_pair_of_four_points_no_longer_refuses_26`; the spec asks for name and
  docstring both. Leave the rest of the test unchanged.
- Run the rewrite on exactly the four files. Read its summary lines (`links: …`, the scan's
  `leak check: …`), not its hit lines. Commit hashes and dates in the lines stay as written.
- The rewrite needs the private list at `~/.config/amc/leak-check-private.txt` (the user wrote it at
  the plan stop). If it is absent or the rewrite exits 2, stop and report: a blocker only the user
  can clear.
- The rewrite writes one file outside the worktree, the labels file
  `~/.config/amc/leak-check-labels.txt`, adding each run-time name it lacks. That write is expected
  and allowed (`claude/agents/amc-builder.md` in the plugin, rules 1 and 3). It runs in parallel
  with the other wave 4 briefs, which the rewrite's lock handles. Do not edit that file by hand.
- Write no other project's name, short name or home path in any file, commit message or report;
  refer to them as the rewrite's labels. Paths repo-relative or from `~/`.
- Checks this brief owes, from the plan (all in `test`):
  1. `python3 tools/leak_check.py` on the four files exits 0 and prints `run-time names: read`
     (`not checked` fails even at exit 0);
  2. the rewrite, run again, exits 0 and prints `links: … 0 broken`. Run after the rewrite it finds
     nothing to change, so it checks no link (brief 3 checks links only in files it would change or
     rename); it stays as the plan's check and a preflight that the tool runs clean;
  3. the link comparison, an inline `python3 -c`, read-only, run after 1 and 2: over the row's tracked
     `.md` paths (only `claude/AGENTS.md`), the paths must be exactly those in the base tree
     (`git merge-base main HEAD`, read with `git ls-tree` and `git show` only; this row expects no
     rename), no file may resolve fewer local links than at the base, and the totals must be equal. A
     link is a `](t)` target as brief 3 defines it (a target with a scheme, `#` only, a leading `/`,
     `~` or `<` is not counted; `#…` is dropped; resolved against the file's folder). At the base only,
     a link written as an absolute path into this repo (`<home>/Projects/amc/<path>`, `<home>` read at
     run time with `os.path.expanduser`, never written) counts when `<path>` is in the base tree; now it
     must be a relative target that exists on disk, so a link changed to `~/…` fails. It prints
     `links resolved: base <n> now <m>`;
  4. leftover search: `git grep` for the old test name, in `claude`, returns nothing; the new name is
     in `claude/tests/test_usage.py`;
  5. the spec's `checks` (spec → `## Checks`): the three unittest suites (`common/tests`,
     `claude/tests`, `tools`), `python3 tools/backlog.py check` and `claude plugin validate claude`,
     the Claude suite with the renamed test included. The suites run with `TMPDIR` outside `/tmp` and
     outside the repo (`AGENTS.md` → `## Commands`): `~/Projects/amc-probes/wave4-claude-lines`. The
     test creates that folder; remove it afterwards by hand, not as a step of the test.

## Tests that pin this behaviour

Searched `git grep -n -e docs/supporting -e docs/deliverables -e BACKLOG -e AGENTS.md -e amc_host.py`
and the test names over `common/tests`, `claude/tests`, `tools`: no test pins the four rewritten
lines or the renamed test's name.
- `claude/tests/test_host_layer.py` `ReviewLap::test_the_layout_names_the_host_script_and_its_commands`
  reads `claude/AGENTS.md` → `## Layout` only, not the bullet; it must still pass.
- `claude/tests/test_host_layer.py` `ReviewLap::test_the_removed_route_is_named_nowhere` bans words
  the rewrite never writes; it must still pass.
- Both test files are in `files` already: no pinning test added.

## New names

none
