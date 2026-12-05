---
type: log
summary: plan-phase-2-approval: the user's answer, word for word.
---

**Asked:** Approve the plan for phase 2 (open-source-files) of d0002, or request changes?

**Readiness.** Codex reviewed the plan twice: 2 of 5 laps used.
- First review: ready with edits, with two minor findings, both fixed:
  - The pull-request checklist's box said "no file in the other edition's area". `AGENTS.md` allows the other vendor's adaptation on the same branch. The box now says each edition's files were edited only by their own vendor.
  - The release's by-hand steps lacked one item: open a draft pull request and see one passing hosted CI run before `checks` becomes a required check. It is added.
- Second review: ready. Both findings are resolved and nothing new was found. Raw verdict: ready.

Codex reviewed both fixes, so nothing rests on the checker alone. No minor finding was fixed after the last review, none is left unfixed, and no checker note is open on the plan or the risk report.

**Risk check: 0 high, 0 medium, 4 low, 2 none.** No mitigation was applied, because only high and medium risks get one.

**No spec change.** The plan proposes none.

**Choices you may change now.** Pick "No, keep planning" and type your words.
- The code of conduct is Contributor Covenant 3.0. Reports go through GitHub's private reporting or its report-abuse form, because no email may be committed.
- CI installs Codex although no check needs it, because the spec's phase line says so.

**Two open issues, put to you before the merge approval, not now:**
- The leak check run on a file git does not track says "0 files, 0 hits" and passes. This plan's tests check the file count, and phase 3's grep script replaces the check.
- Private vulnerability reporting is off on today's repo, yet `SECURITY.md` and the code of conduct point to it. Turning it on is a by-hand GitHub step.

**The approval brief, word for word** (full reading: `docs/deliverables/d0002-release-4-open-source/phase-2/plan.md`, also on the progress page):

Approval brief: phase 2 (open-source-files) plan of d0002, `plan.md` at d127e984 (250 lines, cap 300).

**What it builds** (`plan.md:13-22`, `245-250`). It adds 10 new files and changes no existing file or code. Four briefs in two waves.
- Wave 1, run in parallel with no shared file (`plan.md:233-236`):
  - Brief 1, add-the-licence-code-owners-security-policy-and-code-of-conduct (`plan.md:112-130`): `LICENSE` (MIT, `2026 ChironMind`), `CODEOWNERS` (`* @ChironMind`), `SECURITY.md`, `CODE_OF_CONDUCT.md`.
  - Brief 2, add-the-issue-forms-and-pr-checklist (`plan.md:132-155`): `.github/ISSUE_TEMPLATE/bug_report.yml`, `.github/ISSUE_TEMPLATE/feature_request.yml`, `.github/PULL_REQUEST_TEMPLATE.md`.
  - Brief 3, add-the-ci-workflow (`plan.md:157-177`): `.github/workflows/ci.yml`.
- Wave 2 (`plan.md:238-241`):
  - Brief 4, write-the-readme-and-contributing-guide (`plan.md:179-210`): `README.md` and `CONTRIBUTING.md`. It needs brief 1's files and brief 3's workflow name.

**Decisions and readings** (`plan.md:212-220`, `62-67`, `95-110`)
- Code of conduct: Contributor Covenant 3.0, with three edits (blank lines trimmed, means of reporting filled, one editor's-note paragraph removed). The result is 89 lines with a fixed sha256. The reporting means is GitHub's private vulnerability reporting or its report-abuse form, because no email may be committed. The owner may choose 2.1 or another channel at this stop, and brief 1's text and hash then change. The archive tag's copy is 2.1 and is not used.
- Issue forms: GitHub YAML issue forms, not markdown templates. There is no `ISSUE_TEMPLATE/config.yml`, because the spec names only the two forms and the checklist.
- Runner: pinned `ubuntu-24.04`, not `ubuntu-latest` (now 26.04). Reason: it has Python 3.12.3, as this machine does. Node 24 via `setup-node`. Claude Code 2.1.333 and Codex 0.172.0 are installed with `npm install -g`. Actions are `checkout@v7` and `setup-node@v7`.
- Check commands live only in `ci.yml`. Every other file points to the workflow and to `AGENTS.md` → `## Commands`, so the leak-check-rework phase changes the command in one file (`plan.md:104-106`).
- `AGENTS.md` is not changed in this phase (`plan.md:220`).
- Codex is installed in CI although no check needs it. The suites and the leak check pass without either CLI; only the plugin validation needs `claude` (`plan.md:37-39`). The spec's Phases bullet pins both CLIs (`plan.md:169`). One difference: the spec's `checks` list has six commands and omits `codex/tests`, while the workflow runs seven, adding `-s codex/tests` (`plan.md:171-173`).
- The `README.md` needs, slogan and install steps come from the spec. No version numbers or badge. The Codex install text points to `codex/README.md`.
- The archive tag's files are reference only and none is copied except the licence (`plan.md:108-110`).

**Checks** (`plan.md:95-102`). Every test fails before the build and passes after, never ends in `rm`, and runs `python3 tools/leak_check.py <its files>`, requiring the exact line `leak check: <n> files, 0 hits; run-time names: read`.
- Brief 1 (`plan.md:128-130`): both sha256 sums, the `CODEOWNERS` rule, `SECURITY.md` holds `Report a vulnerability` and `private vulnerability reporting`, the validate output no longer holds `LICENSE_MISSING`; leak check on 4 files.
- Brief 2 (`plan.md:152-155`): PyYAML loads each form; `name`, `description` and a non-empty `body`; element types within the six allowed; `id` and label on each non-markdown element; labels `bug` and `enhancement`; the PR template has at least 4 `- [ ]` lines and names `ci.yml`; leak check on 3 files.
- Brief 3 (`plan.md:174-177`): PyYAML loads the file; `push.branches == ["main"]` with `pull_request` empty; `permissions == {"contents": "read"}`; the only job is `checks` on `ubuntu-24.04`; the seven commands and the npm line with both pins appear exactly; no `secrets.`; leak check on 1 file.
- Brief 4 (`plan.md:207-210`): the slogan line exactly; the eight `/amc:` commands; `$amc:intake`; links to `LICENSE`, `CONTRIBUTING.md`, `SECURITY.md`, `CODE_OF_CONDUCT.md`; every relative link resolves to a tracked path; the validate output holds no `README_` or `LICENSE_` code; leak check on 2 files.
- The CI workflow (`plan.md:165-173`) has one job, `checks`. After checkout, setup-node, setting `TMPDIR=$RUNNER_TEMP` and the npm install, it runs seven steps, each with `if: ${{ !cancelled() }}`: the unittest suites for `common/tests`, `claude/tests`, `codex/tests` and `tools`, then `python3 tools/backlog.py check`, `claude plugin validate claude` and `python3 tools/leak_check.py`. It triggers on push to `main` and on every pull request.
- The plan's own runner-like run (`plan.md:29-36`) passed every check in 150 s: 137, 57, 315 and 48 tests, backlog 89 entries with 0 errors, validation exit 0 with warnings, leak check 0 hits.
- The gate's checks are the spec's six, with `TMPDIR` outside `/tmp` and outside the repo.

**Risk report** (`risks.md`): high 0, medium 0, low 4, none 2. No mitigation applied.
- Safeguards, low: the Covenant's harassment wording is copied by hash; if a builder balks, the brief says "write from the hash-checked upstream text".
- Live content, low: all tests are local. The workflow's first hosted run is unverified (`npm install -g`, `$RUNNER_TEMP`, `v7` actions), so a draft-PR step goes in the by-hand plan.
- Secrets, none: no secrets, read-only permissions.
- Missing tools, low: runner Git 2.56.1 against 2.43.0 here; Claude Code 2.1.333 in CI against 2.1.334 here; the image will age. Suggested: backlog the pins as a re-check at each release.
- Size and time, none: 4 briefs, 10 new files, 150 s.
- Tool facts, low: the questions were written for older CLI versions, and the plan relies on the validator's `README_` and `LICENSE_` codes, so a rename would fail the tests.

**Review and gates**
- Plan gate: round 1 full pass, round 2 recheck, pass; no open note.
- Risk gate: one minor note G1-1, resolved in round 2; no open note.
- Review: lap 1 "ready with edits", with minor findings L1-1 (`plan.md:147-149`, PR checklist wording on each vendor editing only its own edition) and L1-2 (`plan.md:227-229`, draft PR before requiring `checks`). Both were fixed in `eef9e683`. Lap 2 "ready", both RESOLVED, no new finding, `follow-up review: complete`. 2 of 5 laps used.

**By-hand release items the plan lists** (`plan.md:222-229`)
- Turn on private vulnerability reporting on the public repo. It is off today, and `SECURITY.md` and the code of conduct name it.
- The branch rule's required status check is named `checks`.
- Before the rule requires it, open a draft PR on the public repo and see `checks` pass its first hosted run.

**Open candidates** (`supporting/issue-candidates.md`), to be put to the owner before phase 2's merge approval at the latest
- C19: `tools/leak_check.py` on an untracked path prints `0 files, 0 hits` and exits 0, so a test could pass vacuously. Phase 2 works around it by asserting the file count. Worth covering in leak-check-rework.
- C20: `SECURITY.md` and the code of conduct point to private vulnerability reporting, which is off on today's repo. It is a by-hand GitHub step and belongs in the release's by-hand plan, before the first push.

**Accepted limitations**
- None recorded.
- Two things approval does not settle: the hosted run of `ci.yml` is unverified until the public repo exists (covered by the by-hand draft-PR step), and the code of conduct is Covenant 3.0 with GitHub's reporting channel, which the owner may change now.

**Approval permits.** The briefs stage may write these four briefs from this plan. Nothing goes to GitHub: no push, no repo setting, no PR.

Observation for the session to record: the workflow runs `codex/tests`, which the spec's `checks` list lacks (`spec.md:6`). The plan and the gate treat this as in scope, with no spec-change proposal. Candidate issue: none new beyond C19 and C20.

(The session's check of that observation: the spec's `## Checks` says the Codex suite stays out of `checks` and runs in CI from phase open-source-files, so the workflow's seventh command is as the spec says.)

**Options:** plan mode's approval dialog (its labels do not reach the session)

**Answer:** Implement the following plan:
