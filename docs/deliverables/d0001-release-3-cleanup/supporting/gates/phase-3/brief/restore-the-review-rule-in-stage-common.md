---
type: log
summary: Pre-review gate of phase-3/brief/restore-the-review-rule-in-stage-common: each round's checker notes, word for word (RULE-11).
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Disposition (orchestrator, 2026-11-24): no blocking note. The two minor notes, G1-1 and G1-2, go to a fresh writer and are fixed now, none deferred: the owner's standing answer, `docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md`. No severity is changed. The `read:` line holds every path under the task's `Must read:`.

Two minor notes on the draft. Extra checks 1 and 2 pass: the wave, title and `files` match the row, and `## New names` is `none`. The other four wave-1 briefs create nothing this one also creates. The line numbers I spot-checked match the phase branch HEAD.

read: ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-3/wave-1/restore-the-review-rule-in-stage-common.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-3/plan.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/spec.md, ~/Projects/amc/docs/GLOSSARY.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-3/wave-1/remove-deferral-from-the-stage-files.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-3/wave-1/remove-deferral-from-the-agents-and-the-build-stage.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-3/wave-1/remove-deferral-from-the-templates.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-3/wave-1/remove-deferral-from-the-glossary-and-the-claude-guide.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md, ~/Projects/amc/common/reference/stage-common.md (optional), model `git show f7e6c6cb^:common/reference/stage-common.md` (optional), ~/Projects/amc/common/CHARTER.md (optional, `## Review`)

notes:
G1-1 [minor] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-3/wave-1/restore-the-review-rule-in-stage-common.md:39-40 — The brief says to keep "Send-back" (`stage-common.md:196-213`) unchanged because it "holds no deferral". It also says open minor notes go, word for word, to the next subagent that revises the work, "a send-back" included. Send-back step 1 (`stage-common.md:200`) sends only "the selected blocking notes". A builder following the kept step 1 never receives the gate's open minor notes, which contradicts the new "Open notes" rule. The model's step 1 says "the open notes, blocking and minor". Trigger: a send-back round with minor notes open. Consequence: the minor notes skip that round and wait for the later minor-fix step, against the "every finding fixed" rule. Evidence: code path (`stage-common.md:196-201` against the brief's edit 4 "Open notes"). Origin: new in this work, since the brief's "stays" instruction creates the conflict. — Change the brief so "Send-back" step 1 reads "the open notes, blocking and minor" in place of "the selected blocking notes", as the model does. Drop "stays" for that sentence only.

G1-2 [minor] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-3/wave-1/restore-the-review-rule-in-stage-common.md:31-50 — The brief never edits "Risk check" step 7 (`stage-common.md:241`). That step still gives the mitigation writer "the selected release criteria", which is a policy remnant. The model reads "the draft's open minor notes" (model `:234`). Edit 4 says open minor notes go to the risk-mitigations reviser, and step 8's leftover grep (`readiness|review-policy|triage|polic|defer|adoption`) does not match "release criteria", so nothing catches it. Trigger: a risk check with mitigations. Consequence: the mitigation writer gets undefined "release criteria" in place of the draft's open minor notes. That contradicts the new "Open notes" rule, and the stale wording survives the sweep. Evidence: code path (`stage-common.md:239-241` against the model). Origin: new in this work. — Add an edit under "Risk check" step 7 changing "the selected release criteria" to "the draft's open minor notes". Keep the rest of the step.

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 1 of 2, revision: draft
- Disposition (orchestrator, 2026-11-24): pass. G1-1 and G1-2 are reported resolved and no new note is raised; no note of this subject is open, deferred or accepted.

The diff settles both notes, and the line references in the new edits check out against HEAD and the model.

- G1-1: the brief now edits "Send-back" step 1 so "the selected blocking notes" becomes "the open notes, blocking and minor". The model has that wording at :193, and HEAD has the old wording at :199-201. The rest of "Send-back" stays.
- G1-2: new edit 4a changes "the selected release criteria" in "Risk check" step 7 to "the draft's open minor notes". HEAD has the old wording at :241, and the model has the new wording at :234.

I found no new note on the lines the diff changed.

G1-1 [minor] resolved
G1-2 [minor] resolved

pass

## Round 3 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: blocker fix of lap 1
- Disposition (orchestrator, 2026-11-24): pass. L1-1 and L1-2 are reported resolved for this brief and no new note is raised; no note of this subject is open, deferred or accepted.

Recheck of phase-3/brief/restore-the-review-rule-in-stage-common (gate round 3): both findings are resolved for this brief, and I raised no new notes. I did not run the suites.

L1-1 [blocking] resolved. The suites run inside `{ ...; }; S=$?`, which saves their exit status. Each added check ends in `|| S=1`, the cleanup `rm -rf` runs, and the command ends with `exit $S`. A failed suite or a failed added check therefore still fails the test after cleanup.

L1-2 [blocking] resolved. The test now asserts the replacement wording and runs the leftover grep. I probed it against the working tree at HEAD and against the model.
- (a) At HEAD: six of the seven asserted phrases are absent from `common/reference/stage-common.md`, so the test fails. The seventh, "Open minor notes never send work back", already appears at HEAD. The leftover grep also finds many hits at HEAD (lines 8-11, 26, 176 and 495-512, among others), so the test fails on that alone as well.
- (b) After a correct build:
  - Leftover grep: every current hit is on a line a brief edit removes or replaces (edits 1, 2, 3, 4, 4a, 5, 6 and 7). Lines 275 and 277 are the allowed fallback-policy and unknown-reading-policy lines, and the test's `grep -v` filters them out. The model's own hits (484, 620, 625 and 631) are adapted away by the brief's "not the word readiness" and "never deferral, deferred" rules.
  - Asserted phrases: each of the seven phrases is text the brief requires word for word:
    - edit 2 gives "a saved fix alone does not finish the review while laps remain";
    - edit 4 gives "No blocking note open: the gate passes.", "the open notes, blocking and minor" and "Open minor notes never send work back";
    - step 8 gives "follow-up review: due" and "not performed: lap limit reached";
    - edit 6 gives "accepted limitations".

  A correct build therefore passes the test. The `tr -s '[:space:]' ' '` step makes the phrases match across line wraps.
- (c) Exit status: it covers both the suites and the added checks, as described under L1-1.

read: diff, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-3/wave-1/restore-the-review-rule-in-stage-common.md, common/reference/stage-common.md (grep only), f7e6c6cb^:common/reference/stage-common.md (grep only)

pass
