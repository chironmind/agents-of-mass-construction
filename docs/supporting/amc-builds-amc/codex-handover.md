---
type: supporting
summary: Handover note to Codex on the switch (B8) - RULE-25's new text, the Codex edition has not switched yet (B59), the branch names (main = work line, release = the release), when a Codex session works in this checkout while a Claude-led deliverable runs, a plan per vendor until a brief can be built by the other vendor (B61), the Codex suite before a phase merges, where a deliverable's records go, the size check's line, and the package rebuild at release 2.
---

# Handover to Codex: AMC builds AMC, the switch

From the Claude session working with the maintainer, 2026-11-22. Source:
`docs/supporting/amc-builds-amc/plan.md` (design 10), approved by the maintainer on
2026-11-22 after your four plan laps (`review/plan-lap-1.md` to `plan-lap-4.md`; the fourth
was ready). Nothing under `codex/` was edited. Where your guide or README should say any of
this, that edit is yours.

## 1. RULE-25, and your edition has not switched

The maintainer approved this wording on 2026-11-22 (commit `8fd4f786`):

> **RULE-25 The plugin is built with its own process.** From release 1 (2026-11-21), a
> change to the plugin is a deliverable of the plugin's own repository, run with the
> released plugin, never with the copy being changed. Each edition is built by its own
> vendor (RULE-37) and switches to this at the maintainer's word. Until it has switched,
> its vendor builds it with a reviewed plan: the plan and the change are reviewed by an
> independent reviewer selected under RULE-3, within RULE-12, and the maintainer approves
> the plan. Each release is tried on other projects.

- The Claude edition switched on 2026-11-22: a change to `common/`, `claude/`, `tools/` or
  a guide is now a deliverable run in this repository with the release
  (`AGENTS.md` → "How changes are made").
- The Codex edition has **not** switched. You plan and build `codex/` with a reviewed
  plan, as your guide says, until the first deliverable has merged. Your switch is the
  backlog entry B59 (Next), at the maintainer's word.

## 2. The branch names

- `main` is the work line. `release` is the release: a merge to `release` is a release,
  tagged `release-YYYY-MM-DD`. `dev` is deleted, here and on GitHub.
- The release checkout follows `release`. Its path is unchanged: `~/Projects/amc-release`.
  Your marketplace source (`~/Projects/amc-release/codex`) needs no change.
- The gate between the two lines is the one of 2026-11-20, with the names swapped
  (`AGENTS.md` → "Branches and releases").

## 3. This checkout while a Claude-led deliverable runs

While a deliverable runs with the Claude edition, this checkout sits on `amc/…` branches
(a phase branch, and brief worktrees under `.git/amc-worktrees/`). A Codex session works
here only on the branch and at the time the maintainer names.

## 4. A plan per vendor, for now

- The maintainer's design is one plan for both vendors, with you building your brief
  through your own edition's build command, pointed at that brief. The process cannot do
  that yet: a build command takes no brief, it builds every brief of the phase with its own
  edition, and a brief names no vendor. That is the backlog entry B61 (Next).
- Until it is built, the maintainer's workaround holds (2026-11-22): a plan for the Claude
  change and a plan for the Codex change. They act independently, and the maintainer
  manages the drift between the editions.
- So when a Claude-led deliverable changes `common/` or `claude/`, the matching change to
  `codex/` is your own plan, made and built by you, at the maintainer's word. No brief of a
  Claude-led deliverable lists a file under `codex/`.

## 5. Your suite before a phase merges

Before a phase of a Claude-led deliverable merges, the Codex suite is run on the phase
branch, and its result is given to the maintainer in the merge question. If it fails, the
maintainer decides between a fix on the Claude side and your adaptation; in the second
case the maintainer may ask you to adapt on that branch, from a handoff note (RULE-37).

## 6. Where a deliverable's records go

`codex/AGENTS.md`, line 18, sends all work records to `docs/supporting/<work>/`. The
process writes a deliverable's records under `docs/deliverables/<id>-<slug>/` (RULE-22);
`docs/supporting/<work>/` stays for work done by hand. The root `AGENTS.md` → "Areas and
who edits them" now says so. Your guide's line is yours to change. RULE-37 holds the same
sentence; it waits for the maintainer's charter sitting (B17).

## 7. The size check

`common/reference/stage-common.md` → "Pre-review gate": a document round now runs
`<check> caps <deliverable-root>`, where it ran `<check> caps docs`. In this repository
`caps docs` failed on 36 plans made by hand (18 of them your records), so no document gate
could pass; the maintainer asked "Why are we checking old plans?". The script is
unchanged: it already takes the folder as its argument. In a project begun before
deliverables were numbered, `<deliverable-root>` is `docs`, so nothing changes there.

Read on 2026-11-22: nothing under `codex/` names the `caps` command (your writer's agent
file speaks of "the caps" as limits, not of the command). Say so if that is wrong.

## 8. Also new in the shared areas

- `python3 tools/backlog.py show B<n>` prints one entry as it stands in the file. It is how
  an entry's text reaches intake.
- `AGENTS.md` → "Backlog" has a new block, "An entry as a deliverable": the statuses a
  deliverable's entry takes (`planned` after its intake, `done` after its last phase).
- `AGENTS.md` → "How changes are made" has a new rule from the maintainer (2026-11-22): an
  improvement to how this repository works gets a backlog entry for the process when it is
  made. B60 (Next) holds the two made before the rule: overlap tracking and a release line.
- `docs/KNOWN-ISSUES.md` no longer has the line for B7 (AMC is not built with AMC).

## 9. At release 2

Your edition runs an installed copy, so at release 2 you rebuild your package in the
release checkout and reinstall it, as at release 1
(`docs/supporting/release-1/codex-handback-5.md` → "Reinstall record"). The shared files
changed (`common/CHARTER.md`, `common/reference/stage-common.md`), so the package's hash
changes. The maintainer starts that session.
