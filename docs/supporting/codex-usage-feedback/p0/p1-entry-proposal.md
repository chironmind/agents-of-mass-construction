---
type: supporting
summary: Proposed maintainer decision for bounded P1 development review only; no qualified product profile or P2 compatibility waiver.
---

# P1 entry proposal — ceiling accepted, estimate corrected for review

R0 finding 1 identifies a real dependency: `review-subjects.md` requires a qualified
routine-packet profile before implementation. P0 found none that meets the historical
compatibility requirement. This proposal requests a narrow substitute for **P1/R1 only**;
the implementation plan and this P1-only ceiling are now approved, subject to R0 passing.

Use the existing isolated Claude Opus 5.5/xhigh review route with a **350,000-byte hard
ceiling on the complete visible prompt plus schema**, including numbered source, full
changed files, scoped diff, instructions, prior findings and required evidence. This is
conservative sizing, not an exact token count or a qualified product fallback. Provider
context/transport failures remain failures with retained evidence and no completed lap.

## R1 full-packet estimate before coding

Maintainer acceptance of the original ceiling and stop rule is recorded in
[p1-entry-decision.md](p1-entry-decision.md). The table below corrects the estimate's
numbering and lap-2 accounting without changing that accepted 350,000-byte limit.
The historical question/answer retain the original figures verbatim; no larger ceiling
or additional scope is inferred from the correction.

[measure_p1_packet.py](measure_p1_packet.py) invokes the actual baseline
`amc_review.evidence` assembler. [p1-packet-estimate.json](p1-packet-estimate.json) records
raw bytes, line counts, full numbered bytes and hashes for each of seven existing P1
files and six authority/dependency/schema inputs. The seven files total 2,775 lines,
179,472 raw bytes and **192,832 numbered bytes**. Context is **32,711 numbered bytes**;
exact authority extracts identify original paths, revision and line ranges.

| Complete serialized evidence | Bytes |
|---|---:|
| Seven existing full P1 files, measured including numbering/labels/separators | 192,832 |
| Authority, two complete dependency files, native schemas and actual P1 decision, measured | 32,711 |
| Existing-file growth, already allowing for numbering | 11,000 |
| New helper, already allowing for numbering | 18,000 |
| New tests, already allowing for numbering | 27,000 |
| Complete modified-existing-file diff plus new-file path/mode manifest | 25,000 |
| R0 outcome and validation receipts | 5,000 |
| Actual review preamble/markers + R1 instructions + full schema + separators | 2,740 |
| **Lap 1 estimated complete visible packet** | **314,283** |
| Lap 2 prior findings, dispositions and fix diff, in addition to the fixed complete change above | 30,000 |
| **Lap 2 estimated complete visible packet** | **344,283** |
| **Lap 2 headroom under the accepted ceiling** | **5,717** |

Composition is fixed before coding: each new file is supplied **once in full**, marked
as an addition with path/mode metadata. The patch contains the complete changes to
modified existing files; it does not repeat the new-file bodies. No changed code is
omitted. The 25,000-byte patch/manifest estimate allows 10,000 raw net existing-file
growth, twice 5,000 replaced old bytes, and 5,000 for line prefixes, context, hunk/file
headers and new-file metadata. These are estimates, not per-file limits.

Lap-2 overhead is derived from the comparable R0 lap-2 reply (12,881 bytes), disposition
record (6,757) and a 10,000-byte fix-diff allowance: 29,638, rounded to 30,000. The fixed
326-byte review preamble/evidence markers are extracted from the actual review function;
instructions/schema plus those markers total 2,612, plus 128 separator bytes = 2,740.
Current measurement includes the clarified P1 decision record. The earlier 348,776-byte
estimate duplicated new bodies in its patch allowance and undercounted lap-2 overhead;
this table supersedes that composition. Its execution/commit provenance is recorded in
`repair-validation.md`; earlier measurements remain in Git/ignored scratch.

The ceiling applies to **every dispatched R1 lap**, not just lap 1. Each attempt must
retain measured complete visible bytes and packet SHA-256 before dispatch. Lap 2 is
budgeted explicitly as the full fixed change plus prior findings and fix diff; laps 3+
retain RULE-12's findings/fix scope and the same ceiling. The estimates are below the
361,671-byte demonstrated success and 672,000-byte provisional bound. This is conservative
sizing, not routine-profile qualification. At the ceiling, the candidate byte estimate
plus 128k output + 100k host + 100k safety totals 678,000 against the observed 1M window.

Headroom is 5,717 bytes. Re-estimate while coding; every real packet must include all evidence
needed to assess the change, even if it exceeds these allowances. If the complete packet
exceeds 350,000 bytes, preserve work and bring a concrete reviewed partition/revised
sizing proposal for maintainer approval before dispatch. Never truncate evidence, raise
the ceiling or reset laps. R1 keeps one subject and its five-lap budget unless a separately
approved split applies C3's shared accounting.

## Boundaries of the requested decision

- Permit P1/R1 on this explicit conservative sizing basis in place of the currently
  unavailable qualified routine-packet profile, **only after the remaining R0 findings
  are resolved and R0 review completes**.
- Keep P2 blocked until its compatibility/profile problem has a reviewed and approved
  solution. This accepts no large-packet regression and changes no product defaults.
- Keep all implementation checks, reviewer/provider requirements, vendor ownership,
  charter protections and approval/merge boundaries.
- This is not a usage-budget extension. P0's current reserve permission remains scoped
  to probes/R0; later review subjects use their applicable usage decisions/settings.

Decision choices: Accept bounded P1 review basis; Keep P1 blocked until a qualified
routine profile is available. No answer, preselection or implementation-plan approval
is treated as acceptance of this new exception.
