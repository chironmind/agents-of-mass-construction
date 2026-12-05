---
type: log
summary: Triage of Codex's implementation lap 1 on the Claude P5 adapter - I1-1 confirmed and blocking, its tests added on the Claude side and its runtime fix handed to Codex; I1-2 deferred to the known-issues list.
---

# Implementation lap 1 disposition

The Claude session that wrote the adapter agrees with both of the reviewer's
classifications. Each was checked against the code at `60b4c764` before anything was
changed. The raw verdict stays **not ready** until I1-1's runtime fix lands.

- **I1-1, confirmed, blocking.** With Codex active, `transition` asks its own installation
  whatever `--source-root` names (`codex/scripts/amc_manage.py:371`:
  `source_plugin = source_root if source == 'claude' else PLUGIN_ROOT`). Reproduced with
  the real command through the new tests: a takeover by Claude that names a Codex source
  that does not exist exits 0 and makes Claude the active host, for a project without an
  index (`resume: /amc:plan`) and for a nested deliverable (`resume: /amc:intake`), as the
  reviewer's table shows. C1 asks for explicit source roots in either direction, validated
  against the recorded active host, with their boundary hooks required.
  - **The Claude side, done here.** `claude/tests/test_takeover.py` gains the cases the
    reviewer named, for both layouts: a Codex source that is missing, that is another
    host's installation, and that predates the hooks, each refusing with the state
    unchanged, then success through the right root. Two tests fail until the runtime is
    corrected and are committed failing on purpose; they are not weakened.
  - **The runtime, Codex's.** The line is in `codex/`, which this session never edits. It
    is H3 in `../codex-handback.md`.
- **I1-2, confirmed, deferred.** `_boundary` (`claude/scripts/amc_host.py:676`) checks
  that the manifest's state is a string, not that it is a state this route writes, so
  `pending_kind` (`claude/scripts/amc_codex_review.py:945`) classifies an unknown state
  with no result evidence as `review-attempt`, which a withdrawal can settle. The route
  writes only `prepared`, `launched`, `thread-started`, `turn-<n>-sent`,
  `turn-<n>-completed`, `validated`, `recorded`, `failed`, `stopped`, `interrupted`,
  `replaceable` and `recovery-needed`. A completed result stays protected. Under the
  adopted policy it goes to `docs/KNOWN-ISSUES.md` and is not fixed in this lap.

## The reviewer's coverage note

Not a finding, but it was right about the test file's claims, so it is acted on in the
same change:

- **Codex's own pending intent** was not exercised through the real command. One test now
  does it: an unfinished revision in Codex's controller state refuses a takeover with
  Codex as the inactive target and as the source, and is withdrawn through the Codex host
  with `host: codex`, the original kept in `withdrawn_intent`. It passes today.
- **Missing-source cases in the nested layout** are now covered for a Claude source
  (passing) and a Codex source (failing with I1-1).
- A refusal's snapshot now also compares the bytes of every `amc-*.json` in the Git common
  directory, which is where Codex keeps its saved state.
- The file's opening lines said "withdrawal on either host" when every withdrawal named
  the Claude host; they now say what is covered.

Codex's pending questions (as distinct from a revision), its wave gate and its controller
recovery are still exercised only by Codex's own tests.

## Suites after this change

Claude: 137 tests, 135 pass, and the two Codex-source tests fail as described. The shared
and Codex suites are not rerun: nothing under `common/` or `codex/` changed, and the only
file changed under `claude/` is `tests/test_takeover.py`. Codex measured 142 and 275 at
`84c2d9bf`.

```amc-review-triage
{
  "actor": "orchestrator",
  "policy": {
    "path": "docs/supporting/review-policy.md",
    "sha256": "39731d5f9c05dfb9f5ea885d944b0e68548858389ae0e4c788f343239deef345"
  },
  "review": {
    "path": "docs/supporting/deliverables-claude/review/implementation-lap-1.md",
    "sha256": "47b48315428a00b807d03807cce9f705ab9d0eb8332b44657daa1d34320f6107"
  },
  "findings": [
    {
      "id": "I1-1",
      "original_severity": "BLOCKING",
      "severity": "BLOCKING",
      "disposition": "blocking",
      "origin": "new functionality",
      "issue": "P5 implementation I1-1: a takeover from Codex ignores the source installation that is named",
      "location": "codex/scripts/amc_manage.py:371; claude/tests/test_takeover.py",
      "requirement": "C1: accept explicit source roots in either direction, validate the source manifest and host identity against the recorded active host and require its boundary hooks; a missing or wrong adapter refuses without changing state.",
      "trigger": "With Codex active, `transition claude --source-root <a root that is not the Codex installation>`.",
      "impact": "The takeover succeeds on the evidence of a different installation's boundary, so the selected source is never shown to be clear and the active host changes.",
      "evidence": "The line was written in ea4325b6. The two new tests in claude/tests/test_takeover.py fail with exit 0 and `resume: /amc:plan` (no index) and `resume: /amc:intake` (nested), matching the reviewer's table.",
      "reason": "It is the agreed acceptance for P5 and C1, and step 8 of the approved plan claimed both directions.",
      "recovery": "The tests are added on the Claude side and fail until the runtime is corrected. The runtime correction is Codex's (H3 in docs/supporting/deliverables-claude/codex-handback.md); the tests then pass unedited."
    },
    {
      "id": "I1-2",
      "original_severity": "MINOR",
      "severity": "MINOR",
      "disposition": "deferred",
      "origin": "new functionality",
      "issue": "P5 implementation I1-2: an unknown reviewer attempt state is classified as withdrawable",
      "location": "claude/scripts/amc_host.py:676; claude/scripts/amc_codex_review.py:945",
      "requirement": "The hook's own contract: a malformed marker or manifest raises, so unknown state refuses.",
      "trigger": "A manifest whose state is a string the route does not write, with no live process and no final-reply evidence.",
      "impact": "A damaged or future-version manifest can be settled by a withdrawal as if its state were understood.",
      "evidence": "The reviewer's focused fixture: `context --boundary` exited 0 with `review-attempt`, and a committed withdrawal wrote `withdrawn.json`. `_boundary` checks only that the state is a string.",
      "reason": "The route does not write such a state, a valid completed result stays protected, and no normal-flow harm was shown; the reviewer asked that it not be fixed in this lap.",
      "recovery": "Validate the manifest's state against the supported set before classifying, refusing an unknown one without changing the attempt, when the owner schedules it."
    }
  ]
}
```
