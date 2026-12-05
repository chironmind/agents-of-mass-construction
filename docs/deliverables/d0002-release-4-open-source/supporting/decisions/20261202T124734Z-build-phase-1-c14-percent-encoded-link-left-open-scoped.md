---
type: log
summary: build-phase-1-c14-percent-encoded-link-left-open-scoped: the user's answer, word for word.
---

**Asked:** The rewrite's new link check reads a link target as the raw text between `](` and `)`. A percent-encoded target such as `](a%20b.md)` therefore counts as not resolving, so if a rewrite broke such a link, the check wouldn't catch it. A titled link such as `](a.md "t")` is cut at the space and still checks correctly. No tracked markdown file has a percent-encoded or titled link, so no planned cleanup run can hit this. The gate checker found a fix to be outside this brief, which defines a target only as `](t)`. Right now nothing handles it. The builder suggested fixing it when the cleanup briefs meet such links. I recommend leaving it open, as a line in the known issues list. What should happen to it?

**Options:** Leave it open (Recommended) — Write no code. It gets a line in the known issues list, linked to this decision. No planned run can hit it. | Fix it in this brief — A builder decodes percent-encoded targets, then the gate and review run again. This goes beyond the brief's definition of a target. | Stop — Stop the run here and save the work so far. A later /amc:pbbm picks it up.

**Answer:** Leave it open (Recommended)

Scope: candidate C14 (docs/deliverables/d0002-release-4-open-source/supporting/issue-candidates.md), tools/leak_check.py link_targets, brief wave-3/add-the-rewrites-labels-file-and-link-check of d0002 phase 1.
