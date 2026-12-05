---
type: log
summary: Codex handoff 1 for phase 7 (procedures) - what rows 1, 2, 5, 6 and 8 changed in common (stage-documents.md split out, six risk questions, leftovers out, barrier sentences, guides cut), Codex's matching parts with host-codex.md:37 first, the start condition with the second-worktree rule, and the checkable end.
phase: 7
---

# Codex handoff 1

Base: `9fe4c6e2` (`git rev-parse HEAD` at this writing, phase 7 after waves 1 to 3; wave 4 is this file only).
D = `docs/deliverables/d0001-release-3-cleanup`, P = `D/phase-7/plan.md`. Every count and line below was re-measured
there with `git grep -n -E` over `codex/` (and `grep -n`, `grep -c` and `wc -l` over `common/`). Rows are P → `## Waves`:
row 1 "Split the shared stage procedures by when they are read" (wave 1), row 2 "Trim the risk questions" (wave 1),
row 5 "Remove the leftovers and older-project steps from the shared texts" (wave 2), row 6 "Write the barrier sentences
into the stage procedures and templates" (wave 3), row 8 "Cut the guides to instruction" (wave 3).
CX = `codex/reference/host-codex.md`, SC = `common/reference/stage-common.md`, SD = `common/reference/stage-documents.md`.

## 1. Start condition

Codex runs these before it writes; if one fails it does not start and says so (P → `## Approach` → "Codex in step").

- Waves 1 to 3 have merged to `amc/d0001/phase-7`:
  `grep -L '^status: merged' docs/deliverables/d0001-release-3-cleanup/phase-7/wave-{1,2,3}/*.md` prints nothing.
- No Claude brief is building: `git branch --list 'amc/d0001/brief/*'` prints nothing (a branch under
  `amc/d0001/brief/` is a brief in progress; a worktree count is not the test, because wave 4's own worktree
  carries one while this file is written).
- The second worktree is closed first. The owner's answer is "Close it first"
  (`docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261129T170206Z-plan-phase-7-second-worktree-closed-first.md`,
  slug `second-worktree-closed-first`): `git worktree list` shows only the main checkout, so
  `fix/codex-review-approval-handoff` is merged, or `~/Projects/amc-review-handoff` is removed, first, by the owner or
  by Codex outside this run, not by this phase's briefs. While `git worktree list` shows `amc-review-handoff`, Codex
  does not start, and says so. At this writing it is still listed (section 5).
- `git status --porcelain` is empty.
- Codex records `git rev-parse HEAD` as its start (`<start>` below).
- Codex writes only in `codex/` and its own `docs/supporting/<work>/` folders.

## 2. The one checkable end

All of, at Codex's commit on `amc/d0001/phase-7`:

- `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s codex/tests` passes (`TMPDIR` under
  `~/Projects/amc-probes/<dir>`, removed after).
- `git status --porcelain` is empty.
- `git diff --stat <start>..HEAD -- common claude tools` is empty.

No Claude brief follows: the phase merges once Codex's change is committed and every suite passes.

## 3. What common is after waves 1 to 3

By plan row; rows 3, 4 and 7 change no common file Codex reads (row 4's `host-claude-stops.md` and
`host-claude-intake.md` are Claude's). No name Codex calls is removed or renamed; the changes are texts.

- row 1: SD (`common/reference/stage-documents.md`) is new, read with SC by the spec, plan, briefs and merge stages.
  Its sections "Risk check", "Approval" and "Spec-change proposal" moved from SC word for word, so SC no longer has
  an "Approval" heading (the one Codex test failure, section 4). SC keeps "Changes to approved documents" and points
  to SD → "Spec-change proposal". The stage files `spec.md`, `plan.md`, `briefs.md` and `merge.md` (not `build.md`)
  follow SC and SD; `session.md`, the stage files and `claude/reference/host-claude.md` cite SD's sections.
- row 2: `common/reference/risk-questions.md` asks six (Safeguards, Live content and sandbox limits, Secrets, Missing
  tools with the CI-version check, Size and time, Tool facts); Shared resources and Terms and licences go.
- row 5: the `known issue:` line mentions (SC, `build.md`), SD's walkthrough sentence, the "execution store" words
  (`session.md`, `settings.md`), the older-project steps (`session.md`, SC, `spec.md`), and texts in
  `common/GLOSSARY.md` and `common/schemas/review.schema.json` are out. `intake.md` takes the run lock itself (step 4:
  `deliverable-start` fails "Project run lock is held" while any run holds it), and a session holding it from
  `session.md` → "The loop" step 4 releases it first and takes it again after success (C35).
- row 6: barrier sentences in `plan.md`, `briefs.md`, `spec.md`, `build.md` (the checker's task gets the builder's
  `suppression:` lines, word for word), `common/templates/brief.md` and `common/templates/review-change.md`.
- row 8: `common/PROPOSALS.md` is two lines pointing to `docs/BACKLOG.md` (it ships in Codex's package, so the
  package hash changes). `AGENTS.md`, `claude/AGENTS.md` and `CLAUDE.md` are Claude's; Codex's own guides are its own.

## 4. Codex's parts

P → "Codex in step", re-read at this base with `git grep -n`. Each line is as measured.

| Codex now | Row | Codex's part |
|---|---|---|
| `codex/reference/host-codex.md:37` `<common-root>/reference/stage-common.md` → "Approval", "for the inline brief and read-only walkthrough" (walkthrough text also at `:38-40, 55, 76, 80`) | 1 moves "Approval" to SD; 5 drops SD's walkthrough sentence | repoint to `stage-documents.md` → "Approval"; the walkthrough in its own text |
| Codex-only terms row 5 drops from common: `codex/README.md:14, 202`, `codex/reference/host-codex.md:328, 443, 505`, `codex/reference/visuals.md:132`, `codex/skills/visuals/SKILL.md:43` | 5 | define them in its own glossary or host file if still needed |
| `codex/agents/amc-builder.md`, `codex/agents/amc-checker.md`, `codex/agents/amc-writer.md` | 6, 7 | G2 (prefer changing or removing code; delete code left without a caller), G5 (the `suppression:` lines `build.md` step 4 passes on to the checker), T7 (the writer adds a term to the glossary only when its task allows new terms) |
| `codex/reference/host-codex.md` (595 lines), `codex/AGENTS.md` (26), `codex/README.md` (213) | 4, 8 | split by when read, cut to instruction: its own plan's judgement |
| `codex/skills/intake/SKILL.md:18, 33`: its intake follows the session procedure, intake routing before its stage guard | 5 (C35) | check its intake's lock against the reworded `intake.md` step 4 |
| `codex/scripts/amc_package.py:13` (`SHARED_FILES` carries `PROPOSALS.md`), `:14` (`SHARED_DIRS` carries `reference`, copied whole) | 8 | none: text only; `common/PROPOSALS.md` ships, so the package's hash changes, and SD ships with `reference/` |
| unmerged `fix/codex-review-approval-handoff` (worktree `~/Projects/amc-review-handoff`, 2 commits ahead of `main`, 973 behind) adds two 16-line insertions to CX | 9 | before editing, see section 5; keep those paragraphs intact; report any it must move in `unsettled:` |

`codex/reference/host-codex.md:93, 301` and `codex/reference/visuals.md:28` cite sections that stay ("Changes to
approved documents" in SC, twice; `:301` names `common/reference/stage-common.md` for the commit of the owner's answer).
The one failing test between row 1's merge and Codex's commit is `codex/tests/test_host_layer.py` →
`References.test_every_section_reference_resolves`: `reference/host-codex.md: ... stage-common.md → "Approval": no
such heading`. The other `codex/tests` lines naming `stage-common`, `risk-questions`, `stages/` or `session.md` are one
`resolve("stages/no-such-stage.md")` fixture (`codex/tests/test_host_layer.py:99`). Codex's own `codex/CHARTER.md:31`
also has the walkthrough option (Codex's file, its own judgement).

## 5. The unmerged fix branch

Before editing CX, Codex runs `git diff main...fix/codex-review-approval-handoff -- codex/reference/host-codex.md`.
P gives two 16-line insertions, after the merge-base's lines 225 and 500, worktree `~/Projects/amc-review-handoff`.
Section 1 closes that branch first, so the diff may be empty by then. At this writing it is not: two hunks (`@@ -223,6
+223,22 @@` and `@@ -498,6 +514,22 @@`), 32 inserted lines, and `git worktree list` still shows `amc-review-handoff`
(2 commits ahead of `main`, 973 behind). Any paragraph the diff shows is kept intact when Codex splits or cuts CX; one
it must move is reported in `unsettled:`.

## 6. Counts

At `9fe4c6e2`, each `<label>: <n> — <command>`; every search is `git grep -n -E` over `codex/`:

- common-reference lines: 28 — `git grep -n -E 'stage-common|risk-questions|stages/|session\.md' -- codex` (27 outside the tests; the one test line is `codex/tests/test_host_layer.py:99`)
- dropped-term lines: 31 — `git grep -n -E "<S2>" -- codex`, S2 being `` `known issue:` line|execution store|executions/|attempt index|execution grants?|host sidecar|workflow grant|saved result may be reused|walkthrough|started before the list|drafted before it existed|set up before the host ``, case-sensitive (by file: `codex/CHARTER.md` 1, `codex/README.md` 1, `codex/reference/host-codex.md` 9, `codex/reference/visuals.md` 1, `codex/skills/visuals/SKILL.md` 1, `codex/scripts/` 12 in five files (Codex's own `docs/supporting/executions/` record paths), `codex/tests/` 6)
- fix-branch inserted lines: 31 — `git diff main...fix/codex-review-approval-handoff -- codex/reference/host-codex.md | grep -c '^+[^+]'` (P: 32 while unmerged, 0 once merged or removed; the pattern skips the one blank inserted line, and the diffstat says 32 insertions)
- host-layer failures: 1 — `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s codex/tests -p test_host_layer.py`, count of `FAIL:`/`ERROR:` lines (P: 1)
- stage-documents headings: 3 — `grep -c '^## ' common/reference/stage-documents.md` (P: 3: Risk check, Approval, Spec-change proposal)
- risk questions: 6 — `grep -c -E '^[0-9]+\. ' common/reference/risk-questions.md` (P: 6)
- stage-common.md lines: 451 — `wc -l < common/reference/stage-common.md`
- stage-documents.md lines: 122 — `wc -l < common/reference/stage-documents.md`

P names seven of the dropped-term lines, a subset of the Codex-only terms (section 4): `codex/README.md:14, 202`,
`codex/reference/host-codex.md:328, 443, 505`, `codex/reference/visuals.md:132`, `codex/skills/visuals/SKILL.md:43`.
S2 finds six of them: every one but `codex/README.md:202` ("Execution grants and stage decisions apply"), which says
"Execution grants" with a capital E and so is outside the case-sensitive S2. The six are inside the 31; the seventh is
not. This is known, not a new finding.

The whole Codex suite, run once at this base (`PYTHONDONTWRITEBYTECODE=1 TMPDIR=~/Projects/amc-probes/<dir> python3 -m
unittest discover -s codex/tests`, dir removed after): 307 tests in 148 s, 1 failure, the same
`test_every_section_reference_resolves`. No other failure.

## 7. What Codex hands back in `unsettled:`

- By name, each Codex test it changed, and each that fails against `common` as waves 1 to 3 leave it.
- a count or line that differs from this file's.
- a part it cannot finish.
- a fix-branch paragraph it must move.
- A failure needing a change in `common/`, `claude/` or `tools/` is a blocker for the owner, who chooses a fix brief or
  Codex's adaptation from a handoff (spec → `## Constraints`); the plan has no wave for a fix brief after Codex.

## 8. Order

Codex starts when waves 1 to 3 have merged and section 1 holds; no Claude brief follows its change. It tests against
`common` as waves 1 to 3 leave it.

Differences from the plan: the plan's CX `:37` and the other lines of its table are as measured. `fix-branch inserted
lines` counts 31 with the brief's pattern where the plan says 32 (the pattern skips the blank inserted line; the stat
shows 32). `codex/README.md:202` is outside S2 (section 6), the other six lines the plan names are inside it. The fix
branch is still unmerged and `~/Projects/amc-review-handoff` is still a worktree, so section 1's second-worktree
condition does not hold yet; the owner closes it first. Nothing else differs; no Claude brief follows.
