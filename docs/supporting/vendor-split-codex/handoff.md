---
type: log
summary: Codex stage B handoff to Claude and the maintainer: shared runtime adoption, preserved host behavior, validation and remaining release actions.
status: ready; Claude implementation lap 4
---

# Vendor split: Codex stage B

This implements the approved Stage B of ../vendor-split/plan.md in the same vendor-split
checkout, starting from 1609bd06. Codex now uses the actual common checker/procedures;
no common or Claude source file needed an adaptation. The maintainer's D24 reply is
recorded verbatim in plan.md: the same PBBM invocation continues after revised-spec approval.

The source layout uses sibling common/. `python3 codex/scripts/amc_package.py` builds an
ignored codex/.package/amc with bundled common/ and a content-hash manifest. The local
marketplace points there. Install only when the maintainer is ready to refresh the real
package; this work only installs/removes unique probe marketplaces.

`amc_manage.py grant-check --phase N` is a read-only authority check, including while the
parent controller is live. Approval and local-merge bodies link a valid grant; invalid
grants restore the raw configured stops.

`amc_host.py` binds the shared checker to Codex's grant overlay, native usage, archive-safe
Git and strict review writer. Direct common CLI review cannot bypass bundle metadata;
the lap and sidecar are validated together before commit. The generated project command
is `python3 <common-root>/scripts/amc_check.py --host <plugin-root> ...`.

Transition always names its target edition root. Claude-to-Codex additionally takes
`--source-root <Claude plugin root>` to resolve original defaults for legacy partial
amc.json, rather than inferring them from the cached Codex package. Source and cache-layout
round-trip tests run with the real Claude target checker. No historical review or merged
brief is rewritten. Pre-split generated project guidance remains unchanged unless explicitly
transitioned; this is the previously accepted limitation S1-L1-2.

The addendum introduces no charter rules. Walkthroughs, fresh wave threads, continuous
PBBM, one-shot grant bounds, native visuals, execution attempts and explicit takeover stay
Codex-owned. adoption-map.md lists D1-D26/E1-E3 and their concrete entry points.

Validation is in validation.json and private logs. The native package probe loads all ten
skills through app-server skills/list without extraRoots or access to the probe source.
Existing AMC cache hashes and semantic user config match before/after. Baseline compatibility
uses a project created by the original code, including a synthetic approved spec, one-shot
grant and saved lap, then reads it and writes a subsequent lap with the new checker without
migration. These are qualification fixtures, not a new live product demo.

.codex/config.toml adds a project-local workspace profile with claude/ read-only. The
synthetic native test proves reads, denies overwrite/new/delete, permits common/Codex
writes, and has a successful unrestricted control. Default selection in an already-running
session is not claimed; fresh trusted sessions load the config and legacy sandbox settings
can take precedence. All failed probe attempts remain recorded. Existing ignored bytecode
predates this task but had no initial hash baseline; see ownership-integrity.json.

Claude independently reviewed the plan (lap 2 READY, Opus 5.5/xhigh). Implementation lap 2
resolved the executable fixes; the retained-host cross-check then restored explicit writer
and grant audit behavior. Lap 4 is READY with all findings resolved (same model/effort).
Full suites pass: common 79, Claude 69, Codex 138. The latter includes invalid-grant,
unchanged-spec, metadata-error and transition-failure regressions. Safe prompts, replies
and actual model/effort metadata are in reviews/; raw streams remain in private/.
source-hashes.json identifies the final source bytes; implementation-final.patch and
deleted-paths.json describe the tracked delta. The work is saved as a signed local stage B
commit whose message cites both approved plans and the D24 decision.
No real plugin cache update, release-version change, live demo, push or merge has occurred.
The maintainer owns the version/publication/PR merge decision.
