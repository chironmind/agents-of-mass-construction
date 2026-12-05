---
type: review
summary: Codex lap 1 on the v1.1 plan: 5 blocking findings, all accepted.
lap: 1
verdict: not ready
---

# v1.1 plan, Codex lap 1

## Prompt

You are reviewing a plan for additions to a Claude Code plugin called AMC. In this folder:
CHARTER.md (the authority), GLOSSARY.md (its terms), PLAN.md (the plan under review), and
plugin/ (the plugin's current skills, agents, shared reference and defaults, which the plan
changes). Read only these. Do not look anywhere else.

AMC's purpose: when building complex projects with AI, keep an audit trail and drive
spec-driven development, so every decision stays queryable later. Claude Code orchestrates
and builds through subagents; you, Codex, are the adversarial reviewer. A previous attempt
failed by over-engineering: review loops that never converged, very long documents, and
every edge case turned into a rule. Do not push this one the same way.

The four additions (context clearing, a progress page as a claude.ai artifact, a hurdle
check, repo setup files) and the deferral of configurability are the maintainer's own
choices, recorded in PLAN.md's interview record; do not re-raise them. The "Facts this plan
relies on" section was checked against the Claude Code docs; treat it as given.

Review as an adversary, but only for things that matter:
1. Contradictions between the proposed charter amendments and the rest of the charter, the
   glossary, or the current plugin files.
2. Gaps that would leave the plugin unable to act or an agent unable to proceed, or steps
   that cannot work as written (for example the order of operations in a stage, the
   progress-page procedure, the scout's stray check).
3. Anything likely to cause bloat or endless loops despite the charter's intent.
Respect RULE-20: suggest no speculative edge cases.

Classify each finding as BLOCKING (it would change how the plugin or an agent behaves) or
MINOR (anything else). Do not report prose style, formatting or line wrapping. Report at
most 10 findings, most important first. For each give: severity, file and line, the
problem in one or two sentences, and a concrete suggested fix in one sentence.

End with a one-line verdict: "ready", "ready with edits" or "not ready".

## Reply

1. **BLOCKING — [PLAN.md:150](./PLAN.md#L150).** The scout’s report-only stray check can reject legitimate spec-stage changes: the current spec skill commits `docs/GLOSSARY.md` at approval, while this check runs before approval. **Fix:** Commit pending stage-owned documents and review decisions before spawning the scout, then enforce the report-only check.

2. **BLOCKING — [PLAN.md:91](./PLAN.md#L91).** Files and frontmatter alone cannot distinguish a phase awaiting merge from a completed phase: the existing merge skill commits the summary before checks and approval, and merging need not change any document contents. The snapshot therefore cannot reliably identify the current stage or next command. **Fix:** Allow the snapshot to use the existing `git cat-file -e main:docs/phase-<N>/summary.md` completion test and align RULE-28’s source wording.

3. **BLOCKING — [PLAN.md:114](./PLAN.md#L114).** Progress updates unconditionally call `ArtifactData`, including after intake has recorded `progress_url: null` because artifacts are unavailable. This contradicts proposed RULE-28’s requirement to carry on without the page. **Fix:** Skip publication updates when no progress page is configured or the required tools are unavailable.

4. **BLOCKING — [PLAN.md:109](./PLAN.md#L109).** The existing intake skill supports resuming an interview, but this procedure publishes a new artifact on every intake invocation and overwrites the saved URL. That breaks the stated publish-once procedure and creates duplicate pages during an already-supported workflow. **Fix:** Reuse an existing `progress_url` and publish only when no page has been recorded.

5. **BLOCKING — [PLAN.md:132](./PLAN.md#L132).** `command -v` checks executable availability; it cannot determine whether a library is installed. Applying it to libraries can produce false missing-dependency reports and unnecessary design changes. **Fix:** Use `command -v` for executables and appropriate read-only runtime or package checks for libraries.

not ready
