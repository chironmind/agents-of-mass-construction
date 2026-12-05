---
type: log
summary: Pre-review gate of phase-3/brief/remove-deferral-from-the-stage-files: each round's checker notes, word for word (RULE-11).
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Disposition (orchestrator, 2026-11-24): no blocking note. The three minor notes, G1-1 to G1-3, go to a fresh writer and are fixed now, none deferred: the owner's standing answer, `docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md`. No severity is changed. G1-1's range `:55-59` is also the plan's (`### Wave 1` item 2); the brief gives the current range, so the plan is not changed. The `read:` line holds every path under the task's `Must read:`.

I found no blocking problems. I raised three minor notes: two wrong line ranges and a test command that hides failures. Extra check 1 passes: the wave, title and `files` match the row. Extra check 2 passes: the brief's `## New names` is "none", and none of its six files appears in another wave-1 brief's `files`. Only the templates brief creates a name, `TemplatesHoldNoDeferral`, and nothing here overlaps it.

I checked the brief's line numbers and claims against the six files at HEAD and against `git show f7e6c6cb^` for the model wording. Most are right: spec `:14-15` and `:36`, plan `:10-11`, briefs `:9-10` and `:60-63`, merge `:10-11`, `:16`, `:29`, `:36-55`, `:80` and `:98-101`, and `settings.md:78`. The leftover grep would come back clean once the edits are made. No test pins any of the removed wording.

read: ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-3/wave-1/remove-deferral-from-the-stage-files.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-3/plan.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/spec.md, ~/Projects/amc/docs/GLOSSARY.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-3/wave-1/restore-the-review-rule-in-stage-common.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-3/wave-1/remove-deferral-from-the-agents-and-the-build-stage.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-3/wave-1/remove-deferral-from-the-templates.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-3/wave-1/remove-deferral-from-the-glossary-and-the-claude-guide.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md

notes:
G1-1 [minor] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-3/wave-1/remove-deferral-from-the-stage-files.md:34 — The brief says the review-policy bullet in `intake.md` is `:55-59`. At HEAD it runs `:55-60`: line 60 holds the tail "record: tell the user that the next command will ask again and stop without it." A builder who deletes exactly `:55-59` leaves line 60 behind as an orphan sentence. The leftover grep cannot catch it, because line 60 holds none of the grep's terms. Evidence: code path (`sed -n 50,62p` of `intake.md`; the plan's "Wave 1" item 2 carries the same range). Origin: new in this work. — Change the range to `:55-60`, or say "delete the whole bullet through its last line, `... stop without it.`".
G1-2 [minor] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-3/wave-1/remove-deferral-from-the-stage-files.md:37 — The brief says to delete "the two bullets about reading the project policy (`:16-18`)" in `spec.md`. At HEAD `:16-18` is one bullet ("Read the project policy and its adoption as `readiness.md` says…"). The next bullet, `:19`, is the intake-record rule and must stay. A builder who looks for a second bullet could delete `:19`, or stop to ask. Evidence: code path (`sed -n 8,40p` of `spec.md`). Origin: new in this work. — Say "the bullet at `:16-18`", and add that the `intake.md must be committed` bullet at `:19` stays.
G1-3 [minor] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-3/wave-1/remove-deferral-from-the-stage-files.md:10 — The `test` command ends with `; rm -rf …`. The shell then returns `rm`'s exit status (0), whatever the unittest runs returned. A failing suite would not fail the brief's test, so any gate that trusts its exit code would pass a broken change. Evidence: code path (shell semantics of the `test` string). The templates brief avoids this with `s=$?; …; exit $s`. Origin: new in this work. — Capture the status before the `rm`, as `remove-deferral-from-the-templates` does: `…; s=$?; rm -rf …; exit $s`.

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 1 of 2, revision: draft
- Disposition (orchestrator, 2026-11-24): pass. G1-1 to G1-3 are reported resolved and no new note is raised; no note of this subject is open, deferred or accepted.

I read the diff and nothing else. The diff settles all three notes.

- G1-1: the brief now gives the range as `:55-60`. It says to delete the whole bullet through its last line, `... stop without it.` (`:60`).
- G1-2: the brief now says "the bullet at `:16-18`". It adds that the `intake.md must be committed` bullet at `:19` stays.
- G1-3: the `test` field now ends with `; s=$?; rm -rf ...; exit $s`, so the exit status of the unittest runs is kept.

I did not re-read `intake.md` or `spec.md` at HEAD. The diff gave no sign that a line number is wrong. I found no new note.

pass

G1-1 [minor] resolved
G1-2 [minor] resolved
G1-3 [minor] resolved

## Round 3 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: blocker fix of lap 1
- Disposition (orchestrator, 2026-11-24): pass. L1-2 is reported resolved for this brief and no new note is raised; no note of this subject is open, deferred or accepted.

L1-2 [blocking] resolved. The new frontmatter `test` proves the task, and I found no problem in (a) to (d).

(a) Both added checks fail at HEAD. The leftover grep over the six files returns 27 hits, so `! grep ... || s=1` sets s=1. All four `grep -qF` assertions return 0 matches at HEAD ("Settings are project-wide.", the decision-record input phrase, and the two closeout fields), so each sets s=1.

(b) After a correct build they pass. All 27 HEAD hits are covered by the brief's edits:
- `stages/intake.md:55-59` and `:98`: bullet deletion and the "selected policy adoption" drop.
- `stages/spec.md:14,16-18,36`: Adoption check sentence, policy bullet, and "recorded review-policy choice".
- `stages/plan.md:10`, `stages/briefs.md:9`, `stages/merge.md:10`: the Adoption check sentence.
- `stages/briefs.md:63`: "Policy-deferred notes..." deleted.
- `stages/merge.md:16,29`: rewritten to "decision record ... links".
- `stages/merge.md:36,43,49,51,52,55`: the Tell it paragraph, "triaged", "adopted-policy triage evidence", "silently deferred", "valid policy deferral" and "triage history" are all named for deletion or rewording.
- `stages/merge.md:80,99`: the policy deferral wording and the review-policy.md sentence.
- `settings.md:78`: becomes "Settings are project-wide."

No hit is left that the brief keeps, and none is in another sense of "policy". The four asserted phrases are wording the brief requires word for word.

(c) `s=$?` is saved right after the two suites, and the added checks only set `s=1`. The final `exit $s` therefore covers the suites and the added checks.

(d) If `cd common/reference` failed, the `grep -qF` checks would fail on missing files and set s=1. The `! grep` would pass silently on exit 2, but those `grep -qF` checks still report it. `cd ../..` returns to the root, and `rm` uses an absolute `~` path.

No new notes.

pass
