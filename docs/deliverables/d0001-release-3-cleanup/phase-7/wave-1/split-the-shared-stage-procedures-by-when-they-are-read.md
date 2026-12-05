---
type: brief
summary: Move stage-common.md's Risk check, Approval and spec-change proposal word for word into a new stage-documents.md, repoint every reference to them, and fix the three tests that pin the old place (B29, common and Claude references).
phase: 7
wave: 1
model: opus
effort: high
depends_on: []
files: [common/reference/stage-common.md, common/reference/stage-documents.md, common/reference/session.md, common/reference/stages/spec.md, common/reference/stages/plan.md, common/reference/stages/briefs.md, common/reference/stages/merge.md, claude/reference/host-claude.md, common/tests/test_deliverables.py, common/tests/test_common_layer.py, claude/tests/test_host_layer.py]
test: "P=$HOME/Projects/amc-probes/split-the-shared-stage-procedures-by-when-they-are-read; mkdir -p $P && export TMPDIR=$P && python3 -m unittest discover -s common/tests && python3 -m unittest discover -s claude/tests && python3 -m unittest discover -s tools && claude plugin validate claude && python3 tools/backlog.py check && python3 -c 'import re,subprocess as S;o=lambda p:S.check_output([\"git\",\"show\",\"39f7a348:\"+p],text=True);n=lambda t:\" \".join(t.split()).replace(\"`stage-common.md` → \",\"\").replace(\"`stage-documents.md` → \",\"\");sec=lambda t:{x.split(chr(10))[0]:x for x in (chr(10)+t).split(chr(10)+\"## \")[1:]};R=\"common/reference/\";rd=lambda p:open(R+p).read();old=sec(o(R+\"stage-common.md\"));new=sec(rd(\"stage-documents.md\"));sc=sec(rd(\"stage-common.md\"));assert list(new)==[\"Risk check\",\"Approval\",\"Spec-change proposal\"];assert \"Risk check\" not in sc and \"Approval\" not in sc and \"Changes to approved documents\" in sc;assert all(n(new[k])==n(old[k]) for k in [\"Risk check\",\"Approval\"]);q=chr(34);p=n(chr(10).join(o(R+\"stage-common.md\").split(chr(10))[464:487])).replace(\"- **Spec-change proposal** (a plan). \",\"\").replace(\"the point above\",q+\"Changes to approved documents\"+q);assert n(chr(10).join(new[\"Spec-change proposal\"].split(chr(10))[1:]))==p;F=\"Follow `<common-root>/reference/stage-common.md`\";assert all(F+\" and `<common-root>/reference/stage-documents.md` throughout.\" in n(rd(\"stages/\"+s+\".md\")) for s in [\"spec\",\"plan\",\"briefs\",\"merge\"]);assert F+\" throughout.\" in n(rd(\"stages/build.md\")) and \"stage-documents\" not in rd(\"stages/build.md\");assert \"Read with `stage-common.md` by the spec, plan, briefs and merge stages\" in n(rd(\"stage-documents.md\"));assert \"stage-documents.md\" in open(\"claude/reference/host-claude.md\").read();c=lambda t:\" \".join(t.split());S=c(rd(\"stage-common.md\"));D=c(rd(\"stage-documents.md\"));P=c(rd(\"stages/plan.md\"));H=open(\"claude/reference/host-claude.md\").read();Hc=c(H);a=\"`stage-common.md` → \";assert all(a+q+s+q in D for s in [\"Subagents\",\"Asking the user\",\"Commits\",\"Pre-review gate\",\"Stopping\"]);assert \"`stage-documents.md` → \"+q+\"Spec-change proposal\"+q in S and \"**Spec-change proposal**\" not in S and \"A plan\"+chr(39)+\"s spec-change proposal: `stage-documents.md` → \"+q+\"Spec-change proposal\"+q+\".\" in S;i=H.index(\"The shared procedures\");g=H[i:i+400];assert 0<g.index(\"`stage-common.md`\")<g.index(\"`stage-documents.md`\");assert \"approval question (`stage-documents.md` → \"+q+\"Approval\"+q+\")\" in S and \"approval question (\"+q+\"Approval\"+q+\")\" not in S;assert \"step 3 is `<host>` → \"+q+\"Approval\"+q+\" (`stage-documents.md` → \"+q+\"Approval\"+q+\", `stages/merge.md` → \"+q+\"Approval\"+q+\")\" in S;assert P.count(\"`stage-documents.md` → \"+q+\"Spec-change proposal\"+q)==3 and \"Changes to approved\" not in P;assert Hc.count(\"`stage-documents.md` → \"+q+\"Spec-change proposal\"+q)==1 and \"Changes to approved\" not in Hc' && (PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s codex/tests >$P/codex.out 2>&1 || true) && test $(grep -cE '^(FAIL|ERROR):' $P/codex.out) -eq 1 && grep -qE '^FAIL: test_every_section_reference_resolves' $P/codex.out && grep -qF 'host-codex.md: `<common-root>/reference/stage-common.md` → \"Approval\": no such heading' $P/codex.out && ! git grep -n -E 'stage-common[.]md`? → \"(Approval|Risk check)\"|risk check [(]`stage-common[.]md`[)]' -- common claude tools AGENTS.md CLAUDE.md docs/templates docs/GLOSSARY.md; s=$?; rm -rf $P; exit $s"
status: merged
---

# Split the shared stage procedures by when they are read

## Task

Move three parts of `common/reference/stage-common.md` into a new `common/reference/stage-documents.md`, text unchanged,
and repoint every reference to them. Only the spec, plan, briefs and merge stages read the new file. Behaviour is unchanged.

## Context

- Why: a build wave reads `stage-common.md` and never uses these parts (about 8,300 characters); B29. Plan:
  `docs/deliverables/d0001-release-3-cleanup/phase-7/plan.md` → `## Waves` → "Wave 1" row 1, and `## Approach` → "Codex in step".
- Lines below are at base `39f7a348` (also this branch's HEAD content for these files). Recheck each with `grep -n` first.
- Every `` `stage-common.md` → "X" `` form is exactly that: backticked file name, arrow, quoted heading. Tests resolve it.
- `test` writes only under `~/Projects/amc-probes/split-the-shared-stage-procedures-by-when-they-are-read/`, outside the worktree and `/tmp`; it removes the folder last and keeps the exit status.

### Move into `stage-documents.md` (new)

- Line 1 `# AMC document stages`. Then: "Read with `stage-common.md` by the spec, plan, briefs and merge stages, which draft, gate and approve documents. `<plugin-root>`, `<common-root>`, `<check>`, `<host>`, N and `<stage>[ phase <N>]` are as `stage-common.md` says."
- Then, word for word from `common/reference/stage-common.md`, as `##` sections in this order:
  - `## Risk check`: `:208-242`.
  - `## Approval`: `:340-392`.
  - `## Spec-change proposal`: the bullet `:465-487`, without its lead "**Spec-change proposal** (a plan). " and without the bullet dash; its numbered sub-list (`:473-487`) kept. Line 488 ("The closeout writer finds...") stays in SC.
- In moved text only: a quoted section that stays in SC becomes `` `stage-common.md` → "<name>" ``: "Subagents", "Asking the user", "Commits", "Pre-review gate", "Stopping". "the point above" (`:472`) becomes `` `stage-common.md` → "Changes to approved documents" ``. Quotes of sections inside SD ("On the approve answer", "Approval"'s last point) and `` `stages/merge.md` → "Approval" `` stay as they are. Change nothing else; the test compares them word for word.
- Frontmatter: none (no other file in `common/reference/` but `risk-questions.md`, whose frontmatter is data, has any).

### Edit `common/reference/stage-common.md`

- Remove the three moved parts. In the bullet's place under "Changes to approved documents" (where `:465-487` was): `- A plan's spec-change proposal: ` + `` `stage-documents.md` → "Spec-change proposal" `` + `.`. Keep the heading "Changes to approved documents" and `:488`: `codex/reference/host-codex.md:93` and `codex/reference/visuals.md:28` cite that heading.
- `:179` ("Approval"): `` (`stage-documents.md` → "Approval") ``. `:411`: the bare ("Approval") after `<host>` → "Approval" becomes (`stage-documents.md` → "Approval"); the `<host>` one stays. `:346`, `:412` quote `merge.md` → "Approval": unchanged.

### Repoint to `stage-documents.md`

- `common/reference/session.md:207`: `` `stage-common.md` → "Approval" `` becomes `` `stage-documents.md` → "Approval" ``.
- `common/reference/stages/spec.md:46`: "Run the risk check (`stage-common.md`)" → `` `stage-documents.md` → "Risk check" ``; `:55`: Approval, as above.
- `common/reference/stages/plan.md:55`: risk check as above. `:69`: Approval. `:39-40`, `:53-54`, `:74`: the proposal, as `` `stage-documents.md` → "Spec-change proposal" `` (they now quote "Changes to approved documents" for it).
- `common/reference/stages/briefs.md:62` and `common/reference/stages/merge.md:78`: Approval. `briefs.md:42` stays (a change to an approved document: SC).
- `claude/reference/host-claude.md`: `:5` lists `stage-documents.md` after `stage-common.md`; `:146, 160, 189, 224, 260, 265-266, 274` (each `` `stage-common.md` → "Approval" ``, `:189` inside a code block) → `stage-documents.md`; `:258-259` (spec-change proposal) → `` `stage-documents.md` → "Spec-change proposal" ``. `:76, 79, 128, 223, 225, 229, 254, 298, 345` name sections that stay: unchanged.
- The `Follow` line of `stages/spec.md:8`, `plan.md:3`, `briefs.md:3`, `merge.md:3`: "Follow `<common-root>/reference/stage-common.md` and `<common-root>/reference/stage-documents.md` throughout." plus the rest of the line as now. `stages/build.md:3` is not in `files` and stays on SC alone.

### Tests

- `common/tests/test_deliverables.py:19-27` (`ScopedProcedures`): `:22` becomes `('stage-documents.md', 1)` for SC's entry (the proposal path is in SD only); `stages/plan.md` keeps 2.
- `common/tests/test_common_layer.py:87-101` (`test_common_references_resolve_in_common`) and `claude/tests/test_host_layer.py:53-69` (`test_every_section_reference_resolves`) resolve every reference; they fail on a reference to a moved heading or to an SD heading that is not there. Edit them only if the run shows a need.
- `common/tests/test_common_layer.py:46-52` (`test_no_host_only_step`) scans SD too: the moved text holds none of its tokens (checked).
- The `test` line holds the text-equality and Codex checks (not a suite, spec → `## Constraints`; the plan's Approach → "Checks"):
  (a) SD's `## ` headings are exactly the three; SC lacks `## Risk check` and `## Approval`, keeps "Changes to approved documents". (b) Each moved section, `` `stage-common.md` → `` and `` `stage-documents.md` → `` removed and whitespace collapsed, equals its `39f7a348` text (the proposal without the lead and with "the point above" replaced). (c) The four `Follow` lines name both files, `build.md`'s only SC. (d) The Codex suite prints exactly one `FAIL:`/`ERROR:` line, `test_every_section_reference_resolves`, with `` host-codex.md: `<common-root>/reference/stage-common.md` → "Approval": no such heading ``: `codex/reference/host-codex.md:37` cites the moved heading; Codex repoints it in its own change. (e) SD holds the five prefixed forms `` `stage-common.md` → "Subagents" `` etc.; SC holds `` `stage-documents.md` → "Spec-change proposal" `` in the replacement bullet and no "**Spec-change proposal**"; `stage-documents.md` follows `stage-common.md` in `host-claude.md:5`'s list; the repointed SC `:179`/`:411` quotes, `plan.md` `:39-40`, `:53-54`, `:74` and `host-claude.md` `:258-259` name `stage-documents.md` (no "Changes to approved" left in them). Any other Codex failure is a regression to report, not to fix: never write under `codex/`.
- Expected values come from the `39f7a348` text and the plan, not from running the code under test.

### Leftover check (last step, after the suites)

`git grep -n -E 'stage-common[.]md`? → "(Approval|Risk check)"|risk check [(]`stage-common[.]md`[)]' -- common claude tools AGENTS.md CLAUDE.md docs/templates docs/GLOSSARY.md` returns nothing (13 lines at base; `test` runs it). Also run `git grep -n 'stage-common' -- codex`: its hits are Codex's, listed in `unsettled:`, never changed. A hit outside your files goes in `unsettled:`.

### Not here

No change to `claude/reference/host-claude.md` beyond the repoints (the split of that file is wave 2's brief). No `codex/` write. No change to `docs/GLOSSARY.md` (no new term).

## Tests that pin this behaviour

- `common/tests/test_deliverables.py:19-27`: SC and `stages/plan.md` each hold the deliverable's spec-change path (`:22` changes).
- `common/tests/test_common_layer.py:87-101`: every `` `file.md` → "Heading" `` reference in `common/reference` and `common/templates` resolves in common (SD must be found, headings must exist).
- `claude/tests/test_host_layer.py:53-69`: the same for `claude/` and `common/` texts, `host-claude.md` included (its six `` `stage-common.md` → "Approval" `` become `stage-documents.md`).
- `claude/tests/test_host_layer.py:84`: every entry point names `host-claude.md` on its `Host file:` line (kept passing; no entry point changes).
- `codex/tests/test_host_layer.py` → `References.test_every_section_reference_resolves` (read only): fails on `codex/reference/host-codex.md:37` until Codex's change; `test` expects exactly that.

## New names

- `common/reference/stage-documents.md`: the shared procedure read with `stage-common.md` by the spec, plan, briefs and merge stages; sections "Risk check", "Approval", "Spec-change proposal".
- `## Spec-change proposal` (in that file): the plan's spec-change proposal, moved out of SC's "Changes to approved documents".
