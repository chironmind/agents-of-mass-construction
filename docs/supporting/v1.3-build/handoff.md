---
type: log
summary: Where v1.3 stands (2026-11-03) - steps 0-8 done, PR #229 open; project-t restarted; next is demo run 3.
---

# v1.3 build: handoff after step 7

- **Branch:** `v1.3-build`, signed commits `v1.3 step <n>: …`, from `main` at `9ab0129e`.
  - Step 0 `511e8d07`: run 2 report and usage, this plan with its interview, Codex laps 1-3,
    release re-check (Claude Code 2.1.317, Codex 0.166.0), SendMessage probe.
  - Step 1 `a07e768c`: Charter Draft 6 and glossary, approved as written.
  - Steps 2, 4, 6 scripts `9d99b915`: `stage` markers and session attribution, intake
    status, `roles.stage` removed, `approve` stages typeless documents and takes a body,
    `diff` directory entries, per-window usage snapshot.
  - Steps 2, 3 `d7c59e55`: the session runs each stage; `/clear` at each stop; the gate in
    rounds with gate records, rechecks, blocking/minor notes, accept with open notes.
  - Steps 4, 5, 6 `a3e1e5b1`: design in intake, project `AGENTS.md`/`CLAUDE.md`, run 2 fixes.
  - Step 7: `AGENTS.md`, `PROPOSALS.md` (the Codex plugin line), this note.
- **PR:** #229, `v1.3-build` into `main`; the maintainer merges it.
- **Step 8 done (2026-11-03):** run 2's lock released (left held at the merge stop, the
  maintainer confirmed the session was closed); `demo/restart.py --run 2 --amc v1.2
  --usage-to 2026-11-03T03:43:12Z`, with the caches, `.venv` and bytecode discarded and the
  run 2 report added as `archive/amc-v1.2/maintainer-report.md`; `--apply`, then tags
  `run-1/amc-v1.1` and `run-2/amc-v1.2` pushed and the new `main` (`b7f1612`) force-pushed to
  `origin` (the maintainer's choice), then `--clean`. Run 2's phase 1 is the local branch
  `run-2/amc-phase-1`, not pushed.
- **Audit (2026-11-03, `audit-plan.md`):** `demo/audit.py` splits each run's context tokens
  exactly into fixed start, own output and new input by stage and role, with an estimated
  split by category and turn types; `restart.py` saves it as `audit.json` and keeps the run's
  transcripts in `~/.local/share/amc/runs/<repo>/run-<N>/` (not committed). Runs 1 and 2 are
  audited (`run1-audit.txt`, `run2-audit.txt`) and kept there.
- **Next:** demo run 3, once #229 is merged:
  `cd ~/Projects/project-t && claude --plugin-dir ~/Projects/amc`, then
  `/amc:intake ~/Projects/amc/demo/rough-idea.md`. Compare with run 2's `run2-report.md`.

## Choices made while building (not in the plan, for the maintainer)

- A wave stop's "continue" also ends the run (`/clear`), recorded in an empty commit.
- A failed gate command is a send-back but not a gate round in the record.
- `--allow-empty` also for `fix minor findings of lap <k>` and `resume: <what>`.
- Gate subject `spec/revision-<r>` for a spec revision.
- A change's recheck diff is limited to the brief's `files`, so a "merge phase before fix"
  does not bring other briefs' code into it.
- Intake record markers `## Design`, `**Artifact:** <url>`, `**Unavailable:** <why>`; a
  resumed intake with an artifact and no `docs/design/` goes back to the Done/Skip question.
- Project setup skips a file already holding `## Built with AMC`; both templates carry
  frontmatter (`type: agents`, `type: claude`).
- Builder report's permission line is `permission:`.
- Spec-change proposal: its checker also checks each current text word for word; Codex also
  confirms no change touches goals, non-goals or phases; the applying writer is
  `roles.writer`; without a plan stop the commit stays `approved after review` with the
  RULE-16 question in its body.
- The closeout writer and checker run its `git log` commands themselves.
- `ui: yes` with no saved design keeps the plan's own screens/content/layout description.

## Unverified until demo run 3

- The session running a whole stage in front of the user, and its context at each stop.
- The checker's `recheck` converging, and gate records resuming after a usage stop.
- The design loop in intake (create, revise, save of only the artifact's own files).
- Session-turn attribution from `stage` calls in a real transcript.
- The status line's per-window merge with real input.
