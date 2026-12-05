---
type: review
summary: Second implementation review: all earlier findings resolved; seven minor edits.
lap: 2
verdict: ready with edits
reviewer: claude
claude_session: cff8f773-bf8a-46f5-889f-c6d625c5e55c
reviewer_model: claude-opus-5-5
reviewer_effort: xhigh
bundle_hash: 211bb1ac9ea5234d1ee446c08a86997558c581fdf892c39a9d4dcc6d1774a5f1
---

# Claude lap 2

## Prompt

Re-review the revised AMC Codex implementation after implementation lap 1. That lap's concise record contains all 23 open findings, numbered 1-23; report resolved entries by those numbers, then any remaining consequential findings. The assessment maps every fix. Current source and tests are supplied in full (not the old raw bundle). Native namespaced skills are now $amc:intake etc; all eight were discovered from installed cache after source removal. All 108 source tests and 124 unchanged Claude-root tests pass. The exact Opus 5.5/xhigh requirement persists. Design was ready in design lap 2. A live synthetic phase is underway and has successfully preserved builders/worktrees across two fixture-caused stops, recording labelled synthetic decisions; owner project-t acceptance is still pending and not claimed. Review behavior and audit/authority contracts, not cosmetic churn. The local consent receipt is deliberately not cryptographic human proof; policy/instructions plus active-agent/stage guards are the boundary. Complete-project takeover handles no-next-action gracefully instead of refusing a host change. No original Claude files are changed or source-repo commits made. Verdict ready only when no blocking issues remain; report concrete minimal fixes otherwise.

## Reply

### Earlier findings

1. **RESOLVED** — codex/scripts/amc_run.py:238 calls wait_turn(turn['id'], timeout=None), and codex/scripts/amc_rpc.py:92-100 then pumps with no deadline, relying on the reader's 'App-server closed' ProtocolError (amc_rpc.py:35).
2. **RESOLVED** — codex/reference/stage-common.md:219-222 now passes the template-filled "$P" as --prompt and keeps $P.json.prompt.txt private, and codex/scripts/amc_review.py:39-41,130-133 records input paths, revisions and hashes plus bundle_hash in the metadata.
3. **RESOLVED** — codex/scripts/amc_check.py:450-467 requires --meta for new Claude laps (provider, model, effort, session and bundle_hash checked; --reviewed must match head), writes them into the frontmatter at amc_check.py:412-417 and writes the lap-<k>.meta.json sibling.
4. **RESOLVED** — codex/scripts/amc_review.py:45-51 rejects a diff without --path scopes and appends them after `--`; host-codex.md:57-58 requires the brief's files or the document paths on every lap, and test_runtime.py:207-211 shows sibling changes are left out.
5. **RESOLVED** — codex/scripts/amc_state.py:46-47 makes a project with amc.json but no sidecar Claude-origin, amc_manage.py:42 works out the origin before writing amc.json, and amc_run.py:201-203 plus test_runtime.py:239-244 refuse it until transition.
6. **RESOLVED** — codex/scripts/amc_manage.py:267 (guided) and :229 (transition) clear the shared common-directory receipt, amc_state.py:125 and amc_manage.py:79-80 require main's spec hash, and test_runtime.py:231-238 cover both cross-branch cases.
7. **RESOLVED** — codex/scripts/amc_run.py:110-123 warns once on telemetry faults and flags worker-tracking failure, which then fails completion at :240, and amc_run.py:70-75 returns success:false for malformed dynamic-tool calls.
8. **RESOLVED** — codex/scripts/amc_run.py:144-145 matches design_writer with a regex and registers stage_label() (amc_run.py:125-126), which includes the phase; test_runtime.py:255-256 checks role design_writer and stage 'plan phase 2'.
9. **RESOLVED** — codex/scripts/amc_run.py:212-217 revokes the receipt, saves state and returns 'paused' with a scope-complete message once every granted phase has a closeout on main (amc_state.py:113-116).
10. **RESOLVED** — codex/scripts/amc_run.py:199-200 initializes a new project's settings before the first stage, and amc_run.py:221 uses rev-parse --verify -q HEAD with check=False or None.
11. **RESOLVED** — codex/scripts/amc_run.py:47-48 stores non-durable prompts under control_pending without changing state, so the check at :163 asks again; test_runtime.py:257-262 proves the question survives a launch without a terminal.
12. **RESOLVED** — codex/scripts/amc_manage.py:68 asks for [SECRET:<name>] placeholders, host-codex.md:17-18 requires redaction before any commit, and intake.md:64-66 commits the controller decision records with intake.md.
13. **RESOLVED** — codex/scripts/amc_state.py:143, README.md:57-59 and settings.md:24 now call the receipt an audit guard, and amc_manage.py:76-77 refuses while a run lock is held or CODEX_THREAD_ID/CODEX_SESSION_ID is set (test_runtime.py:245-248).
14. **RESOLVED** — codex/scripts/amc_check.py:159-164 re-raises ValueError/OSError from effective_settings as CheckError, and test_runtime.py:263-265 shows a malformed sidecar exits 1 with FAIL.
15. **RESOLVED** — codex/scripts/amc_check.py:710-714 uses amc_usage.summary (amc_usage.py:147-156), which returns only cached windows and per-provider/role totals, and test_runtime.py:266-271 asserts no transcript scan and no sessions key.
16. **RESOLVED** — codex/scripts/amc_manage.py:217 falls back to '(all phases complete)' when next is None, and the guidance and handoff at amc_manage.py:118,221 write <plugin-root> instead of absolute paths.
17. **RESOLVED** — codex/scripts/amc_manage.py:152-157 compares only the `phases` frontmatter of main and the checkout, and README.md:76-77 documents that approved phase-local corrections are allowed.
18. **RESOLVED** — codex/scripts/amc_manage.py:176-181 merges amc.json over defaults.json updated with claude-bindings.json for a Claude source, and test_runtime.py:244 asserts the recorded Claude writer is sonnet.
19. **RESOLVED** — codex/reference/stage-common.md:107 and :359 now both say provider `codex`, count 1.
20. **RESOLVED** — codex/reference/risk-questions.md:36-38 points to the AGENTS.md and host-codex.md facts, and codex/AGENTS.md:14-17 lists the probed releases and capabilities.
21. **RESOLVED** — codex/GLOSSARY.md:44 no longer mentions a progress-page address, and codex/GLOSSARY.md:55-59 adds controller, guided, one-shot grant, host transition and the Codex settings file.
22. **RESOLVED** — codex/scripts/amc_usage.py:174-180 adds a register subcommand, and host-codex.md:34-37 requires registering ordinary-chat workers and the orchestrator, reporting the orchestrator as unknown when its id is not exposed.
23. **RESOLVED** — codex/reference/stages/merge.md:79-80 and stage-common.md:281-282 add 'Authorized by one-shot grant <grant.approval_record>' to the local merge commit and to no-stop approval commits.

### Findings

1. **MINOR** — `codex/scripts/amc_manage.py:267` — `guided` runs clean(root) before revoke(root), so a user with uncommitted work who wants to end one-shot is refused and the local receipt stays valid; a request that only reduces authority fails without taking effect. **Fix:** Call revoke(root) before clean(root) in the guided branch, so the receipt is cleared even when committing the sidecar change is refused.
2. **MINOR** — `codex/scripts/amc_manage.py:87` — authorize accepts a subset such as --phases 2 while phase 1 has no closeout on main; grant_valid then fails for the active phase, and amc_run.py:218 says the grant 'expired or is invalid' even though nothing expired. **Fix:** Require min(phases) to equal the first phase without `main:docs/phase-<n>/closeout.md` and reject other subsets with that reason.
3. **MINOR** — `codex/scripts/amc_run.py:218` — An approved spec-change proposal applied on amc/phase-N during one-shot (a normal plan path) invalidates the grant by design. The controller then exits 1 and tells the user to authorize again, which amc_manage.py:79-80 refuses until the phase merges. **Fix:** When a one-shot sidecar's grant fails, save state and return 'paused' with the specific reason (spec changed since authorization, or active phase outside the grant) and the `amc_manage.py guided` command, instead of raising.
4. **MINOR** — `codex/scripts/amc_run.py:160` — Neither recover() nor boundary() (amc_manage.py:132) checks amc-transition.json. After a failed transition to codex, the uncommitted sidecar already says codex, and two generic prompts (stale lock, keep dirty work) can let a stage run on settings the target never validated. **Fix:** In recover() and boundary(), refuse while amc-transition.json in the Git common directory has state 'writing' or 'failed', naming its recorded files and the manual recovery step.
5. **MINOR** — `codex/scripts/amc_review.py:157` — The raw evidence bundle `$P.json.prompt.txt` is written with Path.write_text, so it gets default umask permissions (usually 0644) in /tmp, unlike the mkstemp-based 0600 reply and metadata files; this contradicts the 'keep raw bundles private' rule. **Fix:** Write the prompt file with mode 0o600 (for example os.open with O_CREAT|O_EXCL|O_WRONLY, 0o600, or the existing atomic writer).
6. **MINOR** — `codex/reference/settings.md:14` — The settings procedure shows and validates `<check> settings`, whose output includes the one-shot overlay (stops: []). A settings writer that saves that output back to amc.json would persist the grant's waived stops beyond the grant, contrary to RULE-13's 'Shared stops are unchanged'. **Fix:** State that changes are applied to amc.json's own keys only and that `<check> settings` output (with its grant overlay) is never written back to amc.json.
7. **MINOR** — `codex/scripts/amc_run.py:237` — The --argument (the rough-idea path) goes into every stage prompt for every invocation, including the identical rerun the README suggests. session.md:66 tells a phase stage to treat an argument as a possible spec revision request. **Fix:** Pass the argument to self.prompt only when status['stage'] is 'intake', and an empty argument otherwise.

**Verdict:** ready with edits

## Open findings

1. **L2-1** **MINOR** — `codex/scripts/amc_manage.py:267` — `guided` runs clean(root) before revoke(root), so a user with uncommitted work who wants to end one-shot is refused and the local receipt stays valid; a request that only reduces authority fails without taking effect. **Fix:** Call revoke(root) before clean(root) in the guided branch, so the receipt is cleared even when committing the sidecar change is refused.
2. **L2-2** **MINOR** — `codex/scripts/amc_manage.py:87` — authorize accepts a subset such as --phases 2 while phase 1 has no closeout on main; grant_valid then fails for the active phase, and amc_run.py:218 says the grant 'expired or is invalid' even though nothing expired. **Fix:** Require min(phases) to equal the first phase without `main:docs/phase-<n>/closeout.md` and reject other subsets with that reason.
3. **L2-3** **MINOR** — `codex/scripts/amc_run.py:218` — An approved spec-change proposal applied on amc/phase-N during one-shot (a normal plan path) invalidates the grant by design. The controller then exits 1 and tells the user to authorize again, which amc_manage.py:79-80 refuses until the phase merges. **Fix:** When a one-shot sidecar's grant fails, save state and return 'paused' with the specific reason (spec changed since authorization, or active phase outside the grant) and the `amc_manage.py guided` command, instead of raising.
4. **L2-4** **MINOR** — `codex/scripts/amc_run.py:160` — Neither recover() nor boundary() (amc_manage.py:132) checks amc-transition.json. After a failed transition to codex, the uncommitted sidecar already says codex, and two generic prompts (stale lock, keep dirty work) can let a stage run on settings the target never validated. **Fix:** In recover() and boundary(), refuse while amc-transition.json in the Git common directory has state 'writing' or 'failed', naming its recorded files and the manual recovery step.
5. **L2-5** **MINOR** — `codex/scripts/amc_review.py:157` — The raw evidence bundle `$P.json.prompt.txt` is written with Path.write_text, so it gets default umask permissions (usually 0644) in /tmp, unlike the mkstemp-based 0600 reply and metadata files; this contradicts the 'keep raw bundles private' rule. **Fix:** Write the prompt file with mode 0o600 (for example os.open with O_CREAT|O_EXCL|O_WRONLY, 0o600, or the existing atomic writer).
6. **L2-6** **MINOR** — `codex/reference/settings.md:14` — The settings procedure shows and validates `<check> settings`, whose output includes the one-shot overlay (stops: []). A settings writer that saves that output back to amc.json would persist the grant's waived stops beyond the grant, contrary to RULE-13's 'Shared stops are unchanged'. **Fix:** State that changes are applied to amc.json's own keys only and that `<check> settings` output (with its grant overlay) is never written back to amc.json.
7. **L2-7** **MINOR** — `codex/scripts/amc_run.py:237` — The --argument (the rough-idea path) goes into every stage prompt for every invocation, including the identical rerun the README suggests. session.md:66 tells a phase stage to treat an argument as a possible spec revision request. **Fix:** Pass the argument to self.prompt only when status['stage'] is 'intake', and an empty argument otherwise.

## Input archive

Exact supplied source/test bundle: implementation-lap-2.bundle.txt.
