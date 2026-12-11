---
type: log
summary: "Pre-review gate of phase-3/plan: each round's checker notes, word for word."
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft

read: docs/deliverables/d0003-public-ci-and-marketplace/phase-3/plan.md, docs/GLOSSARY.md, docs/deliverables/d0003-public-ci-and-marketplace/spec.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-2/closeout.md, docs/BACKLOG.md (the two ranges), docs/deliverables/d0003-public-ci-and-marketplace/supporting/intake.md (the two ranges), docs/deliverables/d0003-public-ci-and-marketplace/risks.md (the two sections), docs/PROPOSALS.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md, diff

Two more files I read were not on the "Must read" list: docs/deliverables/d0003-public-ci-and-marketplace/phase-2/plan.md (the table and `### Codex brief`) and docs/deliverables/d0003-public-ci-and-marketplace/phase-2/codex-brief.md (frontmatter only). I read the second only to compare the table format and the Codex brief shape.

I also ran `git grep`, `git ls-files` and short reads of `.github/workflows/ci.yml`, `claude/AGENTS.md`, the Claude and common test files and `claude plugin validate --help`. These confirmed the CI pins (claude-code 2.1.333, codex 0.172.0), `claude --version` 2.1.337, no tracked symlink or submodule, the `../common` locations the plan lists, and that no test reads `ci.yml`.

The glossary addition "release script" is a new row, not a change to an existing entry. The plan is 233 lines, under the 300 cap, and has no `## User interface` section. The wave and file-sharing checks pass.

notes:
N1-1 [minor] plan.md, `## Briefs` table, Title column — the titles are spaced phrases ("plugin manifest and readme", "marketplace file", "release script", "install route texts", "risk questions and ci pin", "tool facts re check"); the stage requires kebab-case, and phase 2's table uses `reviewer-wording` style — Retitle as `plugin-manifest-readme`, `marketplace-file`, `release-script`, `install-route-texts`, `risk-questions-ci-pin`, `tool-facts-recheck`.
N1-2 [minor] plan.md, `### The release re-check`, row 6 — step 3's simplifications go to `docs/PROPOSALS.md`, but `docs/GLOSSARY.md` → "backlog" says ideas go in `docs/BACKLOG.md`, and the charter's RULE-25 says the plugin's own ideas are its repository's backlog entries. `claude/AGENTS.md` → "At each new Claude Code or Codex release" step 3 says only "Plan those changes". Code path: RULE-25; `claude/PROPOSALS.md` is a pointer to the backlog. The row also lists `docs/PROPOSALS.md` and no backlog file — Send them to `docs/BACKLOG.md` as entries (add the file to row 6, run `python3 tools/backlog.py check`), or record the owner's reason for using `docs/PROPOSALS.md`.
N1-3 [minor] plan.md, `### The release re-check`, row 5, and `### The package and its branch` ("No script check: no incident yet") — row 5 adds a `RisksReport` test that ties `risk-questions.md` `claude_code` to CI's pin. That is a new guard with no incident named, and it sits beside the plan's own "no incident yet" stance on version checks. The spec asks only for the bump. Code path: RULE-23 and the stage's guard rule — Drop the test, or name the incident it answers.
N1-4 [minor] plan.md, `### The package and its branch`, last bullet — it cites "`host-marketplace.md` → 'Release a new version', read 2026-12-07" for "versions reach users only when `version` changes". No such file is tracked here (`git grep` finds nothing) and no URL is given. Row 4's `AGENTS.md` text relies on the claim, and a builder cannot look it up — Give the docs URL and heading, as lookup 1 does for the marketplace reference.

C7 (setup writes the absolute plugin root, wrong for a marketplace install): the plan does not settle it. Decision 3 and row 4 reword the `--plugin-dir` restart texts and the `project-claude.md` load line, but rows 1-6 leave setup's substitution (`common/reference/session.md` Setup step 5) unchanged. The candidate is real: `claude/templates/project-claude.md` and `claude/reference/host-claude-stops.md` carry `<plugin-root>` as an absolute path. Scope: the spec's marketplace phase covers the package, the marketplace file, validation and the re-check, and names no setup change. So it is outside phase 3 as worded. It needs a backlog entry or a spec change, and the owner's choice at the plan stop; the plan should say which.

C8 (CI's Codex pin is 0.172.0, local is 0.174.0): the plan settles it. `### Not in this phase` says the spec names only Claude Code's pin, and `### The release re-check` says Codex's pin is "not named there". It is outside phase 3: the spec's only bump is Claude Code's. Row 5 records `codex: 0.174.0` in `risk-questions.md` while CI stays on 0.172.0, which is a stated, accepted gap.

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: user's edits

read: the diff (git diff 8c3d8e7 for phase-3/plan.md and docs/GLOSSARY.md), docs/deliverables/d0003-public-ci-and-marketplace/phase-3/plan.md (line count only), the six decision records you named, AGENTS.md, claude/AGENTS.md, common/CHARTER.md, docs/GLOSSARY.md, common/reference/session.md, claude/reference/host-claude.md, claude/templates/project-claude.md, claude/templates/project-agents.md, .github/workflows/ci.yml, claude/tests/test_host_layer.py, common/tests/test_common_layer.py, codex/tests/test_host_layer.py (all three via git grep), docs/PROPOSALS.md (ls only)
N1-1 resolved
N1-2 open — the writer's reason comes from the maintainer's guide, `AGENTS.md` → "What a run notes" (a writer's idea goes to `docs/PROPOSALS.md`). It is not a recorded answer of the owner, so the note's second option is not met. The first option is not taken either: the row still has no `docs/BACKLOG.md`. The conflict with the glossary's "backlog" (ideas go in `docs/BACKLOG.md`) and RULE-25 is still there. Send them to `docs/BACKLOG.md` (add the file to row 6, run `python3 tools/backlog.py check`), or put the question to the owner and record the answer.
N1-3 resolved
N1-4 resolved — lookup 6 gives the `publish.md` URL and its headings.
O2-1 open — row 6 still says "each dated heading gains `Re-checked <date> …`", and "`test_the_tool_facts_name_the_reviewer` follows the headings". The section has none, only paragraphs starting `Checked <date> with …` (claude/AGENTS.md lines 85-276). Say what the brief changes in terms of those `Checked …` lines.
Checks on the five decisions:
- Decision 1 (icon): applied faithfully. It copies the PNG byte for byte, confirms the sha256, and sets `--strict` exit 0 and no findings. The size, path and hash match the record.
- Decision 2 (tool facts): applied faithfully.
- Decision 3 (install texts): applied faithfully. The four texts are all in row 4's files.
- Decision 4 (C7): applied as a text-only fix. It matches the record's first option (texts stop naming the versioned folder). Every existing test that pins the behaviour is untouched by it: `claude/tests/test_host_layer.py` and `common/tests/test_common_layer.py` do not pin step 5's words or `project-claude.md`. `codex/tests/test_host_layer.py` needs only the "Project files" heading, which stays.
- Decision 5 (C8): applied. The CI pin is bumped to 0.174.0 and the Claude Code pin to 2.1.337; `ci.yml` today has 2.1.333 and 0.172.0.
Standing checks: the plan is 276 lines, under the cap of 300. No absolute home path, user name or email appears. Briefs in one wave share no file. The plan assigns no work to the session.
no new notes

## Round 3 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: risk mitigations
- Redacted: the checker quoted this machine's user name and host name in N3-1; they are written here as `user@host` (the repo is public). The rest is word for word.

read: docs/deliverables/d0003-public-ci-and-marketplace/phase-3/plan.md (diff and surrounding sections), docs/deliverables/d0003-public-ci-and-marketplace/supporting/decisions/20261207T140002Z-plan-phase-3-gate-note-n1-2-ideas-route.md, claude/AGENTS.md (grep of Checked lines and headings), claude/tests/test_host_layer.py (test_the_tool_facts_name_the_reviewer), git diff 73c04b8 -- plan.md docs/GLOSSARY.md

N1-2 resolved — the owner's recorded answer is "Proposals list (Recommended)". Decision 6 records it, row 6 cites it, and `docs/PROPOSALS.md` is in brief 3's files.
O2-1 resolved — row 6 now speaks of the `Checked <date> with …` paragraph lines. I counted 12 `Checked` lines before 2026-12-07, and the "lines 85-268" range fits. The test slice `Checked 2026-11-01` to `Checked 2026-11-02` is unaffected by the added `Re-checked` lines, because the capital "C" does not match "Re-checked".

Mitigation applied faithfully: the tests set the identity in the bare clone, one run has an empty `HOME` and `GIT_CONFIG_GLOBAL=/dev/null`, and the script exits non-zero with git's message. Lookup 8 holds on this machine. I probed in `docs/supporting/temp/` with git 2.43.0 and empty `HOME`, `GIT_CONFIG_GLOBAL=/dev/null` and `LC_ALL=C`. `commit-tree` in a bare clone without identity exits 128 with `*** Please tell me who you are.`. The v2.56.1 string is unverified (I could not check it).
The plan is 296 lines, under the cap. Brief 3's files hold the test that pins the section. I found no absolute path, user name or non-noreply email.

N3-1 [minor] plan.md lookup 8 and the row 3 tests — the "bare clone without identity exits non-zero" test depends on git failing to auto-detect an identity. Git builds one from the passwd name and an FQDN hostname. On a runner where both resolve, `commit-tree` succeeds, the test fails, and the "missing identity" claim holds only in the environment checked. Evidence: code path in git's `ident.c`. Here the failure came from `user@host.(none)`, a bogus hostname; unverified for CI. Change: have that test also set `user.useConfigOnly=true` in the clone, which git 2.43.0 and 2.56.1 should handle alike (unverified). Then assert only a non-zero exit, no new ref and a non-empty stderr. The `Please tell me who you are` string would no longer appear, because the message differs under `useConfigOnly`.

## Round 4 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: minor fix of round 3

read: diff, docs/deliverables/d0003-public-ci-and-marketplace/phase-3/plan.md (line count only)
N3-1 resolved — the writer's departure meets the note's intent. Probed on git 2.43.0 with HOME empty, GIT_CONFIG_GLOBAL=/dev/null, LC_ALL=C and GIT_CONFIG_NOSYSTEM=1: with user.useConfigOnly=true and no identity, commit-tree exits 128 and stderr has both `Please tell me who you are` and `fatal: no email was given and auto-detection is disabled`. With repo-local identity it exits 0. Asserting `auto-detection is disabled` is stricter than the note's non-empty stderr, and it fails before the script exists, because Python's "can't open file" error lacks it. I did not check git 2.56.1 (it is not installed here); the plan cites `ident.c` and `config/user.adoc` for it.
C10 fixed — GIT_CONFIG_NOSYSTEM=1 is now in the environment of every script run in the row's tests, and lookup 8 records the system-identity probe (exit 0, then 128 with NOSYSTEM). I did not re-run the GIT_CONFIG_SYSTEM probe.
Standing checks: the plan is 300 lines, at the cap. I found no absolute home path, user name, host name or non-noreply email in the diff. The tests use no behaviour that differs between 2.43.0 and 2.56.1 on my reading.
no new notes
Scratch folder removed.

## Round 5 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: fix of lap 1

read: docs/deliverables/d0003-public-ci-and-marketplace/phase-3/plan.md (the diff and its context), docs/deliverables/d0003-public-ci-and-marketplace/supporting/decisions/20261207T134515Z-plan-phase-3-tool-facts.md, claude/AGENTS.md (the `Checked` lines and the start of two blocks), diff
L1-1 resolved. The skip is now a legal outcome. Each of the 12 blocks ends in `Re-checked …` or `Not re-checked at 2.1.337: <reason>`, and the test accepts either. I did not open `risks.md` or `test_host_layer.py`, so that reasoning rests on the plan's own text.
Addition (a fact skipped in a re-checked block takes the mark): consistent with decision 2 and the owner's "keep their dates, marked needs the owner's session". It extends the mark from whole blocks to single facts and the plan names no test for it. That is a minor gap, not a change the owner did not ask for.
N5-1 [minor] plan.md:204-211 — Placement conflict. The test asserts "the next non-blank line after each of the 12" `Checked` lines starts with the mark. In `claude/AGENTS.md` each `Checked` line heads a block, and its bullets follow it (lines 85-92 and 105-110 show this). Some `Checked` lines wrap onto a second line, for example 141-142. The mark "followed by" a block would then fall after the bullets, where the test cannot find it. A mark placed right after the `Checked` line would split a wrapped line. A builder cannot satisfy both — evidence: code path in the AGENTS.md layout. Fix: say where the mark goes, for example "on its own line directly after the `Checked` line's paragraph", and have the test look there.
Standing checks: the plan is exactly 300 lines, at the cap. The test fails before the build, since no mark exists yet. The plan assigns no work to the session. I found no home path, user name or non-noreply email in the diff. The decision 2 wording is still faithful to the owner's answer.

## Round 6 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: minor fix of round 5

read: diff, claude/AGENTS.md (lines 83-280), claude/tests/test_host_layer.py (test_the_tool_facts_name_the_reviewer), docs/deliverables/d0003-public-ci-and-marketplace/phase-3/plan.md (grep only, for line count and privacy)
N5-1 resolved. In `claude/AGENTS.md`, each of the 12 `Checked` paragraphs, wrapped ones included, is followed by a blank line and then a `- ` bullet. So the first line after the first blank past each `Checked` line is a bullet today and the new test fails before the build. After the build, with the mark paragraph there, the rule and the test agree for all 12. The existing test flattens whitespace and takes `Plugin agents load as` up to the next " - "; the new mark paragraph sits before the first bullet and doesn't touch that slice, so it still holds.
no new notes. plan.md is exactly 300 lines, at the cap. The only `@` hits are npm package pins and `owner/repo[@ref]`. No home path, user name, host name or non-noreply email.

## Round 7 (recheck)

- Checked: ea7e18f (the plan change, committed before this round)
- Send-backs: 0 of 2, revision: the user's change of 2026-12-07 during the briefs stage (decision 20261207T152427Z-briefs-phase-3-codex-root-marketplace-file.md)
- Commands before the checker: `frontmatter` ok; `caps` ok (300 lines, at the cap)
- Diff: `git diff ea7e18f~1 ea7e18f -- docs/deliverables/d0003-public-ci-and-marketplace/phase-3/plan.md`; notes given: none (the user's decision)

Recheck, round 7: the change is applied as decided, and no new note.

1. Codex brief files: applied. Line 247-249 now reads "files under `codex/` plus the one repo-root file `.agents/plugins/marketplace.json`, which Codex creates", and cites the decision record by path. "Claude edits nothing in `codex/`" is kept.
2. "Missing" bullet: applied. It calls "the marketplace (that root file)" and says `codex plugin marketplace add` clones the default branch, reads only its root, in the order `.agents/plugins/{marketplace,api_marketplace}.json`, then `{.claude-plugin,.cursor-plugin}/marketplace.json`, never `codex/`. That matches the record's facts. The record itself names only `.agents/plugins/marketplace.json` first and `.claude-plugin/marketplace.json` as the fallback. The fuller order is as supplied in the task.
3. Scope: the diff touches only lines 244-272, inside `### Codex brief`. The diff stat shows only this file. `status` is not in the diff, so it is unchanged.
4. Requirements kept, old against new:
   - Directory look-up: kept, reworded to "checks read-only ... or records none".
   - "Project files" match (C7, row 4): kept unchanged.
   - "Not Codex's" list: `claude-package`, root `.claude-plugin/marketplace.json` and `tools/release_package.py` all kept.
   - Root `AGENTS.md` and `README.md` wording goes to the maintainer: kept.
   - Branch, script and source left to Codex: kept as "Where and how the package is built at release is Codex's to settle". The branch of its own (never `claude-package`) is kept.
   - Breakage line: kept, with "no Codex test reads row 5's common file" and the `session.md` heading kept (lookup 5).
5. `codex/` across the plan:
   - Lines 78, 82 and 163-164 concern common files and the release script, so they don't conflict.
   - Line 249 ("Claude edits nothing in `codex/`") is consistent.
   - I found no other statement of "codex only" scope in the plan that contradicts the root file.

pass

## Round 8 (recheck)

- Checked: 9219485
- Send-backs: 0 of 2, revision: user's edits
- Commands before the checker: `frontmatter` ok; `caps` ok
- Diff: `git diff 9219485^ 9219485 -- docs/deliverables/d0003-public-ci-and-marketplace/phase-3/plan.md`; notes given: none; evidence: the decision record `20261207T154136Z-build-phase-3-icon-lossless-reencode.md` and the brief `plugin-manifest-readme`'s icon item

The diff matches the user's decision and the brief, so I raise no new note.

- **Decision:** the plan now re-encodes the PNG losslessly instead of copying it. It cites the decision record and gives the leak-check reason. This is what the user chose, and the plan adds nothing beyond it.
- **Brief agreement:** the plan and the brief agree on the method and the sha256 (03e906c7…dc768). Both say to confirm the source's sha256 first, stop and report if it differs, and write one IDAT at zlib level 6 with the same IHDR and pixels. Both keep the no `icon` field rule.
- **Size:** the plan does not state the re-encode's 1,437,475 bytes. It keeps the "under 2 MB" test and the sha256 pin. This is an omission, not a contradiction, since the sha256 fixes the bytes.
- **Stale copy wording:** no "byte for byte" or copy wording about the icon remains elsewhere in the plan. Its other icon mentions (the lookup-7 scratch icon, the `ICON_MISSING` finding, the row 1 and 3 descriptions) don't contradict the change.

read: diff, docs/deliverables/d0003-public-ci-and-marketplace/supporting/decisions/20261207T154136Z-build-phase-3-icon-lossless-reencode.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-3/wave-1/plugin-manifest-readme.md, docs/deliverables/d0003-public-ci-and-marketplace/phase-3/plan.md

pass
