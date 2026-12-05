---
type: supporting
summary: The orchestrator's triage of Codex's plan lap 2 for B8 (AMC builds AMC, the switch) - six of lap 1's findings resolved; L2-1 and L2-2 blocking, both true, fixed by taking Codex's brief out of the build stage (a section of the phase plan, built by hand between the build and merge stages); L2-3 minor, fixed; L2-4 minor, named in Codex's handover note, with RULE-37's sentence staying in B17.
---

# Plan lap 2: triage

One triage pass by the orchestrator (RULE-11, RULE-12, RULE-36), 2026-11-22, of
[plan-lap-2.md](plan-lap-2.md) (verdict **not ready**; Codex `gpt-6-astra`, `xhigh`,
session `01a200c9-73d7-7be0-abc7-9ebdf4566dad`, CLI 0.167.2; 1,494,208 tokens, 1,484,405
input of which 1,340,032 cached, 9,803 output; about 5 minutes; Codex's week read 7% after
it). Raw severities stand as Codex gave them. The plan reviewed was `6e2b4be3`.

Lap 1's findings: 1, 2, 3, 5, 6 and 8 resolved. 4 not resolved (L2-1 and L2-2 below). 7
not resolved (L2-4 below).

## L2-1, BLOCKING: fixed, by a different remedy

- **Checked.** True. `check_fields` (`common/scripts/amc_check.py:314`) wants a brief's
  `model` to be one of the host's `models`; under the Claude edition's settings those are
  Claude's. A brief built by Codex either fails its document gate or names a model that
  did not build it.
- **Codex's remedy** (add a Codex model to the project's `models` setting) is not taken:
  it would let any brief of the run name a model the Claude edition cannot spawn.
- **Fix.** Design 4: Codex's brief is not a brief of the process. It is a section of the
  phase plan, "Codex's brief", outside the briefs table, so no brief document names a
  Codex model.

## L2-2, BLOCKING: fixed, by the same change

- **Checked.** True. The build stage continues a brief from its marker and sends a failed
  gate or a blocking finding "to a fresh builder in the same worktree"
  (`common/reference/stages/build.md`, "Markers", and "Waves" steps 4 and 5), and that
  builder is the host's. On a Codex brief each of those paths would put a Claude builder
  on `codex/` files, or stop with no step to resume from.
- **Codex's remedy** (define the manual substitute for every one of those paths, with the
  report, the marker and the resume step) is not taken: it rebuilds the build stage by
  hand for one brief.
- **Fix.** Design 4: Codex's brief is built between the build stage and the merge stage,
  on the phase branch, when no step of the process is in flight. The maintainer starts the
  Codex session; a fresh Claude reviewer reads the change; a blocking finding goes back to
  a Codex session; Claude commits the review. The owner's choice of 2026-11-22, "By hand
  at a stop", stands: the stop is the one between two stages, not one inside the build.

## L2-3, MINOR: fixed

- **Checked.** True. The Codex suite also tests shared behaviour
  (`codex/tests/test_shared_runtime.py`), so its failure can be a regression in `common/`.
- **Fix.** Design 4, "What every deliverable's spec holds": the cause is found first. A
  regression in `common/` goes to a fix brief Claude builds, as the merge stage's failing
  check already does (RULE-16); a change Codex owes goes to a Codex session.

## L2-4, MINOR: Codex's guide is named in its handover note; RULE-37 stays in B17

- **Checked.** True. `codex/AGENTS.md:18` and RULE-37 both send all records to
  `docs/supporting/<work>/`.
- **Disposition.** Design 10 names the line as Codex's to change. RULE-37's sentence is in
  B17's list since lap 1 (only the maintainer changes the charter). No fix here beyond
  that, and no further lap for it.

## What else changed because of these

- Design 10: Codex builds its brief in this checkout on the phase branch, not in a brief's
  worktree.
- Design 12's risks: Codex's brief is outside the process's records, and the plan template
  has no such section.
- B61's "What is known" holds L2-1 and L2-2 as two more places that assume one vendor.
