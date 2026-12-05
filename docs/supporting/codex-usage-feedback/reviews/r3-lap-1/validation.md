---
type: log
summary: R3 review completed; three selected fixes pass all 562 tests and portable-package smoke; follow-up review and final integration readiness remain pending.
---

# R3 lap 1 corrections — 2026-11-16

The owner's latest instruction permits Claude **review**, with Codex retaining
implementation. One independent Claude Opus 5.5/xhigh review completed against
dad1c6b0 (product 8cab887d), with two BLOCKING and three MINOR findings.
The raw prompt/reply/metadata and ledger are retained unchanged beside this note.
No Claude author session ran; no file under `claude/` changed.

Codex triage confirmed L1-1 and L1-2 and upgraded L1-4 after inspecting both
actual project templates. The three selected fixes are:

- Approve a nested spec together with the fixed project glossary, proposals and
  optional known-issues files. Those companions retain their exact bytes. Foreign
  deliverable documents and status-bearing project companions still refuse before
  mutation. Existing legacy approval coverage passes unchanged.
- Use the active deliverable's spec-change proposal in both the plan gate and its
  review instructions, completing H2's previously partial correction.
- Update only the active-deliverable sub-block in AGENTS.md; preserve concrete host
  continuation commands, other instructions and surrounding bytes. Tests use both
  real edition templates with CRLF and two consecutive deliveries.

L1-3 (misbound acceptance receipt) and L1-5 (hand-authored recovery decisions) are
recorded as policy-deferred limitations in `docs/KNOWN-ISSUES.md`, with triggers,
impact and recovery in `triage.md`. No individual owner acceptance is inferred.

## Verification

Before changing production source, five new checks ran against baseline 6107992f:
four failed for the three selected defects, while the existing scope-refusal
behavior passed. After correction, all 24 focused deliverable/approval checks pass.
Each full suite then ran separately, with fixtures under `~/Projects/amc-probes/`
and bytecode disabled:

| Suite | Passed | Exit |
|---|---:|---:|
| common | 148 | 0 |
| claude | 137 | 0 |
| codex | 277 | 0 |

All **562 tests pass**. Claude's takeover tests remain byte-identical to 9833bc63.
The rebuilt 96-file package passes the existing copied-bundle smoke test: imports,
two deliveries, history, static export and a clean fixture, with source-checkout
reads denied by an audit hook. Its manifest hash is
`2c16d51a53dec24e4e1d68ff127c5895b42795f24535f2c165fbad5a9bf8e08c`.
`validation.json` binds source and log hashes; raw test logs remain in ignored
`docs/supporting/codex-usage-feedback/dump/r3-fixes/`.

## Saved checkpoint

These fixes are locally validated and **not yet independently re-reviewed**. The
raw not-ready review is not rewritten as ready; R3 is still pending. This invocation
used one R3 lap out of five, with no allowance reset and no automatic extra lap.
The next review evidence must include the three fixes, both actual host templates,
the original findings and triage, and the current validation. Retain the complete
subject requirements and measure before sending; reuse the original settled work.

After R3's required follow-up, remaining readiness work includes the applicable
R4/R6 component reviews, current-source native qualification, RC3/RI integration
and final handoff/acceptance gates already recorded in the review schedule. The
older RC3 offline evidence and deferred reporting issue retain their exact scope.
No installation, merge, push, publication or complete-release readiness is claimed.
