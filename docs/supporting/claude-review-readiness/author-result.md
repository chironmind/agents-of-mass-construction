I've adapted the Claude edition to the approved readiness policy. All three test suites pass on the combined tree, though that includes Codex's uncommitted `common/` and `codex/` work. Nothing is staged or committed, and I called no reviewer or other model. The full record is in `docs/supporting/claude-review-readiness/changes.md`.

**What changed in `claude/`:**
- **Checker (`agents/amc-checker.md`):**
  - Its task now names the project's review policy. Under the new policy, a note is blocking only for a demonstrated release failure or a regression of required behaviour. Other concerns, defensive ones included, are minor and deferred, but a missing safeguard against serious harm can still block.
  - If no policy is named, it keeps the old rule, so unadopted projects behave as before.
  - Every note now gives its trigger, consequence, evidence and, when known, its origin. It keeps its id and the checker's original severity tag.
  - The checker now also flags broken required behaviour, and tests that were weakened or removed. The note format the gate reads is unchanged.
- **Builder (`agents/amc-builder.md`):**
  - It fixes only what it is given and can't dismiss a finding.
  - A fix records the revision before the change, uses a test that fails before and passes after (or names the code path and says so), and stays narrow.
  - A test or check that newly fails is a regression: the builder repairs or reverts the fix, never weakens the test.
  - There is a new optional `fix evidence:` report line. Candidate reports keep the four-part shape Codex uses, with trigger, impact, evidence, origin and recovery inside the issue text.
- **Writer (`agents/amc-writer.md`):**
  - Same fix-only rule and richer candidate reports as the builder.
  - It touches `docs/KNOWN-ISSUES.md` only when its task names the owner's decision or a validated triage record.
  - In a closeout it never calls a deferred issue fixed, or calls a policy deferral the owner's acceptance.
- **Templates and guide:**
  - The progress page shows the reviewer's original verdict and, when `status` provides them, the effective verdict and deferred/accepted counts. Legacy projects display exactly as before.
  - The project `AGENTS.md` template and `claude/AGENTS.md` now describe the new triage.
- **Unchanged, because they carry no old review semantics:** `host-claude.md`, the scripts and the demo tools. Policy adoption is handled by the shared procedures. The maintainer addendum doesn't contradict the amended charter.
- **Tests:** four new contract tests in `claude/tests/test_host_layer.py`. Two of them fail against the old agent text, and the report-order check caught a deliberately broken builder report.

**Test results:**

| Check | Result |
|---|---|
| `claude/tests` | 72 OK |
| `common/tests` | 122 OK |
| `codex/tests` | 255 OK (run before my last two wording edits; it doesn't read Claude agent files) |
| `claude plugin validate claude` | passed, with only the expected icon/README/licence warnings |
| `plugin details` | 8 skills and 5 agents load |
| Progress page | syntax and sample-data checks pass; not tried in a live artifact |

**For the orchestrator:**
- **Checker policy isn't passed in yet.** The shared gate's checker task list (`stage-common.md` → "Pre-review gate", step 2) doesn't include the policy. Until it does, an adopted project's checker uses the stricter old rule. That means more blocking notes and send-backs, but nothing gets deferred silently.
- **The Claude tests now depend on shared files:**
  - `amc_readiness.py`, which was still uncommitted, must land with this change.
  - The progress page relies on Codex's `status` field names. If they change, it quietly falls back to showing only the original verdict.
- **The fix-protection rules also apply to legacy projects.** That adds work there, even for a minor fix.
- **Older projects keep the old wording.** Their `AGENTS.md` still says "accepted limitations" until edited.
- **Not addressed:** the deferred L1-6 (root `AGENTS.md` known-issues pointer) is outside my scope.
- **Review coverage:** as L1-8 records, the authorized implementation review covers this Claude-written portion with a same-provider (Claude) reviewer only.
