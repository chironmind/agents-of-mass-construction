---
type: log
summary: Root records the exact qualification-document wording and the contrasting first-turn counter evidence.
---

# Qualification documentation observation

At signed commit 6898c6bd, `claude/AGENTS.md:255` states:

> Native input stayed within P + B (bytes) on every turn,

The source SHA256 is `b5cbb3c19ba0fbbfd963c0bc9f5631bcc146b4ba73a45a3d04aa8b1db46d07ad`.
The canonical native qualification SHA256 is `23764b07019abed955e98bbd1f5cc7479f58d03e82b6154b654ac966232c3f7b`.
Its N1 baseline preflight records P=0, B=440 and inputTokens=9162.
That first turn passes its separate 64000 host allowance; the P + B growth check
applies after the first turn. The counters and production admission are correct;
the sentence is imprecise. Root identified this as a documentation observation,
not an independent reviewer finding or a native qualification failure.
