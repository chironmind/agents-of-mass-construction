---
type: brief
summary: Write phase 7's Codex handoff 1 (what rows 1, 2, 5, 6 and 8 changed in common, Codex's matching parts with CX :37 first, the start condition with the second-worktree rule, the end condition) and run the phase's leftover sweep S1 to S5.
phase: 7
wave: 4
model: sonnet
effort: high
depends_on: [wave-1/split-the-shared-stage-procedures-by-when-they-are-read, wave-1/trim-the-risk-questions, wave-1/add-the-barrier-backlog-entries, wave-2/split-the-claude-host-file-by-when-it-is-read, wave-2/remove-the-leftovers-and-older-project-steps-from-the-shared-texts, wave-3/write-the-barrier-sentences-into-the-stage-procedures-and-templates, wave-3/write-the-barrier-sentences-into-the-builder-and-checker-and-the-writers-glossary-rule, wave-3/cut-the-guides-to-instruction]
files: [docs/deliverables/d0001-release-3-cleanup/phase-7/codex-handoff-1.md]
test: "D=~/Projects/amc-probes/write-codex-handoff-1-and-sweep-the-phase && mkdir -p \"$D\" && { A='common claude tools AGENTS.md CLAUDE.md docs/templates docs/GLOSSARY.md'; H=docs/deliverables/d0001-release-3-cleanup/phase-7/codex-handoff-1.md; c() { local s=$1 w; shift; for w; do sed -n \"/^## $s\\. /,/^## $((s+1))\\. /p\" $H | grep -qF -- \"$w\" || return 1; done; }; m() { git grep -n -E \"$1\" -- codex | wc -l; }; S1='stage-common\\.md`? → \"(Approval|Risk check)\"|risk check \\(`stage-common\\.md`\\)'; S2='`known issue:` line|execution store|executions/|attempt index|execution grants?|host sidecar|workflow grant|saved result may be reused|walkthrough|started before the list|drafted before it existed|set up before the host'; S3='once `status` carries one|the demo.s `archive|settings: clear option|## Host-specific files|set up before it existed'; S4='\\*\\*(Missing tools|Shared resources|Terms and licences|Sandbox limits)\\.\\*\\*'; S5='switched on 2026-11-22|B60 holds the two|charter sitting \\(B17\\)|cold build cache|charter-review/|proposal to trim the risk questions'; TMPDIR=\"$D\" python3 -m unittest discover -s common/tests && TMPDIR=\"$D\" python3 -m unittest discover -s claude/tests && TMPDIR=\"$D\" python3 -m unittest discover -s tools && claude plugin validate claude && python3 tools/backlog.py check && head -6 $H | grep -q '^type: log$' && head -6 $H | grep -q '^phase: 7$' && head -6 $H | grep -q '^summary: .' && test \"$(grep -c -E '^## [1-9]\\. ' $H)\" = 8 && test -z \"$(git status --porcelain | grep -v codex-handoff-1.md)\" && c 1 \"grep -L '^status: merged'\" 'wave-{1,2,3}' 'git worktree list' 'amc/d0001/brief/' 'git status --porcelain' 'git rev-parse HEAD' '<start>' 'amc-review-handoff' 'fix/codex-review-approval-handoff' 'does not start' 'second-worktree-closed-first' && c 2 'unittest discover -s codex/tests' 'git status --porcelain' '<start>..HEAD -- common claude tools' && c 3 'row 1' 'row 2' 'row 5' 'row 6' 'row 8' 'stage-documents.md' 'Risk check' 'Approval' 'Spec-change proposal' 'risk-questions.md' 'Tool facts' 'known issue:' 'walkthrough' 'intake.md' 'suppression:' 'review-change.md' 'common/PROPOSALS.md' && sed -n \"/^## 4\\. /,/^## 5\\. /p\" $H | grep -E '^\\|' | sed -n 3p | grep -qF 'codex/reference/host-codex.md:37' && c 4 'test_every_section_reference_resolves' 'codex/README.md' 'codex/skills/visuals/SKILL.md' 'codex/agents/amc-builder.md' 'codex/agents/amc-checker.md' 'codex/agents/amc-writer.md' 'codex/skills/intake/SKILL.md' 'codex/scripts/amc_package.py' 'unsettled:' && c 5 'git diff main...fix/codex-review-approval-handoff -- codex/reference/host-codex.md' 'intact' 'unsettled:' 'amc-review-handoff' && c 6 \"common-reference lines: $(m 'stage-common|risk-questions|stages/|session\\.md') — \" \"dropped-term lines: $(m \"$S2\") — \" \"fix-branch inserted lines: $(git diff main...fix/codex-review-approval-handoff -- codex/reference/host-codex.md 2>/dev/null | grep -c '^+[^+]') — \" \"host-layer failures: $(PYTHONDONTWRITEBYTECODE=1 TMPDIR=\"$D\" python3 -m unittest discover -s codex/tests -p test_host_layer.py 2>&1 | grep -c -E '^(FAIL|ERROR):') — \" \"stage-documents headings: $(grep -c '^## ' common/reference/stage-documents.md) — \" \"risk questions: $(grep -c -E '^[0-9]+\\. ' common/reference/risk-questions.md) — \" \"stage-common.md lines: $(wc -l < common/reference/stage-common.md) — \" \"stage-documents.md lines: $(wc -l < common/reference/stage-documents.md) — \" && c 7 'blocker for the owner' 'a count or line that differs' 'a part it cannot finish' && c 8 'Differences from the plan:' 'no Claude brief follows' && test -z \"$(git grep -n -E \"$S1\" -- $A)\" && test -z \"$(git grep -n -E \"$S2\" -- $A ':!*.py')\" && test \"$(git grep -n -E \"$S3\" -- $A | grep -c -v -E '^common/scripts/amc_check\\.py:[0-9]+:')\" = 0 && test \"$(git grep -c -E \"$S3\" -- common/scripts/amc_check.py | cut -d: -f2)\" = 1 && test \"$(git grep -n -E \"$S4\" -- $A | grep -c .)\" = 1 && git grep -n -E \"$S4\" -- $A | grep -q -E '^common/reference/risk-questions\\.md:[0-9]+:4\\. \\*\\*Missing tools\\.\\*\\*' && test -z \"$(git grep -n -E \"$S5\" -- $A)\"; rc=$?; rm -rf \"$D\"; exit $rc; }"
status: merged
---

# Write Codex handoff 1 and sweep the phase

## Task

Write `docs/deliverables/d0001-release-3-cleanup/phase-7/codex-handoff-1.md` (shape in Context), then run the sweep
below. Write nothing else; a sweep hit outside the allowed lines is not fixed here but listed in your report under
`unsettled:`. Waves 1 to 3 have merged: describe `common/` as it is now. Re-measure every line number and count at
this brief's base with the commands below; a changed one goes in the handoff as measured, and the plan's value beside
it where the plan gives one. The handoff is read by Codex, which plans and builds its own matching change
(`AGENTS.md` → `## How changes are made`, "Areas and who edits them"). It is not the run's handoff note
(`docs/GLOSSARY.md` → "Codex handoff"). Do not edit `codex/` (RULE-37).

## Context

D = `docs/deliverables/d0001-release-3-cleanup`; P = `D/phase-7/plan.md`; CX = `codex/reference/host-codex.md`;
SC = `common/reference/stage-common.md`; SD = `common/reference/stage-documents.md`. Plan rows are P → `## Waves`.
Follow, read-only, the shape of `D/phase-6/codex-handoff-1.md`: frontmatter `type: log`, one-line `summary`, `phase: 7`;
`# Codex handoff 1`; a lead paragraph (base `git rev-parse HEAD`, D, P, that every count and line was re-measured, the
rows by title: 1 "Split the shared stage procedures by when they are read", 2 "Trim the risk questions", 5 "Remove the
leftovers and older-project steps from the shared texts", 6 "Write the barrier sentences into the stage procedures and
templates", 8 "Cut the guides to instruction"); then eight sections, in this order and with these headings (numbers
kept), content from P → `## Approach` → "Codex in step" and the rows, not from phase 6:

1. `## 1. Start condition`. Codex runs the commands before it writes; if one fails it does not start and says so. Waves
   1 to 3 merged: `grep -L '^status: merged' D/phase-7/wave-{1,2,3}/*.md` prints nothing. No Claude brief building:
   `git branch --list 'amc/d0001/brief/*'` prints nothing (not a worktree count). The owner's answer on the second
   worktree (`D/supporting/decisions/20261129T170206Z-plan-phase-7-second-worktree-closed-first.md`, "Close it first"):
   `git worktree list` shows only the main checkout, so `fix/codex-review-approval-handoff` is merged or
   `~/Projects/amc-review-handoff` removed first, by the owner or Codex outside this run; while that worktree is
   listed, Codex does not start, and says so. `git status --porcelain` is empty. Codex records `git rev-parse HEAD` as
   `<start>`. It writes only in `codex/` and its own `docs/supporting/<work>/` folders.
2. `## 2. The one checkable end`. At Codex's commit on `amc/d0001/phase-7`: `PYTHONDONTWRITEBYTECODE=1 python3 -m
   unittest discover -s codex/tests` passes (`TMPDIR` under `~/Projects/amc-probes/<dir>`, removed after); `git status
   --porcelain` is empty; `git diff --stat <start>..HEAD -- common claude tools` is empty. No Claude brief follows.
3. `## 3. What common is after waves 1 to 3`, by plan row, each with the section it changed (rows 3, 4 and 7 change
   no common file Codex reads; row 4's `host-claude-stops.md`, `host-claude-intake.md` are Claude's):
   - row 1: SD is new (`stage-documents.md`, read with SC by the spec, plan, briefs and merge stages): "Risk check",
     "Approval", "Spec-change proposal" moved from SC word for word; SC keeps "Changes to approved documents" and a
     pointer to SD → "Spec-change proposal"; the stage files `spec.md`, `plan.md`, `briefs.md`, `merge.md` (not
     `build.md`) follow SC and SD; `session.md`, the stage files and `claude/reference/host-claude.md` cite SD's
     sections.
   - row 2: `common/reference/risk-questions.md` asks six (Safeguards, Live content and sandbox limits, Secrets,
     Missing tools with the CI-version check, Size and time, Tool facts); Shared resources, Terms and licences go.
   - row 5: `known issue:` line mentions (SC, `build.md`), SD's walkthrough sentence, the "execution store" words
     (`session.md`, `settings.md`), the older-project steps (`session.md`, SC, `spec.md`), `common/GLOSSARY.md` and
     `common/schemas/review.schema.json` texts; `intake.md` takes the run lock itself and a session holding it from
     `session.md` releases it first (C35).
   - row 6: barrier sentences in `plan.md`, `briefs.md`, `spec.md`, `build.md` (the checker's task gets the builder's
     `suppression:` lines), `common/templates/brief.md`, `common/templates/review-change.md`.
   - row 8: `common/PROPOSALS.md` is two lines pointing to `docs/BACKLOG.md` (it ships in Codex's package, so the
     package hash changes); `AGENTS.md`, `claude/AGENTS.md`, `CLAUDE.md` are Claude's and Codex's own guides are its own.
4. `## 4. Codex's parts`: the table of P's "Codex in step" (columns: Codex now | Row | Codex's part), re-read at this
   base with `git grep -n`. The first data row is `codex/reference/host-codex.md:37` (repoint `stage-common.md` →
   "Approval" to `stage-documents.md`; the walkthrough in its own text); then the Codex-only terms row 5 drops
   (`codex/README.md`, `codex/reference/host-codex.md`, `codex/reference/visuals.md`,
   `codex/skills/visuals/SKILL.md`: define them in its own glossary or host file if still needed);
   `codex/agents/amc-builder.md`, `amc-checker.md`, `amc-writer.md` (G2, G5's `suppression:` lines, the writer's
   glossary rule); its host file, `codex/AGENTS.md`, `codex/README.md` (split by when read, cut to instruction: its own
   plan's judgement); `codex/skills/intake/SKILL.md` (its intake's lock against the reworded `intake.md` step 4, C35);
   `codex/scripts/amc_package.py` (`SHARED_FILES` carries `common/PROPOSALS.md`; `common/reference/` is copied whole, SD
   ships). The one failing test between row 1's merge and Codex's commit: `codex/tests/test_host_layer.py` →
   `test_every_section_reference_resolves` (`host-codex.md: ... stage-common.md → "Approval": no such heading`). Give
   each line as measured.
5. `## 5. The unmerged fix branch`. Before editing CX, Codex runs `git diff
   main...fix/codex-review-approval-handoff -- codex/reference/host-codex.md` (P: two 16-line insertions, after the
   merge-base's lines 225 and 500, worktree `~/Projects/amc-review-handoff`; the branch is closed first by section 1, so
   the diff may be empty). Any paragraph it shows is kept intact when Codex splits or cuts CX; one it must move is
   reported in `unsettled:`.
6. `## 6. Counts`, each as `<label>: <n> — <command>` (the ` — ` after the number is verbatim), every search `git grep
   -n -E` over `codex/`, re-measured at this base: `common-reference lines` (`stage-common|risk-questions|stages/|session\.md`);
   `dropped-term lines` (S2's pattern, below, with no pathspec filter: `git grep -n -E "<S2>" -- codex`; 31 at the
   brief's check, case-sensitive). P names seven lines, a subset of the Codex-only terms (section 4): `codex/README.md:14, 202`,
   CX `:328, 443, 505`, `visuals.md:132`, `SKILL.md:43`. `README.md:202` ("Execution grants and stage decisions apply")
   is outside S2; the other six are inside it. List the seven separately from the count, say which of them S2 finds, and
   put the difference in "Differences from the plan:" as known, not as a new finding; `fix-branch inserted lines`
   (`git diff main...fix/codex-review-approval-handoff -- codex/reference/host-codex.md | grep -c '^+[^+]'`; P: 32 while
   unmerged, 0 once merged or removed); `host-layer failures` (`PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s codex/tests -p
   test_host_layer.py`, count of `FAIL:`/`ERROR:` lines; P: 1); `stage-documents headings` (`grep -c '^## '` over SD; P: 3);
   `risk questions` (`grep -c -E '^[0-9]+\. '` over `common/reference/risk-questions.md`; P: 6); `stage-common.md lines`
   and `stage-documents.md lines` (`wc -l`). Also run the whole Codex suite once (`PYTHONDONTWRITEBYTECODE=1 TMPDIR=~/Projects/amc-probes/<dir> python3 -m unittest
   discover -s codex/tests`, dir removed after) and name any other failure in section 8.
7. `## 7. What Codex hands back in `unsettled:``. By name, each Codex test it changed and each that fails against
   `common` as waves 1 to 3 leave it; a count or line that differs; a part it cannot finish; a fix-branch paragraph it
   must move. A failure needing a change in `common/`, `claude/` or `tools/` is a blocker for the owner, who chooses a
   fix brief or Codex's adaptation from a handoff (spec → `## Constraints`); the plan has no wave for one after Codex.
8. `## 8. Order`. Codex starts when waves 1 to 3 have merged and section 1 holds; no Claude brief follows its change.
   End with "Differences from the plan:" listing what the re-measure found (or "none").

The test greps these strings each in its own section, so write them verbatim: 1: `grep -L '^status: merged'`,
`wave-{1,2,3}`, `git worktree list`, `amc/d0001/brief/`, `git status --porcelain`, `git rev-parse HEAD`, `<start>`,
`amc-review-handoff`, `fix/codex-review-approval-handoff`, `does not start`, `second-worktree-closed-first`; 2:
`unittest discover -s codex/tests`, `git status --porcelain`, `<start>..HEAD -- common claude tools`; 3: `row 1`, `row 2`,
`row 5`, `row 6`, `row 8`, `stage-documents.md`, `Risk check`, `Approval`, `Spec-change proposal`, `risk-questions.md`,
`Tool facts`, `known issue:`, `walkthrough`, `intake.md`, `suppression:`, `review-change.md`, `common/PROPOSALS.md`; 4:
a table (separator `|---|---|---|`) whose third `|` line (header, separator, first data row) holds
`codex/reference/host-codex.md:37`, and `test_every_section_reference_resolves`,
`codex/README.md`, `codex/skills/visuals/SKILL.md`, `codex/agents/amc-builder.md`, `codex/agents/amc-checker.md`,
`codex/agents/amc-writer.md`, `codex/skills/intake/SKILL.md`, `codex/scripts/amc_package.py`, `unsettled:`; 5: the command
`git diff main...fix/codex-review-approval-handoff -- codex/reference/host-codex.md`, `intact`, `unsettled:`,
`amc-review-handoff`; 6: the eight labels above with the number the test measures; 7: `blocker for the owner`, `a count or line that differs`, `a part it cannot finish`; 8: `Differences from the plan:`, `no Claude brief follows`.

## The sweep (the `test` runs it)

Over A = `common claude tools AGENTS.md CLAUDE.md docs/templates docs/GLOSSARY.md`, all `git grep -n -E`; P → `## Approach`
→ "Leftover check", counts at `39f7a348`. The `test` holds each pattern as a shell variable; the lines allowed:
- S1 ``stage-common\.md`? → "(Approval|Risk check)"|risk check \(`stage-common\.md`\)``: none.
- S2 (`':!*.py'`) ``known issue:` line|execution store|executions/|attempt index|execution grants?|host sidecar|workflow
  grant|saved result may be reused|walkthrough|started before the list|drafted before it existed|set up before the host``: none.
- S3 ``once `status` carries one|the demo.s `archive|settings: clear option|## Host-specific files|set up before it
  existed``: exactly one line, in `common/scripts/amc_check.py` (a docstring, `:533` at the plan's base).
- S4 `\*\*(Missing tools|Shared resources|Terms and licences|Sandbox limits)\.\*\*`: exactly one line,
  `common/reference/risk-questions.md`'s `4. **Missing tools.**`.
- S5 ``switched on 2026-11-22|B60 holds the two|charter sitting \(B17\)|cold build cache|charter-review/|proposal to trim
  the risk questions``: none.
Read each remaining hit by hand; name any hit outside these in `unsettled:`. The `test` also runs the spec's five
`checks` with `TMPDIR` in `~/Projects/amc-probes/write-codex-handoff-1-and-sweep-the-phase/` (outside the worktree,
removed last, the exit status kept). It does not run the Codex suite beyond `test_host_layer.py` (146 s whole).

## Tests that pin this behaviour

none (`git grep -n -i -E 'codex-handoff'` over `common claude tools codex AGENTS.md` finds no test or text naming the
file; `type: log` fixtures in the tests are their own).

## New names

- `docs/deliverables/d0001-release-3-cleanup/phase-7/codex-handoff-1.md`: the Codex handoff of phase 7, as above.
