---
type: review
summary: P5 plan lap 1 - two blocking corrections for review scope and completed-result withdrawal; inventory accepted and Q1-Q4 answered.
lap: 1
verdict: not ready
reviewer: codex
model: gpt-6-astra
effort: xhigh
session_id: 01a1d0e5-3340-72a0-a018-0ad61a8a9ff4
reviewed_commit: c1b7483615d5f4d8e9c50e39cc762f09e314ed84
---

Reviewed `docs/supporting/deliverables-claude/plan.md` at the requested commit, against
P5, C1, the handover's adoption items 1-6 and the current implementation. Product files
in `common/`, `codex/` and `claude/` are unchanged between `e89a2215` and this commit.
This is the single authorized plan-review lap, performed in the existing Codex session.
No Claude session or reviewer subprocess was launched.

The plan covers the intended adapter work, and all three inventory corrections are
sound. The reviewer script and its tests need inclusion; real takeover tests belong
in the plan; the status-line script only records account usage windows and needs no
deliverable adaptation. I found two required corrections below. These are prospective
failures in the proposed design, not claims that this documentation commit broke code.
H1 and H2 are existing shared dependencies already identified by the author.

## Findings

### P1-1 — BLOCKING: bind ordinary review metadata to the deliverable

**Where:** Design 2, plan lines 105-114; `claude/scripts/amc_codex_review.py:332`
(`admit`, especially line 347); `common/scripts/amc_check.py:644`
(`validate_review_scope`, especially lines 657-658).

**Workflow, trigger and impact:** Recording an ordinary, non-split review for a nested
deliverable requires more than changing the review folder and `--out` check. The Claude
adapter reconstructs its ordinary `review_scope` with subject, lap, limit and optional
authorizations, but no `deliverable`. That scope becomes the dispatch-bound metadata.
The shared validator rejects a nested review without its matching deliverable ID with
`Review scope must bind its deliverable`. Implementing the path changes alone therefore
still prevents the first ordinary review from being recorded in the new layout.

**Correction:** Explicitly include scope binding in Design 2: derive the deliverable ID
from the resolved current context and include it in the ordinary nested `review_scope`
before sealing dispatch and producing metadata. Preserve the shared split admission's
binding, and retain the existing no-index legacy format. Keep admission, recovery and
recording consistent with that binding; a directory name alone is insufficient.

**Check:** Step 2's nested recording test must exercise the Claude recording wrapper
through the actual shared scope validation, asserting the recorded metadata's ID. Also
exercise the same subject/lap in two different deliverables and the existing no-index
case. This strengthens the planned check; it does not require a live model call.

**Classification:** Release blocker in newly added functionality: nested reviews are a
required part of P5 and would otherwise remain unusable. This is not a defensive fix.

### P1-2 — BLOCKING: withdrawal must not turn a completed result into a fresh same-lap review

**Where:** Design 1, plan lines 86 and 96-101; `claude/scripts/amc_codex_review.py:926`
(`inspect`, especially lines 936-961); `claude/reference/host-claude.md:73` and `:84`;
`docs/supporting/claude-reviewer-continuity/plan.md:134` and its section 6.8.

**Workflow, trigger and impact:** A successful review has reached `validated`, but its
canonical recording has not started. The proposed catch-all row makes this attempt
withdrawable because `validated` is absent from its final-state list. Treating the
withdrawn attempt as final for the reviewer route then permits an ordinary retry of the
same subject/lap while its canonical ledger is still empty. That can replace an already
completed review with another model call. The same catch-all includes dead attempts
with a persisted final completion, and `recovery-needed` attempts with a final reply.

At the reviewed baseline, `inspect` returns `import` for a validated result, validates
and imports a persisted final completion, or stops for recovery when a final reply
cannot safely be imported. It does not launch another reviewer in these cases. Existing
coverage explicitly asserts this in
`claude/tests/test_codex_review.py:901` (`test_import_running_validate_replace_and_recovery_needed`).
RC2 permits replacement only after proving the old attempt cannot run or supply a
usable result. Keeping its files unchanged does not preserve that admission guarantee.

**Correction:** Distinguish completed-result/import/recovery obligations from withdrawable
unfinished intent. Require import or the existing recovery disposition before ordinary
withdrawal can make an attempt replaceable; classify dead attempts using the existing
completion evidence, not only their last manifest state. A general boundary withdrawal
must not silently authorize discarding a completed result and reusing its lap. If a
different discard policy is wanted, it needs an explicit owner decision changing that
RC2 guarantee, rather than being implicit in this adapter change.

**Check:** Add withdrawal cases for a validated result, a persisted final completion and
an unpersisted final reply. Verify that withdrawal cannot admit a new call for that same
lap, and that import/recovery remains available. Retain the existing recovery assertions
and test ordinary eligible withdrawal separately. These can use the existing fixtures.

**Classification:** Proposed regression of required RC2 behaviour, compared with
`c1b74836`'s implementation and the cited existing test. It affects normal completion
before recording, not merely a speculative crash safeguard. No implementation regression
has yet occurred in this plan-only commit.

## Answers to Q1-Q4

**Q1 — Run markers.** Yes: both adapters should independently report shared unfinished
execution markers. Duplication is harmless because transition asks whether either host
has pending work; it does not settle or count those markers twice. The precise boundary
is an **existing run marker whose state is not `merged`**, or an unfinished brief
worktree, not every approved brief that has not been built yet. Planned, unstarted briefs
without such execution state do not prohibit takeover. This matches
`codex/scripts/amc_manage.py:289` and `codex/scripts/amc_host.py:123`.

**Q2 — H1 and H2.** Keep both with Codex under D7; the Claude plan need not acquire edits
to `common/`. I accept them as the next Codex implementation follow-up, outside this
reply-only request. H1 must land before the progress page is declared complete against
the approved revision-display requirement. H2 must land before exercising the nested
spec-change workflow. Both belong before the combined integration checks and closeout,
not merely in an unresolved final handover.

The two reports are correct: `project_status` at `common/scripts/amc_check.py:1768` has
no revision field, and `common/reference/stage-common.md:579` still names the project-wide
spec-change path while the checker expects the deliverable path at
`common/scripts/amc_check.py:1351`. H1 can add the requested HEAD revision; label it as
that revision, since status also reads working-tree state. No shared change is made by
this review. The page's temporary missing-field fallback is useful during implementation,
but does not satisfy the final H1 requirement.

**Q3 — Withdrawal.** A sidecar is compatible with the common API; common code does not
require a Claude controller journal or recognize a particular withdrawal filename.
`Lifecycle.resolve_boundary` at `common/scripts/amc_context.py:504` acquires the project
locks, validates the committed decision and passes its contents plus `record` to the
selected resolve hook. It returns the hook's result without interpreting its saved state.
The host must implement the exact-ID/context checks and effective revocation itself.

Transition does not consume the resolve result. It queries both **read hooks** anew and
validates their `host` and `pending` fields, including every pending item's exact shape
(`codex/scripts/amc_manage.py:314` and `:371`). Return `host`, `resolved` and remaining
`pending` consistently from resolve, but a successful return alone cannot clear a
boundary. The sidecar must affect both subsequent boundary reads and every reviewer
entry point that could still record or resume that attempt. Apply P1-2's restriction;
common code will not enforce it for the adapter.

**Q4 — Usage marker.** Yes, the indexed format is fixed by C1 for this release:
`stage <stage> deliverable <id> [phase <N>]`. `cmd_stage` emits it at
`common/scripts/amc_check.py:1959`. The no-index format remains
`stage <stage> [phase <N>]`. Phase appears only for stages that take one. An indexed
legacy deliverable also carries its ID; the distinction is index presence, not whether
its files are nested. Read the successful command's printed result, preserve unknown
historical attribution and do not infer identity from command text or phase number.

## Coverage and disposition

With the two corrections, the proposed steps provide a reasonable implementation and
verification plan. Keep the existing RC2 tests, the three full suites as separate
processes, and C1's real takeover cases, including explicit-root recovery and state
retention on refusal. Include the focused cases above in steps 1-2 and 8. No additional
mandatory file outside the inherited P5 inventory and the three stated corrections was
identified in this review.

This was a source-and-plan review; I did not run the suites or native qualification and
do not claim implementation acceptance. The Claude session can triage these findings
and prepare the corrected plan for the maintainer's implementation approval. Local
corrections are not re-reviewed by this reply. No further review lap is requested or
authorized here, and no speculative defensive improvement is made a release condition.
