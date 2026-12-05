---
type: log
summary: Phase 1's proposed changes to approved documents, applied only on approval (RULE-16).
---

# Phase 1 spec-change proposal

All four changes are applied at the plan's approval, by the writer that applies this proposal
(`~/Projects/amc-release/common/reference/stage-common.md` →
`## Changes to approved documents (RULE-16)`, "Spec-change proposal"). No brief applies one, so
each proposed text holds from that approval until the phase merges.

## Change 1

Document: `docs/deliverables/d0001-release-3-cleanup/spec.md`. Section: `## Decisions`, "Rule ids".
Why: phase `unused-code` deletes four items that open entries' Touches name, and moves
`common/scripts/amc_readiness.py` into `common/scripts/amc_check.py`, which the Touches of open
entries and of the done entry B3 name, before phase `charter`'s plan stop settles how Touches
lines are kept (plan → "Notes for the brief writers"; plan → "S22 and S35").
When: at the plan's approval, in `spec.md`; no brief applies it.

Current text:

```
  `python3 tools/backlog.py check` passes at every phase's merge (Checks), including after a later
  phase renames a heading a Touches line names. How (re-point those Touches lines in each such
  phase, or bring the Touches part of the backlog-tool change into phase `charter`) is open for the
  owner's decision at phase `charter`'s plan stop. The approved plan carries that answer before
  any of the phase's briefs is written, so its briefs make `check` pass at its merge
  (`<deliverable-root>/risks.md` → `## 6. Size and time`).
```

Proposed text:

```
  `python3 tools/backlog.py check` passes at every phase's merge (Checks), including after a later
  phase renames a heading a Touches line names. How (re-point those Touches lines in each such
  phase, or bring the Touches part of the backlog-tool change into phase `charter`) is open for the
  owner's decision at phase `charter`'s plan stop. The approved plan carries that answer before
  any of the phase's briefs is written, so its briefs make `check` pass at its merge
  (`<deliverable-root>/risks.md` → `## 6. Size and time`). Phase `unused-code` comes before that
  stop: a brief of it that deletes or moves a file or section an entry's Touches names drops
  that item, or re-points it to where the code moved, in that brief or an earlier one.
```

## Change 2

Document: `docs/GLOSSARY.md`. Section: `# amc glossary`, the "demo tools" row.
Why: `spec.md` → `## Phases`, `unused-code`, removes the demo tools with every line naming them,
and uses the term, so the glossary keeps it defined (RULE-14), as it keeps every other thing
release 3 removes ("host takeover", "index guards", "start journal"). The row drops the two
file paths that brief 1 deletes, and holds before and after it.
When: at the plan's approval, in `docs/GLOSSARY.md`; no brief applies it.

Current text:

```
| **demo tools** | `claude/demo/restart.py` and `claude/demo/audit.py`, which archive a demo run and split its tokens. Removed in release 3 (d0001 intake Q12). |
```

Proposed text:

```
| **demo tools** | The Claude edition's two demo scripts, which archive a demo run and split its tokens. Removed in release 3 (d0001 intake Q12). |
```

## Change 3

Document: `docs/GLOSSARY.md`. Section: `# amc glossary`, the "deferral machinery" row.
Why: phase 1's brief 7 merges `common/scripts/amc_readiness.py` into `common/scripts/amc_check.py`
and deletes it (S35; plan → "S22 and S35"), so the row would name a file that no longer exists.
The proposed text names no file, so it holds before and after brief 7.
When: at the plan's approval, in `docs/GLOSSARY.md`; no brief applies it.

Current text:

```
| **deferral machinery** | What lets a minor finding go unfixed under an adopted policy: the readiness policy and its adoption check, triage records and the `deferred` disposition, the readiness check (`amc_readiness.py`, `readiness`), and the texts that allow deferral (d0001 intake Q2). |
```

Proposed text:

```
| **deferral machinery** | What lets a minor finding go unfixed under an adopted policy: the readiness policy and its adoption check, triage records and the `deferred` disposition, the readiness check (the `readiness` command and its code), and the texts that allow deferral (d0001 intake Q2). |
```

## Change 4

Document: `docs/deliverables/d0001-release-3-cleanup/spec.md`. Section: `## Decisions`, "Demo tools
removed" (renamed "Demo logic removed") and "Lean charter"; each proposed text replaces its own
current text.
Why: the owner's word of 2026-11-22, before this plan's stop, to remove all demo logic and keep the
notes citing a past demo run, of which it was shown three (the two decision records the proposed
text names). The spec removed only the two demo tools. Each part goes in a phase whose `## Phases`
line already does that work, so no line of Goals, Non-goals or Phases changes, with two
exceptions. No line names removing the host-file example "(the demo's `archive/**`)" in
`claude/reference/host-claude.md` → "Project files": it rides on phase `procedures`' rewrite of
that file (B29, its text moved and its behaviour unchanged), and the example drives no behaviour.
No line names deleting `common/demo/rough-idea.md` or its part of the `claude/AGENTS.md` →
"Layout" row: they wait for a change to a phase's wording, which goes back through the spec stage
(`amc:spec <the change>`), the owner's command to give, between phases. The sentence "The next
demo run starts in a new folder; nothing archives the old one; past runs stay archived in the demo
repo" is dropped: it described the demo project's next run, which no AMC text names once this
lands and no brief acts on; intake Q12's option text keeps it in the intake record. "Release 2's
charter and glossaries name none either" held for demo tools only: they name the demo project
(release 2's `common/CHARTER.md` RULE-26, RULE-18, `## v1 is done when`; `common/GLOSSARY.md` → "demo project"), so it is reworded.
When: at the plan's approval, in `spec.md`; no brief applies it.

Current text, "Demo tools removed":

```
- **Demo tools removed.** `claude/demo/restart.py` and `claude/demo/audit.py` go, with their
  tests. The next demo run starts in a new folder; nothing archives the old one; past runs stay
  archived in the demo repo (intake Q12).
```

Proposed text:

```
- **Demo logic removed.** Everything that treats the demo project as part of AMC goes, from
  `common/`, `claude/`, `tools/`, the guides and the non-record files of `docs/`, and from Codex's
  area in step, except `common/demo/rough-idea.md` and its part of the `claude/AGENTS.md` →
  "Layout" row, which wait for a change to a phase's wording (below). Owner (2026-11-22): "I think
  it's time to remove demo logic from our codebase"; "let's remove all demo logic"; on the notes
  that cite a past demo run: "Keep those three notes"
  (`supporting/decisions/20261122T224735Z-plan-phase-1-steering-remove-all-demo-logic.md`,
  `supporting/decisions/20261122T224735Z-plan-phase-1-demo-incident-notes-stay.md`). Not demo
  logic, so it stays: a note citing a past demo run as the incident behind a rule, as the test for
  what stays keeps what names its incident (Decisions → The test for what stays). This rule, not a
  count, decides. The owner was shown three: `claude/AGENTS.md` → "Verified tool facts", "demo run
  2 showed it hid the work" and the block "Checked 2026-11-05 on demo run 4's transcripts", and
  `common/reference/stages/intake.md` → "The interview", "run 6's scope drifted from an earlier
  demo's that way". The same rule keeps the others citing a numbered run as their evidence
  (`git grep -nE "\b[Rr]uns? [0-9]|\brun[0-9]"`, 2026-11-22; over `claude/AGENTS.md`, `AGENTS.md`,
  `CLAUDE.md` and `common/reference`): in `claude/AGENTS.md` → "Verified tool facts", the block
  "Checked 2026-11-03 on runs 1 and 2's transcripts" (that opening, "run 2's new input" and "in
  run 2, 7,430 of 12,051"), "Shell variables" ("run 3") and, in the 2026-11-05 block, "Deny rules"
  ("run 4: 5 refusals of `archive`; run 3: 4"); over the rest of `claude/` and `common/`,
  `claude/agents/amc-designer.md` (runs 2 and 4), the comments at `claude/scripts/amc_host.py:130`
  (run 3) and `common/scripts/amc_check.py:73-74, 452` (run 6), and the docstrings at
  `claude/tests/test_usage.py:254` and `common/tests/test_amc_check.py:113, 1000`. A hit of that
  search that names a deleted demo tool or sits in one of their deleted tests is not a kept note: it
  goes with them under `unused-code` (the "Audit check" bullet of `claude/AGENTS.md` → "Verified
  tool facts", `claude/tests/test_audit.py` and `claude/tests/test_restart.py`).
  `claude/AGENTS.md` calls runs 2 and 4 demo runs; for runs 1, 3 and 6 the text does not say.
  Either way such a note stays: it is not demo logic unless it treats the demo project as part of
  AMC. Also not demo logic: the records (Decisions → Records), a record folder's name included
  (`demo-restart/` in `claude/AGENTS.md` → "How changes are made"); a quote kept word for word
  (`docs/BACKLOG.md`, B31's "Your words"); a test's sample text (`common/tests/test_amc_check.py`,
  "The AI news reader."); `claude/agents/amc-scout.md`'s "never the project's `archive/` folder",
  a general guard that names no demo; and `docs/GLOSSARY.md` → "demo tools" and "demo logic",
  terms the spec uses. By phase:
  - `unused-code`: `claude/demo/restart.py` and `claude/demo/audit.py` go, with their tests and
    every line naming them (intake Q12).
  - `charter`: RULE-26, RULE-18's "After the demo project" clause and the demo run of
    `## v1 is done when` leave the charter, and `common/GLOSSARY.md` → "demo project" goes
    (Decisions → Lean charter).
  - `procedures`: the host-file example "(the demo's `archive/**`)" in
    `claude/reference/host-claude.md` → "Project files", the demo repo's `archive/`, which
    `claude/demo/restart.py` wrote and denied. No line of `## Phases` names this edit; it rides on
    that phase's rewrite of the file (B29, its text moved and its behaviour unchanged: Decisions →
    Backlog entries in release 3), and the example drives no behaviour: the session reads the
    denied paths from the project's `.claude/settings.json`.
  - `backlog-and-records`: B8's "each edition's demo-run test" goes with B8, a finished entry
    (Decisions → Finished entries).
  - No phase's line covers deleting `common/demo/rough-idea.md`, the demo project's idea, or the
    rough-idea part of its row in `claude/AGENTS.md` → "Layout". They stay until a change to a
    phase's wording gives them a phase; such a change goes back through the spec stage
    (`amc:spec <the change>`), the owner's command to give, between phases. Codex's package copies
    the file by name and refuses a missing input (`codex/scripts/amc_package.py:14, 28-29`), so
    Codex's change must first stop packaging it, before a brief deletes it (Constraints, the
    sequential-handoff rule).
  - Codex removes its own part, in its own plan, from the Codex handoff of the phase that removes
    the matching common part: its demo profile (`codex/demo/permissions.toml`, packaged at
    `codex/scripts/amc_package.py:12`, and its lines in `codex/README.md` and
    `codex/reference/host-codex.md` → "Project files") from phase `charter`'s handoff, as that phase
    removes the demo project from the charter. Whether its `exclude_archives` setting, given there
    for a demo, is demo logic is Codex's to judge by this rule. Not demo logic by it: its notes citing demo
    run 5 (`codex/reference/host-codex.md` → "Subagent", "Review lap"; `codex/tests/test_evidence.py:1`)
    and its lines on the owner's acceptance of a build (`codex/README.md` → "Qualification and
    later work", "Native images and visual checks"; `codex/reference/visuals.md` → "Generate or
    edit", "Browser and screenshot checks").
```

Current text, "Lean charter" (its last two lines):

```
  report on demand). It and its addendum name no demo tool (intake Q12); release 2's charter
  and glossaries name none either.
```

Proposed text:

```
  report on demand). It and its addendum name no demo tool, demo project or demo run, which
  release 2's charter names in RULE-26, RULE-18 and `## v1 is done when`; both plugin glossaries
  follow in phase `charter` (intake Q12; Decisions → Demo logic removed). Release 2's charter and
  glossaries name no demo tool.
```
