---
type: brief
summary: Rewrite common/reference/stage-common.md so the deferral machinery is gone and release 3's review rule and lap rule (every finding fixed, a lap for every fix) are back, as the file read before the readiness feature, adapted.
phase: 3
wave: 1
model: opus
effort: high
depends_on: []
files: [common/reference/stage-common.md]
test: "mkdir -p ~/Projects/amc-probes/restore-the-review-rule-in-stage-common && export TMPDIR=~/Projects/amc-probes/restore-the-review-rule-in-stage-common && { python3 -m unittest discover -s common/tests && python3 -m unittest discover -s claude/tests && python3 -m unittest discover -s tools && claude plugin validate claude && python3 tools/backlog.py check; }; S=$?; F=common/reference/stage-common.md; N=$TMPDIR/n.txt; tr -s '[:space:]' ' ' < $F > $N; grep -qF -- 'does not finish the review while laps remain' $N || S=1; grep -qF -- 'No blocking note open: the gate passes.' $N || S=1; grep -qF -- 'the open notes, blocking and minor' $N || S=1; grep -qF -- 'Open minor notes never send work back' $N || S=1; grep -qF -- 'follow-up review: due' $N || S=1; grep -qF -- 'not performed: lap limit reached' $N || S=1; grep -qF -- 'accepted limitations' $N || S=1; if git grep -n -i -E 'readiness|review-policy|triage|polic|defer|adoption' -- $F | grep -v -E 'recorded fallback policy|unknown-reading policy'; then S=1; fi; rm -rf ~/Projects/amc-probes/restore-the-review-rule-in-stage-common; exit $S"
status: merged
---

# Restore the review rule in stage-common

## Task

Edit `common/reference/stage-common.md` only: remove every text that lets a finding or note be deferred without the user's own decision on it, and restore the review rule and lap rule from the model, adapted. Never copy the model back whole.

## Context

- The model: `git show f7e6c6cb^:common/reference/stage-common.md` (the file before `f7e6c6cb`, the readiness feature). Find its parts with `grep -n -E '^## |^[0-9]+\. '`, read their ends with `sed -n`. The model's lines below are in that output.
- Adapt, never copy: no rule ids (`RULE-<n>`, "(RULE-16)" is "a change to an approved document"); paths as today (`<deliverable-root>/supporting/…`, not `docs/supporting/…`); keep every later change unrelated to deferral (the `<deliverable-root>` paths, `send_backs`/`review_laps` wording, the candidate-issue five parts). Where the model and `common/CHARTER.md` → `## Review` differ, the charter holds.
- Keep every `##` heading and "Review lap" steps 1 to 8 numbered as now. Codex's texts cite "Approval" and "Changes to approved documents" (`codex/reference/host-codex.md`); Claude's and common's cite the rest. Never name a policy, never use the word "triage", never write `readiness`, `adoption`, `deferral`, `deferred`.
- Do not touch "Review lap"'s first paragraph (`:252-263`) except its lap-3 scope sentence, nor `:265-266`, nor step 1's first sentences, the "recorded fallback policy" and "unknown-reading policy" (`:274-278`): Codex-only review code, phase `reviewer-and-deliverables`. Step 2 (`:290-292`) stays.
- Line numbers are today's, at `ddf51a43`; they were checked and match the plan. Recheck before editing; edit from the bottom up so they hold.
- The severity, to write wherever a note or finding is classed: blocking when it stops the deliverable or its next stage (the next agent unable to act included), breaks a constraint of the spec, or breaks behaviour that worked; any other is minor.
- Step 8 says when the review is done and what `## Outcome` holds: each affected finding id with its fix commit and gate round or later lap, or the user's decision and known-issues line; the laps used and left; the reviewed and fixed commits; `follow-up review: due`, `complete` or `not performed: lap limit reached`. Model `:333-346`.
- Known-issues line: `- YYYY-MM-DD — <issue> — <where> — <why not now> — <worth fixing when> — decision: <path>`, the path a decision record. A candidate issue is fixed within scope or put to the user: fix it, leave it open with a reason, or stop.

Edits, in file order (current lines; model lines in brackets):
1. Preamble `:8-11` ("The readiness steps…"): delete the paragraph. Model `:1-7`, minus the rule ids, is today's `:1-6`.
2. "Setup" step 4 (`:23-39`): delete "or triage" (`:26`) and "and its committed triage" (`:27`). Replace "a saved blocking fix alone does not finish the review while an authorized follow-up remains due" (`:32-33`) with the model's "a saved fix alone does not finish the review while laps remain" (model `:21-33`, step 4).
3. "Subagents" (`:62-66`): `docs/KNOWN-ISSUES.md` only for a task that names the committed decision record it applies; drop "(owner decision or validated policy triage)" for "(the user's decision)" (model `:62-66`).
4. "Pre-review gate":
   - Revisions (`:119-121`): "a fix for a review finding, the minor fix," in place of "a selected blocker fix," (model `:119-121`). `<revision>` (`:170-171`): "draft, fix of lap <k>, minor fix of lap <k>, risk mitigations, user's edits, or resume edit".
   - Recheck's open notes (`:144-146`): "the last round's still open, less any the user accepted" in place of "excluding accepted/deferred notes".
   - Step 5 (`:176-180`): the model's "No blocking note open: the gate passes. Otherwise "Send-back"." Delete the triage, known-issues and `notes:`-reply sentences.
   - "Open notes" (`:182-186`): the model's `:174-179`, adapted: a note stays open until a recheck, or a retry of an incomplete round, says `resolved`, or the user accepts it. Open minor notes never send work back: give them, word for word with their ids, to the next subagent that revises the work (a send-back, a fix for a review finding, the minor fix, risk mitigations) and to its recheck. Any still open are listed in the approval question ("Approval").
   - "Send-back" (`:196-213`): step 1 (`:199-201`), "the selected blocking notes" becomes "the open notes, blocking and minor" (model `:193`), so the builder gets the gate's open minor notes. The rest of "Send-back" stays: it holds no deferral.
4a. "Risk check" step 7 (`:239-245`): in `:241`, "the selected release criteria" becomes "the draft's open minor notes" (model `:234`). Keep the rest of the step.
5. "Review lap" (`:250-339`):
   - First paragraph: replace only "From lap 3, keep the unresolved-blocker/fix scope with necessary affected-boundary evidence." (`:257-258`) with the lap rule's scope: from lap 3, a lap reads only the earlier findings and the fix's diff, with the affected-boundary evidence it needs. The rest of the paragraph stays.
   - `review-admit` paragraph (`:267-273`): admits lap k only when k is that next number and, past `review_laps`, when committed lap k-1 holds the user's answer (a `## User decision` after its `## Open findings`, with text under it, step 6). Delete "the project's adoption record is committed (`session.md` → "Adoption check")," and its "only when". Keep `<check> review` making the same check and "A failed check starts no reviewer and consumes no lap."
   - Step 1 (`:283-284`): "with every standing decision from this subject's lap files (step 4)" (model `:263-280`); drop "committed triage disposition", "with the selected policy and evidence for classification differences".
   - Steps 4 to 8 (`:305-339`): restore from the model's steps 4 to 8 (model `:293-302`, `:303-306`, `:307-314`, `:315-332`, `:333-346`, in that order), adapted as above. Step 4 collects the standing decisions; step 5 sends every open finding, blocking first, with the gate's open minor notes, to a fresh fixer, then the gate, an outcome (step 8), then lap k+1; step 6 asks the user once at the limit; step 7 is the minor fix with a follow-up lap while laps remain; step 8 is the completion and `## Outcome`, committed as `<stage>[ phase <N>]: outcome of lap <k> on <subject>`.
   - Step 6 keeps today's single question about the blockers left (`:316`: accept them as they are, have them fixed with no further review, or allow one more lap), and drops its release-risk sentence (`:317-318`, no incident behind it). Accepted: a known-issues line with a decision record. Fixed with no further review: reported as not re-reviewed in the outcome. One more lap: recorded as now (`:322-324`, "never a reset"; `<host>` → "Review lap" names any further record). Drop the `accepted`/`fixed` triage rows and the "A prose appendix alone" sentence. Keep "A change to the requirement follows the rule on changes to approved documents."
   - After the limit, minor fixes get the checks only and are reported as not re-reviewed; a bookkeeping change causes no lap (model step 7's end).
6. "Approval" (`:341-392`): the approval brief's list (`:358`): "accepted limitations" for "policy-deferred limitations and accepted risks" (model `:470`). The question's two bullets (`:371-377`) become the model's two (model `:484-488`; not the word "readiness"): leads with the laps used of `review_laps` (and any extra lap), and whether the latest fixes were reviewed or only passed the checker; the reviewer's last verdict stays as given; then the minor findings fixed after the last lap, any the user left unfixed, and the minor checker notes still open on the documents approved. Keep the risk-mitigations lines and everything after.
7. "Known issues" (`:491-518`): replace with the model's section (model `:604-639`), adapted: heading without the rule id; `<deliverable-root>/supporting/issue-candidates.md` for `docs/supporting/issue-candidates.md`; "a change to an approved document" for RULE-16; Known-issues line rule above; only a decision of the user adds a line (a finding left unfixed, a change that drops behaviour, a candidate left open); `<check> issues --base main` as the model says; the file created from `<common-root>/templates/known-issues.md` at its first line. Keep the candidate line's retained history. Never a policy record or "provenance of a policy".
8. Last step, after the tests: run `git grep -n -i -E "readiness|review-policy|triage|polic|defer|adoption" -- common/reference/stage-common.md`. Only these lines may remain: the "recorded fallback policy" and "unknown-reading policy" in step 1 (`:275, 277`). Anything else goes in your final message under `unsettled:`.

Keep (do not change): `` `<deliverable-root>/supporting/phase-<N>-spec-change.md` `` (`:469`, ≥1 occurrence), "Changes to approved documents" (`:447-489`), "Approval" and every heading.

## Tests that pin this behaviour

- `common/tests/test_deliverables.py` → `ScopedProcedures` (`:20`): counts `` `<deliverable-root>/supporting/phase-<N>-spec-change.md` `` in `stage-common.md` (≥1). Read only; stays true.
- `common/tests/test_common_layer.py` → `References` and `claude/tests/test_host_layer.py` → `References`: resolve each `` `<file>.md` → "<heading>" `` in this file. Removing `readiness.md` and "Adoption check" references is allowed (they are in rows 2 to 6); no heading of this file is removed. Read only.
- `codex/tests/test_host_layer.py` (`:50`) resolves common's references the same way; "Approval" and "Changes to approved documents" stay. Read only; Codex's suite is not in `test`.
- No test pins the lap-3 scope sentence or any removed wording (searched `common/tests claude/tests tools codex/tests` for `stage-common`, `Review lap`, `readiness.md`, `Pre-review gate`: the only hits are the three above and a docstring at `common/tests/test_amc_check.py:287`).

## New names

none
