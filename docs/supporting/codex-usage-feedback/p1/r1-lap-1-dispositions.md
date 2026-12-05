---
type: supporting
summary: R1 lap 1 findings fixed locally and validated; five total laps, independent lap 2 pending.
---

# R1 lap 1 dispositions

Reviewed source: `0f63eb72`; independent fresh Codex session
`01a1d323-bbad-7253-8dd9-bc4c43bfbb44`, gpt-6.1-sol / xhigh. The common
checker registered not ready with four blocking findings and one minor finding.
One of five total R1 laps is complete. The actual owner answer `proceed` in
`native-approval.md` authorizes the native 600,000-byte basis, normal quota only.
The historical 350,000-byte receipt in implementation.md is superseded for this
native route. RF1 remains independently ready; P2 remains blocked.

- L1-1 (blocking): Structured amc_ask_user calls require explicit project-relative
  subject/input paths. Scope hashes these before presentation and consumption.
  Native/legacy transports conservatively bind project documents except decision,
  execution and temporary transport logs. Tests change a design subject and supporting
  review record, create a missing subject, and reject path escapes/directories.
- L1-2 (blocking): Native choice replies with no selected meaning are retained in
  unapplied_native_answers and raise Pending. Their raw approval label never returns
  as an authorized native answer. A regression supplies Approve with a conflicting
  Stop ID, verifies no response, then answers a newly correlated question.
- L1-3 (blocking): Scope/drift invalidation leaves the wave gate incomplete. A later
  invocation first preserves the invalid record at a clean, correct phase boundary,
  then asks a fresh scoped question. Wrong branch/dirty unrelated work stays stopped.
  Regressions exercise a subsequent invocation for both changed source and spec;
  the second Stop answer is required and the first raw Continue remains committed.
- L1-4 (blocking): Recovery suspends scoped setup/wave pending envelopes separately
  while resolving recovery controls, then restores their exact ID and received answer.
  Regressions crash after received is saved but before the owning consumer runs;
  setup and wave consume the actual saved answer without asking again. Wave EOF also
  retains its ID across recover(). Legacy permission controls still cannot replay.
- L1-5 (minor): Execution setup preserves the validated controller presentation
  reference, legacy question ID and context when adding its final scope checks.
  A setup interruption regression verifies both references in the committed record.

`r1-lap-1-fix-validation.json` binds 194 passing Codex tests, unchanged common/Claude
suite evidence, the patch and all nine current P1 source files. Native question
attempt 3 passed the updated schema and explicit empty inputs in a synthetic fixture;
this is backend evidence, not a real UI click or owner acceptance.

The complete change evidence is the original P1 existing-file patch plus the exact
subsequent `r1-lap-1-fixes.diff` against the lap-1 reviewed source. Current full files
and the updated addition manifest are included. RF1 changes between original P1 and
lap 1 remain covered by its separate ready review; this patch changes no RF1 adapter.
All five dispositions require independent confirmation; none is self-closed.
