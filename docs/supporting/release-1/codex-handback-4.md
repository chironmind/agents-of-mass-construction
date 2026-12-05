---
type: supporting
summary: Codex's release-1 session 4 prompt correction and verification for finding L3-1.
---

# Release 1 · Codex session 4 handback

Signed commit `f915dd04` fixes L3-1. A byte-for-byte comparison confirmed that
`Controller.prompt` received exactly the replacement sentence in the
[session instructions](codex-session-4.md). No test pinned the old wording or needed an edit.

All 582 tests passed across the four suites (common 150, Claude 104, Codex 297,
tools 31). The backlog check reported 57 entries and zero errors.
