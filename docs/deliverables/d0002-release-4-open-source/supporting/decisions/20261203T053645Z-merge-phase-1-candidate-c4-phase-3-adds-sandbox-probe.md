---
type: log
summary: merge-phase-1-candidate-c4-phase-3-adds-sandbox-probe: the user's answer, word for word.
---

**Asked:** Before the merge, one open idea from phase 1's risk report needs your call (candidate C4). While planning, a probe showed that Codex's read-only sandbox, which every review lap runs in, can list ~/Projects and read ~/.config but cannot write there. The plan relied on that, but it was checked on one release only, and it isn't in the plugin's "Verified tool facts" in claude/AGENTS.md, the list that is re-checked at each new Claude Code or Codex release. The idea: add it to that list. Now: only phase 1's plan and risk report record it. Suggested: phase 3 adds it, since phase 3 reworks the leak check that relies on it. What should happen to it?

**Options:** Phase 3 adds it (Recommended) — The /amc:spec change that adds phase 3 also lists this: add the sandbox probe to "Verified tool facts" in claude/AGENTS.md. | Backlog entry only — Add a backlog entry for it, outside this release; phase 3 does not take it. | Drop it — No change and no entry; the candidate is closed as not wanted.

**Answer:** Phase 3 adds it (Recommended)
