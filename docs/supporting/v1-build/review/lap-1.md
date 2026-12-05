---
type: review
summary: Codex lap 1 on the v1 build plan: 6 blocking findings, all accepted.
lap: 1
verdict: not ready
---

# v1 build plan, Codex lap 1

## Prompt

You are reviewing a build plan for a Claude Code plugin called AMC. Three files are in this
folder: CHARTER.md (the authority), GLOSSARY.md (its terms) and PLAN.md (the plan under
review). Read only these three files. Do not look anywhere else.

AMC's purpose: when building complex projects with AI, keep an audit trail and drive
spec-driven development, so every decision stays queryable later. Claude Code orchestrates
and builds through subagents; you, Codex, are the adversarial reviewer. Under RULE-25 the
plugin is built with ordinary plan mode plus your review of this plan. A previous attempt
failed by over-engineering: review loops that never converged, very long documents, and
every edge case turned into a rule. Do not push this one the same way.

The decisions table (P1-P3, Q1-Q8) records choices the user made in an interview; the
interview record at the end of PLAN.md is the source. Do not re-raise those choices unless
the plan's wording of them causes a concrete misbehavior or contradicts the charter.

Review as an adversary, but only for things that matter:
1. Contradictions between the plan and the charter or glossary.
2. Gaps that would leave the plugin unable to act or an agent unable to proceed: a stage
   with no defined input or output, a loop with no exit, a step that cannot work as written.
3. Mechanics likely to fail as written (git, worktrees, the codex exec invocation, the
   frontmatter parser, the scripts), where you can say concretely why.
4. Anything likely to cause bloat or endless loops despite the charter's intent.
5. The "Interpretations for review" section: say whether each is consistent with the charter.
Respect RULE-20: suggest no speculative edge cases.

Classify each finding as BLOCKING (it would change how the plugin or an agent behaves) or
MINOR (anything else). Do not report prose style, formatting or line wrapping. Report at
most 10 findings, most important first. For each give: severity, file and line, the
problem in one or two sentences, and a concrete suggested fix in one sentence.

End with a one-line verdict: "ready", "ready with edits" or "not ready".

## Reply

1. **BLOCKING — [PLAN.md:103–105](<<review-dir>/PLAN.md:103>).** “None of these starts a new lap” includes changes to goals, non-goals or phases, contradicting RULE-16’s requirement for renewed spec review and approval. **Fix:** Apply the no-new-lap exemption only to the first two change categories.

2. **BLOCKING — [PLAN.md:124–125](<<review-dir>/PLAN.md:124>).** Selecting the first phase without an approved plan advances past a phase whose plan is approved but whose build remains unfinished. The next branch would then start from main without that phase’s changes. **Fix:** Advance by completed phase merges, resuming the active phase until it has merged into main.

3. **BLOCKING — [PLAN.md:135–137](<<review-dir>/PLAN.md:135>).** Tests and the allowed-files check precede send-backs and review fixes; the shared fix procedure specifies only a whole read before another lap. Consequently, revised code can reach review or merge without passing RULE-9’s checks. **Fix:** Repeat the brief test, project checks and diff check after every code revision, including a user-selected final-lap fix.

4. **BLOCKING — [PLAN.md:140–145](<<review-dir>/PLAN.md:140>).** After integrated checks fail, the flow builds a fix brief and proceeds to approval without explicitly repeating those checks or updating the already-written summary. That can leave the merged phase unverified and its fix brief undocumented, contrary to RULE-10. **Fix:** Return to the start of the merge stage after the fix brief merges, refreshing the summary and requiring passing phase-branch checks before approval.

5. **BLOCKING — [PLAN.md:92](<<review-dir>/PLAN.md:92>).** The shell command uses `${CLAUDE_PLUGIN_ROOT}`, although lines 54–55 say it is unavailable in Bash and promise substitution only in skill and agent text. The command lives in the shared reference document, so the specified mechanism does not establish a valid schema path. **Fix:** Pass the resolved plugin root from the invoking skill and substitute an absolute schema path before executing the command.

6. **BLOCKING — [PLAN.md:179–180](<<review-dir>/PLAN.md:179>).** Step 1’s verification requires `/amc:*` skills to appear, but those skills are not created until steps 4–7. This check cannot pass at the specified point. **Fix:** Check skill discovery as the skills are added, with the complete set checked after step 7.

All five “Interpretations for review” are consistent with the charter: the orchestrator-appended intake transcript reflects Q2; the parked list concerns the plugin; the branch placement supports the phase workflow; RULE-10 requires no Codex summary review; and charter changes remain maintainer-only.

not ready
