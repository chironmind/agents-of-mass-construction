---
type: log
summary: Pre-review gate of phase-7/brief/split-the-claude-host-file-by-when-it-is-read: each round's checker notes, word for word (RULE-11).
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Disposition (orchestrator, 2026-11-29): one blocking note, G1-1, sent back. G1-2 and G1-3 are minor, as the checker tagged them, and are fixed now, not deferred: the owner's standing answer, `docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md`. All three go to a fresh writer as send-back 1. No severity is changed. Orchestrator evidence for G1-1 at HEAD: `claude/reference/host-claude.md:258-259`, inside "An approval with the clear", holds `` `stage-common.md` → "Changes to approved documents" ``; the wave-1 brief (`phase-7/wave-1/split-the-shared-stage-procedures-by-when-they-are-read.md:50`) repoints `:258-259` to `` `stage-documents.md` → "Spec-change proposal" ``; this draft's Context (`:25-26`) lists wave 1's six "Approval" repoints and not `:258-259`. So after wave 1 the section's quoted heading differs from the text at `39f7a348` that the `test` compares it with. The orchestrator did not read the `test`'s qualifier pattern (the reply says it strips only the qualifiers) and did not recheck G1-2 and G1-3. The checker's answers to the writer's three readings are in the reply: all three supported by the plan. The gate's commands passed (`frontmatter`, `caps`; the spec's `doc_checks` is empty). The `read:` line holds every path under the task's `Must read:`.

Checks run: row match, wave-2 collision, `depends_on`/`model`/`effort`, `test` as bash, pinning tests, `## New names`, cited lines, and readings 4a-4c.

- Row match: `wave`, title and `files` match row 4.
- Collision: the other wave-2 brief lists `## New names` as `none` and creates nothing, so there is no collision.
- `depends_on`, `model`, `effort`: all valid.
- `test` shape: the probe folder is `~/Projects/amc-probes/split-the-claude-host-file-by-when-it-is-read/`, outside the worktree and `/tmp`. It is valid bash joined with `&&`, removed last with the exit status kept, and runs the spec's five `checks`. The quoting survives the YAML-to-bash step.
- Pinning tests: `git grep` over `common/tests`, `claude/tests`, `tools` and `codex/tests` finds only `claude/tests/test_host_layer.py` reading the host file. It is in `files`. The Codex test reads its own host file only.
- New names: `## New names` is complete.
- Cited paths: every line range cited in `claude/reference/host-claude.md` and `claude/tests/test_host_layer.py` is at that place in this checkout, which is still at the pre-wave-1 text. Each is also given by heading, test name or quoted text.
- Readings 4a, 4b, 4c: all three are supported by the plan, and none leaves the builder unable to act. The wave-1 brief says `test_host_layer.py` is edited only if its run shows a need. The plan gives the content of the pointer and lead lines. The brief names the approve halves by their opening phrases.

read: ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-7/wave-2/split-the-claude-host-file-by-when-it-is-read.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-7/plan.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/spec.md, ~/Projects/amc/docs/GLOSSARY.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-7/wave-2/remove-the-leftovers-and-older-project-steps-from-the-shared-texts.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md, ~/Projects/amc/AGENTS.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-7/risks.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-7/wave-1/split-the-shared-stage-procedures-by-when-they-are-read.md, ~/Projects/amc/claude/reference/host-claude.md, ~/Projects/amc/claude/tests/test_host_layer.py

notes:
G1-1 [blocking] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-7/wave-2/split-the-claude-host-file-by-when-it-is-read.md:10 — The `test` line fails on a correct build, so the builder cannot pass it without editing the test. Evidence is the code path: `assert n(sec(hs,"An approval with the clear"))==n(sec(o,"An approval with the clear"))`. The `test` runs the equality on `git show 39f7a348:claude/reference/host-claude.md`. Wave 1 changes lines 258-259 of the host file (wave-1 brief, "Repoint to `stage-documents.md`"). The spec-change reference there goes from `` `stage-common.md` → "Changes to approved documents" `` to `` `stage-documents.md` → "Spec-change proposal" ``. The `n()` helper strips only the qualifiers, not the quoted heading, so the old text still says "Changes to approved documents" and the moved text says "Spec-change proposal". The brief's Context lists wave 1's repoints and omits 258-259. Origin: new in this work. The plan's "qualifiers stripped" wording overlooks that this repoint changes the heading. — In the `test`, make the old text's `"Changes to approved documents"` read `"Spec-change proposal"` before comparing, for example `.replace('"Changes to approved documents"','"Spec-change proposal"')` on the 39f7a348 side of that one assertion. Also add 258-259 to the wave-1 repoints listed in Context.

G1-2 [minor] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-7/wave-2/split-the-claude-host-file-by-when-it-is-read.md:40 — The brief does not say whether the "Any other answer" intro and the bullet leads move into HS. The leads are "A `Yes` that keeps context.", "`No, keep planning`. Plan mode stays on, so nothing can be written or committed." and "Plan mode declined or not loaded, or no clear option in the settings." Each approve half depends on its lead, and "no other word changes" gives the builder no way to decide. The `test` checks only three phrases, and two of them ("Approve form: take the run lock", "Approve form, at the spec, plan or briefs stop") also pass on other text. A wrongly split bullet therefore passes the `test`. Evidence: code path in `test`, `all(p in n(hs) for p in [...])`. Origin: new in this work. — Say in the brief which lead words go with each moved half, and check each moved half in full (for example the whole approve half from `git show 39f7a348`) rather than a three-phrase opening.

G1-3 [minor] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-7/wave-2/split-the-claude-host-file-by-when-it-is-read.md:10 — The `test` never checks what the host file keeps after the move. It does not check that the "Approval" section is cut to its pointer line, that "Design" is cut to its pointer, or that Create and Publish are out of "Progress page". It does not check the content of the four pointer lines either. The builder can leave the full "Approval" or "Design" text in the host file, leave the Create and Publish bullets in "Progress page", or write a pointer with the wrong target, and still pass. The tests in `test_host_layer.py` cover only the heading list and the approve form's counts. Evidence: the heading-list assertion plus `"host-claude-stops.md" in hc and "host-claude-intake.md" in hc`. Origin: new in this work. — Add assertions that the host file's "Approval" section does not contain "walkthrough" or the approval-brief sentence, that "Design" has no `## Design` body step "1. The offer", that "Progress page" has no "**Publish**" or "**Create**" bullet, and that the "Approval", "Clear", "Design" and "Progress page" sections each contain the file name of their target.

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 1 of 2, revision: draft
- Disposition (orchestrator, 2026-11-29): pass; G1-1 (blocking), G1-2 and G1-3 are resolved and no new note is raised. The fix writer's own report, kept here: where the plan leaves the "Any other answer" leads open it chose to put "Any other answer:" and the three leads in both files, each approve half with its lead in `host-claude-stops.md` and each clear half with its lead in the host file, which the checker finds consistent with the plan's row 4; it ran the new comparisons against today's host file with stand-ins for the two new files, and every new assertion on what the host file keeps is false today, so each fails before the build; it could not run the equality checks end to end, since the two new files do not exist yet; the brief is 108 lines; its scratch folder under `docs/supporting/temp/` is removed. The gate's commands passed (`frontmatter`, `caps`), and the orchestrator decoded the `test` value with Python's `json.loads` and ran `bash -n -c` on the result: both pass. The writers' stray check for this batch passed.

All three given notes are resolved and I found no new note. I read the diff and the affected-boundary evidence only, and did not rerun anything.

**G1-1 resolved.**
- The `test` now applies `.replace("Changes to approved documents","Spec-change proposal")` to the `39f7a348` side of the "An approval with the clear" assertion.
- Context now lists `:258-259` among wave 1's repoints.
- (i) The base section holds "Changes to approved documents" once, at the spec-change reference in step 3 of "Act on it". Wave 1 pins `:258-259` as the repoint to `` `stage-documents.md` → "Spec-change proposal" `` (its brief line 50). Wave 1's other repoints in that section are only qualifier swaps, which `n()` strips on both sides.

**G1-2 resolved.**
- The brief now names the three leads and "Any other answer:". It pairs each lead with its approve half, and says HC keeps the same leads before its clear halves.
- (ii) The `test` cuts the three halves from `n(o)` and checks each in full against `n(hs)`. Each cut runs from its opening phrase to its closing phrase, one stripped line after the other. `n` strips the `` `session.md` → `` and `` `stage-common.md` → `` qualifiers (and the stage-documents ones) on both sides. So wave 1's repoints cannot make a half differ.
- The `test` also checks that the leads and "Any other answer:" are in both files, and that no approve-half opening is left in HC.
- The plan does not contradict the split. Row 4 only says "the approve halves of `:206-226`" go to HS, and HC keeps "Clear". Leaving the leads in both files is consistent with that.

**G1-3 resolved.** Each new assertion holds on a build that follows the plan.
- (iii) Today's "Clear" holds exactly 3 "Clear form: say exactly: type `/clear`, then `<next command>`." sentences once whitespace is collapsed. They are the three bullets under "Any other answer". The plan keeps all three in HC.
- (iv) "A wave stop and every other question use" is in today's "Approval" (collapsed from a line break). The plan has HC keep it as part of the "Approval" pointer line. "**Available**", "**Open**" and "**Update**" sit in today's "Progress page" at lines 92, 107 and 109. The plan moves only the Publish and Create bullets (`:95-106`) to HI, so HC keeps those three.
- Plan row 4 has the pointers in "Approval" and "Clear" go to HS and the pointers in "Design" and "Progress page" go to HI. So the `host-claude-stops.md` and `host-claude-intake.md` file-name checks fit.
- "walkthrough" must be gone from "Approval": the plan removes it (T21), and the earlier grep also bans it. "approval brief included" and "1. The offer" are in text the plan moves out, so a correct build has neither left in HC.
- `git diff 39f7a348 -- claude/reference/host-claude.md` prints nothing, so this checkout's copy equals the base.

**The changed `test` line.** Decoded, the bash and the inline Python are consistent.
- The quoting is sound. The new `cut`, `h`, `ld`, `a`, `c`, `d` and `g` names do not clash with `n`, `sec`, `hs`, `hi`, `hc` or `o`.
- The new assertions come before the heading-list checks, so all of them are reached.
- `rm -rf "$P"; exit $s` is unchanged, so the probe folder is still removed last with the exit status kept.

pass

## Round 3 (recheck)

- Checked: c17c9f88
- Send-backs: 0 of 2, revision: RULE-16 correction (the failed `test` of the change's gate, build stage)
- Commands (orchestrator, main checkout): `amc_check.py frontmatter` on the brief and `caps` on the deliverable pass; the spec names no `doc_checks`. The correction changes two lines: the `test` line (one `.replace(…)` added to the fourth assertion of its inline python) and the Context bullet "Plan:". The `test` value decodes with `json.loads` and parses with `bash -n`; its inline python, run by the session against the built change at `7e9ffa7b`, exits 0. The writer's stray check passed (only the brief changed).
- The note, T1, is not one of this record's own: it is the failed command of the gate of the change built from this brief (`supporting/gates/phase-7/wave-2/split-the-claude-host-file-by-when-it-is-read.md`). The brief's `test` exited 1 at `7e9ffa7b` on its fourth assertion, which compares the moved "An approval with the clear" section with its text at `39f7a348`. Wave 1 repointed that section's `stage-common.md` → "Approval" reference to `stage-documents.md`; the arrow ends its line, so the test's qualifier pattern does not strip it, and the test mapped back only "Changes to approved documents". The builder reported the cause; the session confirmed it against git before the correction. The correction is committed as `c17c9f88` (`build phase 7: RULE-16 correction: …`). The diff the checker read, from `c08e7660`, also shows the `status: draft` → `status: approved` line of the brief set's approval commit.
- Disposition (orchestrator, 2026-11-29): pass. T1 is resolved for the brief and no new note is raised. No fix builder is needed: the change is as the brief asks. The phase branch is merged into the change's worktree so it holds the corrected brief, and the change's round 1 then runs.

I read the diff and the base and phase-branch text of "An approval with the clear". The correction settles T1.

- **T1 settled:** At `39f7a348`, `stage-common.md` → ends line 27 of that section, and "Approval" starts the next line. The qualifier pattern `q` needs a space after the arrow, so it never stripped this reference. The phase branch names `stage-documents.md` there. The new `.replace("`stage-common.md` →\n","`stage-documents.md` →\n")` maps the base text onto the wrapped phase-branch text. The orchestrator's run of the test against `7e9ffa7b` exited 0, so I did not rerun it.
- **Mapping is no wider than that one reference:** It is applied only to the "An approval with the clear" section of the base file. Within that section, `stage-common.md` appears 5 times. Only the one at the end of a line, before "Approval", matches the new replace string. The other four have a space or a quote after the arrow, or no arrow at all, so `q` already strips them.
- **Assertion still fails if the task is not done:** If `host-claude-stops.md` were missing, or the section were not moved, the read or the equality would fail. A moved section that still said `stage-common.md` there would also fail, because the replacement expects `stage-documents.md`.
- **Context bullet matches the test:** It now says the `test` maps back the quoted heading and the `stage-common.md` qualifier at the end of the line before "Approval" in "An approval with the clear". That is what the test does.

read: diff, 39f7a348:claude/reference/host-claude.md, amc/d0001/phase-7:claude/reference/host-claude.md, amc/d0001/phase-7:common/reference/stage-documents.md (headings)

pass

## Round 4 (recheck)

- Checked: 4f9d18bc
- Send-backs: 0 of 2, revision: RULE-16 correction (G1-1 and G2-1 of the change's gate, build stage)
- Commands (orchestrator, main checkout): `amc_check.py frontmatter` on the brief and `caps` on the deliverable pass (118 of 150 lines); the spec names no `doc_checks`. The diff from `963ce516` adds ten lines to the Context rule for moved text (the exception, with each pointer's old and new text) and changes the `test` line (five `.replace(…)` mappings on the `39f7a348` side of the "Approval" and "An approval with the clear" assertions). The `test` value decodes with `json.loads` and parses with `bash -n`. Its inline python, run by the session: exit 1 on the change as built (`946142c5`), at the "Approval" assertion; exit 0 on a scratch copy of the three host files with the five lines edited as the brief gives them; exit 1 again with any one of the five edits left out. The writer's stray check passed (only the brief changed).
- The notes are those of gate round 2 of the change built from this brief (`supporting/gates/phase-7/wave-2/split-the-claude-host-file-by-when-it-is-read.md` → `## Round 2 (full)`), not this record's own. The correction is committed as `4f9d18bc` (`build phase 7: RULE-16 correction: …`). The plan is untouched; the checker found no contradiction with its row 4.
- Disposition (orchestrator, 2026-11-29): pass. Both notes are resolved for the brief and no new note is raised. A fresh builder now edits the five lines as the brief gives them (send-back 1 of 2 on the change), after the phase branch is merged into the brief's branch; the change's round 3 rechecks that.

I checked the corrected brief against the built HS file, HC "Clear", the plan's row 4 and the base text; the correction settles both notes and I found nothing new. I did not rerun the orchestrator's commands.

- **Old texts.** Each old text in the brief is word for word in `W/claude/reference/host-claude-stops.md` at lines 10, 13, 69, 77 and 79.
- **New pointers.** Each new `"Approve form"` points at a section that holds what its sentence says:
  - Line 13's first pointer: the third bullet of "Approve form" says when the dialog is not available.
  - Line 13's second pointer: the same bullet says how the question is asked instead.
  - Lines 10 and 69: they name the approve form's heading and plan file.
  - Lines 77 and 79: the `Options:`/`Answer:` text and the declining answer are in the closing paragraph "What the session receives".
- **Pointers that stay.** All still find their text in HC "Clear".
  - Line 19: steps 1, 2 and 4.
  - Line 35: the `Deliverable:` check, at HC lines 159-163.
  - Line 74: the `Deliverable:` check.
  - Line 99: the clear form's message.
- **`test` mappings.** All five are exact-phrase replacements: two on "Approval" and three on "An approval with the clear". No mapping is wider than its pointer, and line 74's `("Clear")` stays unmapped.
- **Plan row 4.** The brief does not contradict it. The row says HC "Clear" points to HS → "Approve form", and the correction only retargets HS-internal pointers to a same-file quote.

G1-1 [blocking] resolved
G2-1 [minor] resolved

read: diff, ~/Projects/amc/.git/amc-worktrees/d0001/phase-7-split-the-claude-host-file-by-when-it-is-read/claude/reference/host-claude-stops.md, ~/Projects/amc/.git/amc-worktrees/d0001/phase-7-split-the-claude-host-file-by-when-it-is-read/claude/reference/host-claude.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-7/plan.md

pass
