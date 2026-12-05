---
type: log
summary: spec-codex-constraint-scoped: the user's answer, word for word.
---

**Asked:** The repo's AGENTS.md ("How changes are made" → "What every deliverable's spec holds") requires every spec to state, as a constraint, that no brief lists a file under codex/ (it may be read). This spec doesn't; the writer noticed it, and neither the checker nor Codex flagged it, since neither was given AGENTS.md. Have the fix add it?

**Options:** Add it (Recommended) — The fix adds the constraint as AGENTS.md words it: no brief lists a file under codex/; it may be read. The Codex edition's own changes for this release stay Codex's to make. | Leave it out — The spec stays without it; this release's briefs might then touch codex/ (personal data in the Codex edition's files, for example).

**Answer:** What did that mean that the brief can have no file under codex?

Question: Each AMC brief lists the files its builder may change. The rule AGENTS.md asks every spec to state: no brief in this release lists a file under codex/, so Claude's builders may read the Codex edition but never change it; its changes stay Codex's own work. Intake found the Codex edition already free of personal data, so this release's cleanup needs no brief there. Have the fix add that constraint to the spec?
Options: Add it (Recommended) — The spec gains the constraint as AGENTS.md words it: no brief lists a file under codex/; it may be read. Nothing in this release's planned work changes. | Leave it out — The spec stays as it is; a plan could then give a Claude brief a file under codex/, which the repo's settings would block at build time.
Answer: But why is it there? The way you're wording it makes it sound like we can't ever list a file under codex

Question: Have the fix add this constraint, scoped as AGENTS.md scopes it? "This deliverable runs with the Claude edition, so none of its briefs lists a file under codex/ (it may be read); any matching Codex change is Codex's own plan. This holds until one plan can give Codex its own briefs (backlog B61)." Intake found codex/ already free of personal data, so no planned work changes.
Options: Add it, scoped (Recommended) — The spec states the constraint for this deliverable only, citing AGENTS.md's "One plan per vendor, for now" and B61, so it doesn't read as a permanent ban. | Leave it out — The spec stays as it is; a plan could then give a Claude brief a file under codex/, which the repo's settings would block at build time.
Answer: Add it, scoped (Recommended)
