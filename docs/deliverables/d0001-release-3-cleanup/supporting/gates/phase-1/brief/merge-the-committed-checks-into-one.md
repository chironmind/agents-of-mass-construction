---
type: log
summary: Pre-review gate of phase-1/brief/merge-the-committed-checks-into-one: each round's checker notes, word for word (RULE-11).
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Disposition (orchestrator, 2026-11-23): three minor notes, G1-1 to G1-3. All three go to a fresh writer and are fixed now, none deferred, by the owner's standing answer, `docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md`. The session has not checked them against the code: the checker says it read no code and marks G1-2's consequence unverified, so the writer reads the code each note names and, where its evidence says a note is wrong, leaves the brief and reports that evidence for the session to decide. No known-issues line is written.

read: ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-1/wave-4/merge-the-committed-checks-into-one.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-1/plan.md, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/spec.md, ~/Projects/amc/docs/GLOSSARY.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md

Extra checks: the brief's `wave` (4), title and `files` match its row of the plan's table. It has no wave mate, so there is nothing to compare for check 2. I did not read the code, so I could not verify any code line number the brief cites.

notes:
G1-1 [minor] merge-the-committed-checks-into-one.md:31-36 — The contract of `committed` is ambiguous, so a builder can implement it more than one way, and some of those ways change a refusal text.
- Trigger: a builder reads the bullets under `committed(src, path)`.
- The Task and "New names" fix the signature as `committed(src, path) -> bytes`. The third bullet then allows "Takes the refusal text as an argument", which contradicts that signature.
- The brief does not say what happens at a site when the record is missing at HEAD. `committed` would raise `_review_bytes`'s "Missing committed review evidence". `_saved`, `Lifecycle.decision` and `issue_provenance` today give their own text, and "every text below byte-identical" does not say which one wins.
- For `issue_provenance`, "calls `committed` and compares with the file as the check does now" is unclear. When `src.ref is None`, `committed` already guarantees the working copy equals HEAD. When `src` carries a ref, `committed` returns the bytes at that ref, not at HEAD.
- Consequence: a refusal text or the `problems.append` text may change, or a redundant or wrong comparison may be added. The tests pin only some of the texts.
- Evidence: code path, taken from the brief's own wording. Origin: new in this work.
- Change: fix one signature, either with or without a text parameter. State, per site, which text covers both the "differs from HEAD" and the "missing at HEAD" failures. Say whether `issue_provenance` compares the file again after `committed`.

G1-2 [minor] merge-the-committed-checks-into-one.md:54-57 — The `effective`/`_review` change as written cannot tell a triage's ref from `effective`'s path-only ref, so it may weaken the check on a triage's ref.
- Trigger: `effective` passes `{'path': review_path}`, and `_review` is told to check the hash only "when the ref carries one".
- A triage's ref with no `sha256` has the same shape, `{'path'}`. It would pass where `set(ref) != {'path', 'sha256'}` refuses it today. "Checking the two shapes explicitly" cannot separate the two cases by shape alone.
- Consequence: a triage row could cite a review without its hash and be accepted. No test in the brief's list pins this refusal.
- Evidence: code path, from the brief's text only; I did not read the code, so the consequence is unverified. Origin: new in this work.
- Change: have `effective` pass a distinct argument, such as a `path` with `ref=None`, or validate the triage ref's shape in `triage` before calling `_review`. Add a test that a triage ref without `sha256` is still refused.

G1-3 [minor] merge-the-committed-checks-into-one.md:75-86 and the `test` field — No test needs `committed`, so the brief's test passes without the task.
- Trigger: the brief creates a new name, `committed`, but "Tests that pin this behaviour" lists only existing tests. The brief says they pass unchanged and that behaviour does not change.
- Consequence: the suite passes if no `committed` exists, or if it is wrong in a branch no site exercises. Those branches are `src.ref` set (no HEAD comparison), the working copy changed, and the record missing at HEAD.
- Evidence: code path; the brief's own text says no test changes. Plan: brief 2 got "a test of both names" for the same reason. Origin: new in this work.
- Change: require a new test in `common/tests/test_amc_check.py` for `committed`. It should cover the unchanged case returning bytes, the differing case raising `CheckError`, the missing-at-HEAD text, and `ref` set. Add it to "Tests that pin this behaviour" and to the brief's `test`.

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 1 of 2, revision: draft
- Disposition (orchestrator, 2026-11-23): a fresh writer fixed G1-1 to G1-3, and reported that its revision lets `Lifecycle.decision` change in two ways and adds the name `NotCommitted`. The session read the plan's `### S22 and S35`, the paragraph "Brief 6, S22, with no behaviour change" ("each keeping its error text"; `Lifecycle.decision` "still raising `ContextError`"), and gave it to this recheck as affected-boundary evidence. The checker finds the three notes resolved and raises one minor note, G2-1. It is fixed now, not deferred, by the owner's standing answer, `docs/deliverables/d0001-release-3-cleanup/supporting/decisions/20261122T175241Z-intake-minor-findings-fixed-now.md`, and of the note's two changes the session selects the first: the approved plan holds, so the brief keeps both of today's behaviours of `Lifecycle.decision` and states for `_saved` and `issue_provenance` whether each keeps today's missing-at-HEAD text. No departure from the plan is recorded and the owner is not asked for one. This is the second and last send-back of the draft revision. No known-issues line is written.

The revision settles G1-1, G1-2 and G1-3, but it departs from the plan paragraph on `Lifecycle.decision`, so I raised one new note, G2-1.

Agreement with the plan paragraph "Brief 6, S22, with no behaviour change": the revision does not fully agree. The plan says "no behaviour change", "each keeping its error text" and `Lifecycle.decision` "still raising `ContextError`". The brief itself says `Lifecycle.decision` changes in two ways:
- A decision missing at HEAD now says "Missing committed review evidence", where it said "Missing committed source".
- A decision missing in the working copy is now a `CheckError`, where it was an `OSError`.

Only `NotCommitted` is re-raised as `ContextError`, so `Lifecycle.decision` no longer always raises `ContextError`. The brief also adds `NotCommitted`, a name the plan does not give. No test pins these changes, and the brief says so and tells the builder to report them.

Two smaller points. The brief says `_saved` "keeps" "Missing committed review evidence" for a record missing at HEAD. I did not read the code, so I cannot tell whether that is `_saved`'s text today. `issue_provenance` also moves from a text comparison to a byte comparison, which the brief discloses.

read: diff, plan.md (the `### S22 and S35` lines 66-100)

notes:
G1-1 [minor] resolved
G1-2 [minor] resolved
G1-3 [minor] resolved
G2-1 [minor] docs/deliverables/d0001-release-3-cleanup/phase-1/wave-4/merge-the-committed-checks-into-one.md:44-48 — The `Lifecycle.decision` bullet contradicts the plan's "no behaviour change", "each keeping its error text" and "still raising `ContextError`", and it adds a name the plan lacks. Trigger: a builder follows the bullet, and the brief and plan disagree on whether these changes are in scope. Consequence: the refusal for a decision missing at HEAD (new text) and for one missing in the working copy (`CheckError` instead of `OSError`) changes. A caller catching `OSError` or `ContextError` there would stop catching it, and no test would show this. Evidence: code path (`Lifecycle.decision`, per the brief's own text, compared with the plan paragraph); origin: new in this revision. Whether `_saved`'s "keeps" text is today's text is unverified. — Change: either make `Lifecycle.decision` keep both today's behaviours, by wrapping `committed` and re-raising each failure as today's text and error type, or record the two changes and `NotCommitted` as a deliberate departure from the plan, with the owner's approval stated in the brief. Say explicitly whether `_saved` and `issue_provenance` keep today's missing-at-HEAD text.

## Round 3 (recheck)

- Checked: this commit
- Send-backs: 2 of 2, revision: draft
- Disposition (orchestrator, 2026-11-23): the second and last send-back's writer made the brief's statements of today's behaviour exact, and reported that one `committed(src, path)` cannot keep both of `Lifecycle.decision`'s missing-file refusals, so it left `decision` unconverted and marked open (its candidate issue is C9, `supporting/issue-candidates.md`). The session read the code lines itself before this round (`common/scripts/amc_context.py:416-423`, `common/scripts/amc_check.py:899-906` and `1058-1069`) and found the writer's account of them right; the checker, given the same lines as affected-boundary evidence, confirms it. G2-1 stays open, updated. Classification: the checker keeps its `[minor]` tag, as its instructions require of a given note, and says the note meets the policy's test for blocking; the session classifies it BLOCKING. Reason: with `decision` unconverted the brief's own leftover check cannot pass, so the builder cannot finish (the next agent unable to act). The send-backs of the draft revision are used up (2 of 2), and settling the note either way changes the approved plan (its four callers of `committed`, or its "no behaviour change"), so it is put to the owner as one question (`stage-common.md` → "Send-back" step 2 and "Changes to approved documents"). Nothing is deferred and no known-issues line is written.

G2-1 stays open. The fix makes the brief's statements of today's behaviour accurate, but it leaves `Lifecycle.decision` unconverted. That leaves a decision unmade and a contradiction with the leftover check. I read the diff, the whole brief, and the plan paragraph and row-6 text you named. I read the code lines you named, with the one-line exception noted at the end.

1. **Today's behaviour matches the code.**
   - `Lifecycle.decision` (`amc_context.py:420-423`): it reads HEAD first through `Source(root,'HEAD').read_bytes`. A decision missing at HEAD raises `CheckError('Missing committed source: <path>')` (`amc_check.py:899-906`). A decision missing in the working copy then raises an `OSError` from `safe_path(...).read_bytes()`. A difference raises `ContextError('Decision must be committed and unchanged')`.
   - `_review_bytes` (`amc_check.py:1058-1069`) reads the working copy first and raises `CheckError('Missing review evidence: <path>')`. Only then does it read HEAD and raise `CheckError('Missing committed review evidence: <path>')`. So the writer's claim that one `committed` cannot keep both of `decision`'s missing-file refusals is correct.
   - `issue_provenance` (485-493): a missing HEAD (`saved.returncode`) and a changed record give the same `problems.append` text. The brief says this correctly.
   - `_saved` (`amc_readiness.py:18-26`): missing at HEAD comes from `_review_bytes` as "Missing committed review evidence: <path>". The brief says "keeps" correctly.
   - `_bound_review_record` (1108-1116): the brief's text matches the code.

2. **It no longer agrees with the plan or the leftover check.**
   - The plan paragraph names four callers of `committed`, including `Lifecycle.decision`, which it says is "still raising `ContextError`". The brief now converts three and leaves `decision` open, with no departure recorded.
   - Row 6 of `### Leftover checks` and the brief's last step both say only `committed`'s own HEAD read and `_review`'s hash check may remain.
     - The searched names are `Source(root, 'HEAD')` and `read_bytes() != raw`.
     - With `decision` untouched, `amc_context.py:422` (`Source(self.root, 'HEAD')`) and `amc_context.py:423` (`… .read_bytes() != raw`) will still hit.
     - The leftover check cannot pass as written. The brief's own rule treats a hit in a file it touches as one to remove, which would force the conversion it declines.
   - The row's list of five sites includes `amc_context.py:422`, and the brief neither updates nor excepts it.
   - The unchanged text "Callers: `recover` (446) and `resolve_boundary` (515)" is fine.

3. **A builder could do the three conversions but would stall at the end.**
   - The three conversions are fully specified.
   - The `decision` point is explicitly "the orchestrator settles", and the leftover check then fails on lines 422-423, so the builder has no way to finish. A builder can be stopped here, so the brief is not ready to hand over.

**Tag.** I keep the tag `[minor]`, as instructed. The leftover-check contradiction could stop the next agent, which is blocking by the policy's own test, so the orchestrator may want to re-tag.

**What to change.**
- Preferred: convert `decision` in a way that keeps all three of today's behaviours, in this order:
  1. Keep the HEAD read first and the `CheckError('Missing committed source')` for a record missing at HEAD.
  2. Keep the working-copy `OSError`.
  3. Replace only the byte comparison with `committed`, mapping `NotCommitted` to `ContextError('Decision must be committed and unchanged')`.
- Or record the departure from the plan, with the owner's approval, and in the same brief:
  - add `amc_context.py:422-423` to the leftover check's allowed remainder;
  - drop `decision` from the plan's four-caller statement.
- Either way, make the Task and summary say which one applies.

Note on reading: I also ran `grep -n` on `plan.md` for the row-6 text, which is a section of the plan you named.

notes:
G2-1 [minor] open — `Lifecycle.decision` is left unconverted and "open for the orchestrator". The plan names it as the fourth caller of `committed`, "still raising `ContextError`", and no departure is recorded. The brief's leftover check (and plan row 6) allows only `committed`'s own HEAD read and `_review`'s hash check to remain. `amc_context.py:422` (`Source(self.root, 'HEAD')`) and `:423` (`read_bytes() != raw`) would still match, so the check fails and the builder cannot finish. Evidence: code path (`Lifecycle.decision` against the leftover-check text). Origin: new in this revision. Change: either convert `decision` keeping the HEAD-first read, its `CheckError('Missing committed source: <path>')`, the working-copy `OSError` and the `ContextError` text, replacing only the comparison with `committed`; or record the departure with the owner's approval and add `amc_context.py:422-423` to the allowed remainder.

## User decision

Asked on 2026-11-23, after round 3, with the draft revision's send-backs used up (2 of 2). The answer is free text, not one of the options.

- Question: The approved plan folds four copies of the "is this record committed and unchanged?" check into one shared check, with no behaviour change. Three fit. The fourth, the check on boundary decision records (used by start recovery and host-takeover withdrawal), cannot keep its behaviour: today a missing record fails as "Missing committed source" or a raw file error, and the shared check words both differently. No test covers those messages, and both automatic retries on this brief are used up. The spec has a later, not yet planned phase remove both things that call this check. What should the brief do with the fourth check?
- Options: Leave it as is (Recommended) — Merge three, leave the fourth untouched. No behaviour changes anywhere. The plan then says three instead of four and lets two duplicate lines stay. One more writer pass on the brief and a small plan change. | Merge, new messages — Merge all four. A missing decision record then fails with the shared check's wording ("Missing review evidence"). The plan records that one exception to no behaviour change. | Merge, keep messages — Merge all four and keep today's exact messages, as the checker suggests. The fourth keeps its own two file reads and only the comparison is shared: more code at that spot than today. | Stop — Save everything and stop the run here. Nothing is lost; /amc:pbbm resumes at this question.
- Answer: Let's stick to the plan
- Reading (orchestrator, not the owner's words): the plan is not changed. Of the options, only "Merge, keep messages" leaves the plan as approved: `Lifecycle.decision` is the fourth caller of `committed`, "still raising `ContextError`", "each keeping its error text", "with no behaviour change". The other two each change the plan (three callers instead of four, or an exception to no behaviour change). So the answer allows one more attempt (`stage-common.md` → "Send-back" step 3): a fresh writer converts `decision` as round 3's checker sets out, keeping the HEAD-first read with its `CheckError('Missing committed source: <path>')`, the working-copy `OSError` and the `ContextError` text, and replacing only the comparison with `committed`. Then one recheck. The session told the owner this reading in chat when acting on it.

## Round 4 (recheck)

- Checked: this commit
- Send-backs: 2 of 2, then the one more attempt the owner allowed (the `## User decision` above), revision: draft
- Disposition (orchestrator, 2026-11-23): a fresh writer converted `Lifecycle.decision` as the fourth caller of `committed`, keeping its HEAD-first read, its working-copy read and its `ContextError` text and replacing only the comparison, as the owner's answer was read. The checker finds G2-1 resolved and raises no new note: no note is open, so the gate passes. The checker left one of the brief's claims unread (that `committed`'s `supporting_path` check passes for the decision folder); the session checked it: `common/scripts/amc_context.py:13` sets `PROJECT_DECISIONS = 'docs/supporting/project-decisions'`, `decision` already refuses any path outside it (417-419), and `supporting_path` (`common/scripts/amc_check.py:1047-1052`) passes every path under `docs/supporting/`. The plan is unchanged. Nothing is deferred and no known-issues line is written.

G2-1 settled; no new note. The brief now converts `decision` as the fourth `committed` caller and keeps today's behaviour.

1. Refusals kept, in today's order. The HEAD read (`self.core.Source(self.root, 'HEAD').read_bytes(path)`, lines 420-421) stays first. A record missing at HEAD raises `CheckError('Missing committed source: <path>')`, including when it is also missing in the working copy, because the HEAD read raises before the working-copy read runs. The bare `safe_path(self.root, path).read_bytes()` at 422 comes second and still raises the `OSError` for a missing working copy. Only the 423 comparison is replaced: `committed(...)` with `except NotCommitted` re-raised as `ContextError('Decision must be committed and unchanged')`. `committed` runs after both reads succeed, so neither "Missing" error can fire inside it. Error types, texts and order are as today.

2. Agreement with the plan and the leftover row.
- The plan paragraph says four callers, `decision` through `self.core`, "still raising `ContextError`", each keeping its text. The brief matches.
- Against the row-6 fixed strings: line 420 is `self.core.Source(self.root, 'HEAD')`, which contains neither `Source(root, 'HEAD')` nor `Source(src.root, 'HEAD')`. Line 421 matches nothing. The working-copy read has no `!= raw`. The new `committed(self.core.Source(self.root), path)` line has no `HEAD`. No kept line is a hit the row does not allow.

3. A builder can carry it out from the brief's text. It gives the lines to keep, the statement to strip, the exact replacement, and the claim that `committed`'s `supporting_path` check passes for the decision folder. That last claim is the brief's own assertion; I did not read `PROJECT_DECISIONS`, as instructed. The leftover check should then return only `committed`'s own HEAD read and `_review`'s hash check.

read: diff, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-1/plan.md, ~/Projects/amc/common/scripts/amc_context.py, ~/Projects/amc/common/scripts/amc_check.py

pass

## Round 5 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: blocker fix of lap 1
- Disposition (orchestrator, 2026-11-23): a fresh writer fixed finding L1-1 of review lap 1 of the brief set (`supporting/reviews/phase-1/briefs/lap-1.md`) as far as it concerns this brief: only the `test` line changed. The command now runs the suites and the backlog check in a subshell, saves the status, removes the probe folder and ends with a test of the saved status (`… && (…); s=$?; rm -rf ~/Projects/amc-probes/b6; [ $s -eq 0 ]`). The writer proved the shape with a failing and a passing chain. The checker finds L1-1 resolved for this brief and raises no note: the gate passes. Nothing is deferred and no known-issues line is written.

I read the new `test` line as shell. It settles L1-1 for this brief.

- **Exit status:** `mkdir -p … && (TMPDIR=… python3 -m unittest … && python3 tools/backlog.py check)` is the test chain. `s=$?` captures its status right after it. If `mkdir`, the suites or the backlog check fail, `&&` short-circuits and `s` is non-zero. `s` is 0 only when all pass.
- **Cleanup:** `rm -rf ~/Projects/amc-probes/b6` runs after `;`, so it happens in both cases. The command then ends with `[ $s -eq 0 ]`, so its exit status is the chain's.
- **Same checks, same order:** the suites and `tools/backlog.py check` are unchanged and run in the same order. `TMPDIR` still applies only to the unittest invocation, as before. The subshell keeps it from leaking.
- **No bare `exit`:** there isn't one, so a calling shell is not ended.
- **Frontmatter:** it is still one line in double quotes. The new line has no inner double quotes or other characters that would break it.

No new note.

pass

## Round 6 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: RULE-16 small correction
- Commands (orchestrator, in the main checkout, both pass): `amc_check.py frontmatter <the brief>` (ok); `amc_check.py caps docs/deliverables/d0001-release-3-cleanup` (ok). The spec's `doc_checks` is empty.
- Diff given to the checker: `git diff 853da188 -- docs/deliverables/d0001-release-3-cleanup/phase-1/wave-4/merge-the-committed-checks-into-one.md` (`853da188` is round 5's commit). It shows the `test` field, which is the correction (`bbd69445`), and `status: draft` to `status: approved`, which is the owner's approval of the brief set.
- Disposition (orchestrator, 2026-11-23): the note is the brief's builder's report, kept word for word as candidate issue C15 (`supporting/issue-candidates.md`): the brief's `test` exits 1 before and after the change, because it names two test files by dotted module and they load only with `discover -s common/tests`. The session confirmed it by running the command at `9e0721bd` and at `4c702db1`, and ran the corrected command at both (exit 0) before ordering it. A fresh writer changed only the `test` field (`bbd69445`, "RULE-16 correction"): the same four test files and the backlog check, in the same probe folder, each test file loaded with `discover`. The checker finds C15 resolved for this brief and raises no note: the gate passes. It judged the second test file by the first one's header and the session's runs; the session's runs show it loading (19 tests at both revisions).

C15 resolved; no new note. I did not rerun the command. I judged it from the diff and the test-file header, plus the session runs you gave.

1. C15: the corrected command loads the same four files in the same order, then `python3 tools/backlog.py check`, in the same `b6` probe folder. `common/tests/test_readiness.py` line 8 has a bare `import test_amc_check`. `discover -s common/tests` puts that folder on `sys.path`, so the import resolves, which the dotted names could not do. The 4c702db1 and 9e0721bd runs you gave exit 0 on the corrected command, and the old command exits 1 at both. `common/tests/test_deliverables.py` is covered by the same reasoning and runs. I did not read its header.
2. Meaning kept:
   - `s=$?` still saves the chain's status.
   - `rm -rf` still removes the probe folder whatever the status.
   - `[ $s -eq 0 ]` still ends the command on the saved status.
   - `TMPDIR` is set on each of the four unittest commands and not on the backlog check.
   - The `test` field is one double-quoted line. It has only single quotes inside and no backslashes or inner double quotes.
3. Line 119 still holds. `CommittedBytes` goes in `common/tests/test_amc_check.py`, and the `test` field still runs that file with `discover -p 'test_amc_check.py'`.

The `status: draft` to `status: approved` change is the owner's approval, so I did not review it.

read: diff, ~/Projects/amc/docs/deliverables/d0001-release-3-cleanup/phase-1/wave-4/merge-the-committed-checks-into-one.md (lines 115-120), ~/Projects/amc/common/tests/test_readiness.py (lines 1-15)

pass

## Round 7 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: RULE-16 small correction
- Commands (orchestrator, in the main checkout, both pass): `amc_check.py frontmatter <the brief>` (ok); `amc_check.py caps docs/deliverables/d0001-release-3-cleanup` (ok). The spec's `doc_checks` is empty.
- Diff given to the checker: `git diff a1735f72 -- docs/deliverables/d0001-release-3-cleanup/phase-1/wave-4/merge-the-committed-checks-into-one.md` (`a1735f72` is round 6's commit). It shows the correction (`e6baee59`) and `status: approved` to `status: merged`, which is the brief's merge.
- Disposition (orchestrator, 2026-11-23): the note, D1, is a doubt the wave 4 approval brief's writer reported, kept word for word below and in `supporting/issue-candidates.md`. The session confirmed it against `common/scripts/amc_readiness.py:52-60`: the brief ordered `_review(core, src, path, digest=None)`, the default that let a null `sha256` through (checker note G1-1 of the change's gate), and the merged fix uses a sentinel, `_UNBOUND`, and adds a test. By the owner's standing word that a minor finding on this deliverable's own documents is fixed now, a fresh writer corrected the brief (`e6baee59`, "RULE-16 correction"): the signature as merged, the new test in its two lists, `_UNBOUND` under its new names. The checker finds D1 resolved and raises no note: the gate passes. The checker tagged the doubt minor; the tag is its own.

D1 [minor] resolved. The `effective` bullet gives `_review(core, src, path, digest=_UNBOUND)` and describes `_UNBOUND` as a module-level sentinel meaning "no digest given". It says a null `sha256` is still compared and refused with "Triage review identity changed". This matches amc_readiness.py lines 50-64. The null-hash test is listed under "Tests that pin this behaviour" and under "New names", with the refusal text "Triage review identity changed". That is true of `test_a_triage_review_ref_with_a_null_hash_is_refused`, which sets `sha256` to None. `_UNBOUND` is listed in "New names" as an `object()` sentinel and the default of `digest`, which is also true.

Meaning kept. `effective` still calls with no digest and gets no identity check. `triage` still refuses a ref that is not exactly `{path, sha256}` with "Triage needs a bound review record" and passes `ref['sha256']`. The two refusals keep their order.

No new problem. Nothing in the diff contradicts the code, the rest of the brief or the glossary, and the frontmatter is intact.

read: diff, common/scripts/amc_readiness.py (lines 50-64), common/tests/test_readiness.py (the named test)

pass
