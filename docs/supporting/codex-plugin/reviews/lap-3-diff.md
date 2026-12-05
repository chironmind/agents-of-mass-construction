---
type: log
summary: Exact plan diff submitted for Claude lap 3.
status: reviewed
---

# Plan diff for lap 3

```diff
--- lap-2-plan.md
+++ plan.md
@@ -115,12 +115,16 @@
 | One-shot | Interview, review and approve the spec, then run the remaining authorised stages/phases. | Save and start a fresh stage automatically; no routine clear/continue questions. |
 
 The spec defines phases (RULE-6); each later plan splits one phase into waves (RULE-7).
-One-shot spec approval explicitly covers all those phases through local merge and sets
-`stops: []`, waiving routine plan, brief-set, wave and merge approvals. It preserves review
-and all checks. A selected subset or different merge policy must be recorded explicitly;
-publishing is never implied. Guided mode retains the chosen stops. Both stop for required
-decisions, scope changes, blockers, usage and dirty-work conflicts. Spec changes require
-spec review/approval again. Silence or elapsed time never means approval.
+One-shot spec approval records a grant: approved spec revision, authorised phases, local
+merge policy and the user's chosen stops. Its Codex-only settings overlay supplies effective
+`stops: []`, waiving routine plan, brief-set, wave and merge approvals while preserving
+reviews/checks. Shared `amc.json.stops` stays unchanged. Before each stage, validate the
+grant against the current spec and phase. Completion, spec change, guided-mode selection
+or host takeover deactivates it, immediately restoring the shared stops; an interrupted
+one-shot resumes only after revalidating that same grant. Never carry it to Claude implicitly.
+A subset or different merge policy must be explicitly approved; publishing is never implied.
+Both modes still stop for scope changes, blockers, usage and dirty-work conflicts. Spec
+changes require spec review/approval again. Silence or elapsed time never means approval.
 
 Starting a fresh thread through app-server is documented and exists in the installed
 0.166.0 schema. Direct self-clearing from a plugin has not been proved. A fresh worker
@@ -157,9 +161,11 @@
    session identity, usage and read-only evidence access with a synthetic document/diff.
    Check actual tools and customizations, not just auto-approval flags. Do not assume
    `--bare` retains the current authentication route. No auth secrets enter records.
-5. **Interchange:** hand-author minimal candidate settings, sidecar, handoff, model bindings
-   and provider-tagged review records, then exercise the unchanged Claude validators and
-   status reader. No completed Codex edition is required here. Define target preparation
+5. **Interchange:** hand-author candidate settings, sidecar, handoff, provider-tagged reviews
+   and both unstarted and merged briefs with Codex model/effort values. Check the unchanged
+   Claude validators/status reader with target roles and historical allowlist entries;
+   resolve any rejection at the design gate without rewriting merged briefs. No completed
+   Codex edition is required here. Define target preparation
    from those results; prove actual cross-edition resume in Steps 3–4. In-flight worktree
    takeover remains excluded.
 6. **Usage:** inspect available Codex rate-limit readings and parent/child events, plus
@@ -238,7 +244,8 @@
 Use the copied/adapted test suite and focused integration fixtures for the new contracts:
 package relocation; malformed/refused reviews; two-lap finding carryover; recorded approval;
 fresh-stage history; pending question; interrupted transition; dirty-work preservation;
-provider attribution; unknown/stale readings; saved-stop takeover in both directions.
+provider attribution; unknown/stale readings; saved-stop takeover in both directions;
+one-shot grant expiry, same-grant resume and unchanged shared stops after mode/host changes.
 Retain failed probe evidence. Record versions and remaining unsupported behaviours in the
 Codex edition's instructions and risk questions; leave Claude's release records untouched.
 
```
