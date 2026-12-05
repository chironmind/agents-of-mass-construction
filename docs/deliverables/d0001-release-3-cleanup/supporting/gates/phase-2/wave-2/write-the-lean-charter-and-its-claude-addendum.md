---
type: log
summary: Pre-review gate of phase-2/wave-2/write-the-lean-charter-and-its-claude-addendum: each round's checker notes, word for word (RULE-11).
---

# Gate: phase-2/wave-2/write-the-lean-charter-and-its-claude-addendum

## Round 1 (full, incomplete)

- Checked: `38fee6b5`
- Send-backs: 0 of 2, revision: draft
- Missing: docs/deliverables/d0001-release-3-cleanup/supporting/exploration/charter.md, the release-2 `common/CHARTER.md` and `claude/CHARTER.md` (`git show amc/d0001/phase-2:<path>`, read only through a grep for RULE-22's tree), common/defaults.json, common/reference/settings.md, common/reference/stage-common.md, claude/reference/host-claude.md, claude/AGENTS.md, AGENTS.md (all under `Must read:` as the brief's inputs; by its own reply not read, the builder's table relied on instead)

read: W/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-2/write-the-lean-charter-and-its-claude-addendum.md, W/docs/deliverables/d0001-release-3-cleanup/phase-2/plan.md (The lean charter, The owner's approval of the wording, Notes for the brief writers, Leftover checks), W/docs/deliverables/d0001-release-3-cleanup/spec.md (Lean charter, Rule ids, and the Decisions text around them), W/docs/deliverables/d0001-release-3-cleanup/supporting/intake.md (Q1, Q2, Q3, Q4, Q10-Q12, Q15-Q18, Q26, Q27), W/docs/GLOSSARY.md, diff, W/common/CHARTER.md, W/claude/CHARTER.md, W/common/reference/session.md, W/claude/tests/test_host_layer.py

Scope: I did not read exploration/charter.md, the old charter files via git show (except RULE-22's old tree through a grep), the other "Moves" targets (defaults.json, settings.md, stage-common.md, host-claude.md, claude/AGENTS.md, AGENTS.md) or the plugin glossaries. For those I relied on the builder's table; the plugin glossaries were optional.

Summary:
- The lean charter and addendum match the brief and the intake answers I checked: Q1's barrier sentence, Q2, Q4, Q11, Q17, Q18, Q26, Q27 and the one-commit start. Neither file names a demo tool, project or run.
- The charter is 189 lines with RULE-1 to RULE-31 in the keyed bullet form, and the addendum entries use the lean ids.
- The test edit re-pins ADDENDUM to the addendum's new reviewer entry with the same meaning. The assertNotIn of the old wording is kept, and nothing else in the file changed.
- The Codex failure the plan names is expected and not a note against this change.
- The old rule citations that remain in session.md are brief 6's, so no note on them.

notes:
G1-1 [minor] common/reference/session.md:46-51 — The moved tree is a verbatim copy of release 2's RULE-22 tree. It still lists `legacy-d0001-handoff.md`, `review-policy.md`, `start-recovery/` and "legacy d0001 stays above". These describe things this deliverable removes or does not support: the legacy layout (Q27), the start journal and recovery (Q10) and the readiness policy (Q2). Agents read `## Setup`, where the tree now sits, and could treat them as live records. Evidence: code path, the added lines in the diff of session.md. Origin: new in this work. The brief says "less the legacy tree" and the builder copied the whole block. — Drop those four items from the tree, or leave them for the later phase that rewrites session.md.

## Round 2 (full)

- Checked: `38fee6b5`
- Send-backs: 0 of 2, revision: draft
- Disposition (orchestrator, 2026-11-24): the `read:` line names every `Must read:` path: the round is complete. It settles round 1's G1-1 as open and raises no new note. Checked first: release 2's `common/CHARTER.md` holds two trees, the legacy one (its own `  spec.md` line, 205) and the indexed one after "New records resolve below fixed indexed roots:" (229); the builder moved the indexed one and dropped the legacy one, as the brief says. Three of the four items G1-1 names are still written or read by the phase branch's code: `common/scripts/amc_context.py:329` writes `docs/supporting/legacy-d0001-handoff.md`, `:477` writes `docs/supporting/start-recovery/`, and `session.md` → "Adoption check" (188) reads `docs/supporting/review-policy.md`. Dropping them now would leave the tree out of step with that code until the later phases remove it, so the owner is asked how G1-1 is settled. No known-issues line is written.

I read every `Must read:` path in full except the large inputs, which I read in their named sections. I found no new note; G1-1 is still open.

The lean charter meets the brief's form. It has 189 lines and 31 numbered `- **RULE-n Name.**` bullets. It states the purpose with the owner's barrier sentence, the test for what stays, minors always fixed with the lap rule, "The plugin starts small" with the no-incident backlog sentence, the reviewer, one layout with a one-commit start, and progress with window meters and no token use. It has no `demo`, `v1`, `legacy` or `never reused`, and no rule asks texts to cite ids. The addendum is keyed by the lean ids and states the fresh read-only Codex session with no fallback and no continuation. `ADDENDUM` in `claude/tests/test_host_layer.py` matches the addendum's reviewer entry line for line. The old-wording `assertNotIn` is kept, and nothing else in that file changed.

The builder's old-rule table matches the old charter, the old addendum and the new files for every row I traced. The moved texts are in place: `common/defaults.json` `caps`, `settings.md` "The questions" (Document caps, Risk check), `stage-common.md` "Risk check", `host-claude.md` "Models" and "Design", `claude/AGENTS.md` "At each new Claude Code or Codex release", and `AGENTS.md:52` "tried on other projects".

G1-1 [minor] open — The fix did not change `common/reference/session.md`. Its diff is still the verbatim copy of the release-2 tree. The tree under `## Setup` still lists `legacy-d0001-handoff.md`, `review-policy.md`, `start-recovery/` and "legacy d0001 stays above". Those name the legacy layout (Q27), the start journal and recovery (Q10) and the readiness policy (Q2), all of which this deliverable removes. Agents read the tree under `## Setup` and could treat them as live records. Evidence: code path, the added lines in the diff of `session.md`. Origin: new in this work. To fix, drop those four items from the tree, as the brief's "less the legacy tree" says.

read: ~/Projects/amc/.git/amc-worktrees/d0001/phase-2-write-the-lean-charter-and-its-claude-addendum/docs/deliverables/d0001-release-3-cleanup/phase-2/wave-2/write-the-lean-charter-and-its-claude-addendum.md, ~/Projects/amc/.git/amc-worktrees/d0001/phase-2-write-the-lean-charter-and-its-claude-addendum/docs/deliverables/d0001-release-3-cleanup/phase-2/plan.md, ~/Projects/amc/.git/amc-worktrees/d0001/phase-2-write-the-lean-charter-and-its-claude-addendum/docs/deliverables/d0001-release-3-cleanup/spec.md, ~/Projects/amc/.git/amc-worktrees/d0001/phase-2-write-the-lean-charter-and-its-claude-addendum/docs/deliverables/d0001-release-3-cleanup/supporting/intake.md, ~/Projects/amc/.git/amc-worktrees/d0001/phase-2-write-the-lean-charter-and-its-claude-addendum/docs/deliverables/d0001-release-3-cleanup/supporting/exploration/charter.md, old:common/CHARTER.md, old:claude/CHARTER.md, W/common/defaults.json, W/common/reference/settings.md, W/common/reference/stage-common.md, W/claude/reference/host-claude.md, W/claude/AGENTS.md, W/AGENTS.md, W/docs/GLOSSARY.md, diff, W/common/CHARTER.md, W/claude/CHARTER.md, W/common/reference/session.md, W/claude/tests/test_host_layer.py

notes:
G1-1 [minor] open — common/reference/session.md:46-51 — the moved tree is a verbatim copy of release 2's tree and still lists `legacy-d0001-handoff.md`, `review-policy.md`, `start-recovery/` and "legacy d0001 stays above"; agents reading `## Setup` could treat them as live records. Evidence: code path, the added lines in the diff of `session.md`. Origin: new in this work. Change: drop those four items from the tree.

## User decision

Question: The gate on the lean charter change is down to one minor checker note. The records tree the brief moved from the charter into session.md (under Setup) still lists legacy-d0001-handoff.md, review-policy.md, start-recovery/ and "legacy d0001 stays above". The checker wants those four lines dropped because this deliverable removes them. I checked: today's code still uses three of them. amc_context.py writes the legacy handoff and start-recovery/, and session.md's own adoption check reads review-policy.md. The builder did drop the old separate legacy tree, as the brief asked. Now: the tree matches today's code. Suggested: drop the four lines now. Recommended: keep them; each later phase that removes that code also removes its line, and that brief's leftover check (a git grep of every name it removes) catches the line. Which do you want?
Options: Keep the tree (Recommended) — Your answer is recorded as the decision on G1-1. The gate passes and Codex's first review lap starts. | Drop the four lines now — A fresh builder removes them, then a recheck. Until later phases remove the code, session.md's tree won't list records the code still writes, and its adoption check will name a file the tree leaves out. | Stop — Save the work, write the handoff note and end the run.
Answer: Keep the tree (Recommended)

- Disposition (orchestrator, 2026-11-24): G1-1 stays as it is by the owner's own decision on it, recorded in `docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261124T002049Z-build-phase-2-g1-1-keep-the-tree.md`; it is no longer open, and the gate passes. No known-issues line is written: the owner kept the tree because it matches the code that still writes and reads those records.

## Round 3 (recheck)

- Checked: `475a7c51`
- Send-backs: 0 of 2, revision: blocker fix of lap 1
- Disposition (orchestrator, 2026-11-24): the brief's test, the spec's five checks and `diff` pass at `475a7c51`. The checker finds L1-1 resolved and raises no new note; G1-1 stays settled by the owner's decision after round 2. The gate passes.

L1-1 is resolved. The diff changes only common/CHARTER.md RULE-12, to "Every fix passes its gate first: for a document, the checks for documents; for a change, the brief's test and the project's checks; for both, a checker reading the fix's diff."

- **Boundary match:** this matches stage-common.md "Pre-review gate" → "A round", step 1, which has a document command set and a separate change set that includes the brief's `test`. Document corrections no longer require a brief that does not exist yet.
- **Rest of RULE-12:** the text outside that sentence is only re-wrapped, with the same meaning. "Any fix, minor included, gets another lap until a lap finds nothing or the lap limit (five by default)" is unchanged. So are the third-lap diff-only rule, the after-limit handling and the user question, bookkeeping changes never causing a lap, and "nothing is downgraded in silence".
- **Length:** common/CHARTER.md is 190 lines, inside 165 to 190.

No new notes.

notes:
L1-1 [blocking] resolved
