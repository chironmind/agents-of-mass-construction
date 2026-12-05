---
type: log
summary: Responses to independent Claude plan and implementation reviews for the Codex 0.2 iteration.
---

# Review resolutions

Plan lap 1: 4 blocking and 8 minor findings. The revised plan's numbered resolution
section addresses all 12. Two proposed details are narrowed deliberately: capability
qualification only claims the actual tested surface/role, and scratch follows the owner's
explicit supporting/temp preference while secret-bearing images are excluded before capture.
No hidden-tool availability, binary visual review by text-only Claude, or owner acceptance
is inferred. Implementation began with the authorized validator and read-only reporting
corrections while the review ran; the archive/controller work must satisfy these amendments.


## Implementation features lap 1

1. Asset records now include sanitized request, effective prompt and inspection verbatim,
   native surface/role/tool/time, project-relative reference snapshots/hashes and exposed
   response metadata. Private raw streams remain linked; tests assert portable content.
2. Writers no longer have blanket KNOWN-ISSUES stray allowance. The new `issues` check
   verifies added lines link unchanged committed records containing the same issue/location
   and an actual answer. Closeout explicitly reads the question/options/answer and checks
   semantic consent; mechanical link checking alone is not consent. Unlinked insertion test.
3. Visual briefs declare the three public asset/record directories; a real worktree import
   is committed and passed through the actual diff checker. Builder evidence-only exception
   names ignored main-checkout scratch and forbids main product/doc edits.
4. Asset and record publication now uses fsync plus atomic no-overwrite linking. Tests
   interrupt publication and completion, then resume; fail cannot orphan a published asset.
5. Rejected outputs use fail with a sanitized inspection diagnostic and never enter design
   assets. Secret-bearing binaries are not copied into the repository. Rejection test passes.
6. Invalid event timestamps are reported per record without losing the identified session;
   unreadable metadata paths are disclosed rather than silently omitted.
7. Host guardians require the exact observed source `{subagent:{other:guardian}}`; an agent
   path merely containing guardian remains unregistered. Regression covers both cases.
8. Status/audit regression checks existing ledger/index bytes and mtimes, as well as new
   files. All Git read paths set GIT_OPTIONAL_LOCKS=0. Live project-t snapshots stayed equal.
9. Plan status now states lap 4 READY. Its reviewed content is retained in the review packet.

## Implementation runtime lap 1

1. Stage command examples use `<git>`, explicitly defined as the packaged wrapper for the
   current checkout, including merge/abort, switch, commit and worktree removal. PR sync
   uses fetch plus guarded ff-only merge. Command audit plus actual denied-path fixtures
   validate this; no wording-only test duplicates the instructions.
2. A wave answer never commits onto a changed branch/HEAD, merge/sequencer state, other
   staged work or unexpected dirty file. It remains on disk with a hash and pauses. Tests
   cover an external same-branch commit and switching to main during the question.
3. Immutable common-dir history is durable before the restored journal marker. Closed
   verification/removal does not toggle flags or overwrite observations. Crash-window and
   worktree-removal tests check original history bytes remain unchanged.
4. Prepared journals retain each target's resolved commit alongside its name. Tree identity
   comparison does not read archived working-tree contents or invoke diff text drivers.
5. Wave questions persist a destination and received response before atomically publishing
   a decision. A committing marker identifies the exact decision-only commit on resume.
   Missing uncommitted records preserve the prior answer in state and ask again, avoiding
   an endless failure. Tests crash after record publication and after commit without a
   duplicate question; lost-record test preserves the old response.
6. Wave questions require a wave actually completed in the thread. A final direct-stage
   question says finish build/save handoff, not continue into merge; no-wave-stop renewal
   stores authority basis without an invented answer. Both are controller tests.
7. Missing worktrees name their Git admin and journal state without pruning. Flag drift
   diagnostics list original/current flags and restoration commands; host guide documents
   explicit owner-directed restoration or re-baselining with retained evidence.
8. Git wrapper errors are plain stderr diagnostics with nonzero exit, not tracebacks.
9. Auto-GC must be observed immediately after the guarded commit, with no fallback command;
   staged/--only commit is tested with a denied archive. 194 full-suite tests pass.

## Implementation runtime lap 2

The only remaining finding was the redundant final-wave question in a direct single-stage
run. The controller now skips it when no later wave and no chain authority remain; the
completed build already ends at the saved merge handoff. The controller regression expects
only the between-wave question. PBBM still offers its configured stop before merge.

## Implementation features lap 2

1. Input capture recognizes the attempt's own inspection/response/error paths without
   copying a file onto itself; a regression completes both success and failure this way.
2. Metadata is read before publication. Non-object/non-JSON bytes remain intact, with an
   explicit unparsed/unknown statement and empty summary in the complete public record.
3. Atomic-publication temporaries carry the unique attempt output name. Retry removes
   only that output's stale temporaries, including before an already-published target is
   reused; another attempt's files survive. Regression covers both asset and record.
4. RULE-16 changes require a committed verbatim supporting decision as well as the commit
   body. Dropped behaviour links that decision; the record is committed before issues checks.
5. Every new nonblank line must match the template or a six-part dated accepted issue;
   prose/alternate lists no longer bypass checking. Issue/location matching uses word
   boundaries. Tests cover template rendering, prose, alternate lists and UI inside build.
6. Closeout receives candidates plus all linked decisions. Mechanical/semantic rejection
   explicitly asks the Known-issues question: fix via brief, owner deferral or stop; it
   does not send a writer around a loop that cannot supply missing owner consent.

Full suite after lap-2 changes: 199 tests pass, 34.731 seconds, private/tests-7.log.

## Implementation features lap 4 (integration)

1. Clarified the distinction between an explicit user request and explicit-only host
   selection. The installed Skill Creator instruction requires retaining automatic
   selection unless the user asks for an explicit-only skill; this owner requested native
   niceties without a new command requirement. The plan's ambiguous "explicit invocation"
   wording now means an explicit visual-work request, either ordinary language or command.
   The visuals entrypoint explicitly refuses generation, writes, setup or locking without
   that request outside a stage. In-stage work remains assigned workers only; the
   orchestrator delegates. Default selection is guidance, not execution authority. The
   existing eight explicit-only workflow commands retain their policy. See
   skill-selection-policy.md for the exact governing skill instruction and resolution.
2. Validation now cites the actual 51-file original-Claude baseline, saved comparison
   result and zero mismatches. The Codex iteration baseline is not mislabelled as a Claude
   baseline. It also cites the 74-file installed-cache comparison, both refreshed live.

## Implementation features lap 5 — evidence erratum

Both prior integration findings are RESOLVED. The only new finding was in this work's
validation record: it said 74 cache files while the comparison script had unnecessarily
excluded .agents/plugins/marketplace.json and recorded 73. Re-ran the comparison against
every baseline entry: **74 expected, 74 actual, zero missing/added/changed**. The corrected
cache-preservation.json now includes baseline path/hash, counts, all three difference
lists and complete expected/actual hashes. The earlier result remains preserved as
cache-preservation-before-erratum.json; no history was replaced with a false success.

The owner previously instructed: "please investigate its suggestions and mark changes
to your plan accordingly, and keep going back and forth until you get a ready status."
Under that standing direction, one narrowly scoped sixth development review verifies
this evidence-only erratum. This is an explicit exception to this development plan's
five-lap cap, not a silent new subject or a change to the plugin's runtime review limit.
There are no code or package changes after the five reviewed laps.

Final evidence-only follow-up: features lap 6 returned READY and marked the sole erratum
RESOLVED. Runtime lap 3 and feature core lap 3 were already READY. No open findings remain.
Source identity and checks are in reviewed-package.json and final-verification.json.
