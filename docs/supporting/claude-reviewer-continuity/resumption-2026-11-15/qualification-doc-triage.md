---
type: log
summary: Root records one nonblocking qualification-document wording issue without another fix or review.
---

# Qualification documentation observation

This is a policy deferral, not owner acceptance or a native qualification failure.
The first preflight uses its explicit host allowance; P + B describes later-turn growth.
The raw receipt is correct. No product change or additional lap is requested.

```amc-issue-triage
{
  "policy": {
    "path": "docs/supporting/review-policy.md",
    "sha256": "39731d5f9c05dfb9f5ea885d944b0e68548858389ae0e4c788f343239deef345"
  },
  "source": {
    "path": "docs/supporting/claude-reviewer-continuity/resumption-2026-11-15/qualification-doc-observation.md",
    "sha256": "ed8c9eb7268bc40794e30a77a9b36612f47f38525a9d8741c5ba01aa8bdcb2d8"
  },
  "actor": "orchestrator",
  "findings": [
    {
      "id": "RC2-DOC-1",
      "original_severity": "UNCLASSIFIED",
      "severity": "MINOR",
      "disposition": "deferred",
      "origin": "new functionality",
      "issue": "RC2-DOC-1: Qualification facts overstate the first-turn input bound",
      "location": "claude/AGENTS.md:255",
      "requirement": "RC2 verified native facts must accurately describe the recorded qualification and its separate first-turn host reserve.",
      "trigger": "A reader applies the AGENTS sentence about every turn to the first preflight.",
      "impact": "The sentence is imprecise for the preflight. The real admission and qualification use their explicit first-turn host allowance, and the full receipt retains the correct counters.",
      "evidence": "Current N1 baseline preflight: P=0, B=440, inputTokens=9162. The canonical receipt records all these values and passes the separate 64000 first-turn host allowance. This wording was already present before the transport repair.",
      "reason": "A documentation precision issue does not prevent the approved adapter or next integration stage; no admission bypass, runtime regression or lost evidence is demonstrated.",
      "recovery": "Read the first-turn reserve and exact counters in rc2-native-qualification.json; the owner may schedule a wording correction later.",
      "quote": "Native input stayed within P + B (bytes) on every turn,"
    }
  ]
}
```

Record correction: the issues validator requires source evidence under
`docs/supporting/`. The first binding directly named AGENTS and was refused;
this triage now binds the retained exact observation above. No disposition,
source quotation or product file changed.
