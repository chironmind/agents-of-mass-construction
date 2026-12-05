---
type: log
summary: H1 and H2 are implemented; all 556 tests and the rebuilt portable-package smoke pass. Live qualification, remaining reviews and release authority are separate.
---

# Codex H1/H2 hand-back — 2026-11-16

The owner approved this bounded H1/H2/package batch with: "Yes, let's proceed with that".
Source plan: `docs/supporting/deliverables-claude/plan.md`, H1, H2 and step 9;
request: `docs/supporting/deliverables-claude/codex-handback.md`.
Baseline: `bad2b294231a898d5ac7c7ce17c421ae0a43a1dc`. The source changes and this record are committed together.

## Completed

- **H1:** shared `project_status` supplies the full HEAD hash as `revision`, or null
  before the first commit or outside Git. The existing Claude page consumes it.
  This identifies HEAD; the other status fields may reflect uncommitted files.
  One regression test covers no repository, unborn HEAD, two commits, dirty files
  and detached HEAD. Compact status retains its existing fields.
- **H2:** the spec-change proposal procedure uses
  `<deliverable-root>/supporting/phase-<N>-spec-change.md`, matching the existing
  checker. Legacy deliverables still resolve to `docs/supporting/`.
- **H3:** the earlier takeover correction remains at `bad2b294`. Both Claude
  acceptance tests pass unchanged from `9833bc63` in the full suite below.
- **Package:** rebuilt `codex/.package/amc` from the current common/Codex source.
  The generated bundle stays ignored; its 96 runtime files were copied
  outside the checkout and every copied file hash was checked against the manifest.

## Validation

Each suite ran as a separate process using
`python3 -B -m unittest discover -s <suite>/tests`, with temporary fixtures under
`~/Projects/amc-probes/` and bytecode disabled. All 556 tests pass, with no skips.

| Suite | Tests passed | Exit |
|---|---:|---:|
| common | 143 | 0 |
| claude | 137 | 0 |
| codex | 276 | 0 |

The existing `package-smoke.py` passed from a copied bundle with checkout reads
blocked by its Python audit hook: bundled imports, two successive deliverables,
history preservation, static export and a clean fixture. Bundle manifest hash:
`5eb8a92d654cdfc1f53474190f30cd9da07ec9e2e04cce7552585576f853d258`.

Source SHA256 bindings:

| File | SHA256 |
|---|---|
| `common/scripts/amc_check.py` | `c930e648be04de7c68a2575944497cda996d037804bf0701a55bd88d30f6e8bd` |
| `common/reference/stage-common.md` | `ab2fc82709aefdaea574335262159eb8455f33f6f002131f8a3b33a63a434a39` |
| `common/tests/test_amc_check.py` | `79e3deb5921672d33368cedb0ad23c510abfbbe1e704ac31de464aa910ec60ce` |

Local raw logs are in the ignored `docs/supporting/codex-usage-feedback/dump/h1-h2-validation/`:

- `common.log`: `15dbe4d415bd36d8ac6a68ed679fc569ec8b9de8911d14fd0dfc08fd39170d6e`
- `claude.log`: `21a516f695d36f2c461f540e37a6bef7fd051015662124a027508f909c0d3a6e`
- `codex.log`: `2ef5b285c0828dc12ef6d153aa981bf0c0a3bde93803bf2a23e3cd7374e799b6`
- `package-smoke.log`: `27ef2c52ef1f8b6d72b42249d38fbe58bca3c7468934e5951f5772c3c0cc3e85`

## Remaining boundary

No Claude model session or additional independent review was started. No file
under `claude/` changed. This closes the H1/H2/package follow-up; it does not
claim combined release readiness. The separate remaining work is current-source
native requalification, RC3/RI integration and the applicable R3/R4/R6 reviews,
followed by owner acceptance and separately authorized installation/landing/release.
The known minor issues remain deferred. Historical validation records retain their
original source bindings; this record supersedes their local suite/package status.
