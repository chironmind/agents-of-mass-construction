---
type: log
summary: Pre-review gate of spec/risks: each round's checker notes, word for word (RULE-11).
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Disposition (orchestrator, 2026-11-22): no blocking note. The one minor note, G1-1, goes to a fresh scout and is fixed now, not deferred: the owner's standing answer, `docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md` (intake Q7).

I found one minor note. The figures and frontmatter checked out against the spec, the repo and this machine; the one problem is a wrong date range in the Tool facts answer.

Checked read-only, and these agree with the report:
- `git ls-files docs/supporting` lists 2731 files, and the folder is 648 MB.
- `docs/BACKLOG.md` has 65 `RULE-` ids and 14 Touches lines naming a `CHARTER.md → RULE`.
- `archive/*` tags exist, and `~/Projects/amc-probes` exists.
- `git`, `python3` 3.12.3, `claude` 2.1.330 and `codex` 0.167.2 are present.
- The root `AGENTS.md` requires `TMPDIR` outside `/tmp` and outside the repo.
- The frontmatter counts (high 0, medium 2, low 3) match the nine risk levels.
- The questions are in order, level low is given where the versions differ (question 9), and the report is within the 150-line cap.
- The figures it shares with the spec agree: about 740 citations, the 165 to 190 line charter rewrite, and seven phases.

No mitigation works around a safeguard or sandbox.

read: ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/risks.md, ~/Projects/amc-release/common/reference/risk-questions.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/spec.md, ~/Projects/amc-release/claude/AGENTS.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md, ~/Projects/amc/docs/GLOSSARY.md

notes:
G1-1 [minor] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/risks.md:107 — Question 9 says the guide's "Verified tool facts" were checked "2026-11-01 to 2026-11-04 with Claude Code 2.1.316 and Codex 0.165.0", so "older than both". Code path: `claude/AGENTS.md` → "Verified tool facts" also has sections dated 2026-11-05 (2.1.318), 2026-11-06 (2.1.318, Codex 0.166.0), 2026-11-17 (Codex 0.167.2), 2026-11-18 (2.1.325) and 2026-11-19 (2.1.328). The facts the report names (worktree, agents, substitution, `summary.md` guard, status line, `--output-schema`) do date from 2.1.316 and 0.165.0 or earlier. Consequence: the report misstates the guide's age and could mislead the later probe step. Origin: new in this work. — Reword to say the named facts were last checked 2026-11-01 to 2026-11-04 with Claude Code 2.1.316 and Codex 0.165.0, and that some other facts were checked as late as 2026-11-19 (2.1.328) and with Codex 0.167.2 on 2026-11-17.

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 1 of 2, revision: draft
- Disposition (orchestrator, 2026-11-22): no blocking note. G1-1 is still open, an incomplete fix; it goes to a fresh scout once more and is fixed now, not deferred (the owner's standing answer, intake Q7, the decision record named in round 1).

`G1-1` stays open. The new sentence still misstates the age of the facts it names, and the correct dates sit in sections the scout did not check.

In `~/Projects/amc-release/claude/AGENTS.md` → "Verified tool facts", the new sentence says the facts the spec relies on were last checked 2026-11-01 to 2026-11-04 with Claude Code 2.1.316 and Codex 0.165.0, so they are older than both `questions_for` versions. The section dates the named facts like this:
- **Worktree, substitution, `summary.md` guard, status line:** these date from 2.1.316 and 0.165.0 (2026-11-01 and 2026-11-02), so the sentence is right for them.
- **Agents (`amc:amc-*`):** checked again 2026-11-03 with `plugin details` (Claude Code 2.1.317, Codex 0.166.0). Checked again 2026-11-06 with Claude Code 2.1.318, where the guide says 5 agents loaded.
- **`--output-schema`:** checked again 2026-11-03 with Claude Code 2.1.317 and Codex 0.166.0, and the reply still validated.

So the sentence is wrong for the agents and `--output-schema`. Their last checks were on versions equal to `questions_for` (2.1.317, 0.166.0), not older, and the agents' last check ran as late as 2026-11-06. The later probe step could be misled about which facts are already current at the `questions_for` versions.

The added sentence about other facts is accurate: 2026-11-19 with 2.1.328, and Codex 0.167.2 on 2026-11-17. I raised no new note.

read: diff, ~/Projects/amc-release/claude/AGENTS.md (lines 108-295)

notes:
G1-1 [minor] open — The reworded sentence at `~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/risks.md` lines 106-111 (Question 9 evidence) still misstates the named facts' age. Evidence is the code path `claude/AGENTS.md` → "Verified tool facts". Agents and `--output-schema` were last checked 2026-11-03 with Claude Code 2.1.317 and Codex 0.166.0 (agents again 2026-11-06 with 2.1.318), which equal `questions_for`. So "last checked 2026-11-01 to 2026-11-04 with 2.1.316 and 0.165.0 … older than both" is wrong for them. Only the worktree, substitution, `summary.md` guard and status-line facts date from 2.1.316 and 0.165.0 (2026-11-01 and 2026-11-02). Origin: incomplete earlier fix, keeps its id. Change: give each named fact its own last-check date and versions, or split them into those two groups, and drop "older than both" for the agents and `--output-schema`.

## Round 3 (recheck)

- Checked: this commit
- Send-backs: 2 of 2, revision: draft

Round 3 recheck: the diff settles G1-1, and I found no new note. I checked each date, version and "older than" statement in the rewritten Question 9 evidence against the "Verified tool facts" blocks.

- (a) Worktrees: the 2026-11-01 block gives Claude Code 2.1.316 and Codex 0.165.0, and nothing later restates it. The text matches.
- (b) `summary.md` write guard and (c) status line: both sit in the 2026-11-02 block with 2.1.316 and 0.165.0. The text matches.
- (d) Substitution rule: the rule was stated on 2026-11-01 with 2.1.316 and 0.165.0. The 2026-11-06 block (2.1.318, 0.166.0) only shows `${CLAUDE_PLUGIN_ROOT}` working on a SKILL.md line. It does not re-check the "only" rule or `$ARGUMENTS`. The text says exactly that.
- (e) Agents: the last explicit statement of the `amc:amc-*` names is the 2026-11-05 block, with 2.1.318 and no Codex version, as the text says. The 2026-11-06 block loads "5 agents" with 2.1.318 and 0.166.0, and the text cites it only as an agent-loading re-check. Both dates are later than `questions_for`, so "not older" is right.
- (f) `--output-schema`: the 2026-11-03 block gives 2.1.317 and 0.166.0, equal to `questions_for`. "Not older" is right.
- Later blocks: the closing sentence, with 2.1.328 on 2026-11-19 and Codex 0.167.2 on 2026-11-17, matches the 2026-11-19 and 2026-11-17 blocks.
- Fact count: the sentence says "six facts" and (a) to (f) list six.

The wrong blanket "older than both" for the agents and `--output-schema` is gone. Each fact now carries its own last-check date and versions.

read: diff, ~/Projects/amc-release/claude/AGENTS.md

pass

## Round 4 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft (the report written anew for spec revision 1)
- Disposition (orchestrator, 2026-11-24): no blocking note. Both minor notes, G4-1 and G4-2, go to a fresh scout and are fixed now, not deferred: the owner's standing answer, `docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md` (intake Q7). The orchestrator checked both: `risks.md` line 29 names phases 4 and 5 for the review fallback; tracked files under `docs/supporting` sum to about 101 MB, while `du -sm docs/supporting` gives 679. Their tags are the checker's and are not changed.

I checked the cited evidence against HEAD with read-only commands. Most of it holds. Two minor notes follow.

Confirmed at HEAD:
- `python3 tools/backlog.py check` gives "61 entries, 0 errors".
- 2761 tracked files under `docs/supporting`, of which 225 are `.py` or `.sh` files.
- `common/CHARTER.md` is 190 lines.
- The phase 4 plan in the `d0001-phase-4-before-split` branch is 322 lines.
- `git grep "brief=\|controller"` over `common/scripts` and `codex/scripts` gives 49 lines.
- The `RULE-` counts match: 36, 11, 16, 6, 27, and 2.
- `codex/scripts/amc_run.py:709` and `codex/tests/test_deliverables.py:13` read as cited.
- The branches `d0001-phase-4-before-split` and `amc/d0001/phase-1` to `3` exist.
- `~/Projects/amc-probes` and the `archive/*` tags exist.
- `git status` showed only `risks.md` modified.

Other checks:
- The five release-2 reads match the spec's Constraints (four files plus the deliverable's folder).
- The medium and low counts in the frontmatter match the sections.
- The Codex-handoff ordering in section 7 matches the spec's phase lines for `reviewer` and `deliverables`.

read: ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/risks.md, ~/Projects/amc-release/common/reference/risk-questions.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/spec.md, ~/Projects/amc-release/claude/AGENTS.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md, ~/Projects/amc/docs/GLOSSARY.md

notes:
G4-1 [minor] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/risks.md:65 — Section 6 says `git ls-files docs/supporting` lists "2761 files (679 MB)". The 2761 count is right, but the 679 MB is `du -sm docs/supporting`, the folder's size on disk. The tracked files total about 101 MB (100,803,990 bytes, summed with `stat` over `git ls-files`). This is an inflated size figure presented as the tracked set's size, which is a code-path/reproduced mismatch. It is new in this rewrite, since the old report was not checked for it. Consequence: the Size and time evidence overstates the tracked bulk about sixfold. — Change it to the tracked size (about 101 MB), or say that 679 MB is the folder's size on disk.
G4-2 [minor] ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/risks.md:29 — Section 2 says "Phases 4 and 5 are exactly the ones that remove the review fallback code." The spec removes `review_fallback` and the Codex-only review code only in phase `reviewer` (4), per its Phases and Decisions → Reviewer. Phase `deliverables` (5) removes the start journal, index guards, takeover, legacy hand-over and AGENTS.md block, not fallback code. The claim is unsupported by the spec (code path: `spec.md` `## Phases`). It is new in this revision's rewrite. Consequence: the Codex-outage risk is tied to the wrong phase. — Say phase 4 only, or drop the sentence.

## Round 5 (recheck)

- Checked: this commit
- Send-backs: 1 of 2, revision: draft (the report written anew for spec revision 1)

Both open notes are settled by the diff. For G4-1, I reran the byte sum over `git ls-files docs/supporting` and got 100,803,990, about 101 MB, which matches the new "about 101 MB tracked" wording. I did not read `spec.md`, since the G4-2 fix is a plain narrowing of the claim to phase 4.

G4-1 [minor] resolved
G4-2 [minor] resolved

pass
