---
type: review-responses
summary: Author responses to sizing-amendment lap 5 (reviewed at faf6d49f), its six new blocking findings and the four carried ones, with where each fix lives in lap 6 and the test that proves it.
status: proposal
---

# Responses to lap 5 (sizing amendment)

The canonical open order is L2-1, L2-3, L3-2, L4-2, L5-1, L5-2, L5-3, L5-4, L5-5, L5-6. L1-5, L3-3, L4-1 and L4-3 were resolved at lap 5 and stay as they are. All paths below are in `sizing-amendment/lap-6/` unless named.

## New at lap 5

**L5-1. A separate reply reached the ledger.** Fixed. `rc2_code_dispatch.record(root, base, name, lap, rev, adoption)` takes no reply, metadata, prompt or output argument; every artifact comes from `CANON` in the child lap folder.
- `verify` reads the attempt, prompt, reply and metadata bytes once and checks them against the native evidence.
- `ReviewLedger.record` receives exactly those canonical paths.
- `recorded` then requires the entry's paths to be the canonical ones and its digests to equal the verified bytes, with the verdict and session matching.
- `gate` re-runs `verify` and `recorded` on the last entry, so the ledger and the gate always see the same reply.
- The metadata, prompt and record paths are canonical in the same way; the attempt binds the admission digest, child, lap and session; the execution manifest binds the admission path and digest.
- Tests: `CanonicalReply`.
  - An alternate ready `reply.json` is refused while the native reply has findings ("Submission does not bind the canonical reply").
  - So is the same reply with a consistently rewritten submission ("Native result differs").
  - A ledger entry recorded through substituted paths is refused at settlement ("Ledger entry does not record the canonical verified reply").

**L5-2. `state: qualified` alone was taken as qualification.** Fixed with the producers' own validators (`rc2_code_dispatch.qualification`):
- `amc_review_codex.profile_for` at the adopted route checks state, the loaded driver's source binding, binding, window and ceiling. Its result must equal both the metadata's and the execution manifest's `context_profile`.
- The manifest's `source_binding` must equal `source_binding()`.
- The provider, binding and native identity must agree between the metadata and the manifest.
- `validate_meta` and `validate_bundle_meta` run on the metadata, with the work scope and labelled inputs. They check fresh thread, effective controls, sandbox, empty MCP tools, CLI against the profile, window, aggregate bytes and independence.
- `amc_review_budget.qualified` revalidates the committed receipt named by the budget admission, which must equal the manifest's and match the packet digest.

The successful fixtures now run the real `native.run`, so their identity, profile and source fields are the producer's own. Tests: `Qualification`, with twelve relabelled or missing facts, each refused, then the unaltered evidence records. A read-only probe also ran these validators over the real lap-5 evidence; they accepted it.

**L5-3. Request payloads were checked loosely.** Fixed (`rc2_code_dispatch.payloads`). Every counted request must equal what the qualified driver sends, compared as whole dictionaries:
- `thread/start`: `ROLE`, the controls, model, effort and the manifest's reviewer cwd, with every MCP server `{'enabled': False}` and no other key;
- each evidence `turn/start`: one `{'type': 'text'}` item with its exact chunk prefix and offset, `ack_schema(k)`, the session and effort;
- the final `turn/start`: the driver's exact FINAL REVIEW text, read with `ast` from the source-bound `run`, and the review schema;
- each native turn: its label and `wire_sha256`, which must match the request it answers.

Tests: `Payloads`, with ten consistent forgeries refused (role, extra start key, enabled MCP server, model, extra input item, ACK schema, final text, final schema, extra final key, effort). The real lap-5 requests pass the same check.

**L5-4. The promised digest binding was missing.** Fixed. `mechanism.json` binds the work route and, by sha256, the files listed in `rc2_code_dispatch.MECHANISM`: the controller, `rc2_code_dispatch.py`, `rc2_code_split.py`, the guard, the assembler, the ledger and every Codex/common module the route loads.
- The adoption binds `mechanism.json` (a new `mechanism` role in `rc2_code_split.adopted`).
- `rc2_code_dispatch.mechanism` checks the committed bytes, the files on disk and that each loaded module came from its bound file.
- `admit` refuses a missing binding and writes it into `admission.json`; the controller writes it into the execution manifest and the metadata.
- Record checks the admission, manifest and metadata against a fresh verification; `gate` refuses a final revision whose mechanism fails or differs.
- No file holds its own digest.
- `measure_lap6.py --mode adopted` runs the same check at the entry gate.
- Tests: `Mechanism` (committed drift, an adopted digest that differs from the loaded file, an omitted dependency, a shadow module, tampered manifest and admission, drift after settlement) and `EntryGate` (drift refused by the stated command).

**L5-5. No live controller path had been exercised.** Fixed. `rc2_code_review.py` is a work-only controller that follows the producers' order: admission, then the qualified guarded send, the reply and metadata, recording, and last the validated states. `attempt.json` records each boundary.
- Tests: `Controller`. They run the whole sequence through the real `native.run`, `RequestBytes`, `Execution`, `amc_review_budget.admit` and `qualified`, `bind_submission` and `ReviewLedger`. Only the app-server process, the `codex --version` binary and the reviewer directory are stand-ins.
- The test asserts the order: admission persisted before the send, recording while the attempt is `replied` and the ledger empty, then `recorded`, then `validated`.
- It also covers recovery at each boundary:
  - before admission, nothing is persisted;
  - an unsent attempt retries under its verified admission;
  - a spent call without a reply is retained for the owner;
  - a replied lap resumes into recording;
  - a recorded lap resumes into its final states, idempotently.
- The root probe of an already completed lap-4 record is still only that: evidence the recorder reads existing records. The live-path evidence is these tests.

**L5-6. The entry gate named the old programs.** Fixed. A2's before-code commands name `test_lap6.py` and `measure_lap6.py --mode adopted --revision <adoption-commit>`, and adopted mode checks the mechanism binding too.
- `EntryGate` parses those commands from the proposal and checks that they resolve to the current programs.
- It then runs the stated adopted command in a real temporary committed fixture: PASS at the adoption commit; refused with no adoption, a wrong binding or a drifted mechanism file.
- It also scans the proposal, selection, mechanism record, instruction drafts and the programs' usage text for old program names and sizing-lap paths.

## Carried

- **L2-1** (record not bound to the committed snapshot and inputs): admission binds the commit, trees, inputs and mechanism. Recording and settlement re-derive them from git and accept only canonical files (L5-1, L5-4).
- **L2-3** (adopted gate not runnable as specified): the stated gate is the current program and is run as stated (L5-6). The adopted requirements loader is unchanged from lap 5.
- **L3-2** (no match against the admission and actual inputs): the persisted admission, fresh assembly, sent prompt, complete payloads and wire digests are matched (L5-1, L5-3).
- **L4-2** (request archive not matched to the qualified execution): the guard's files are matched to the qualified execution, session, profile and receipt, and to the native turns and final result (L5-2, L5-3).

## Effect on the figures

Lap 6 adds `mechanism.json` and the controller outside child packets. The changed requirements text, `rc2_code_split.py` and `selection.json` go into every packet. Transport L2 stays MEDIUM: 576,696 bytes context-limited, 3,304 above the HIGH threshold (lap 5: 4,486). Every other lap is LOW. The gate still passes.
