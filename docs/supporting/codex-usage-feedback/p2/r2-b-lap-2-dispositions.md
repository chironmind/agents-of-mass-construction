# R2-B lap 2 repair dispositions

These are implementation claims for independent re-review, not accepted resolutions.
Every original finding remains in the complete carried reply and native metadata.

| Finding | Implementation / status |
|---|---|
| L1-1 | Compare added native tokens with added serialized bytes; retain baseline-visible count. The fake counter at 1.01 tokens per serialized byte refuses qualification. |
| L1-2 | Require integer native output capacity in (0, reserved output]; unknown or 128001 against 128000 fails. |
| L1-3 | Check native transport CLI binding before reuse, including valid budget-receipt early return; stale transport requalifies. |
| L1-4 | Invalid existing receipt stops before any usage/probe call and gives explicit evidence-restoration/archive recovery. |
| L1-5 | Real synthetic files go through evidence(); exact routine and historical near-window/overflow packet sizes are checked under both profiles. Existing in-flight lap remains unchanged. |
| L1-6 | Actual dispatched Claude CLI version and context window must match qualified admission. Both mismatch cases fail. |
| L1-7 | REMAINS: probe attribution is explicitly allocated to the final existing B pass; not accepted. |
| L1-8 | REMAINS: stale/subject-less resume filtering and host-preflight documentation are allocated to the final existing B pass; not accepted. |
| L1-9 | Create qualification execution before binding; preflight catches ordinary exceptions including protocol/settings failures and returns a durable attempt path. |
| L1-10 | Recompute serialized packet from retained dispatched prompt plus schema, and require provider agreement; consistent forged report/serialization pairs fail. |
| L1-11 | Categorize structured error results regardless of exit status, including the native “Prompt is too long” wording. Retained real CLI 2.1.322 error fields establish the observed shape; zero-exit regression also blocks an unchanged retry. No project prompt/source was uploaded for this evidence. |
| L1-12 | Report diff, instructions/schema and JSON serialization overhead separately; tests verify distinct diff contribution. |

Full product bodies remain numbered. Both patch deltas retain every addition/deletion
with zero unchanged hunk context; the original delta was replayed against exact base
blobs and reproduced all seven target blobs. Current full source provides review context.
JSON sharing reconstructs exact original values/types. No finding or unique source is
omitted to meet the unchanged 600,000-byte cap. All three suites passed separately.
