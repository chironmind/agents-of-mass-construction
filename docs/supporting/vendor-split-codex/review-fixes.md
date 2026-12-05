---
type: log
summary: Dispositions of Claude implementation lap 1, with targeted regressions and additional inspected fixes.
---

# Implementation lap 1

1. **Blocking, D24:** store before_spec_hash and request_commit in the pending revision.
   A done outcome with unchanged approved spec becomes a saved pause, leaving the request
   pending. Changed approved main spec is required before chain setup. Tests cover stopped,
   unchanged-done, and changed-approved continuation in the same invocation.
2. **Minor, secrets in revision:** the PBBM skill and host relay replace secrets with
   [SECRET:<name>] before passing/recording the otherwise verbatim request.
3. **Minor, metadata diagnostics:** OSError/ValueError become common CheckError after both
   partial outputs are removed. Actual CLI tests cover missing and malformed metadata,
   FAIL diagnostics, no traceback and no partial pair.
4. **Minor, transition failure coverage:** an actual synthetic target has valid manifest,
   defaults and common layout but rejects settings. The regression verifies failed journal,
   retained lock, preserved edited files and the actual rejecting diagnostic.
5. **Minor, project files binding:** Project files now names AGENTS.md and the settings
   commit message, with an explicit link to Host-specific files.
6. **Minor, broken sentence:** archive operations explicitly separates journalled merge,
   switch and commit-all from ordinary check-only commits.

Additional inspected changes since the first review snapshot:
- Runtime allowlist includes demo/permissions.toml and demo/rough-idea.md, both referenced
  by package documentation. Native install/cache/ten-skills/config preservation probe passes
  again on these bytes. README names actual remove/add commands, not an unavailable update.
- Lap pair verification checks reviewed base/head against metadata, with a tampered-head
  regression; it cannot pass on a mismatched reviewed revision.
- Root AGENTS.md documents the approved local read-only Claude profile.

No shared/Claude source changed. Complete test results are in validation.json. Raw review
streams remain ignored; public prompts/replies and metadata have been scanned for likely
secret patterns, with no matches. No redaction was needed in these synthetic/work records.
