---
type: log
summary: Independent Codex edition implemented and qualified; Claude review ready, owner demos pending.
status: implemented
---

# Codex edition execution

Maintainer instruction, verbatim:

> ok, please oriceed with implementation and make sure claude reviews your changes

This is implementation authority for the reviewed scope. The earlier request for exact
Claude Opus 5.5 at extra-high effort continues to apply. Implementation stays in `codex/`
and these supporting records; the original Claude plugin is unchanged. No publication or
repository commit is implied. A materially different runtime design would require a revised
plan; successful probes within the plan's native-interface/controller alternatives proceed
under this implementation instruction. Claude reviews the concrete design and changes.

## Baseline and boundaries

- Source revision: `a66aa4df3c6da828f5959b27de6f190b92a39170`.
- Codex CLI 0.166.0; Claude Code 2.1.318.
- Existing plan/review files were untracked at implementation start. Preserve them.
- No project-t files, original plugin files or global policy/configuration are edited.
- The copied source inventory and hashes live in `codex/origin.json`.

## Probe observations

- Root portable `plugin.json` installed through native `codex plugin marketplace add`
  and `codex plugin add` into an isolated temporary Codex configuration/cache. No auth
  was copied to that fixture. The original source folder was then made unavailable.
- `skills/extraRoots/set` discovered the installed skill, and a read-only Codex turn
  loaded its cached instructions/reference and preserved the supplied argument.
- Native app-server `thread/start` produced independent thread ids. The second completed
  thread's full paginated history contained only its own input and no first-thread sentinel.
- Experimental `dynamicTools` delivered a synthetic question to the client and its fixed
  fixture answer back to the model. No real user decision was fabricated.
- `account/rateLimits/read` returned native percentage/window/reset fields. Account
  identity and credit/account details are excluded from committed evidence.
- Retained failures: quoted dotted MCP override keys were parsed as a new incomplete
  server configuration; use the real simple server key. An unmaterialized thread rejects
  `thread/turns/list` before its first user message. An overly restrictive initial probe
  prohibited the shell read needed for a resource; only the unfinished read/history checks
  were rerun with the restriction corrected.

Raw probe streams remain private under `<review-dir>`. These observations are capability
evidence, not owner acceptance. The concrete design/charter received Claude ready in design
review lap 2. Implementation lap 1 raised 23 findings; lap 2 resolved all of them and
raised seven minor findings; lap 3 resolved all seven and returned ready with no open
findings. Every review used verified claude-opus-5-5/xhigh. Exact prompts, source bundles,
replies, metadata and the fix dispositions are retained in reviews/.

## Delivered and checked

- Self-contained native Codex package under `codex/`, with eight explicit skills and
  opposite-provider review; original Claude files remain unchanged.
- Guided stages and spec-bound one-shot authority; fresh native stage threads, durable
  decisions, interruption recovery, provider usage and deterministic saved-host takeover.
- All 116 Codex source tests passed. Cached relocation ran the same 116 with two
  source-checkout interchange tests skipped, so 114 passed in isolation. All eight native
  skills loaded after moving the package source away.
- The unchanged Claude edition's 124 tests, manifest validation and original inventory
  checks passed. All 44 copied-source hashes still match the baseline.
- A real synthetic phase completed three independent/dependent briefs, Claude review
  fixes, native checker rechecks and automatic fresh-context local merge: four tests
  passed; clean final checkpoint `5fdec41`, no workers or stage lock left.
- A saved checkpoint switched both ways. A cold Claude session answered why wave-1 tests
  were added from documents alone, with no product-code read. That probe prompted two
  final wording clarifications: explicit future reviewer and phase/single-stage command
  relationship. Supplemental implementation lap 4 reviewed those changes and these
  records and returned ready with no findings, again on claude-opus-5-5/xhigh.

Detailed results, retained failures and qualification limits: `probes/qualification.md`.
No files in `../project-t` were changed. No source-repository files were staged, committed
or published. The maintainer's two separate demos and acceptance remain the next step;
they precede common-code extraction and optional vendor features. Local installation and
run instructions are in `codex/README.md`.

## Commit and pull request authorization

After implementation and review completion, the maintainer instructed, verbatim:

> first please commit, and push a pr

This authorizes committing this package and its supporting records, pushing a feature
branch and opening a pull request against main. The earlier statements about no
source-repository commit or publication describe the implementation/qualification
checkpoint before this instruction. Owner demo acceptance, merging the PR and marketplace
publication remain separate. The package content is unchanged from the reviewed version.
