---
type: supporting
summary: Proposed Claude-owned reviewer-continuity adaptation after shared/Codex plan approval; no Claude file is edited by Codex.
---

# Claude edition handoff

The owner requested one fresh independent reviewer per subject, retained across correction
laps. See plan.md for the proposed common metadata, evidence, context and recovery contract.
This is a draft handoff: no implementation begins until the required plan/rule gates pass.

Claude owns its host transport, instructions, tests and addendum. The current Claude host
invokes fresh `codex exec` and extracts only session-level metadata; it must bind each
resumed result to the actual native turn and exact subject/source/evidence chain, preserve
legacy records, and check both new message and retained native context. A plain `exec
resume` call without those controls does not qualify. Use native app-server if the exec
surface cannot expose the required controls/counters; propose and review its exact file
inventory before coding. Do not import Codex-edition source across the ownership boundary.

`claude-protected-wording.diff` is the exact proposed replacement against the current
attributed `claude/CHARTER.md`, supplied in full in the review packet. It explicitly starts
a fresh independent reviewer and requires complete evidence for every replacement.
Only maintainer/Claude action may apply it; Codex has not modified that file.

The existing `codex_lap_meta` helper uses `setdefault` for model/effort from the first
`turn_context`. Bind each resumed result to its MATCHING native turn_context instead;
prove turn IDs, model/effort and packet/reply chain for every lap. Do not relabel the first
turn's values as evidence for later turns. New continued-lap requirements are gated on
qualified adapter support; unchanged fresh-session legacy records remain valid during
RC1/RC2 rollout. Inability to verify resume uses the qualified fresh path.

Keep artifacts, UI design, stage clear/approval behavior and edition offerings unchanged.
Plan this adapter separately, obtain an independent plan review and maintainer approval,
then implementation review. Common changes land only after both editions adapt and all
three suites plus cross-host cases pass. Any later work-record driver is separately included in RC-code before formal use; it
does not establish Claude-edition integration or release readiness. P2 finishes first
using the existing fresh route, before any RC product implementation.
