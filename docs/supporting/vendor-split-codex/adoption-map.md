---
type: log
summary: Stage B adoption map and retained Codex decisions, with concrete runtime entry points and evidence.
---

# Codex adoption of the vendor split

Authority: ../vendor-split/plan.md and this work's plan.md. Claude plan lap 2 is READY
(Opus 5.5, xhigh). The maintainer confirmed D24's question/options/answer verbatim in the
plan. The final change commit should cite that plan and D24, as well as stage B.

| Decision | Stage B implementation |
|---|---|
| D1–D2 | Shared Review lap procedure: fix minor findings, gate, then another lap while available; record acceptance and exact coverage. |
| D3–D4 | Shared gate and Codex checker hand-in now require Must read/read completeness, retry incomplete rounds, and full code inputs/diff/touched files. |
| D5 | Shared owner-linked KNOWN-ISSUES and closeout rule; native candidate/issue provenance regressions retained. |
| D6–D7 | Shared inline brief; host Approval keeps spec/plan walkthrough and acts on real approval in this stage. |
| D8, D10–D11 | Shared verbatim decisions, immediate on-disk intake answers with stage-end commit, independent constraints; the host keeps Codex writer delegation. |
| D9 | Host Clear uses the checkpoint writer for a bounded committed handoff on every stage end; intake uses one writer for each answer and handoff together. |
| D12 | Tool-free Claude preflight with exact attempts; package identity hashes both roots. A common-only change invalidates saved reuse. |
| D13–D14 | Shared saved-state/lock procedures plus unchanged native controller recovery. |
| D15 | Controller owns wave questions and starts the next fresh thread after a clean checkpoint; host Clear prevents duplicate questions. |
| D16 | Shared fetch and ff-only; host archive bindings apply to shared Git instructions and deterministic calls. |
| D17 | Shared changed-key settings; host Settings keeps sidecar bindings, guided/one-shot and design off. |
| D18–D19 | Existing scoped grant and native usage ledger retained; host approval and local-merge bodies link the grant after the read-only grant-check command; a failed check restores raw stops. Raw settings bypass the overlay. Spawn estimate stays 2. |
| D20 | Shared compact status and bounded reports; Codex status remains read-only. |
| D21 | amc_host.git binds archive-safe reads/staging/commit; unclassified shared Git calls fail closed when exclusion is enabled. Stage mutations use amc_git. |
| D22 | Existing native visuals, assets and visual-check evidence remain host-owned. Host Design adds scope and closeout instructions to shared hand-ins. |
| D23 | Claude-only design artifact saving remains Claude-owned. |
| D24 | amc_pbbm --revision preserves the exact request in a decision, runs spec first, then continues this invocation after approval. Stop keeps it pending; new scope never reuses the old grant. |
| D25 | Shared scratch/metadata plus strict amc_review override: bundle inputs/hashes, lap sidecar pair, all safe execution records and private complete attempts retained. |
| D26 | Explicit target root resolves each edition's actual defaults/checker; Claude-to-Codex also names source root for legacy partial settings. History and owner text remain. |
| E1–E3 | Shared strict reply validator, agents/reference types and generated AGENTS markers. |

The removed shared default keys exactly match baseline Codex values: send_backs 2,
review_laps 5, the five caps, stops [plan, merge], risk_check spec-and-plans. No shared
default changed. All baselined common/ and claude/ source bytes remain unchanged; see
ownership-integrity.json. The initial baseline excluded preexisting ignored bytecode; all
those files predate this task by mtime/ctime, but their original hashes were not captured. No other vendor adaptation is required.

The runtime copies removed are listed in deleted-paths.json. The duplicate checker suite
and its unused Claude transcript/budget tests are covered by common/Claude suites instead;
native Codex usage, authorization, controller, assets, evidence and archive tests remain.
The earlier brittle intake wording test was removed with the duplicate procedure. Shared
immediate answer/stage-end-commit timing is authoritative; Codex writer delegation and
bounded answer/handoff batching remain explicit in host Subagent/Clear, as D9/D10 require.

The generated package contains Codex plus common, identified by a deterministic manifest.
The native CLI probe installs from a unique temporary marketplace, hides its source, loads
ten skills through native skills/list, exercises cached defaults/imports and removes only
that probe. The existing AMC cache and semantic user configuration are unchanged.
The real cache-layout transition test checks both directions with explicit target roots.

The ownership probe loads a trusted project's local profile using a command-only trust
table. Reads of Claude succeed, overwrite/new/delete fail, common/Codex writes succeed,
and the unrestricted negative control succeeds. Earlier syntax/probe failures are retained.
The repository's .codex/config.toml has those same rules; existing sessions are not
retroactively changed, and legacy sandbox settings may take precedence.

No product demo, publication, release-version bump, real installed AMC update, push or
merge was performed. Historical generated AGENTS.md/CLAUDE.md is not silently migrated.
