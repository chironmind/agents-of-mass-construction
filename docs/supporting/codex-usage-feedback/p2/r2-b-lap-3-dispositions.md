# R2-B final repair dispositions

Implementation claims awaiting independent review. No finding is accepted by default.
The canonical previous open list maps resolved finding numbers 1–9 as below.

| Number / ID | Repair and evidence |
|---|---|
| 1 / L1-7 | Claude usage capture explicitly marks qualification as probe while preserving its stage. Codex qualification reclassifies its verified session in a finally block, retaining counters on success/failure and accepted_review=false. Normal native chunk sizing remains; tests require exactly two turns per small case. |
| 2 / L1-8 | No subjectless resume is saved. Preflight compares each scope with subject_scope's next unfinished lap and excludes recorded, pending-record and active attempts. Host guide states budget qualification before host connectivity preflight. |
| 3 / L1-12 | Both provider routes call the same admission_sections helper for distinct diff, instructions/schema and escaping contributions. Complete routed base-review tests assert a nonzero diff entry. |
| 4 / L2-1 | Revisions contain only base/head. Diff size is derived separately from the assembler's known section lengths and two-newline separators. Both providers dispatch a scoped base review, record its canonical lap and pass verify_lap. |
| 5 / L2-2 | Structured-error scanning skips malformed JSON; nonzero exit plus truncated JSON and ENOTFOUND retains the safe DNS diagnostic. |
| 6 / L2-3 | Admission retains serialization before profile validation; unsupported profile/model records the exact unqualified diagnostic, detail, qualification command and formal review resume, without dispatch. |
| 7 / L2-4 | CLI/window mismatch uses the exact unqualified diagnostic and a separate detail. Preflight regression includes that attempt and excludes stale/subjectless/awaiting-record attempts. |
| 8 / L2-5 | Counter method v2 compares each first request with the baseline first request. Peak input remains recorded and bounded by window/output/safety reserves; baseline peak checks host reserve. A generated baseline peak cannot hide a 1.01-byte underestimate. |
| 9 / L2-6 | Successful receipt reuse and preflight commit only their safe record paths, preserving unrelated staging. Tests assert a clean executions directory and untouched owner staging. Failure/stopped records remain for the documented blocker commit. |

L1-1–6 and L1-9–11 were resolved by Claude in lap 2; their full dispositions and source
remain in this packet. The exact final fix delta is against reviewed source 3c11206d.
No shared or Claude-owned product source changed. Integration and native Codex candidate
qualification remain distinct gates. Passing synthetic tests is not reviewer acceptance.
