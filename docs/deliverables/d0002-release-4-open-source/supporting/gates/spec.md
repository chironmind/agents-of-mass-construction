---
type: log
summary: Pre-review gate of spec: each round's checker notes, word for word.
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft

read: ~/Projects/amc/docs/deliverables/d0002-release-4-open-source/spec.md, ~/Projects/amc/docs/GLOSSARY.md, ~/Projects/amc-release/common/templates/spec.md, ~/Projects/amc/docs/deliverables/d0002-release-4-open-source/supporting/intake.md, ~/Projects/amc/docs/PROPOSALS.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md

notes:
G1-1 [minor] ~/Projects/amc/docs/deliverables/d0002-release-4-open-source/spec.md:53 — Lines 53-56 cite four other documents by line number (`claude/AGENTS.md:244`, `claude/scripts/amc_host.py:48`, `claude/tests/test_host_layer.py:257`, `claude/tests/test_usage.py:457`). The line numbers go stale once phase personal-data edits those files, and for `claude/AGENTS.md` the section heading is available. Evidence: code path, the spec text itself. Origin: new in this work. — Cite `claude/AGENTS.md` by its section heading. For the code and test files, name the file and the symbol or test that holds the name instead of a line number.
G1-2 [minor] ~/Projects/amc/docs/deliverables/d0002-release-4-open-source/spec.md:6 — The `checks` list has neither the leak check nor the Codex suite. The Checks section (lines 89-92) says the leak check "joins these on every brief and merge" and the Codex suite runs before each merge question. The writer was told `checks` covers what CI runs, and intake Q10 has CI run the Codex suite. The leak check is not an exact command because phase personal-data creates it, and the spec never says where its command gets added to `checks`. The gate reads `checks` from the frontmatter, so it would not run the leak check after phase 1. That conflicts with intake Q15 and with the Goals line "run in the checks and in CI". Evidence: code path, the frontmatter against intake Q10 and Q15. Origin: new in this work. — Say that phase personal-data's closeout adds the leak check command to `checks` as a small correction under RULE-16. Say too whether the Codex suite belongs in `checks`, or why it stays out.
G1-3 [minor] ~/Projects/amc/docs/deliverables/d0002-release-4-open-source/spec.md:69 — The constraint "`claude plugin validate` counts a README at the repository root for a plugin in a sub-folder" has no intake question behind it and no citation. It is a factual claim about tool behaviour that the brief writers would rely on when placing the README. Evidence: unverified, because intake has no such statement. Origin: new in this work. — Cite where it was checked, or drop it or mark it as a spec-time check.
G1-4 [minor] ~/Projects/amc/docs/deliverables/d0002-release-4-open-source/spec.md:71 — Constraint line 71 and decision lines 119-121 (Q12) require outside PRs to pass "CI and CodeQL". No phase, goal or by-hand step produces CodeQL. The CI workflow in phase open-source-files runs only the suites, the backlog check, the validation and the leak check (lines 77-79). The by-hand GitHub steps may enable it, but the spec does not say so. If nobody enables it, the required check never reports and outside PRs cannot merge. Evidence: unverified. Origin: new in this work. — State whether CodeQL is enabled by hand in the GitHub steps (a non-goal here) or is a workflow in this deliverable's CI.
G1-5 [minor] ~/Projects/amc/docs/deliverables/d0002-release-4-open-source/spec.md:33 — The non-goal and decision (lines 111-112) place the directory-readiness deliverable at "roadmap item 2, priority Next" (intake Q16). No goal or phase records that roadmap entry or the backlog entry that intake Q7 asked for, so the next agent cannot tell who writes it or when. Evidence: unverified, because I did not read the roadmap or backlog. Origin: new in this work. — Say that the roadmap and backlog entries are already recorded, by path. Otherwise add them to a phase's deliverables.

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: risk mitigations

read: diff, docs/deliverables/d0002-release-4-open-source/risks.md (lines 48-84), claude/AGENTS.md (cited lines), claude/scripts/amc_host.py (lines 46-52), claude/tests/test_host_layer.py (cited lines), claude/tests/test_usage.py (cited line), docs/BACKLOG.md (B116), docs/ROADMAP.md (item 2)

Each given note is settled below, and I raised no new note.

- G1-1: resolved. The four citations now use a section heading, a symbol or a test name instead of line numbers. The cited places exist:
  - `claude/AGENTS.md` has `## Verified tool facts`, and the bullet "The progress page in auto mode." is in it.
  - The comment sits above `LEARN_AFTER` in `claude/scripts/amc_host.py`.
  - `SmallItems.test_each_phase_line_shows_its_plan_summary` exists in `claude/tests/test_host_layer.py`.
  - `BudgetCommand` exists in `claude/tests/test_usage.py`.
- G1-2: resolved. The leak check's closeout adds its command to `checks` as a small correction under RULE-16, and the Codex suite stays out of `checks` with a stated reason.
- G1-3: resolved. The claim now names the command and the Claude Code version it was checked on (2.1.333, at spec time). It also names the `README_MISSING` and `LICENSE_MISSING` fixes as the evidence. I did not rerun the command.
- G1-4: resolved. The spec now says plainly that how CodeQL runs is open, because no intake answer settles it. That is an honest record of the gap, but nothing in the spec says who decides or when. Whoever writes the plan or the briefs must settle it before the CI workflow brief.
- G1-5: resolved. The non-goal now cites `docs/ROADMAP.md` item 2 and `docs/BACKLOG.md` → `## B116 · Both plugins ready for the marketplace`. Both exist, and B116 is priority Next with intake Q7 and Q16 as its source.

I also checked the risk report's mitigations against the diff.
- Section 4:
  - The workflow installs `claude` and `codex` at pinned versions: 2.1.333 and 0.172.0.
  - The spec says the leak check's run-time folder-name matching is case-sensitive, so the plain-English folder name is handled by a rule.
  - It leaves the exemption mechanism open, because an exempt list in code would commit a project name against intake Q11.
  - The mitigation said "owner-approved list of exempt words held in the check's code". The spec does not adopt that part, which is consistent with Q11. It adds no unsupported decision.
- Section 5: the phase splits its briefs by area, a script rewrites the records, and a link check is part of each rewrite brief's tests. This matches the mitigation.

pass

## Round 3 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: fix of lap 1

L1-1 [blocking] resolved. The owner chose the private list (decision record `20261201T232058Z-spec-leak-check-private-list.md`). The spec now states a deterministic rule in `spec.md` → Constraints:
- The names matched are every `~/Projects` folder except `amc`, `amc-release`, `amc-probes` and the never-flag words, plus every always-flag short name.
- Matching is case-sensitive and whole-word.
- The spec gives synthetic acceptance examples for both cases: `Lantern`, `example-forge` and `EXF`.
- No private name is committed.
- The spec leaves the private list's path, format and absent-file behaviour to the plan, "with a test".
- The never-flag word is never flagged even in a reference to that project. The owner's answer covers this; the spec says it openly.

L1-2 [blocking] resolved. The owner chose "Own area, then whole" (decision record `20261201T232219Z-spec-leak-check-start.md`). The spec applies it in three places that agree with each other: the personal-data phase, the Checks section and the decisions list:
- Each cleanup brief's test runs the leak check on its own files.
- The phase's last brief runs it on the whole repo.
- The command joins `checks` at that phase's end, for phase open-source-files and after.
- Phase personal-data's closeout adds the command, under RULE-16.

L1-3 [blocking] resolved. The owner chose "Drop CodeQL" (decision record `20261201T232241Z-spec-codeql-dropped.md`). The branch-rules line now requires CI only plus the code-owner approval, and says it supersedes intake Q12's CodeQL requirement. A grep of the whole spec finds no other CodeQL requirement; the one remaining match is that supersession line (spec line 178).

Added constraint (not a finding): it is scoped as the owner worded it, as "This deliverable runs with the Claude edition, so none of its briefs lists a file under `codex/` (it may be read); any matching Codex change is Codex's own plan. This holds until one plan can give Codex its own briefs (backlog B61)". It cites AGENTS.md → "One plan per vendor, for now" and agrees with the decision record and AGENTS.md lines 62-73. It is stated in both Constraints and the decisions list, with no contradiction.

Other-project names: the spec and the new glossary entry name no other project of the owner's and no word from the private list. The only names in the diff are the synthetic `Lantern`, `example-forge`, `EXF` and `EXFIL`. The cited decision-record paths contain no such names. The glossary entry's "private list" is consistent with the spec's use.

No new notes.

pass

## Round 4 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: user's edits
- The checker's reply named three of the owner's folders; the session wrote each as `[project]` below.

The change does what the owner's answer asks. I raise one new minor note: an acceptance example is missing for the "before a `/`" half of the rule.

- **Matches the answer:** the answer was "Catch it in path form". Its option text says never-flag words are still flagged as a path segment (`Projects/[project]`, `[project]/…`), the plain word in prose stays, and the check is deterministic with a synthetic test. Spec lines 70-73 and 178-180 say that. They add no new decision. The wording "directly after a `/` or directly before a `/`" restates "Projects/<word>, <word>/…".
- **Deterministic:** the rule is a whole-word, case-sensitive match adjacent to a `/`. It uses no judgement and no reading of context.
- **Resolves C1 for path-form references:** a real `Projects/<word>` or `<word>/…` line is now flagged. The plain word in prose stays unflagged, as C1 requires.
- **Agrees with the rest of the spec:**
  - Line 69 now says "in prose", which drops the old "or in a reference to that project" clause. That clause would have contradicted the new rule.
  - The `ChironMind` exemption (line 65) is a separate rule, not one of the private list's never-flag words, so the path rule does not apply to it.
  - The Constraints bullet at lines 178-180 matches the Decisions text at lines 70-73.
- **Privacy:**
  - The spec uses only the synthetic names `Lantern`, `example-forge` and `EXF`.
  - A grep found no `[project]`, `[project]` or `[project]` in the spec.
  - The only other-project mention is the decision record's path in a citation, and that record is not the spec.

notes:
G4-1 [minor] ~/docs/deliverables/d0002-release-4-open-source/spec.md:80 — The rule flags a word "directly after a `/` or directly before a `/`". The only path example is `notes in Projects/Lantern`, which covers the after-`/` case. An implementation that checks only the after-`/` case would pass every acceptance example, so the before-`/` case (`<word>/…`) has no example that fails without it. Evidence: code path, from the spec text alone; origin: new in this work. — Add a flagged example for the before-`/` case on the synthetic folder, such as `see Lantern/notes`.

## Round 5 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: minor fix of lap 2

G4-1 [minor] resolved. The diff adds `see Lantern/notes` to the flagged examples, labelled "after and before a `/`". An implementation that checks only the after-`/` case now fails that example. The change is at docs/deliverables/d0002-release-4-open-source/spec.md:80.

L2-1 [minor] resolved. The same added example covers the before-slash case. The diff also says the acceptance examples are "each a case in the leak check's tests", so the examples must appear in the leak-check tests. That gives the coverage requirement L2-1 asked for.

No new note. The other changed lines are only that rewording of the acceptance-examples lead-in.

pass

## Round 6 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: user's edits
- Commands before the checker: `frontmatter` ok, `caps` ok; the spec has no `doc_checks`. The diff given is `git diff HEAD` (this revision, uncommitted), with the decision record `supporting/decisions/20261202T092856Z-briefs-phase-1-name-matching-ignores-case.md`.

The diff makes exactly the stated change and nothing else, so I found no new notes.

- **Spec change:** only the `## Constraints` leak-check lines changed. The name rule and the path-segment rule now say they ignore case, and the `exf` example moved from "stay, not flagged" to "flagged (always-flag short name, case ignored)". No goal, non-goal or phase changed, `docs/GLOSSARY.md` is unchanged, and the diff adds no personal data.
- **Acceptance examples:**
  - Not flagged: `Lantern notes go to the backlog.` and `the Lantern section of the charter` (never-flag word in prose), `example-forged` and `EXFIL` (not whole words).
  - Flagged: `example-forge's tests`, `the EXF report`, `exf`, `notes in Projects/Lantern` and `see Lantern/notes`.
  - Ignoring case, none of the not-flagged examples would be flagged and none of the flagged ones would drop out.
- **Plan and brief 1:** both agree with the spec.
  - The plan now says "matched ignoring case, as a whole word" and adds a test requirement for a lower-case project name flagged.
  - Brief 1 uses `re.IGNORECASE`, moves `exf` to flagged, and adds two cases. `EXAMPLE-Forge` is flagged as `project-name`. `LANTERN notes go to the backlog.` is not flagged as a never-flag word in prose.
  - The plan's brief 8 text on the test rename now gives the whole-word reason (the `_` joining the short name in the `def` line) instead of the old case-sensitive one. That follows from the change.
  - A grep of the three files for "case-sensitiv" and "case differs" finds nothing left.
- **Decision record:** it matches. The user chose "Ignore case + list (Recommended)".

read: diff, ~/Projects/amc/docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261202T092856Z-briefs-phase-1-name-matching-ignores-case.md

pass

## Round 7 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: small correction (merge stage of phase 1: the leak check joins `checks`, commit 6ebd5ffb)
- Commands before the checker: `frontmatter` ok, `caps` ok; the spec has no `doc_checks`. The diff given is `git diff 06f977eb -- docs/deliverables/d0002-release-4-open-source/spec.md docs/GLOSSARY.md`.

read: diff, docs/deliverables/d0002-release-4-open-source/phase-1/plan.md lines 250-258

Checked against the diff and plan.md lines 250-258:
- Frontmatter `checks` keeps the five earlier commands. The only change is the added `python3 tools/leak_check.py`, which matches the command in plan.md line 253.
- The new `## Checks` bullet is true. The reworded bullet moves the verbs to the past tense ("was not", "ran", "joined", "gave", "added") and keeps the decision-record path and the RULE-16 small-correction wording.
- No goal, non-goal or phase text changed, and `docs/GLOSSARY.md` is not in the diff.
- The diff adds no personal data: no home path, user name, email or other project's name.

pass

## Round 8 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: change approved by user (merge stage of phase 2: candidate C19, phase leak-check-rework's grep script never passes an untracked path silently; decision `supporting/decisions/20261203T122223Z-merge-phase-2-candidate-c19-phase-3-covers-untracked-paths.md`)
- Commands before the checker: `frontmatter` ok, `caps` ok; the spec has no `doc_checks`. The diff given is `git diff cd14d324 -- docs/deliverables/d0002-release-4-open-source/spec.md`.

read: diff, ./docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261203T122223Z-merge-phase-2-candidate-c19-phase-3-covers-untracked-paths.md

1. The added words are "it never passes silently on a path git does not track: it fails or says so in its output". They match the user's approved line word for word. They sit in the sub-bullet "the grep script's design, beyond the prototype". They cite the decision record by its repo-relative path.
2. Nothing else changed in meaning. The only other change is the line "the tracked path check is part of the brief that adds the script;", which was re-wrapped onto a new line after the insertion. Its words are unchanged. The diff has a single hunk at lines 147-150, so no goal, non-goal, phase text or frontmatter changed.
3. The added lines contain no home path, user name, email or other project's name.
4. `wc -l` gives 359 lines, within the cap of 401.

No notes.

pass

## Round 9 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: small correction at the merge stage of phase 3 (candidate C28: the `hand-in` and `leak check` entries of `docs/GLOSSARY.md` describe the merged state; decision `supporting/decisions/20261205T114724Z-merge-phase-3-candidate-c28-glossary-wording.md`)
- Commands before the checker: `frontmatter` ok, `caps` ok; the spec has no `doc_checks`. The diff given is `git diff 772aebcf -- docs/GLOSSARY.md`.

read: diff, tools/leak-check.sh (header via sed), common/reference/stage-common.md (lines 82-110), git ls-files tools/ output

1. Meaning kept: pass. In both rows every citation (stage-common `## Hand-in`, C18 plan section, decision record names, spec `## Constraints`, B117, intake Q11, both decision records) is kept. Only the "until/that phase" sentences were rewritten. The diff touches only lines 22 and 27. Each is still one table row, and the table is intact.
2. Current state: pass. `common/reference/stage-common.md` → `## Hand-in` gives repo-relative paths for files in the project, `~/…` for files under the home folder, `../…` for others, and never an absolute path. `git ls-files tools/` lists `tools/leak-check.sh` and not `tools/leak_check.py`. The script header describes the same grep check. The old state is kept as history ("before d0002's phase leak-check-rework it gave absolute paths"; "it replaced `python3 tools/leak_check.py` in d0002's phase leak-check-rework").
3. Privacy: pass. The changed lines hold no absolute home path, user name, email or other project folder name. They use only `~/…` and `../…` as forms.
4. Scope: pass. Only the `hand-in` and `leak check` entries changed, which matches the user's decision to reword both to describe the merged state.

No notes.

pass
