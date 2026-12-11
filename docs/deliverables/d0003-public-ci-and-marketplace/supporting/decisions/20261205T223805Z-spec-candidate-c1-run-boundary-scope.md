---
type: log
summary: spec-candidate-c1-run-boundary-scope: the user's answer, word for word.
---

**Asked:** The spec's run-boundary rule leaves one case open. At intake you chose to drop the status-line write: "I'm thinking 3 as users may not want an open source plugin to do this to their session", which was the option "Nothing is ever written outside the project". The spec now says a run writes nothing outside the project. It doesn't say whether Claude Code's and Codex's own files count: Claude Code's transcripts, Codex's session files, and what Codex writes under /tmp. The run-boundaries backlog entry already lists that last one as still missing. Read literally, the rule is one no run can meet, so a reviewer could flag it on every lap. The writer suggests the rule should cover only what AMC's agents, scripts and tests write, and I recommend fixing the spec that way before review lap 2. How should the spec handle it?

**Options:** Agents' writes only (Recommended) — A writer changes the spec and glossary: the rule covers what AMC's agents, scripts and tests write. Claude Code's and Codex's own files (transcripts, session files, Codex's /tmp use) are outside it. Then the gate, and lap 2 reviews it. | Leave to agent-rules' plan — The spec names the question as open, like its other unsettled points. Phase agent-rules' plan settles it and can come back to you. | Known issue for now — The spec is unchanged. A line in the known issues list records the gap with this decision, until a later deliverable settles it. | Stop — Save the work and stop the spec stage here; resume later with /amc:spec.

**Answer:** Agents' writes only (Recommended)
