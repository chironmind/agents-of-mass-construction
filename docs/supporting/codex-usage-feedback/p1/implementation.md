---
type: supporting
summary: P1 structured decisions implemented and validated; R1 review pending, P2 remains blocked.
---

# P1 implementation

P0/R0 closed at `9cfc7639` with five completed laps, final ready/no findings. The
maintainer's accepted P1 exception caps every complete R1 prompt plus schema at
350,000 bytes. It does not extend the P0 usage allowance or qualify P2's profile.

The new `amc_questions.py` validates structured choices and exact raw answers. It
normalizes Unicode whitespace/case and explicit aliases, while retaining conditional
or conflicting text without authorization. Terminal menus support displayed numbers;
the chat relay supports native reference binding or an explicitly displayed numbered
fallback. Descriptions remain separate from labels. Host permission contexts remain
separate and cannot be replayed into new requests.

Controller, setup, wave and recovery callers retain the raw answer, selected meaning,
scope and receipt before acting. Current document/configuration hashes invalidate an
answer after a scope change; unrelated decision-only commits do not. An unchanged v2
question resumes with its ID; unscoped v1 labels are reissued with a fresh ID/current
scope and require a fresh response, preserving the original ID and historical files.
Creating a deliverable index invalidates legacy scope; indexed questions await P4.

Validation: all 167 Codex tests pass, including a real terminal PTY, `keep guided`
setup once, malformed/stale/conditional answers, missing or mismatched native
references, changed scope, publication interruption and consume-once receipts.
The first PBBM run was stopped after an obsolete test callback failed to recognize
the human label; four old label assertions were then corrected. Subsequent complete
suites passed. Negative-path fixtures intentionally print `FAIL` while their assertions
pass; the unittest result is authoritative.

The live default-mode Codex app-server accepted the new dynamic tool schema and made
exactly one structured `amc_ask_user` call. The synthetic answer `keep guided` returned
`keep-guided` / `label-match`, with faithful raw wording and a decision record.
Attempt 1 failed before initialization because the sandbox made Codex home read-only;
attempt 2 passed through the normal escalated host path. Both reports and private
diagnostics are retained. This proves backend protocol behavior, not a physical UI
click or owner acceptance. No product work was delegated to the fixture.

`validation.json` binds tests, source bytes and the native result. The existing seven
P1 files and new helper/tests are supplied in full. `modified-existing.diff` contains
the full seven-file patch from the P0 closeout; `new-files.json` supplies addition modes
and identities without duplicating their full bodies in the patch. All files outside
the nine authorized P1 paths are documentation records; common/Claude runtime is unchanged.

R1 is a new five-lap change subject. Existing plan/P0 usage exceptions do not cover it.
P2 remains blocked until its compatibility/profile revision is reviewed and approved.
No installation, publication, push, merge, charter amendment or Sites deployment is claimed.
