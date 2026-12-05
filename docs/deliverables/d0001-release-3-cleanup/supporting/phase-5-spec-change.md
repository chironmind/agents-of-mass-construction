---
type: log
summary: Phase 5's proposed changes to approved documents, applied only on approval (RULE-16).
---

# Phase 5 spec changes

## Change 1

- Document: `docs/deliverables/d0001-release-3-cleanup/spec.md`
- Section: `## Constraints`, the bullet "Shared code Codex calls, so its removal waits on Codex in step", its third
  sub-bullet.
- Why: that sub-bullet's call runs from a Claude test into Codex's area, so no Codex handoff can stop it; the Claude
  brief that deletes the test must come before the handoff that lets Codex remove its `transition` script (phase 5
  plan → `## Approach`, "For the owner at the plan stop", item 4; "Codex in step"). The clause "a Codex test reads
  `REVIEW_ROOT`" is removed: phase 1 already removed `REVIEW_ROOT` (phase 1 closeout →
  `## docs/deliverables/d0001-release-3-cleanup/phase-1/wave-3/remove-readiness-and-status-leftovers.md`, "Built", S7),
  and no Codex test reads it (`git grep -n REVIEW_ROOT -- codex claude common`: 0 lines).
- Current text, word for word:

  ```
    - `claude/tests/test_takeover.py` runs Codex's transition script; a Codex test reads
      `REVIEW_ROOT`.
  ```

- Proposed text, word for word:

  ```
    - `claude/tests/test_takeover.py` runs Codex's transition script, a call from Claude into Codex's
      area: the Claude brief that deletes that test comes before the Codex handoff that lets Codex
      remove the script.
  ```
