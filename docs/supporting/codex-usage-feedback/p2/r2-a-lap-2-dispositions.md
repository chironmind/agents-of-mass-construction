---
type: log
summary: Candidate fixes for all nine R2-A lap-1 findings and an additional outcome-binding regression; independent follow-up is due.
---

# R2-A lap 2 dispositions

All nine findings are addressed in code/tests, pending independent confirmation.
The approved plan, inventory, allocation and profile remain unchanged.

- **L1-1:** The complete adjacent Asked/Answer fields must match the bound record,
  including multiline conditions and the following fence boundary. A receipt claiming
  only a prefix of a longer conditional answer is refused. Ambiguous duplicate fields fail.
- **L1-2:** Current declaration paths are checked against their entire committed history.
  Working-tree deletion and committed deletion cannot restore unsplit admission.
- **L1-3:** Every scoped record now runs canonical path validation, including split
  records. result.md and a lap filename inconsistent with the effective lap are refused.
- **L1-4:** Ancestry uses the existing permitted log operation. A regression invokes
  the actual Codex host Git hook with archive exclusion enabled; no host source changed.
- **L1-5:** The declaration binds its authoritative base/source. Parent type and canonical
  subject derive document frontmatter/caps/doc_checks, or brief test/spec checks/diff.
  Required checks are retained across base/current/fix scope; omitted commands fail.
- **L1-6:** The check manifest must equal the complete derived scope: all parent documents
  or expanded brief files, plus authoritative spec/brief/plan files and deletions (null).
  Both fix and current bytes must match. A README-only subset and stale source fail.
- **L1-7:** Declared acceptances retain the original parent decision references, validated
  under the parent subject. Existing parent settlements cannot be dropped. A child's
  NOT RESOLVED does not revoke the parent acceptance or need a fabricated child answer.
- **L1-8:** Committed checker-note revisions use the same bound fix/check evidence and
  child review identity. They require follow-up while budget remains and disclose
  checked-only coverage at exhaustion, including after an originally ready reply.
  A later review covers one only when its recorded source contains the fix commit.
- **L1-9:** Unreviewed fix IDs, commits and check references stay visible after a budget
  extension. Coverage changes to follow-up due and the gate closes until review completes.

Additional author regression: status exposes the hash of reviewer-owned content through
its final Open findings section. Later outcome/decision appendices do not invalidate
an unchanged checked fix; changes to the reviewer content do. The prior failing probes
are retained in ../dump/p2-a/author-regressions.json, and new regression tests pass.

Separate suites pass: common 99, Claude 69, Codex 197. Exact hashes and logs are in
r2-a-lap-2-validation.json. Tests are synthetic, not live project migration or owner
acceptance. Branch-bound source verifies committed content; existing clean-worktree and
host submission guards remain required. R2-B and R2-I remain gated on R2-A completion.

Canonical document scope also preserves the spec-change proposal location and all wave brief paths, including malformed new files. An incomplete closeout partition cannot be bypassed by phase completion metadata; its regression test passes.
