---
type: brief
summary: Trim the nine risk questions to six (B32: Q2 and Q4 merged, Q7 and Q8 dropped, Q5 kept with a CI version check) and note the change in the risk-check data file.
phase: 7
wave: 1
model: sonnet
effort: low
depends_on: []
files: [common/reference/risk-questions.md, docs/supporting/risk-check-data.md]
test: "D=$HOME/Projects/amc-probes/trim-the-risk-questions && mkdir -p $D && export TMPDIR=$D && PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s common/tests && PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s claude/tests && PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tools && claude plugin validate claude && python3 tools/backlog.py check && PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s common/tests -k RisksReport && grep -E '^[0-9]+[.] [*][*]' common/reference/risk-questions.md | grep -oE '^[0-9]+[.] [*][*][^*]+' | sed 's/[*][*]//' | paste -sd, | grep -qxF '1. Safeguards.,2. Live content and sandbox limits.,3. Secrets.,4. Missing tools.,5. Size and time.,6. Tool facts.' && tr -s '[:space:]' ' ' < common/reference/risk-questions.md | grep -qE 'Where the project has CI, do this machine.s versions of the tools its checks run match those its CI files pin or install[?] Never install anything[.]' && tr -s '[:space:]' ' ' < common/reference/risk-questions.md | grep -qF '**Live content and sandbox limits.** Do any tests or reviews need live network access or real third-party content, and will any step need something an agent sandbox may block: GPU devices, network access, writing outside the repository, a long-running server, a browser, a fixed port? Reviews run read-only (the host file'\"'\"'s \"Review lap\").' && diff <(git show 39f7a348:common/reference/risk-questions.md | sed -n 1,7p) <(sed -n 1,7p common/reference/risk-questions.md) && ( for r in 15,19 22,23 27,29 30,31 36,38; do git show 39f7a348:common/reference/risk-questions.md | sed -n ${r}p | tr -s '[:space:]' ' ' | sed 's/^ //;s/ $//;s/ Never install anything[.]$//;s/^[0-9]*[.] //' > $D/p && tr -s '[:space:]' ' ' < common/reference/risk-questions.md | grep -qF -f $D/p || exit 1; done ) && tr -s '[:space:]' ' ' < docs/supporting/risk-check-data.md | grep -qF 'Release 3 (B32) trimmed the nine risk questions to six.' && tr -s '[:space:]' ' ' < docs/supporting/risk-check-data.md | grep -qF 'From release 3 (B32) a report asks six: 1 Safeguards (Q1), 2 Live content and sandbox limits (Q2, Q4), 3 Secrets (Q3), 4 Missing tools (Q5), 5 Size and time (Q6), 6 Tool facts (Q9); its row gives question 2'\"'\"'s level under Q2 and Q4, `—` under Q7 and Q8, and these columns in `Applied`.' && diff <(git show 39f7a348:docs/supporting/risk-check-data.md | sed -n 1,5p) <(sed -n 1,5p docs/supporting/risk-check-data.md) && diff <(git show 39f7a348:docs/supporting/risk-check-data.md | grep '^|') <(grep '^|' docs/supporting/risk-check-data.md) && ! grep -q 'PROPOSALS' docs/supporting/risk-check-data.md && grep -q '[*][*]Missing tools[.][*][*]' common/reference/risk-questions.md && ! git grep -n -E '[*][*](Missing tools|Shared resources|Terms and licences|Sandbox limits)[.][*][*]' -- common claude tools AGENTS.md CLAUDE.md docs/templates docs/GLOSSARY.md | cut -d: -f1 | sort -u | grep -qvxF common/reference/risk-questions.md; s=$?; rm -rf $D; exit $s"
status: merged
---

# Trim the risk questions

## Task

Cut `common/reference/risk-questions.md` from nine questions to six, and add the change to the legend of `docs/supporting/risk-check-data.md`. Text only: no script, no other file.

## Context

- Why: spec → `## Decisions`, "Backlog entries in release 3" (B32 drops two questions and merges two, without its new version check; "Missing tools" stays and checks tool versions against CI's) and "Barriers" (G6). Owner's answer, 2026-11-29, "Keep it, with versions (Recommended)": `docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261129T165238Z-plan-phase-7-missing-tools-question-stays-with-versions.md`. Plan: `docs/deliverables/d0001-release-3-cleanup/phase-7/plan.md` → `## Waves`, "Wave 1", row 2.
- `common/reference/risk-questions.md` today: frontmatter `:1-7`, title `:9`, opening `:11-13`, then nine numbered items: 1 Safeguards `:15-19`, 2 Live content `:20-21`, 3 Secrets `:22-23`, 4 Sandbox limits `:24-26`, 5 Missing tools `:27-29`, 6 Size and time `:30-31`, 7 Shared resources `:32-33`, 8 Terms and licences `:34-35`, 9 Tool facts `:36-38`. Keep the frontmatter (`:1-7`) and opening (`:9-13`) as they are; no re-check against newer releases (B30).
- The six that remain, in this order and renumbered 1 to 6, each item's bold name followed by a period as now:
  1. **Safeguards.** (today's 1, text as is)
  2. **Live content and sandbox limits.** "Do any tests or reviews need live network access or real third-party content, and will any step need something an agent sandbox may block: GPU devices, network access, writing outside the repository, a long-running server, a browser, a fixed port? Reviews run read-only (the host file's "Review lap")."
  3. **Secrets.** (today's 3, text as is)
  4. **Missing tools.** (today's 5, its text as is, plus this sentence before "Never install anything.": "Where the project has CI, do this machine's versions of the tools its checks run match those its CI files pin or install?")
  5. **Size and time.** (today's 6, text as is)
  6. **Tool facts.** (today's 9, text as is)
  "Shared resources" and "Terms and licences" go. Keep the file's wrapping style (about 90 columns, three-space continuation indent).
- Nothing names a question by number: `git grep -n -E 'question [0-9]|Q[1-9]\b'` over `common`, `claude` and `codex` texts finds no such reference, so no other text needs repointing. `common/templates/risks.md:14` ("One section per risk question, in the questions' order") needs no change. The scout reads the file whole.
- `docs/supporting/risk-check-data.md`: `:8-9` reads "The maintainer chose (2026-11-03, v1.4 interview Q2) to keep the nine risk questions unchanged until other projects add data; the idea of trimming them is in `PROPOSALS.md`." Replace that sentence with "Release 3 (B32) trimmed the nine risk questions to six."; `:9-10`'s "After a run on any project, add a row per risk report (`AGENTS.md` → "After a run on a project")." stays. The legend `:12-14` (Q1-Q9) stays; after it add: "From release 3 (B32) a report asks six: 1 Safeguards (Q1), 2 Live content and sandbox limits (Q2, Q4), 3 Secrets (Q3), 4 Missing tools (Q5), 5 Size and time (Q6), 6 Tool facts (Q9); its row gives question 2's level under Q2 and Q4, `—` under Q7 and Q8, and these columns in `Applied`." The table `:16` and its 12 rows, and the frontmatter, stay unchanged. The file must not name `PROPOSALS` afterwards.
- The checkout's `risk-questions.md` carries no rule ids; do not add any.
- Leftover check, the `test`'s last step, run after the suites: `git grep -n -E '\*\*(Missing tools|Shared resources|Terms and licences|Sandbox limits)\.\*\*'` over `common claude tools AGENTS.md CLAUDE.md docs/templates docs/GLOSSARY.md` returns only `common/reference/risk-questions.md`'s `**Missing tools.**` line. A hit in any other file is outside `files`: do not edit it; report it in `unsettled:`.
- The `test` writes only under `~/Projects/amc-probes/trim-the-risk-questions/` (`TMPDIR` points there): outside the worktree and `/tmp`. It removes the folder last and keeps the exit status.
- Frontmatter at base `39f7a348` is the value the test compares; `claude/AGENTS.md:287-288` (the proposal sentence) is another brief's file (wave 3), not this one's.

## Tests that pin this behaviour

- none that pin the number, names or order of the questions or the report's sections: a search of `common/tests`, `claude/tests`, `tools` and `codex/tests` for `risk-questions`, `risk-check-data` and each dropped or renamed heading finds only `common/tests/test_amc_check.py:165-189` (`RisksReport`), which reads the file's frontmatter (`:183-189`) and the report's frontmatter; it stays passing and is not in `files`. `risk-check-data` is in no test.

## New names

none
