---
type: log
summary: spec-codeql-dropped: the user's answer, word for word.
---

**Asked:** Who sets up CodeQL? Your branch-rules answer requires outside PRs to pass CI and CodeQL, but the spec gives CodeQL to neither the CI phase nor the by-hand GitHub steps, so nobody would switch it on and outside PRs could never merge.

**Options:** By hand, default setup (Recommended) — Switched on in the new repo's settings (GitHub's default setup) during the release's by-hand GitHub steps, before the branch rules. No workflow file to keep up to date. | Workflow in phase 2 — A CodeQL workflow file in .github/workflows/, built and reviewed with the rest of CI in phase 2. | Drop CodeQL — The branch rules require only CI and your code-owner approval on outside PRs.

**Answer:** Drop CodeQL
