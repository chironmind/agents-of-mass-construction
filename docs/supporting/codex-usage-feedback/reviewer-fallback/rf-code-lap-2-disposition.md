---
type: supporting
summary: RF-code lap 2 leaves three blocking findings; lap 3 is limited to their fixes and regression checks.
---

# RF-code lap 2 disposition

Two completed laps of five. Lap 2 resolved L1-3 through L1-7, retained L1-1/L1-2 and
added L2-1. None is accepted or waived. Next reply resolution order is **L1-1, L1-2,
L2-1** (three open findings), not all seven original lap-1 entries.

- L1-1: New recording now always requires scoped routed provenance and verifies the
  saved native attempt, even if route fields are removed. Existing historical canonical
  lap/metadata pairs remain readable/importable; raw metadata cannot manufacture a new
  legacy result. Regression coverage strips selection alone and all modern fields from
  actual generated Claude and Codex metadata, then tries to record an altered verdict.
- L1-2: Routed lap validation requires subject scope and submission binding along with
  selection. Formal dispatch requires an explicit canonical subject. Synthetic preflight
  remains unscoped but cannot be recorded as a formal lap. Removing scope from a valid
  persisted pair fails verification; existing canonical legacy pairs still carry counts.
- L2-1: The documented --prompt input is compared with instructions_sha256. The retained
  assembled packet is independently checked against packet_sha256. Successful recording
  tests now use the original instruction text, matching the documented caller workflow.

The existing CLI contract fixtures in test_runtime.py and test_shared_runtime.py now use
adapter-generated synthetic native evidence instead of manufacturing unbound raw legacy
metadata. The latter is an added RF1 test-file inventory entry for these existing common
CLI checks; it changes no new runtime area or P1 question behavior. Native account/model
calls remain mocked in unit tests; the separate native probe exercises the real route.
All product changes in this lap directly repair the three carried findings. From lap 3,
review only these findings and their fix diff, with full relevant files as context.
