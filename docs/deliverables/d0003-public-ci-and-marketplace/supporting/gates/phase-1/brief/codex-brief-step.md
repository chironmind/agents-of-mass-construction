---
type: log
summary: Pre-review gate of phase-1/brief/codex-brief-step: each round's checker notes, word for word.
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Commands before the checker: `frontmatter` ok, `caps` ok; the spec has no `doc_checks`; the orchestrator also decoded the `test` value with `json.loads` and parsed it with `bash -n -c`: ok

read: docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-3/codex-brief-step.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-1/plan.md, docs/deliverables/d0003-public-ci-and-marketplace/supporting/decisions/20261206T144315Z-briefs-phase-1-codex-brief-format.md, docs/deliverables/d0003-public-ci-and-marketplace/spec.md, docs/GLOSSARY.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-3/claude-usage-windows-text.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-3/agents-follow-conventions.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-3/intake-resemble-question.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, common/reference/stages/briefs.md, common/tests/test_common_layer.py (lines 10-60)

Checks 1 to 3 and 8 pass. The wave, title and `files` match the plan's row. Nothing created in the wave overlaps. `depends_on` covers plugin-glossary-terms and the wave-1 brief. The test has no `rm`.

notes:
G1-1 [blocking] docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-3/codex-brief-step.md:10 — The last assert in `test`, `'Inputs' in <Inputs section> and 'codex-brief.md' in <Inputs section>`, requires the literal word "Inputs" inside the `## Inputs` section body. That section's text is lines 8-11 of `common/reference/stages/briefs.md`, which do not contain "Inputs". The heading is cut away by the split, and the Task never tells the builder to write that word there. Code path: the first operand of the `and`. A builder following the Task exactly (change 2) fails the test, so the build stalls or is sent back for no reason. Origin: new in this work. — Drop the `'Inputs' in …` operand and keep only `'codex-brief.md' in` the Inputs section. Better, anchor it on the Task's own wording, for example "counts as missing".
G1-2 [minor] docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-3/codex-brief-step.md:10 — Check 6: `test` leaves part of the Task and Context unasserted, so a builder that skips it still passes. Unasserted: "beside the briefs"; `roles.writer`; `phase: <N>`; `effort`; "`files` under `codex/` only"; "approved with the brief set"; "Other projects: no Codex brief"; the host-neutral or offline wording; and "counts as missing" in Inputs. Also `status: draft` is already in the Draft section (line 37 of `briefs.md`), so that assert passes before the change and proves nothing. Origin: new in this work. — Add asserts, on whitespace-collapsed text, for each of the items above. Anchor the `status: draft` assert on the Codex-brief paragraph, for example by splitting `d` at `codex-brief.md` and checking the part after it.
G1-3 [minor] docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-3/codex-brief-step.md:38-40 — Check 9: the user's decision says the gate checks the Codex brief's frontmatter against the Codex edition's model list, and that the brief is approved with the set. The Task has the builder write that sentence into "Draft" only. It does not touch "Review and approval", where step 1 lists the extra checks and step 4 awaits "every brief of the phase". The same lines then say the Codex brief has "no pre-review gate of its own beyond the frontmatter check above". Consequence: the written step names a gate check that no stage step runs, and it reads as contradicting itself. Evidence: code path, `briefs.md` "Review and approval" steps 1 and 4. Origin: new in this work. — Either add to the Task the matching extra check in "Review and approval" step 1 and the approval wording in step 4, or word the paragraph as the decision does without the "no gate of its own" clause. If the first, add those lines to the `test` and keep the brief within the decision's scope.

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 1 of 2, revision: draft
- Commands before the checker: `frontmatter` ok, `caps` ok; the spec has no `doc_checks`; the decoded `test` parses with `bash -n -c` and holds no `rm`; the writers' stray check passed

read: diff, common/reference/stages/briefs.md

notes:
G1-1 [blocking] resolved
G1-2 [minor] resolved
G1-3 [minor] resolved
G2-1 [minor] docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-3/codex-brief-step.md:61 (Changes, item 3) — The Task adds a Codex-brief bullet to step 1's extra checks but leaves "its `wave`, title and `files` match its row" unscoped, so the written step contradicts itself. Evidence: code path, `briefs.md` "Review and approval" step 1 and the new "It is not a row" wording in "Draft". The new bullet gives no subject and no checker inputs for the Codex brief, which has no `phase-<N>/brief/<slug>`. The row check is a bullet of the same list, and step 1 runs the gate on "every brief" with each checker given "its row". Consequence: a gate checker that treats the Codex brief as a brief of the phase finds no row for it and raises a note that can never be settled. The same list then says the Codex brief is checked as a brief and is not a row. The `test` asserts only that "Codex brief", "Codex edition" and "model list" occur in step 1, so it passes without any scoping. Origin: new in this work, in the lines the fix added. Change item 3 so the row check reads "every brief except the Codex brief", and the new bullet says the Codex brief's frontmatter is checked against the Codex edition's model list in place of the row check, by the same gate with the plan's `### Codex brief` as its input. Add an assert for the scoping words to `test`.

## Round 3 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: lap 1 fix
- Commands before the checker: `frontmatter` ok, `caps` ok; the spec has no `doc_checks`; the decoded `test` parses with `bash -n -c` and holds no `rm`; the writers' stray check passed

read: diff, docs/deliverables/d0003-public-ci-and-marketplace/supporting/decisions/20261206T144315Z-briefs-phase-1-codex-brief-format.md

The fix settles G2-1. Item 3 now scopes the row check to "every brief except the Codex brief", with the reason that the Codex brief is not a row and has no `phase-<N>/brief/<slug>` subject. The new bullet checks the Codex brief's frontmatter against the Codex edition's model list "in place of the row check, by the same gate", with the plan's `### Codex brief` as its input. The step-1 assert now requires all of those words, so it fails on a `briefs.md` that lacks the scoping. I did not run the `test`.

The scoping stays within the user's decision. The decision's option says the gate checks the frontmatter against the Codex edition's model list, and approval comes with the set. The fix adds no new stage or gate.

I raised no new note on the changed lines.

pass

## Round 4 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: user's edits
- Commands before the checker: `frontmatter` and `caps` ok; the spec has no `doc_checks`. The edit is the change approved by user in decision record `supporting/decisions/20261206T203459Z-build-phase-1-codex-brief-gate-subject.md` (commit df154b7).

The diff makes exactly the approved change and nothing else of substance. Item 3 now says "since the Codex brief is not a row; its gate subject is `phase-<N>/brief/codex-brief`" and no longer says the Codex brief has no `phase-<N>/brief/<slug>` subject. The only other changed line is frontmatter `status: draft` to `status: approved`, which is the approval itself; the test command does not check `status`, so I raised no note on it. Item 3 still reads whole. All the phrases it tells the writer to write are still present: "every brief except the Codex brief", "Codex brief", "Codex edition", "model list", "in place of the row check", "by the same gate" and "### Codex brief". The test's step-1 assertions on `## Review and approval` therefore still hold. I did not rerun the test.

read: diff, docs/deliverables/d0003-public-ci-and-marketplace/phase-1/wave-3/codex-brief-step.md (grep of its subject lines only)

pass
