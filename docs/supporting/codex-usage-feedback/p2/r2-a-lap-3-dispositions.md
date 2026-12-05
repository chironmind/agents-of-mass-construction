---
type: log
summary: Candidate repairs for R2-A lap-2 findings L2-1 through L2-4; independent final allocated follow-up is due.
---

# R2-A lap 3 dispositions

All four L2 findings have candidate fixes. None is claimed independently resolved.
The nine L1 findings were resolved by lap 2; they are not reopened for this review.

- **L2-1:** Compare every child lap against committed path history and its original
  reviewer-owned content. Working-tree or committed deletion cannot restore quota or
  reveal an older ready verdict. Original verdict/content edits fail. Permitted Outcome
  and User decision appendices preserve the review identity and checked-fix binding.
- **L2-2:** Require a present, parseable, valid authoritative spec in base/current/fix
  snapshots. Required change checks cannot be missing or empty. Optional doc_checks may
  be omitted from an otherwise valid spec. Invalid authority fails before trusting a
  checked-fix receipt. Regressions cover missing, malformed, omitted and empty checks.
- **L2-3:** Include the spec glossary and a plan's applicable phase spec-change proposal
  as reviewed companions, with frontmatter checks and file identity across the complete
  scope. Glossary context is also retained for other subjects. Edits and deletions after
  checks invalidate receipts. Regression tests exercise both companions.
- **L2-4:** Shared admission pins the complete relevant committed source before dispatch
  in review_scope.source_revision for every review type. Recording verifies those bytes
  still match and persists review_source separately from native provider revisions.
  Normal document and brief-set metadata keeps revisions:null. Checker-only fix
  follow-ups now settle with that actual source binding. Bookkeeping-only later commits
  may pass; source edits during review, committed or uncommitted, require a new review.

Only the three allowed common files changed. Codex and Claude source remain unchanged;
R2-B and R2-I have not started. Passing suite evidence and exact file hashes are in
r2-a-lap-3-validation.json. Tests are synthetic; no live project migration, installation,
push, merge, publication, owner acceptance or additional allowance is inferred.
