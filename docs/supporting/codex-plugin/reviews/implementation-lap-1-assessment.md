---
type: log
summary: Investigation and resolution of all 23 findings from the first implementation review.
status: revised
---

# Implementation lap 1 disposition

All findings accepted; root Claude files remain unchanged. Existing tests plus ten new
regressions pass (108 total). Items describe the implementation supplied for lap 2.

| Finding | Investigation and change |
|---|---|
| 1 | Stage duration includes review and human wait; controller now calls wait_turn(timeout=None), retaining EOF/disconnect detection. |
| 2 | Full bundles would bloat closeout context. Laps contain the bounded template prompt; raw bundles stay private. Metadata records input paths/revisions/hashes. Secrets must be replaced before committing records. |
| 3 | amc_check review now requires --meta for new Claude laps, writes actual model/effort/session/base/head/bundle hash into frontmatter and a metadata sibling. Legacy Codex records remain readable. |
| 4 | Review diffs require repeated --path scopes; tests prove sibling changes are excluded. Main-checkout gate/lap inputs are accepted from the same Git repository's worktrees. |
| 5 | A shared-settings project without a sidecar is Claude-origin; controller refuses it until transition. Init computes origin before writing settings. |
| 6 | Guided selection and takeover revoke common-directory receipts across branches. Authorization and validation require the same approved spec hash on main. Regression covers switching to an old phase after main spec changes. |
| 7 | Telemetry faults warn and preserve the turn; worker-tracking faults prevent successful completion. Malformed dynamic calls return tool failures; unsupported permissions/Pending still stop. |
| 8 | Role parsing recognizes design_writer; native usage includes phase in stage labels. |
| 9 | Completed subset scope returns a normal saved pause and revokes its receipt. |
| 10 | Controller initializes a new project's settings before the first stage and handles a missing HEAD defensively. |
| 11 | Recovery prompts use a separate control_pending field; noninteractive retries still require stopped-worker confirmation. |
| 12 | Terminal asks instruct secret placeholders; host guide requires replacement before commit. Intake commits its decision records as well as intake.md. |
| 13 | Receipt claims now describe an audit guard, not human identity proof. Authorize refuses an active stage lock or CODEX_THREAD_ID/CODEX_SESSION_ID. Both markers were observed present in actual agent tool processes. |
| 14 | Sidecar/receipt parse errors become normal FAIL diagnostics in the checker. |
| 15 | Status uses cached per-provider/role totals and windows, without transcript scans or a growing session ledger. Full refresh is an explicit report operation. |
| 16 | Complete-project transition handles no next command; persisted guidance/handoff use <plugin-root>, not a local absolute path. |
| 17 | Saved transition compares phase definitions, allowing approved phase-local spec corrections. One-shot remains stricter and expires on changed spec content. |
| 18 | Claude-origin source roles merge against the packaged Claude defaults, not Codex defaults. Regression covers missing explicit roles. |
| 19 | Remaining worker gate examples now name provider codex, count 1. |
| 20 | Release-drift questions reference host-codex.md and the edition guidance's actual facts. |
| 21 | Glossary adds controller, guided, one-shot grant, host transition and Codex sidecar; removes artifact-address semantics. |
| 22 | Usage has a register command for ordinary-chat orchestrator/worker ids; unavailable parent identity is explicitly unknown. |
| 23 | One-shot approvals and local merge commit bodies cite the actual approval record. |

Additional qualification corrections: native plugin skills are namespaced, so verified
commands are $amc:intake through $amc:settings. Installed-cache tests pass without source;
the sibling-Claude interchange test runs in the source checkout only. A live phase caught
invalid test fixture settings and missing initial tests; it preserved decisions, builders,
worktrees and markers and resumed only unfinished work after labelled fixture corrections.
