---
type: supporting
summary: Consistency audit pass 2, scripts (2026-11-20) - every subcommand and large function of the shared and Claude scripts with its callers. 36 findings (S1-S36); about 650 of 3,423 lines (19%) could leave - about 470 deleted and about 178 moved behind the Codex host. Largest - Codex-only review provenance in common (S16-S21), the deliverable start journal with recovery and abandonment that has never run outside tests (S32), duplicated readers (S22-S31), usage by deliverable (S34), index guards (S33). Read-only; one Opus agent, $5.07 at list.
---

# Consistency audit, pass 2: the scripts

One Opus 5.5 agent, read-only, wrote no file and ran neither the scripts nor the tests; its
report follows as it returned it. Cost: 77 requests, 13,248,918 tokens, $5.07 at list
(re-reads $2.59, newly cached $1.10, output $1.37). Scope: `common/scripts/` and
`claude/scripts/`; `codex/` read only to find callers.

## Inventory (one line per subcommand and per large function: name, lines, callers class)
Classes: C = a procedure the Claude edition runs (common/reference or claude/); X = Codex edition only (codex/scripts or its procedures); T = tests only; U = no caller; M = maintainer tool.
Subcommands (amc_check.py main 1613-1749; host register amc_host.py:694-716)
- context 980-985: C (session.md:20, host-claude.md:181,279) + X (amc_manage.py:319). Its `--deliverable` option (1629): U
- deliverables 988-990: U (no procedure, no test; only codex/README.md:243 lists it)
- deliverable-start 993-1000: C (stages/intake.md:24) + X (amc_run.py:693 calls Lifecycle.start directly)
- deliverable-recover 1003-1009: C (intake.md:28, through pending()'s resume line) + X; has never run on this machine
- deliverable-resolve 1012-1018: X. In the Claude edition it always refuses (host-claude.md:286)
- frontmatter 323-330, caps 333-343, diff 353-363: C (stage-common.md:130-134, build.md:66)
- snapshot 395-397, stray 400-408: C (build.md, stage-common.md)
- review 807-860: C (stage-common.md:297) + X (codex amc_host wraps it and calls cmd_review)
- review-admit 1163-1165: C (stage-common.md:271) + X
- readiness 521-533: C (readiness.md:9,101,119; session.md:43,174)
- status 1454-1465: C (stage-common.md:541; --compact in session.md:143,206) + X (project_status)
- settings 1468-1470: C (session.md, settings.md; --raw)
- approve 1477-1531, stage 1574-1587, mark 1548-1568, temp 536-556, decision 416-445, issues 512-513, lock 1590-1610: C
- usage (host 460-465): M (no procedure step; claude/demo/audit.py uses usage_report)
- budget (host 536-593): C. codex-meta (host 634-638): C (host-claude.md:71)
Large functions
- validate_settings 174-216 (43), load_settings 219-239: C + X (amc_manage.py)
- issue_provenance 448-509 (62): C
- validate_review_session 680-731 (52): X only
- validate_meta 734-763 (30): C + X; lines 744-762 are X only
- render_lap 766-804 (39): C + X; lines 775-786 are X only; meta=None is T only
- cmd_review 807-860 (54): C + X; 829-843 X only; 844-848 T only
- Source 863-922 (60), review_admission 1138-1160 (23): C + X
- _reviews/_phase/_stage 1168-1303 (136), project_status 1377-1426 (50), compact_status 1429-1451: C (status). X uses project_status and _reviews (amc_sites.py:113)
- amc_context: parse_index 41-78, Context 89-132: C + X. Lifecycle 171-518 (348): start C + X; the journal, recover and abandon code is C + X but has never run; resolve_boundary X
- amc_readiness: triage 104-161 (58), effective 178-260 (83): C + X (group 4 code, under review)
- amc_review_policy.py 1-40: X only (validate_receipt is reached only through validate_meta's Codex branch)
- amc_host: claude_transcripts 193-232, read_claude_messages 235-277, usage_report 383-421, format_usage 424-457, read_windows 468-506, cmd_budget 536-593, _boundary 643-678: C
- amc_statusline.py (all): C (host-claude.md:120)

## Unused or test-only
S1 `deliverables` subcommand, amc_check.py:988-990 and 1630-1631. Callers: none (codex/README.md:243 only lists it). `status` already carries `deliverables`. Delete. 5 lines. Risk: none.
S2 `context --deliverable`, 1629 and 981. Callers: none in procedures, codex or tests. Delete. 2 lines.
S3 `review --reviewer`, `--reviewer-session` and `--codex-session`, 1673-1675 and 844-848. Callers: tests only (test_amc_check.py:385-408). Neither edition's procedure passes them (stage-common.md:297; codex _record_lap). `--codex-session` is the "earlier releases" spelling, kept since c156b18d. Delete. 8 lines. Risk: two tests to rewrite.
S4 cmd_review's path outside the ledger, line 809. Admission runs only when --out is under .../supporting/reviews/. Procedures always write there. The other branch exists so that ReviewCommand can write lap-2.md into a temp dir. Simplify: always require the ledger path. 0 lines saved, and it closes a bypass. Risk: ReviewCommand's 10 tests need a git fixture with an adopted policy.
S5 render_lap(meta=None), 766-768: no production caller, but more than 20 test fixtures in common and codex use it. Keep. It also covers S14's default "codex"/"# Codex lap".
S6 status `review_policy` key, 1417-1420. Readers: tests only (test_readiness.py:452,486,496). The page does not read it, and procedures use `readiness`. Delete. 4 lines. Risk: UnsettledStatus asserts (each subject still reports unsettled through _reviews).
S7 Dead names. 8 lines in all; risk: test fixtures only.
- DECISIONS (412): no reader.
- REVIEW_ROOT (1021): tests only.
- compact_status `("scope",)` (1437): the key has never been set (also absent on main since c65ec731).
- review_readiness's `ref` parameter (516): no caller passes it.
- amc_readiness.effective's `allowed_parent` (178, 207-208): no caller; left over from split reviews.
- amc_context.index's hasattr fallback (138): every source is a Source.
- `import base64` in Lifecycle.recover (434): unused.
S8 codex-meta's cli_version, amc_host.py:620-621,626. It goes into the temp meta and is never validated, rendered or committed. Pinned by test_usage.py:473. Delete. 3 lines.
S9 The host's hidden path options, amc_host.py:701-702, 708-710 and 715, plus the args branch of _usage_paths. Tests only, and the AMC_* environment variables do the same job; status needs those anyway (test_amc_check.py:69, test_usage.py:38). Keep --now. About 7 lines. Risk: test_usage.py and test_audit.py move to the environment variables.

## Leftovers of removed features
S10 The settlements.json branch: amc_readiness.py:210-227 and the skip at 230, plus _saved_review_json at amc_check.py:1069-1076 (its only caller).
- Origin: partitions (fdefcf9d, c57e7879); b7118bb8 kept it "still read".
- Saved records: project-a, project-p, project-v and project-t have none. The only settlements.json on the machine is amc/docs/supporting/review-readiness/reviews/readiness-implementation-lap-1/. It sits beside a pre-v1 review.md and is not a lap ledger, so no procedure reaches it.
- Delete. About 28 lines. Tests: test_readiness.py:192,410,430. Overlaps group 4.
S11 validate_review_scope still allows `authorizations`, `split` and `source_revision` (620, 626-627).
- I read all 54 saved lap sidecars (project-p 36, amc/docs 18). Every review_scope holds only subject, lap and limit; none carries these three. project-a has no sidecars.
- Codex still writes `authorizations` through check.review_limit (codex amc_review.py:690,714), a name 1ccce183 deleted, so that path fails today.
- Delete once Codex adapts. 3 lines. Pinned by test_amc_check.py:853. Overlaps group 4.
S12 Triage OLDER fields (amc_readiness.py:15-17).
- No AMC-run project has a triage record.
- The only 14 are amc's own dev records. They are linked from amc/docs/KNOWN-ISSUES.md on this branch, and `issues --base main` reads them only until the branch merges.
- Delete after the merge. 3 lines. Fixtures use original_severity: test_readiness.py:42,162 and codex test_review_readiness.py:26. Overlaps group 4.
S13 Stale "pre-v1 work-record" wording: the readiness --review help (1682) and the review_readiness docstring (517). Reword. 0 lines.
S14 (See S5.)
S15 The Claude half of deliverable-resolve: resolve_deliverable_boundary (amc_host.py:686-691) only refuses, because 3b41866a removed what it withdrew. Lifecycle.resolve_boundary (512-518) would refuse anyway with "Host lacks resolve_deliverable_boundary" (517). Delete the hook. 6 lines. Tests: test_usage.py:532-536, test_host_layer.py:106 (text).

## Used only by the Codex edition
Claude laps hold only codex-meta's provider, session_id, model and effort, and the Claude edition writes no lap sidecar.
S16 validate_review_session, 680-731, plus cmd_review 829-832: 56 lines. Writer: codex amc_review_session.py. The 10 saved sidecars with review_session are all in amc/docs; project-p has 0. Tests: test_common_layer.py (10 refs), test_amc_check.py.
S17 validate_review_scope, 617-633, plus cmd_review 833-843: 28 lines. Lines 836-843 are the only check that --previous is lap k-1 of the same subject, and the Claude edition never reaches them. If this code moves, keep that check in common and make it unconditional.
S18 validate_meta's selection, requested_binding, policy_config and revisions branches (744-762, 19 lines), all of amc_review_policy.py (40), and the review_fallback setting (validate_settings 196, common/defaults.json). select, receipt and policy_hash are called only from codex (amc_review.py, amc_preflight.py, amc_review_session.py). The Claude host has "No fallback reviewer" (host-claude.md:78). About 61 lines.
S19 _immutable_review_data's selection, record_bytes and record_sha256 check (603-614, about 11 lines). Only Codex writes record_bytes (amc_review.py:275); 13 saved sidecars carry it, all in amc/docs.
S20 render_lap 775-786 (12 lines): bundle_hash, reviewed_base/head, review_subject, review_lap_limit, review_source, preferred_reviewer and review_route.
S21 Smaller Codex-only parts, about 10 lines:
- Context.branch(brief=) (amc_context.py:113-120; codex amc_run.py:68).
- Lifecycle's controller parameter and amc-controller.lock (227-237, 256).
- The git and effective_settings hooks: a documented host interface, so keep them.
Action for S16-S20: move about 168 lines behind the Codex host, which already validates its own meta in its review wrapper (amc_review.py _record_lap). That is a Codex-side task, since Claude never edits codex/. Common must still read Codex laps: replace S19 with the shared appendix cut (S24).
- Risk: codex test_review_sessions, test_review_policy, test_review_budget and the common tests above.
- Codex already calls names common no longer has (_split_declarations amc_review.py:675, review_limit :690), so those calls are no reason to keep anything.

## Duplication
S22 "Committed and unchanged" is checked six ways:
- amc_check.py:1069-1072, 1101-1108 and 489-493
- amc_readiness.py:21-25 and 54-62 (effective() line 203 hashes the lap twice just to run it)
- amc_context.py:420-423
Merge into one committed(src, path) -> bytes. About 20 lines. Group 4 overlap.
S23 _review_bytes (1052-1066) re-does Source.read_bytes (896-903) plus a supporting-path check, and its escape check repeats safe_path. immutable_review_text (587-593, by path) and _saved_review_text (1079-1082, by Source) read the same lap and sidecar. Merge. About 12 lines.
S24 The owner's appendix is parsed three times, and "## Open findings" is found three different ways (643, 1088, 1129).
- _immutable_review_data 610-613 and _review_hash 1088-1097 apply the same heading rule, word for word.
- _owner_answer 1129-1135 does it a third way.
Merge into one reviewer_part(text). About 10 lines.
S25 Decision records are read in several places:
- Fenced JSON blocks: _block (amc_readiness.py:28-38), Lifecycle.decision 425-431, _next_id 284-289, parse_index 45-51.
- **Asked:**/**Answer:** checks: readiness.policy 47-48, _answered 96, Lifecycle.decision 426-427, issue_provenance 507.
About 15 lines.
S26 Known-issues lines are parsed three ways:
- status _known_issues 1336-1358 splits into 5 parts, so a six-part line's `when` carries " — decision: <path>" onto the page.
- issue_provenance 478-480 and amc_readiness._line_in 66-74 split into 6.
- KNOWN_ISSUES is defined twice (amc_check.py:413, amc_readiness.py:9) and spelled out again at 1338.
- _proposals (1321-1332) and _known_issues (1345-1350) share a bullet-and-continuation reader.
About 15 lines.
S27 Run lock and atomic writes:
- The run lock is written two ways: cmd_lock 1597-1603 ({time, what, deliverable}) and Lifecycle.locked 238-247 ({what, pid}).
- Atomic writes are done three ways: cmd_mark 1559-1566, Lifecycle._write 189-202, amc_statusline.write_atomic.
About 12 lines.
S28 `_epoch`: amc_host.py:81-95 has the same body as amc_statusline.py:30-44. About 13 lines.
S29 Git wrappers and repeated reads:
- Four wrappers: _git, _git_ok, _git_run, Lifecycle.git. _main_root_time (amc_host.py:376) calls subprocess directly.
- Phase completion is read twice per status: _phase 1228 (cat-file) and deliverable_complete 966 (Source.exists).
This overlaps group 8's cache, so I leave it to group 8.
S30 _session_stage (140-161) and _session_deliverable (164-190) walk the same tool_use blocks with the same regexes. About 10 lines (gone if S34 goes).
S31 Small repeated patterns:
- SUBJECT_NAME (1022) is repeated as a literal at 622.
- The label regex is repeated at 419, 540 and amc_context.py:118.
About 3 lines.

## Complexity without a recorded reason
S32 Start journal, recovery and abandonment, about 170 lines:
- Where: amc_context.py:204-225 and 375-510, the reserved-ID scan 283-289, the journal build 362-372, cmd_deliverable_recover, project_status 1380-1386, and start_blockers.
- Origin: ea4325b6 (Codex's P3 plan).
- No incident: no project on this machine has docs/deliverables.md or a .git/amc-deliverable-starts journal (project-a, project-p, project-v, project-t). deliverable-start has never run outside tests.
- Suggestion: a start is one commit of index, intake and pointers; drop the journal, recover and abandon code (RULE-20).
- Risk: common test_deliverables.py (recover and abandon tests around 235-263), claude test_restart.py:268-278 (the demo reads journals), codex Controller.recover, intake.md:28, CHARTER.md:240. This needs the owner's decision.
S33 Index guards, about 45 lines. None has fired on a real project, since no index exists.
- validate_deliverable_history (945-957) walks every commit of the index on each decision, approve, mark, lock take and start.
- require_current_context (933-942) resolves HEAD, main and the working tree each time.
- parse_index and _unique (41-78) refuse duplicate keys, out-of-order ids, slugs over 64 characters and a legacy entry anywhere but first, though render_index is the only writer.
- Source._path runs an ls-tree symlink check on every read at a ref (882-887; ea4325b6). Group 8 caches it; deleting it is simpler.
- cmd_approve's nested guards (1482-1487, 1499-1500; 9ff7fe2a).
Risk: test_deliverables.py (18 tests) and codex test_deliverables.
S34 Usage by deliverable in amc_host, about 55 lines:
- Where: STAGE_MARK 135-137, _session_deliverable 164-190, about 15 lines of read_claude_messages (239-260), the deliverable keys in usage_report, format_usage, usage_status and cmd_budget, and cmd_stage's " deliverable <id>" (1585).
- Origin: 4a8e46f0. No Claude-edition project has an index, so the deliverable is always None.
- Delete until a second deliverable runs. Tests: DeliverableAttribution (3 tests).
S35 The core-callback split:
- amc_readiness takes `core` in every function and calls back 14 amc_check names. Lifecycle calls back 9.
- _Core (100-107) only stands in for sys.modules[__name__].
- Suggestion: merge amc_readiness.py into amc_check.py, or move the review-record readers (1021-1135) into it. About 20 lines and no behaviour change. Wait for group 4's review.
S36 Status payload: _reviews copies the whole effective() result (findings with full text, every list, required_checks) into each subject. The page reads only effective_verdict, unsettled and the deferred and accepted counts (progress.html:238-242). Trim the full form; group 8 trims only the compact form.

## Counts, total lines that could go, and the five changes that would remove the most
36 findings:
- 9 unused or test-only
- 5 leftovers (plus S14, a pointer to S5)
- 6 Codex-only
- 10 duplication
- 6 complexity
About 650 of the 3,423 lines (19%) could leave the shared and Claude scripts:
- about 470 deleted outright
- about 178 moved to codex/
Of the about 470, about 37 are unused or test-only and about 40 leftovers; their risk is small, mostly test fixtures.
Five largest:
1. S16-S21: move the Codex-only review provenance and amc_review_policy.py out of common. About 178 lines; a Codex-side task.
2. S32: drop the start journal, recovery and abandonment. About 170 lines; needs a charter and procedure decision.
3. S22-S31: merge the duplicated readers. About 107 lines.
4. S34: drop usage-by-deliverable from amc_host. About 55 lines.
5. S33: drop the index guards. About 45 lines; the symlink part overlaps group 8.
Overlaps:
- Group 4: S10-S12, S22 and S35 touch its code, which is under Codex review.
- Group 8: S29, S33's symlink check, S36, and compact_status (S7's line 1437).
