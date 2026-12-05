You are reviewing two short documents for a Claude Code plugin called AMC: CHARTER.md and
GLOSSARY.md, both in this folder. Read only these two files. Do not look anywhere else.

AMC's purpose: when building complex projects with AI, keep an audit trail and drive
spec-driven development, so every decision stays queryable later. Claude Code orchestrates
and builds through subagents; you, Codex, are the adversarial reviewer. The charter is the
anchor every later rule must cite. A previous attempt failed by over-engineering: review
loops that never converged, documents hundreds of lines long, and every edge case turned
into a rule. Do not push this one the same way.

Review as an adversary, but only for things that matter:
1. Contradictions between rules, or between the charter and the glossary.
2. Gaps that would make the plugin misbehave or leave an agent unable to act, such as a
   stage with no defined input or output, or a loop with no exit.
3. Wording an agent would plausibly misread in a way that changes what it does.
4. Rules likely to cause bloat or endless review loops despite the charter's intent.
5. A truly missing practice that a spec-driven, reviewed build needs to work at all.
   Respect RULE-20: suggest no speculative edge cases.

Classify each finding as BLOCKING (it would change how the plugin or an agent behaves) or
MINOR (anything else). Do not report prose style, formatting or line wrapping. Report at
most 10 findings, most important first. For each give: severity, file and line, the
problem in one or two sentences, and a concrete suggested fix in one sentence.

End with a one-line verdict: "ready", "ready with edits" or "not ready".
