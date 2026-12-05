# RI packet preparation result

Prepared the original RI subject, lap 1/5 independently for Claude and Codex, at product `17ccc3aab2843079b5e21b30562746b77a804284`. No model calls, native qualification, tests, product edits or Git mutations were performed.

Exact frozen-prefix/schema serialization with the unchanged 12,000-byte reserve:

| Provider | Serialized wire | With reserve | Ceiling | Headroom |
|---|---:|---:|---:|---:|
| Claude | 587,311 | 599,311 | 600,000 | 689 |
| Codex | 587,848 | 599,848 | 600,000 | 152 |

Both fit, narrowly. Any packet modification requires remeasurement. The parent integration driver must validate and measure authoritatively before admission; no review has started.

`inputs.json` is the shared **list of packet paths** expected by the integration driver. `shared-inputs.json` is an exact duplicate list for inspection and is not a packet input. `manifest.json` contains hashes and artifact inventory. Provider-specific instructions are `instructions-claude.txt` and `instructions-codex.txt`. `measurement.json` records exact wire/prompt hashes and component input hashes. Ignored `scratch/` contains assembled prompts and serialized wire copies.

`change.diff` is the full selected-path composed interface-code diff; `change.json` is its supplied lossless encoding. Reconstruction was checked byte for byte. `interfaces.md` contains exact committed candidate source ranges with complete selected functions/methods, module state and integration fixtures. `coverage.json` records source range/definition coverage and attribution for component internals retained as literal changed lines. `authority.md` supplies applicable approved plan/C1/P5 interface sections and the exact H3 handback section. `selection.md` identifies the actual interface inventory, component baselines, attributed omissions and test limitations.

Every original raw R3/R4 lap-1 reply is supplied alongside lap-2 raw replies, triage and closeouts; no current carried raw finding is replaced by its triage summary. The R5 original review and triage remain unchanged and supplied. `condition.md` records the source-bound H3 cross-subject resolution through the owning-vendor correction, independent R4 review and unchanged passing Claude acceptance tests. The parent validated that dependency disposition, preserving the original raw history; its evidence is recorded in ../r5-dependency-disposition.json. R5's raw not-ready result and 1/5 completed laps are preserved.

Actual limits: current-source native qualification remains declined/unrun; frozen producer qualification does not qualify product source. Existing real-command bidirectional legacy/nested synthetic integration tests and suite receipt are supplied; no complete proof of every possible pending-question/wave/interruption cross-host interleaving is claimed. RC3, R7, owner acceptance and publication remain separate. No missing mandatory evidence was fabricated; reviewers receive the actual matrix and its limits.

Stage the files in this owned directory, excluding ignored `scratch/` and `__pycache__/`. `broad-measurement.json` is historical overage evidence, not an admission measurement. `prepare.py` reproduces this preparation and checks original evidence against its exact committed record revision; the original source bodies are read with `git show` at the pinned product candidate. `committed-evidence.json` and `source-provenance.json` retain those source/record revisions and hashes. Preparation artifacts themselves must be committed before dispatch.
