---
type: brief
summary: Rewrite session.md, stages/intake.md, settings.md, common/GLOSSARY.md and AGENTS.md so they name no start journal, recovery, host takeover, index hash, legacy layout or AGENTS.md block.
phase: 5
wave: 3
model: sonnet
effort: medium
depends_on: [wave-1/make-the-deliverable-start-one-commit, wave-2/write-codex-handoff-1]
files: [common/reference/session.md, common/reference/stages/intake.md, common/reference/settings.md, common/GLOSSARY.md, AGENTS.md]
test: "T=$HOME/Projects/amc-probes/remove-the-removed-deliverables-code-from-the-common-texts-and-guides && mkdir -p $T && (export TMPDIR=$T PYTHONDONTWRITEBYTECODE=1 && python3 -m unittest discover -s common/tests && python3 -m unittest discover -s claude/tests && python3 -m unittest discover -s tools && claude plugin validate claude && python3 tools/backlog.py check && python3 -m unittest discover -s codex/tests && F='common/reference/session.md common/reference/stages/intake.md common/reference/settings.md common/GLOSSARY.md AGENTS.md' && ! git grep -n -i -E 'amc-deliverable-starts|deliverable-recover|AMC-Deliverable-Transaction|amc-deliverable-recovery|start-recovery|start_blockers|pending_starts|legacy-d0001-handoff|AMC:DELIVERABLE|reserved_id|_abandon|interrupted start|start transaction|the transaction|start journal|[.]recover[(]|[.]pending[(][)]' -- $F && ! git grep -n -i -E 'deliverable_boundary|resolve_boundary|deliverable-resolve|--boundary|brief-recovery|amc-deliverable-withdrawal|pending intent|takeover|host transition|withdraw|state: recorded' -- $F && ! git grep -n -i -E 'index_hash|index hash|[.]pin([^A-Za-z]|$)|[.]layout|unindexed|legacy|dv[.]indexed|Lifecycle|_Core[(][)]' -- $F && ! git grep -n -i -E 'docs/(spec[.]md|risks[.]md|phase-|design/|supporting/(intake|reviews|gates|decisions)/?)|amc/phase-|amc/brief/phase|amc-runs/phase' -- $F); s=$?; rm -rf $T; exit $s"
status: merged
---

# Remove the removed deliverables code from the common texts and guides

## Task

Edit the five files so no line names code that phase 5 removes (the start journal, `deliverable-recover`, pending intent, host takeover, index hash, legacy layout, AGENTS.md block). Change no `##` heading. Write what a start does after rows 1, 4 and 7 (below), not the code now in the tree.

## Context

Spec → `## Decisions`, "Deliverables code" and "No compatibility with earlier releases". Plan → `## Approach`, "What goes", "What stays", "No deliverable yet"; its row 5. Line numbers are at this branch's base; recheck them with `grep -n`.

**Start condition (wave 3), run first.** If one fails, edit nothing and say so in `unsettled:`:
- the base holds a commit after the merge of `wave-2/write-codex-handoff-1` that changes `codex/`: `git log --oneline <that merge>.. -- codex` is not empty;
- `git grep -n -E "Lifecycle|_Core\(\)|require_current_context|'--boundary'|\.index_hash\b|\.pin\b|\.layout\b" -- codex` and `git grep -n -i -E "index hash|deliverable-recover|deliverable-resolve" -- codex` print nothing;
- `git worktree list` shows the main checkout and only this brief's worktree and `phase-5-remove-the-host-takeover-and-the-lifecycle-class`'s; `git -C <main checkout> status --porcelain` is empty.

**What a start is now** (plan row 1; row 4 and 7 behaviour is written ahead of the code on purpose): `deliverable-start` checks clean `main` and that the previous deliverable is complete, takes the run lock (`O_EXCL`; fails "Project run lock is held" while any run, this one included, holds it) and commits the index, the intake and both handoffs in one commit, `intake: start deliverable <id>`. No journal, no recover command, no host hook, no AGENTS.md block, no legacy snapshot. Before the first start a project has no deliverable: `<check> context` prints `null`, `status` gives `stage` `intake`, `decision` writes to `docs/supporting/project-decisions/`.

Edits:

1. `common/reference/session.md` → "Setup" (`:20-57`):
   - `:20-27`: `<deliverable-root>` is `docs/deliverables/<id>-<slug>` (`context`'s `base`); `<branch-root>` is `amc/<id>`; `<worktree-root>` is `<git-common-dir>/amc-worktrees/<id>`. Pin `id` for the run (no `index_hash`); keep "do not guess paths from phase numbers". Delete the legacy, unindexed, changed-index and "never creates or migrates an index" sentences. Add: before the first deliverable `context` prints `null` and only `amc:intake` runs.
   - `:31-32`: "Project setup, host transition, start recovery and withdrawal decisions use `docs/supporting/project-decisions/`" becomes "Project setup decisions use ...".
   - `:33`: drop "once indexed".
   - Tree (`:40-57`): delete the `legacy-d0001-handoff.md` line (`:46`); line `:48` keeps only `project-decisions/` (no `start-recovery/`); `:43` "identity, layout and active-deliverable index" loses "layout"; `:50` loses "; legacy d0001 stays above".
2. `common/reference/stages/intake.md`:
   - `:19-21`: "Resume/Stop leave the input in a project decision record (`<check> decision --project`)"; the "not a pending revision" clause goes (`state: recorded` is Codex's own, `codex/scripts/amc_run.py:676`).
   - Step 4 (`:22-33`): keep the `deliverable-start` command line and "the only initialization path". It checks clean `main` and the previous deliverable complete, and commits the index, the intake and both handoffs at once; if interrupted, `git status` shows what it wrote. It takes the run lock itself and fails "Project run lock is held" while any run, this one included, holds it (`session.md` → "The loop", step 4): release this session's idle lock before it, take it again after success; never release another run's lock. Keep "Re-resolve context after success". Delete the sentences on host pending intent, `deliverable-recover`, "For a legacy draft", "Never replace or duplicate the rough idea already saved by the start transaction", "acquires its own boundary lock" and "A pending journal or intent ...".
   - `:41`: "The transaction does this" reads "The start does this".
3. `common/reference/settings.md`: `:67` `docs/spec.md` becomes `<deliverable-root>/spec.md`; `:76` loses "boundary recovery and transition choices" (reads "record setup choices as project decisions").
4. `common/GLOSSARY.md:68`: "stable ID, index hash, fixed paths" becomes "stable ID, fixed paths".
5. `AGENTS.md`: delete "Deliverable boundary hooks" (`:217-229`, heading included) and the `AMC:DELIVERABLE` block (`:232-237`); keep `<!-- AMC:START -->` (`:231`), `## Built with AMC` and `<!-- AMC:END -->`, one blank line between sections. `:246-247` reads "`<deliverable-root>` below is its `base`, `docs/deliverables/<id>-<slug>`." (no "`docs` in a project begun before deliverables were numbered").

Rules for the edit: add no guard, fallback or legacy sentence. `common/reference` may not hold host-only words (`common/tests/test_common_layer.py:10-18`). Every `` `<file>.md` → "<heading>" `` you write must resolve to an existing heading (same file, `:19-30`). Do not touch `claude/` texts: plan row 8 does (`claude/AGENTS.md`, `host-claude.md`, `project-agents.md` follow `AGENTS.md:246-247` after this row).

**Leftover check, last step** (the `test` runs S1, S2, S4, S5 over the five files; each must print nothing). Also read your diff for any other line naming a removed thing; a hit outside the five files goes in `unsettled:`.

## Tests that pin this behaviour

- `common/tests/test_common_layer.py`: resolves every `` `<file>.md` → "<heading>" `` in `common/reference`, bars host-only words there; no heading may change.
- `claude/tests/test_host_layer.py`: resolves the same references over the Claude edition and pins `host-claude.md`'s "Deliverable boundary" heading (`:99-101`), not `AGENTS.md`'s; no text of the five files is pinned word for word. Search found no test naming `session.md`'s, `intake.md`'s or `settings.md`'s changed lines. None needs a change.

## New names

none
