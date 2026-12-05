---
type: supporting
summary: Release 3 step 1. B62 charter deletion, evidence for all 71 retained lines, the attended-review branch recommendation and the Codex suite result.
---

# Release 3, Codex handback 1

The maintainer's four-line deletion is in signed commit `be0ab55fcdca1f70893c1511526025917f4486c5` on local `main`. All 71 retained lines were checked against the phase 5 removals. None required new wording. The Codex suite passed. I recommend deferring the attended-review port. The release decision belongs to the maintainer in step 2.

## Session record

- Start (`<start>`) was `58c487ca0b860b7f0e690743ebe7d60d803d91dc`, with an empty working tree on `main`. Source and authority are in [the session prompt](codex-session-1.md) and [the maintainer's interview](plan.md#the-interview-word-for-word-2026-11-30-this-session).
- Starting account readings from the source checkout's full status were Claude five-hour 4%, Claude weekly 76%, and Codex weekly 91%. The Claude status-line snapshot was timestamped 2026-11-30 22:27:50 UTC.
- First commit, `be0ab55fcdca1f70893c1511526025917f4486c5`, **codex: remove the retired host takeover entry for release 3**. Second commit, **docs: record the release 3 Codex session 1 handback**, adds this file as its only change. Its stable lookup is `git log -1 --diff-filter=A --format=%H -- docs/supporting/release-3/codex-handback-1.md`. Both commits name the prompt and carry `Backlog: B62`.

## Deleted entry

At `<start>`, `codex/CHARTER.md:70–73` read exactly as follows.

```text
- **RULE-31** Takeover is explicit at a saved boundary, rebinding future work and
  preserving history and owner guidance. Controllers, worktrees and transitions retain the
  pinned active deliverable and refuse a conflicting committed context. Host transfer
  settles saved pending intent on both hosts before rebinding; the run lock remains project-wide.
```

The deletion has no replacement. The retained entry at line 28 still names RULE-31. The common rule describes one command running a phase and retains the project-wide lock at `common/CHARTER.md:186–190`. The rule-reference test at `codex/tests/test_host_layer.py:58–63` checks names only.

## Every retained line

Line numbers are for the addendum after the deletion. Lines 70–71 were 74–75 at `<start>`. Wrapped text is shown without its leading indentation. “Current” means the line survives the specific removal of host transfer, the index pin, its guards and its hash. The [phase 5 handoff](../../deliverables/d0001-release-3-cleanup/phase-5/codex-handoff-1.md) identifies the removed interfaces at lines 51–59 and the retained ID and path interfaces at lines 62–64. Evidence paths are relative to the repository root.

| Line | Text | Finding | Evidence |
|---:|---|---|---|
| 1 | `` # AMC charter: the Codex edition's addendum `` | current | common/CHARTER.md:3–6 names both editions and their addenda. |
| 2 | *(blank)* | current | codex/CHARTER.md:1–3 separates the heading from the introduction. |
| 3 | `` Addendum to the AMC charter (`common/CHARTER.md`), release 3, 2026-11-23. `` | current | common/CHARTER.md:3–4 gives the release, date and common source. |
| 4 | `` Each entry describes how Codex meets the named common rule. The common charter takes `` | current | common/CHARTER.md:4–6 defines the role of each addendum. |
| 5 | `` precedence. Only the maintainer changes this addendum. `` | current | common/CHARTER.md:5–6 reserves changes to the maintainer. |
| 6 | *(blank)* | current | codex/CHARTER.md:5–7 separates the introduction from the rules. |
| 7 | `` - **RULE-1** Codex orchestrates through fresh native writer/checker/builder/scout `` | current | codex/reference/host-codex.md:96–103 requires fresh native agents for these roles. |
| 8 | `` agents. In PBBM the visible chat relays real decisions; independent stage threads do the work. `` | current | codex/reference/host-codex.md:280–282 assigns decisions to the chat relay and stages to separate threads. |
| 9 | `` - **RULE-2** Shared project settings (`amc.json`, under `roles`) select each worker's `` | current | codex/reference/host-codex.md:414–417 locates worker settings in `amc.json.roles`. |
| 10 | `` model and effort. The Codex defaults use `gpt-6.1-sol` at medium effort for writers, `` | current | codex/defaults.json:29–45 sets each worker model and effort. |
| 11 | `` checkers and scouts, and high effort for design writers. Each brief names its builder's `` | current | codex/defaults.json:30–45 sets all four roles. common/templates/brief.md:6–7 names the builder binding. |
| 12 | `` model and effort. The host settings (`amc-codex.json`) default to `gpt-6.1-sol` at high `` | current | common/templates/brief.md:6–7 and codex/codex-defaults.json:3–7 distinguish brief and orchestrator settings. |
| 13 | `` effort for the orchestrator, `claude-opus-5-5` at xhigh for the reviewer and `` | current | codex/codex-defaults.json:4–11 gives both primary bindings. |
| 14 | `` `gpt-6.1-sol` at xhigh for the fallback reviewer. The host records the model and effort used for `` | current | codex/codex-defaults.json:12–16 sets the fallback. codex/scripts/amc_usage.py:64–81 records role bindings. |
| 15 | `` each role and makes any fallback explicit. `` | current | codex/scripts/amc_usage.py:325–326 retains observations. codex/reference/host-codex.md:191–192 requires stating the provider and reason. |
| 16 | `` - **RULE-3, RULE-12** Prefer Claude for independent review. Under the project fallback `` | current | codex/reference/host-codex.md:179–185 specifies Claude preference and the sidecar fallback policy. |
| 17 | `` policy, an independent fresh Codex reviewer may review when Claude usage is blocked. `` | current | codex/reference/host-codex.md:179–184 permits a fresh independent Codex reviewer on Claude usage refusal. |
| 18 | `` Both routes independently review explicit tool-free evidence. Each subject starts in a `` | current | codex/reference/host-review.md:12–22,72–79,97–105 describes scoped inputs and isolation on both routes. |
| 19 | `` fresh session with complete scoped evidence; qualified correction turns resume that `` | current | codex/reference/host-codex.md:135–151 and codex/scripts/amc_review_session.py:230–250 specify qualification, session binding and verified history. |
| 20 | `` exact session with verified history, complete deltas and necessary new context. `` | current | codex/reference/host-codex.md:146–154 and codex/scripts/amc_review_session.py:341–362 require complete changes and additional context. |
| 21 | `` Every attempt, including failures, retains durable evidence. Each route has native `` | current | codex/reference/host-review.md:119–128 retains a manifest, streams and execution record for each attempt. |
| 22 | `` model/effort/session binding and packet admission; continued laps additionally bind `` | current | codex/reference/host-review.md:27–36,78–88 and codex/scripts/amc_review_session.py:399–416 bind the admitted packet and native session. |
| 23 | `` native turns and evidence history and check retained-context admission on every turn. `` | current | codex/scripts/amc_review_session.py:53–63,383–411 checks retained context against the binding and history and records the native turn. |
| 24 | `` Completed laps require validated metadata and a verdict. Replacement sessions and `` | current | codex/reference/host-review.md:78–91,116–118 validates the reply and metadata. codex/reference/host-codex.md:153–154 covers replacements. |
| 25 | `` provider switches receive complete scoped evidence and preserve the subject's budget `` | current | codex/reference/host-review.md:18–25 and codex/reference/host-codex.md:151–154,224–228 keep one subject, its limit and its earlier findings. |
| 26 | `` and findings. Unavailable continuation uses a qualified fresh baseline or checkpoints `` | current | codex/reference/host-codex.md:135–144,151–163 specifies the qualified fresh route and the ambiguous-completion stop. |
| 27 | `` without claiming a completed review. `` | current | codex/reference/host-review.md:57–64,116–126 preserves a refused or partial attempt without completing the lap. |
| 28 | `` - **RULE-4, RULE-31** Guided mode uses configured stops. A recorded one-shot grant after `` | current | codex/reference/host-codex.md:272–275,338–343 defines guided stops and grants after spec approval. |
| 29 | `` spec approval covers named phases and local merges only. Changes to the spec, host or scope `` | current | codex/scripts/amc_state.py:239–265 checks active host, deliverable, approved spec hash, phases and local merge. |
| 30 | `` revoke it; permissions, blockers and scope changes still require actual decisions. `` | current | codex/scripts/amc_run.py:635–640,819–825 and codex/tests/test_pbbm.py:276 cover scope revocation and actual host permission. |
| 31 | `` The walkthrough option explains a spec or plan without approving it. Each grant binds `` | current | codex/reference/host-approval.md:12–18 requires asking again after a walkthrough. codex/scripts/amc_manage.py:338–352 creates the scoped grant. |
| 32 | `` the deliverable ID, spec hash, host, phases and decision receipt. It is valid only for `` | current | codex/scripts/amc_state.py:243–271 validates all five grant components, including the receipt. |
| 33 | `` that deliverable. `` | current | codex/tests/test_deliverables.py:69 checks isolation across deliverables. |
| 34 | `` - **RULE-16** A PBBM revision request is preserved verbatim and runs the unfinished active `` | current | codex/scripts/amc_run.py:809–830 records the request verbatim and selects spec. |
| 35 | `` deliverable's spec first. After its review and actual approval, the same invocation `` | current | codex/scripts/amc_run.py:635,894–906 requires review and actual approval of the changed spec before resuming. |
| 36 | `` continues under current execution scope. A request after completion is preserved and `` | current | codex/scripts/amc_run.py:714–729,904–906 preserves a request after completion and refreshes scope after a revision. |
| 37 | `` directed to next-deliverable intake without reopening the completed spec. `` | current | codex/tests/test_deliverables.py:91 and codex/scripts/amc_run.py:722–729 cover the completed-spec case and its intake instruction. |
| 38 | `` - **RULE-18** Handoffs, decisions, review metadata and safe execution records are committed. `` | current | codex/scripts/amc_run.py:639–645 and codex/reference/host-review.md:116–127 require committing handoff, decisions and safe review records. |
| 39 | `` Private prompts, streams and diagnostics stay under ignored `docs/supporting/temp/`, retained `` | current | codex/reference/host-codex.md:389–394 and codex/reference/host-review.md:119–129 give the ignored evidence location. |
| 40 | `` until archived and explicitly cleaned. Nothing required for resume goes into system temp. `` | current | codex/reference/host-codex.md:389–394 specifies archival, hash verification and explicit cleanup. |
| 41 | `` - **RULE-27** Each stage and build wave has a fresh native thread. Individual stage commands `` | current | codex/scripts/amc_run.py:642–646,871–880 and codex/reference/host-codex.md:265–272 give each stage or renewed wave its own thread. |
| 42 | `` end with a committed handoff; PBBM continues automatically after normal approvals. No `` | current | codex/reference/host-codex.md:251–254,266–269,280–282 requires a committed handoff and continues PBBM after normal approvals. |
| 43 | `` programmatic clear of the user's chat or implicit approval is claimed. Each stage or `` | current | codex/scripts/amc_run.py:628–642 forbids clearing the chat and supplies the actual scope and decision instructions. |
| 44 | `` wave and its handoff retain the pinned deliverable identity. `` | current | codex/scripts/amc_run.py:628–632,656–658 and codex/templates/handoff.md:8 retain the ID and resolved paths. common/scripts/amc_context.py:50–58,81–83 defines those fields. |
| 45 | `` - **RULE-28** Native progress and inline approval briefs remain the default. With recorded `` | current | codex/codex-defaults.json:29–30 and codex/reference/host-codex.md:33–40,231–243 set native progress and inline approvals. |
| 46 | `` project opt-in and presentation scope, native Sites tools may present committed progress `` | current | codex/reference/sites.md:3–8,39–44 reserves hosted progress for future qualification and project opt-in. |
| 47 | `` and deliverable designs, separately from product deployment. Progress identifies the `` | current | codex/reference/sites.md:14–16,39–49 separates the presentation source and product checkout and scopes design bindings by deliverable. |
| 48 | `` active deliverable, completed history, source revision and update time. Its three meters `` | current | codex/scripts/amc_sites.py:96–103,144–151 captures history, revisions and time. common/CHARTER.md:172–176 requires three usage windows in progress. |
| 49 | `` cover Claude's five-hour and weekly windows and Codex's weekly window. New Sites start `` | current | codex/scripts/amc_usage.py:330–340 names the three required windows. codex/reference/sites.md:39–43 gives the future Site audience. See the implementation limit below. |
| 50 | `` owner-private; unavailable or failed hosting retains native progress and local design. `` | current | codex/reference/sites.md:34–43,50–54 preserves native/local presentation and defines owner-private creation. |
| 51 | `` Hosted settings stay disabled until a separately owner-authorized synthetic private-Site `` | current | codex/reference/sites.md:3–8,50–54 keeps hosted settings disabled until an authorized trial. |
| 52 | `` trial qualifies actual access, source export, version/update and resume behavior for the `` | current | codex/reference/sites.md:50–54 lists the qualification checks. |
| 53 | `` tool/skill versions in use. Hosted presentation never answers a question or grants an `` | current | codex/reference/sites.md:30–37,50–54 binds qualification to versions and denies decision authority to presentation results. |
| 54 | `` approval; the recorded question flow remains authoritative. Permission and recovery `` | current | codex/reference/sites.md:22–26,33–37 keeps answers in the owning chat and hides permission and recovery details. |
| 55 | `` details are excluded from the allowlisted projection of committed records. `` | current | codex/scripts/amc_sites.py:73–91 restricts the projection to validated stage, approval and wave questions. |
| 56 | `` - **RULE-30** The usage gate reads native account windows. Registered sessions supply `` | current | codex/reference/host-codex.md:209–219 describes native account windows and registered-session totals. |
| 57 | `` usage totals on request. Unavailable readings stay unknown. The host's default estimate `` | current | codex/reference/host-codex.md:211–222 and codex/scripts/amc_usage.py:341–348 describe reports and unknown readings. |
| 58 | `` for a first spawn is 2 percent. `` | current | codex/defaults.json:21–27 sets `default_spawn_pct` to 2. codex/scripts/amc_usage.py:335 uses it. |
| 59 | `` - **RULE-5** Intake design uses a native design writer when the user enables it. `` | current | codex/reference/host-codex.md:364–370 and codex/reference/sites.md:56–62 tie the native design writer to enabled design. |
| 60 | `` Native visuals are optional and off by default. Supplied designs, `` | current | codex/defaults.json:20 and codex/reference/visuals.md:12–25 set the default and define the optional tools. |
| 61 | `` image generation/editing and browser inspection are used only when available and authorized. `` | current | codex/reference/host-codex.md:356–362 and codex/reference/visuals.md:14–26 require capability and authority for the requested surface. |
| 62 | `` Capability checks, asset provenance and owner acceptance are separate evidence. `` | current | codex/reference/visuals.md:14–25 and codex/reference/host-codex.md:365–373 identify capability evidence, assets, inspection and the owner's acceptance. |
| 63 | `` A selected hosted design saves its complete portable source/assets, content hashes, `` | current | codex/reference/sites.md:58–69,71–83 requires a complete portable design and file hashes when selecting. |
| 64 | `` Site/version, inspection record and actual user choice in the resolved design directory; `` | current | codex/reference/sites.md:71–83 binds Site/version, the recorded choice and inspection to the snapshot directory. |
| 65 | `` later Site edits cannot change that accepted snapshot. `` | current | codex/reference/sites.md:78–84 and codex/tests/test_sites.py:114 preserve the selected local snapshot. |
| 66 | `` - **RULE-19** `amc-codex.json` holds project settings specific to Codex. When archive `` | current | codex/reference/host-codex.md:396–405 and codex/codex-defaults.json:31 locate the host sidecar and archive setting. |
| 67 | `` exclusion is enabled, the host uses its guarded Git operations and dirty inventory. `` | current | codex/scripts/amc_state.py:25–49 routes protected mutations and excludes the historical archive from status. codex/scripts/amc_host.py:61–63 exposes the dirty inventory. |
| 68 | `` - **RULE-21** The project pointer is the marked AMC section in `AGENTS.md`. Setup asks `` | current | codex/reference/host-codex.md:380–387 puts the marked pointer in the project's `AGENTS.md`. |
| 69 | `` before appending it to an existing unmarked file and preserves the owner's text. `` | current | codex/reference/host-codex.md:385–387,409–412 requires asking before appending and preserving owner guidance. |
| 70 | `` - **RULE-26** Codex edits `codex/` and shared areas, reads Claude's edition, and leaves `` | current | AGENTS.md:14–27 and common/CHARTER.md:160–164 assign vendor ownership. |
| 71 | `` changes to `claude/` to Claude. Installed bundles carry a generated common runtime. `` | current | AGENTS.md:28–32 reserves Claude edits to Claude. codex/scripts/amc_package.py:18–33,43–60 builds the bundled common runtime. |

The “pinned deliverable identity” at 43–44 is the ID in the stage prompt and handoff. The controller compares its saved ID with the active one at `codex/scripts/amc_run.py:656–658`. The handoff template asks for that ID and its record root at `codex/templates/handoff.md:8`. The guard at line 67 protects the historical `archive/` during Git operations. The hash at line 32 covers the approved spec, and those at line 63 cover selected design files. None reads the removed deliverable-index hash. No phase 5 wording question or further charter edit arose.

**Presentation limit at lines 48–49.** These lines name the three progress windows required by `common/CHARTER.md:172–176`. Full Codex status exposes the cached window readings at `codex/scripts/amc_host.py:56–58`. The local Codex HTML export explicitly omits usage at `codex/scripts/amc_sites.py:144–151`. The phase 6 handback identifies the Claude page as the surface drawing the three meters at `docs/supporting/codex-d0001-phase-6/handback.md:30`. The table records the current charter requirement. It does not certify three rendered meters in the Codex export.

## Should the attended-review branch go into release 3?

1. **What still fails.** On `main`, the stage supplies the question, choices and inputs. The schema has no frozen-packet request (`codex/scripts/amc_run.py:23–33,230–238`). The normalizer matches declared labels, IDs or aliases (`codex/scripts/amc_questions.py:196–205`). A stage can display the authorization sentence and still omit it as an alias. Typing it then leaves the answer unmapped. The matcher is behaving correctly. The reviewer CLI accepts a prompt and separate inputs with no manifest-digest option (`codex/scripts/amc_review.py:873–883`). At a host refusal, a clean stage can report a generic blocker. The controller saves the thread ID internally, then raises on the blocker and records an interruption (`codex/scripts/amc_run.py:875–891,934–936`). The normal relay error event exposes the error and evidence path only (`codex/scripts/amc_pbbm.py:225–229`). It supplies no attended handback binding the denied packet, originating thread and checkpoint, or proof on re-entry that the same native submission became a committed lap.
2. **Release need and cost of waiting.** I would ship release 3 without this port. Ordinary reviews have an existing permission path and validated lap recording (`codex/scripts/amc_run.py:258–268`, `codex/reference/host-review.md:72–91`). A project whose host requires direct owner input can stall at a mandatory Claude review. It loses the packet-specific approval form, the route back to the originating stage and the controller's verified continuation after the owner completes that lap. A relay answer cannot settle the host denial. The branch's plan records an actual unmapped sentence and earlier host refusals. Its verification records live permitted synthetic arithmetic reviews and synthetic denial/restart coverage. This session made no live transfer and did not reproduce that project's host decision. Branch evidence at `8e73fe94:docs/supporting/review-transfer-handoff/plan.md:3–9` and `8e73fe94:docs/supporting/review-transfer-handoff/verification.md:7–19`.
3. **Work to include it.** The merge base is release 2, `11c7ac856784528fa1b4378da7632266f74e2104`. The two branch commits are `036ddead` and `8e73fe94` (9 files). There are 23 commits touching `codex/` between that base and `<start>`. A read-only three-way text comparison of the Git blobs (`git merge-file -p` on temporary copies) found five conflict regions in `codex/scripts/amc_run.py` and two in `codex/scripts/amc_review.py`. The host reference, relay and existing PBBM test merged textually in that comparison. Four paths are branch-only additions. Even the new verifier imports the removed `scoped` helper and names old paths (`8e73fe94:codex/scripts/amc_review_transfer.py:121–130,147–149`), and its new test writes the old ledger path (`8e73fe94:codex/tests/test_review_transfer.py:35`). A Codex plan on current `main` and independent plan and implementation review are needed. The port must use the resolved review and handoff paths, current sidecar routing policy, shared lock and clean-checkpoint recovery, and current review instructions in `codex/reference/host-review.md`. See `codex/scripts/amc_review.py:660–675,767–781` and `codex/scripts/amc_run.py:884–892`. Re-run the exact-sentence, changed-packet, refusal, repeated restart and committed-lap regressions and the full Codex suite on that port.
4. **Recommendation.** Defer the branch to a separately planned and reviewed Codex change after release 3.

## Completion checks

`git status --porcelain` at start produced no output (exit 0). `git rev-parse HEAD` at start printed `58c487ca0b860b7f0e690743ebe7d60d803d91dc`. `git branch --show-current` printed `main`.

`git grep -n -i "takeover\|host transfer" -- codex` produced no output (exit 1, no matches).

`PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s codex/tests` exited 0. The suite used `TMPDIR=~/Projects/amc-probes/release-3/tmp`, `PYTHONPYCACHEPREFIX=~/Projects/amc-probes/release-3/pycache` and stderr file `~/Projects/amc-probes/release-3/codex-tests.stderr`. The suite printed the following result.

```text
Ran 315 tests in 167.283s

OK
```

The disposable `~/Projects/amc-probes/release-3/` was removed. The absence check exited 0.

`git rev-parse fix/codex-review-approval-handoff` printed `8e73fe94d48c78479a987b151fc9763171368c26`. The live read `git ls-remote origin refs/heads/main` returned the following ref.

```text
28194b4887777894cd158ce361815d849d32798b	refs/heads/main
```

`python3 tools/backlog.py check` printed `44 entries, 0 errors` (exit 0).

`git diff --stat <start>..HEAD` for the completed step is shown below. The figures are from the staged handback tree, for comparison with the same command after its signed commit.

```text
 codex/CHARTER.md                              |   4 -
 docs/supporting/release-3/codex-handback-1.md | 154 ++++++++++++++++++++++++++
 2 files changed, 154 insertions(+), 4 deletions(-)
```

The working tree was clean after the charter commit. The final checks for the handback commit are the two-path diff above and empty output from `git status --porcelain` (exit 0).

## Handoff to step 2

Step 1 ends here. At the maintainer's decision, Codex ran no independent review. Step 2 gives Claude the diff and the four suites, removes B62 from the backlog, and returns the branch decision to the maintainer. The attended-review defect above is for backlog intake if deferred. No branch integration, package build or reinstall for the release, release-checkout work, project-p run or push took place.
