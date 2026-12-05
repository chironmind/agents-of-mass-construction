---
type: log
summary: Core package and live phase qualified, with cold handoff audit and retained failures (RULE-30).
status: core-qualified
---

# Native qualification

Versions: Codex 0.166.0; Claude Code 2.1.318; Linux. Source baseline and copied-file hashes
are in codex/origin.json. Original source hashes were all unchanged on 2026-11-04.

## Package

Commands, in an isolated temporary configuration with no copied authentication:

```text
codex plugin marketplace add <review-dir>/market --json
codex plugin add amc@amc-local --json
codex plugin list --json
```

Then moved the source folder aside and launched native `codex app-server --stdio` with
that same temporary configuration. `initialize` with experimentalApi, then `skills/list`
with the fixture cwd and forceReload, returned eight enabled cached plugin skills:
`amc:intake`, `amc:spec`, `amc:plan`, `amc:briefs`, `amc:build`, `amc:merge`, `amc:pbbm`,
`amc:settings`. Runtime resource resolution uses each installed skill path.
`amc_check.py settings` ran from cache after the source was unavailable.

Preserved first failures: the inventory probe filtered bare names and therefore reported
zero, although the native response contained namespaced skills. Commands were aligned to
verified native names. The relocated test run tried to load the sibling Claude checkout;
that source-only interchange test now skips only when that separate checkout is absent.
The final package runs 116 tests from cache: 114 pass and two tests requiring the separate
Claude source checkout skip. All 116 pass in the development checkout, including
bidirectional real-Git takeover validated by the unchanged Claude checker. The final
installed cache again exposed all eight enabled skills after source removal.
Temporary CODEX_HOME emits a harmless helper-PATH warning; installation/discovery succeeds.
No global configuration was changed.

## Existing Claude edition

- `python3 -m unittest discover -s tests`: 124 tests passed.
- `claude plugin validate .`: validation passed; existing directory-publication warnings
  remain (README/license/icon/author and root CLAUDE.md context warning).
- `claude --plugin-dir . plugin details amc`: eight original skills, five original agents,
  no hooks/MCP/LSP. Nested Codex package did not enter the original inventory.

## Native lifecycle and roles

The bounded probes in design.md used actual model calls, not mocked host capabilities.
Independent parent thread ids and full second-thread history proved no previous-stage
sentinel/message carryover. Dynamic item/tool/call returned a synthetic question answer.
A fresh gpt-6.1-sol/low worker used its specified phase-derived worktree and accepted a
follow-up after completion. Native subAgentActivity supplied identity/model/effort.

## Live phase

A disposable synthetic arithmetic project seeds an approved spec/plan and three briefs:
left and right constants in wave 1, their dependent combination/test in wave 2. Its explicit
test grant is synthetic qualification data, never owner demo acceptance. No project-t data
was touched. Native policy is inherited; unhandled permission requests stop the fixture.

First run stopped on an invalid fixture risk_check value (`never`, accepted value `off`).
The pending question survived the stopped controller. Corrected and committed the fixture
setting, then resumed a fresh thread with an explicitly labelled synthetic answer record.
Both independent builders produced commits and passed their brief tests. The full suite
then failed because this Python runtime exits 5 when it discovers zero tests. Worktrees,
commits and markers were preserved; the initial fixture must supply its test scaffold.
The labelled synthetic answer authorized only discoverable wave-1 tests and the matching
plan/brief corrections, retaining both builder commits. Only unfinished gates/reviews and
remaining briefs resumed after that fixture correction.

The completed run exercised real Claude review fixes and native checker rechecks for both
independent briefs and their dependent brief. It completed build at `7f35ea5`, automatically
started a fresh native merge thread `01a1a741-2021-7f00-bc5e-5e98ff77de32`, merged locally
at `93167b4` and saved final handoff `5fdec41`. Four tests passed. Controller state is
complete, workers empty, tree clean on main, phase an ancestor of main, stage lock released.
The original seeded plan/brief review records remain explicitly marked synthetic; later
document corrections and code reviews used actual claude-opus-5-5/xhigh calls.

This is integrated workflow qualification on a small arithmetic project with seeded
approved documents. It is not a full intake-to-product demo. The package received fixes
during qualification; this was not an immutable-release benchmark. Guided stopping and
one-shot grant/recovery edges are covered by focused tests; the live phase exercised
one-shot continuation and preserved real work across the two fixture stops.

## Saved takeover and cold documentation audit

A disposable clone at build checkpoint `7f35ea5` with main at its pre-phase checkpoint
`3164dc7` switched to Claude and selected `/amc:merge`. It preserved merged Codex brief
bindings and historical Claude review provenance. The first transition passed the target
checker but exposed a missing `CLAUDE.md` pointer in a Codex-origin project. Transition
now creates that pointer when absent and preserves existing owner files exactly; both
cases have regression coverage. The failed observation is retained at clone checkpoint
`0f239f9`. Corrected target preparation then succeeded.

A fresh Claude session `6a42f616-e854-41f9-b338-01092be3aafe` used verified Opus 5.5/xhigh,
Read and StructuredOutput only. It identified merge, `/amc:merge`, writer sonnet/medium,
Codex as the future reviewer and the exact decision explaining why discoverable tests
were added to the wave-1 briefs. It read project/decision documents and no product `.py`
files. It distinguished historical Claude reviews from future Codex reviews.

The probe harness initially rejected correct verbose string answers because it required
exact bare values. The reply was recovered from that same session and checked by meaning;
the model call was not repeated. Claude also identified two documentation ambiguities:
the future reviewer needed an explicit statement, and generic `/amc:pbbm` versus saved
`/amc:merge` needed explanation. Current generated guidance/handoffs now state the reviewer
and explain that the phase command resumes the saved stage, with its single-stage command
in the handoff. The Codex project template also states the opposite-provider review rule.

Only the unfinished reverse transition was then run. It restored Codex bindings, passed
the Codex checker and produced `$amc:merge` at clean checkpoint `ad4b534`. This proves
deterministic preparation in both directions and a native cold Claude audit. It does not
claim Claude rebuilt that phase or that a new Codex model session executed the reverse
continuation. Those broader demonstrations remain owner acceptance work.

## Review and remaining acceptance

Claude implementation lap 3 returned ready with no open findings after investigating and
fixing 23 initial findings and seven follow-up edits. All laps used verified
claude-opus-5-5/xhigh. Supplemental lap 4 reviewed final handoff wording and these updated
qualification records and returned ready with no findings. Reviews, exact inputs,
provenance and dispositions are in
`../reviews/`; private probe streams and synthetic Git histories remain under `<review-dir>`.

The maintainer's separate project-t demos, app acceptance and comparative measurements
remain pending. Neither `../project-t` nor the original Claude edition was modified.
No source-repository staging, commit, push or publication was performed.
