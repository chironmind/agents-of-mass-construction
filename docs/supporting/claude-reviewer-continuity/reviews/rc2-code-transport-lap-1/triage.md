---
type: log
summary: One orchestrator triage of transport lap 1: three release blockers selected, one extreme-configuration defensive guard deferred.
---

# Transport lap 1 disposition

The raw reviewer classified all four findings BLOCKING. Root selects L1-1, L1-2 and L1-4 for bounded correction. L1-3 is MINOR under the adopted policy and is recorded in known issues, with its actual transport-envelope limitation disclosed. Do not fix it or start a lap for it. None of these paths changed in the N1 fixture correction: the whole module AST excluding fixtures() is byte-identical as serialized by ast.dump at 8d0fbf55 and dc205dbb. These are first discoveries in the new adapter, not demonstrated regressions introduced by that correction.

The three selected corrections must expose the actual failure first, preserve existing behavior and pass required suites and requalification before the remaining transport lap. No review allocation resets. The original four-call settling path remains available: T1, repaired T2 and H1, then D1 if both code children are ready. A later blocker after the remaining transport lap retains the existing stop condition.

```amc-review-triage
{
  "actor": "orchestrator",
  "policy": {
    "path": "docs/supporting/review-policy.md",
    "sha256": "39731d5f9c05dfb9f5ea885d944b0e68548858389ae0e4c788f343239deef345"
  },
  "review": {
    "path": "docs/supporting/claude-reviewer-continuity/reviews/rc2-code-transport-lap-1/review.md",
    "sha256": "a817e086c68af4347c2594d68124315a410bdceb1c31bc19e460d7acf59f9217"
  },
  "findings": [
    {
      "id": "L1-1",
      "original_severity": "BLOCKING",
      "severity": "BLOCKING",
      "disposition": "blocking",
      "origin": "new functionality",
      "issue": "RC2 transport L1-1: Interrupted recording can certify missing or changed output",
      "location": "claude/scripts/amc_codex_review.py:1086",
      "requirement": "RC2 section 6.7: resumed recording must check the persisted intent and every on-disk artifact before declaring completion.",
      "trigger": "An interruption leaves lap-written or sidecar-written; an earlier artifact is missing, incomplete or changed when recovery resumes.",
      "impact": "The recovery path can mark the attempt recorded without a valid matching lap/sidecar, undermining the required audit record.",
      "evidence": "steps() verifies prior outputs only in earlier state branches; resuming at a later persisted state skips those checks. The shared lap writer does not fsync its output. The non-fixture module AST is identical at original implementation 8d0fbf55 and reviewed dc205dbb; the N1 fixture correction did not introduce this path.",
      "reason": "Crash recovery is a supported required workflow, and successful recording must mean its claimed artifacts exist and match. This is an integrity blocker, not just a clearer diagnostic for unusual edits.",
      "recovery": "Claude adds focused red/green recovery cases and validates every completed artifact against the persisted intent before completion; no model resend."
    },
    {
      "id": "L1-2",
      "original_severity": "BLOCKING",
      "severity": "BLOCKING",
      "disposition": "blocking",
      "origin": "new functionality",
      "issue": "RC2 transport L1-2: CRLF input cannot complete a review",
      "location": "claude/scripts/amc_codex_review.py:979",
      "requirement": "Approved byte-preserving UTF-8 packet assembly and recording for ordinary source inputs.",
      "trigger": "A supplied UTF-8 file contains CRLF line endings.",
      "impact": "The admitted packet hash and the newline-normalized dispatched/read-back packet differ, so an otherwise supported review cannot be recorded.",
      "evidence": "prepare() hashes the assembled preserved payload; dispatch() and later readers use read_text() with universal newline conversion. The non-fixture module AST is identical at original implementation 8d0fbf55 and reviewed dc205dbb; the N1 fixture correction did not introduce this path.",
      "reason": "CRLF is ordinary source content. This blocks an agreed normal input, rather than adding a defensive safeguard.",
      "recovery": "Claude preserves packet bytes consistently and adds a full CRLF dispatch/recording regression test."
    },
    {
      "id": "L1-3",
      "original_severity": "BLOCKING",
      "severity": "MINOR",
      "disposition": "deferred",
      "origin": "new functionality",
      "issue": "RC2 transport L1-3: Oversized MCP-name inventory can exceed initialization envelope limit",
      "location": "claude/scripts/amc_codex_review.py:708",
      "requirement": "Complete-request sizing and the essential prevention of oversized model review turns.",
      "trigger": "Configured MCP names alone make the local thread/start envelope roughly 600,000 bytes; ordinary packet content cannot trigger this particular gap.",
      "impact": "The initialization-only JSON-RPC envelope can cross the stated transport ceiling. The subsequent preflight admission still stops before any model turn or review evidence is sent.",
      "evidence": "The actual thread/start map differs from the empty-map projection. run() sets C to its real length, then turn(preflight) rejects C+B+R+12000 above 600000 before calling turn/start. The non-fixture module AST is identical at original implementation 8d0fbf55 and reviewed dc205dbb; the N1 fixture correction did not introduce this path.",
      "reason": "The raw concern is valid, but it requires an extreme local configuration and does not bypass the model-turn/context gate or break normal review inputs. Record the transport-envelope limitation; expanding defensive coverage for that configuration does not block this deliverable. This is policy deferral, not an individual owner acceptance or a claim that the unconditional envelope limit always holds.",
      "recovery": "Reduce the oversized local MCP-name inventory before retrying. A pre-send guard for this initialization case remains owner-scheduled work."
    },
    {
      "id": "L1-4",
      "original_severity": "BLOCKING",
      "severity": "BLOCKING",
      "disposition": "blocking",
      "origin": "new functionality",
      "issue": "RC2 transport L1-4: Shutdown-time protocol activity can escape accepted-record validation",
      "location": "claude/scripts/amc_codex_review.py:741",
      "requirement": "Essential RC2 accepted-record guarantee: no tool activity or server request may appear anywhere in an accepted attempt record.",
      "trigger": "An inbound tool notification or server request arrives during Server.close() after the accepted recheck.",
      "impact": "The final protocol log can contain forbidden activity while the attempt still becomes validated, contradicting the explicit safety guarantee for accepted reviews.",
      "evidence": "run() checks rollout equality after close but does not replay the completed protocol log; the RPC reader can append messages during close. The non-fixture module AST is identical at original implementation 8d0fbf55 and reviewed dc205dbb; the N1 fixture correction did not introduce this path.",
      "reason": "The qualified route deliberately retains declared tools, so its final activity detection is an essential release constraint. A gap in that sole acceptance guarantee is a blocker even though the trigger is defensive.",
      "recovery": "Claude validates the fully closed protocol log together with the final rollout and tests shutdown-time tool/server-request messages without provoking native tool use."
    }
  ]
}
```
