---
type: plan
summary: Vendor-split stage B implementation details for the approved Codex handoff, retaining host decisions and deleting shared copies.
status: complete; Claude plan lap 2 and implementation lap 4 ready
---

# Codex stage B

Authority: the maintainer approved `docs/supporting/vendor-split/plan.md`, including its
Stage B list, Q2/Q4/Q5/Q6 and D1–D26. The current request hands that work to Codex in this
same `vendor-split` checkout. Baseline is `1609bd06`; baseline.json retains source hashes.
The old codex/AGENTS.md copy prohibition is superseded by that approved split and handoff.
This implements those decisions; it does not change common charter policy or the Claude
edition. No push, merge, release-version choice, real demo reset or live AMC installation.

## 1. Resolve and package one common source

- Add a small Codex paths/loader layer. In this checkout, common root is ../common; in a
  built package it is ./common. Resolve from the installed script/skill path, never a saved
  absolute source path or cwd. Missing common is an actionable install error.
- A deterministic stdlib build command copies runtime Codex files and the actual common
  runtime files into ignored codex/.package/amc, with a file-hash manifest. No common source
  copies are tracked under codex/. Only this marked generated destination may be refreshed;
  reject an unrelated output, symlink, or any destination containing an input file. Use an explicit runtime input allowlist, which never includes .package, tests or bytecode. Record actual input hashes so stale builds are identifiable.
- Point Codex's local marketplace at ./.package/amc and document build-before-install.
  A cache copy contains all runtime dependencies; no link back to this checkout or Claude.
- Probe a unique temporary local marketplace with the real Codex CLI: install a package
  with its common files, inspect cached skills, and run the cached checker/host commands
  after the source is unavailable. Preserve results, remove only the probe's own install
  and marketplace, and verify the existing AMC cache/config entries are preserved. Do not
  repurpose HOME or CODEX_HOME. This is a local packaging probe, not a product demo.

## 2. Bind the common checker to Codex

- Delete codex/scripts/amc_check.py. A loader imports the one common implementation and
  binds --host/codex defaults; host scripts and tests import this same live module.
- Add codex/scripts/amc_host.py: `$amc:` prefix, native usage summary, dirty inventory,
  optional usage/audit command routes, the existing effective-settings overlay and existing
  archive-safe Git. Translate errors to the common checker contract, retaining diagnostics.
- Split defaults: Codex keeps models, efforts, roles, design off and usage (spawn estimate 2).
  Merge common defaults for project initialization; use raw settings for writes, transition
  and grant-expiry checks. Never persist one-shot's stop overlay in amc.json.
- Route every shared check through these hooks, including status/dirty, diff, snapshot/stray,
  approve and issues. Test real archive exclusion and active-file detection through the
  common CLI and in-process loader, not just the host helper in isolation.
- Retain stricter Claude bundle validation and committed lap metadata in amc_review.py.
  Its host review handler validates provider/model/effort/session, bundle hash and inputs,
  stages lap-N.meta.json before invoking common's lap writer, and rolls both outputs back on any failure. Direct `<check> review` is overridden by that same host handler, so no route bypasses it. The transport supplies
  the common procedure's P.meta.json from its actual result and never guesses metadata.
  Allow explicit project, host-package and common-root bundle inputs with distinct provenance.

## 3. Adopt the shared procedures, preserve host behavior

- Rewrite skills with resolved Plugin root, Common root and Host file bindings. Read shared
  session/stages/templates/charter/glossary from common; read host addendum, host glossary,
  agents and native procedures from Codex. Update controller prompts and all path callers.
- Remove duplicate shared references (session, stage-common, settings, risk questions,
  stages), shared templates, schema and test_amc_check.py. Keep project-agents, handoff and
  visual-check templates and native visuals/offerings references.
- Implement every named host action, including Approval, Settings and progress subactions.
  D6 walkthrough stays a real explanatory option, not approval. D7 acts on approval here.
  D9 writes a handoff at each stage end. D12 preserves preflight reuse and exact failures.
  D15 retains controller-owned wave decisions and automatic fresh threads. D18/D19 retain
  one-shot bounds and native usage. D21 binds common text's Git/status commands to Codex's
  archive wrapper/dirty check, as well as binding the deterministic Git hook.
- D22 retains native visuals, supplied designs, image/browser capability limits, visual
  closeout evidence and worker-specific asset scope. D25 keeps execution records, all retry
  attempts and tool-free review notes; shared prompts do not assume a tool-enabled Claude.
- Adopt D3/D4 in the checker hand-in: Must read/read accounting, incomplete-round retry,
  whole document inputs/charter/glossaries, or brief/inputs/project glossary/diff/touched
  files for a code change. Keep host-model hand-ins and brief model fields native.
- D24 remains a Codex skill route with the exact user argument, revised-spec review/approval
  and no work against the superseded spec. The maintainer confirmed continuation after revised-spec approval in this same invocation (decision below). A stopped or rejected spec never authorizes the chain.
- Write the Codex charter addendum from the approved common rule IDs and retained host
  decisions, adding no rules; replace the copied glossary with host terms. Update PROPOSALS,
  origin provenance, README and AGENTS for the split. Do not migrate old generated project
  guidance silently (approved S1-L1-2); new setup and explicit transition use current paths.

## 4. Restore transition and ownership enforcement

- Transition targets claude/ and the target's common checker with --host. Read the actual
  target defaults, preserve historical reviews/merged briefs/owner guidance, retain failure
  locks/journals and clean saved-boundary restrictions. Both interchange tests must run,
  not skip. Test raw shared stops with an expired or completed grant during takeover.
- Add a repository-local named Codex permission profile extending :workspace with claude/
  read-only. It changes no global setting, network policy or signing setup. Explain trust,
  older sandbox setting precedence and the fact that an already-running session does not
  retroactively gain this profile. Probe identical rules in an isolated fixture: reads
  succeed, writes/deletion under claude fail, common/codex writes remain available.
- Running Claude tests is allowed; editing claude/ is not. Redirect test scratch/bytecode
  to this work's private directory. Verify all baseline Claude file hashes at the end.

## 5. Checks, review and delivery

- Baseline and final: run common, Claude and Codex suites as separate Python processes.
  Move unique Codex checks out of the deleted duplicated test suite rather than dropping
  their coverage. New tests exercise real shared hooks, raw/effective settings, strict
  review metadata, cached-root isolation, transition, and reference/charter resolution.
- A path/section test covers all shared and host reference links and named host actions.
  An addendum test checks every referenced rule exists in common. Verify retained D6–D26
  decisions against an explicit adoption map and the package's actual call sites.
- Probe native package loading and filesystem policy, current reviewer isolation and actual
  model/effort. Current observed CLI: Codex 0.166.0, Claude Code 2.1.319 (a new Claude release
  since 0.2 qualification). Limit claims to what is exercised; document remaining demo work.
- Claude Opus 5.5/xhigh reviews this plan and the implementation. Save prompts, replies,
  actual model/effort, hashes and complete failure streams. Follow RULE-12: focused later
  laps, at most five by default, explicit post-cap coverage and real owner decisions where
  required. A failed transport is an attempt, not a completed lap or permission to substitute.
- Shared changes, if integration exposes a required neutral binding, remain small and must
  pass all suites. No Codex-only behavior is moved into common and no Claude file is edited.
  If Claude must adapt, write a precise handoff and await that vendor's fix on this branch.
- Deliver source, exact patch/hashes, validation, adoption map and a handoff to Claude for
  review. The maintainer controls release version, publication and PR merge; no push here.

## Clarification, verbatim

Asked: "One discrepancy in D24: Claude’s handoff says `$amc:pbbm <spec change>` resumes the phase chain after the revised spec is approved, but the current Codex skill stops after that spec stage. Should this refactor make it continue in the same invocation after approval, or preserve the current stop?"
Options: "Continue after spec approval (Recommended)" | "Preserve the current spec-stage stop"
Answer: "Continue after spec approval (Recommended)".

D24 therefore continues the existing invocation after the revised spec is approved; a rejection or stop still ends it. The implementation and adoption map cite this decision and a regression pins the complete route.

## Official sources

Fetched 2026-11-06:
- https://developers.openai.com/plugins/build/plugins — portable root manifest, local
  marketplace path resolution and supported native install surfaces.
- https://learn.chatgpt.com/docs/permissions — named profiles, read-only subpaths, parent
  profile protections and legacy sandbox precedence.
Live CLI help and bounded probes qualify this machine separately from current web docs.

## Plan lap 1 dispositions and concrete contracts

1. **One core instance.** `amc_core` reuses the common CLI's `__main__` by real path, or
   imports the common checker under a single stable module key. It binds the host once.
   The host uses only injected `core`; it never imports the loader. Its Git hook calls
   subprocess-based amc_state/amc_git, never core Git. The settings overlay validates the
   grant through raw files, approval/frontmatter and subprocess Git; it never calls
   effective `load_settings`. CLI/in-process regression proves one binding and no re-entry.
2. **Git contract.** Current common calls: status, diff, show, rev-parse, cat-file, ls-tree,
   branch --show-current, log (read); add of explicit approved document paths and commit
   (write). Status excludes archive traversal; diff/path reads exclude archive explicitly;
   explicit archive reads/writes are refused. Add allows only explicit non-archive paths;
   commit uses amc_git protection. Other mutation commands are refused through the common
   hook when exclusion is enabled. The host's stage-command bindings route merge, switch,
   commit and worktree remove through the existing guarded script. Tests cover reads,
   staging, commit and unknown commands; no new common Git caller is silently permitted.
3. **Review atomicity.** The host register hook overrides `review` with amc_review's
   strict writer using the injected core. Require bundle hash and nonempty labelled
   inputs, model/effort/session, and matching reviewed head. Reject reused output paths.
   Stage the sidecar before the common writer and remove partial outputs on failure.
   A lap validation command checks that the persisted pair match before commit; both
   direct common CLI and host action use this same path.
4. **Transition.** Target root is an explicit CLI argument, never a guessed sibling of
   the installed package. Validate Claude .claude-plugin/plugin.json, and its sibling
   common checker; validate Codex plugin.json and its resolved common. Cache-layout
   transition tests exercise this explicit target; missing targets give an actionable error.
5. **D24.** Answer received and recorded verbatim above. No unresolved delivery decision.
6. **Package probe.** Assert paths/defaults/host and AMC runtime module realpaths remain
   within the installed cache. Runtime allowlist resolves the generated-output nesting.
7. **Preflight.** Package identity hashes both Codex and common runtime inputs (the build
   manifest in a cache, computed from the same input list in the checkout). A changed
   common input invalidates saved preflight reuse.
8. **Path audit.** Test runtime path tokens and removed paths in skills, agents, references,
   templates and script instructions, in both source and generated layouts.
9. **Claude protection.** Compare the complete Claude file set, including ignored files,
   and content hashes against baseline; redirect bytecode and scratch outside Claude.
10. **Compatibility.** Save a baseline-created project fixture before edits, then run
    status, raw/effective settings, dirty and a new strict lap with the new checker.
11. **Defaults.** Baseline Codex common keys exactly equal common/defaults.json; no new
    project shared default changes. Record that equality in the adoption map.
12. **Provenance.** Bundle inputs retain root labels (project/plugin/common), relative
    paths and SHA256, plus a package hash. Cache absolute paths stay private.
13. **Review evidence.** Raw transport streams remain in ignored private/. Public
    review records contain inspected prompts and structured metadata/replies only; scan
    for secrets and redact if required, recording any redaction.
14. **Ownership probe.** CLI 0.166 `codex sandbox` requires an explicit -P selection;
    the failed default-selection attempt is retained. Load the fixture profile with a
    command-local trust override, plus negative control without its claude restriction.
    Test profile enforcement; do not claim default profile selection was probed by that
    subcommand or that an existing session adopts new configuration.

## Implementation discoveries

- Both transition directions use explicit edition roots. Claude-to-Codex additionally
  requires --source-root, because pre-split projects may keep only shared overrides in
  amc.json; guessing Codex defaults would silently misrecord their original Claude roles.
- The profile syntax was valid. CLI dotted-key overrides treated quotes literally; a
  complete inline `projects` table correctly supplies command-local trust. The final
  native probe loads the actual project-local profile without inline permission overrides,
  and its unrestricted control permits the synthetic write. No user config was changed.
- Stage B deletes only duplicate shared tests and unused copied Claude usage readers.
  Native usage/grants/evidence/archive/relay/asset tests remain, and both interchange tests
  now execute. Shared tests run separately with each host's own suite.
