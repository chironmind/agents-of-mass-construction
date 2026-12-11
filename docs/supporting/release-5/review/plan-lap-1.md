---
type: review
summary: Lap 1 of the review of the plan for release 5 by hand, 2026-12-11, by a fresh read-only Claude subagent on Opus 5.5 - ready; 12 minor findings, all checked true and all fixed in plan.md, summary.md and codex-session-1.md; one was settled by the owner's answer (the tool-facts re-check becomes a backlog entry, B137). Holds the history check the review added to the gate.
lap: 1
verdict: ready
reviewer: claude
reviewer_model: claude-opus-5-5
reviewer_effort: xhigh
reviewed: 765d313
---

# Review of the plan for release 5, lap 1

- **Why:** the owner's answer "Both" to who reviews the plan (`plan.md` → "The interview,
  word for word"), and the plan's step 1.
- **Reviewer:** one fresh, read-only Claude subagent on `claude-opus-5-5` at effort `xhigh`,
  both read from its transcript by `<check> claude-meta`. Its instructions:
  `plan-lap-1-request.md` beside this file. It reviewed `plan.md`, `summary.md` and
  `codex-session-1.md` as committed in `765d313`.
- **Usage:** not measured. No usage reading was taken in this session.
- **The reply** is below, word for word, copied from the subagent's transcript by script.

## Triage

Each finding was checked against the repository, GitHub or this machine before it was fixed.
All 12 are true.

| Finding | Checked | Fixed by |
|---|---|---|
| L1-1: the merge cannot run without the ruleset's bypass | `gh api repos/chironmind/agents-of-mass-construction/rulesets/28818966`: 1 approval, `require_code_owner_review: true`, one bypass actor (`User`, `always`); `.github/CODEOWNERS`: every path to the owner; `gh pr view 1`: `BLOCKED`, `REVIEW_REQUIRED`, `checks` `SUCCESS` | step 4, command 3: the merge asked about is `gh pr merge <n> --merge --admin`, said to be untried here; "Progress" records the bypass |
| L1-2: no instructions for a step 4 that stops part-way | `docs/supporting/release-3/plan.md`: rule 1's half-way sentence, rule 7, "If a command fails or is declined" | rule 1's half-way sentence; rule 7 with the uncommitted "Progress" lines; step 4's "If a command fails or is declined", with the two GitHub reads |
| L1-3: the first CI run on today's tree is unproved, and a fix had no route | `.github/workflows/ci.yml`: `on: push: branches: [main]`; `gh run list`: four `pull_request` runs and one `workflow_dispatch`, no `push` run | step 4, command 1 waits for the push's run and its `checks` job; a fix at the owner's word is committed and pushed before command 2, which opens the PR only once `main` equals `origin/main`. Rule 7's window still opens at command 1, with that one exception: a "Progress" commit made between the push and the PR would be outside the PR, which moving the window to command 2 would allow |
| L1-4: the leak check reads the tip only, and the push publishes 447 commits | `tools/leak-check.sh` reads `git ls-files` and `git grep` on the tree; the history check below, run by this session | step 3's gate gains "the history check"; step 4, command 1 runs it again |
| L1-5: Codex's README gives creating the bare destination to the owner | `codex/README.md:141-143`; `codex/scripts/amc_package_release.py:127-134` signs when the destination's `commit.gpgsign` reads true, which the global config gives | decision 2 says Codex creates it at the owner's word and names the README line; step 6 has the two commands, the remote and where signing comes from; step 7's guide bullet says who creates it |
| L1-6: "clean on `release`" also holds after a declined pull, and the reinstall reads that checkout | `~/.codex/config.toml` → `[marketplaces.amc-local]`: its source is the release checkout's `codex/`; that checkout is at `9295d76`, release 4 | step 4, command 8: at the tag, or the pull recorded as owed; step 5, command 4 carries it into Codex's prompt; step 6 reinstalls only from a checkout at the tag; step 7's "Released" lists what is owed |
| L1-7: step 6 pushes without the leak check | `plan.md`, step 6 as committed in `765d313` | step 6: the leak check right before the push |
| L1-8: Scope item 4 and "Done when" disagree | `codex-session-1.md`, "Scope" item 4 against the `git diff --stat` line | that line also allows a file under `codex/` the handback lists under item 4 |
| L1-9: `<check>` and `<common-root>` undefined; the Codex lap's files unnamed | `python3 common/scripts/amc_check.py budget --help`: "invalid choice: 'budget'", exit 2; with `--host claude`, `temp` and `claude-meta` ran | rule 6 defines both; step 1 names the two files each Codex lap keeps |
| L1-10: decisions 4 and 5 each set a guide line aside without naming it | `claude/AGENTS.md:369-375`; `AGENTS.md` → "Statuses" and the release condition; `docs/supporting/release-3/review/plan-lap-1.md`, L1-2 (release 3's own entry read `open`); B129 covers CI's pins only | decision 4 says why the entry stays `open`; decision 5 names the guide's section; the owner's answer below; B137 and its roadmap line |
| L1-11: the summary's "Where" leaves out four places | `summary.md` against `plan.md` step 6 and `codex-session-1.md` | "Where" lists them |
| L1-12: "Released" would take the summary past 40 lines | 40 lines below the frontmatter today; `docs/templates/plan-summary.md` | step 7: the paragraph replaces "The steps" |

Also changed, with no word changed: in step 7's proposed guide bullet the package command now
sits on one line, so a reader of the raw file cannot copy half of it.

Two things the reply lists under "Not checked" were read here, without running a model:
`codex plugin --help` at 0.175.0 has `add`, `list`, `marketplace` and `remove`;
`codex plugin marketplace --help` has `add`; `codex plugin add` takes `PLUGIN@MARKETPLACE`;
`codex plugin list --help` names `--json`. And `codex exec --help` at 0.175.0 marks
`-c, --config` "Deprecated"; the review-lap command passes it twice.

## The history check

Release 4 pushed one commit with no parent, so no history went public. This release pushes
447 commits. The leak check's own patterns (74 with the private list, the folder names and
the login name; "run-time names: read") were run over everything those commits add, on
2026-12-11 at `765d313`. `<patterns>` below is everything `tools/leak-check.sh` builds before
its line `list=`, evaluated in a subshell with no arguments, then `$pats` joined into one
alternation as the script's `alt` is.

| Read | Command | Result |
|---|---|---|
| Added lines | `git log -p --no-color --format= origin/main..main`, the lines starting `+` but for `+++ ` | 20,107 lines, 0 hits |
| Every new blob, whole | `git rev-list --objects origin/main..main`, the first field, `git cat-file --batch-check`, the blobs through `git cat-file --batch` | 682 blobs, 137,367 lines, 1 hit |
| Every new path | the second field of the same list, sorted | 0 hits |
| Commit messages | `git log --format=%B origin/main..main` | 233 lines hit, each the address of a `Co-Authored-By` attribution line |
| Authors and committers | `git log --format='%an <%ae> \| %cn <%ce>' origin/main..main` | 447 times the GitHub noreply identity |
| The patterns themselves | a line holding a home path, through the same alternation | flagged |

The one hit in a blob is in `ff8d16f`, the first version of `claude/.claude-plugin/icon.png`
(commit `8999503`, re-encoded in `77d5a32`): three bytes at offset 784,485 of its compressed
image data that happen to spell a three-letter folder name. The file has no text chunk
(`tEXt`, `iTXt`, `zTXt`, `eXIf`: none). It is chance, not a name.

## The owner's answer

Asked with AskUserQuestion on L1-10, 2026-12-11. The question, its three options and the
answer are in `plan.md` → "The interview, word for word", word for word. The answer:
"Backlog entry, Next (Recommended)" (option the owner chose).

## The reply

Verdict: ready

## Findings

### L1-1 · MINOR · plan.md → Step 4, command 3 (the merge)
- Running `gh pr merge <n> --merge` without `--admin` will not merge, so the stop the plan allows for is certain. The approval the ruleset needs has to come from the code owner, who is also the PR's author. The question can be asked before step 4 starts instead of after a refusal.
- Evidence: `gh api repos/chironmind/agents-of-mass-construction/rulesets/28818966` shows a `pull_request` rule on main and release with `required_approving_review_count: 1` and `require_code_owner_review: true`. Its only bypass actor is the owner's user id, mode `always`. `CODEOWNERS` assigns every path to the owner's account. `gh pr view 1 --json mergeStateStatus,reviewDecision,statusCheckRollup` gives `BLOCKED` and `REVIEW_REQUIRED` even though `checks` is `SUCCESS`, under the same ruleset with the same author. gh is 2.45.0. `gh pr merge --help` describes `--admin` as "Use administrator privileges to merge a pull request that does not meet requirements". `docs/supporting/release-4-github-steps.md:78` says the bypass was set up "so the owner keeps direct pushes and local merges".
- Suggested fix: command 3 should say the PR stays BLOCKED until the code owner approves, which the author cannot do. Once `checks` passes, ask `gh pr merge <n> --merge --admin` (the ruleset's bypass) as its own question, and record in "Progress" that the merge used the bypass.

### L1-2 · MINOR · plan.md → Rules for every step (1 and 7), Step 4
- If step 4 stops part-way, a fresh session has no instructions for picking it up. Release 3's review laps added those instructions, and they did not carry over to this plan.
- Evidence: release 3's plan has them: `release-3/plan.md:93` ("A step that stops half-way records in Progress what ran and what is owed…"), rule 7 at `:107-112` (a stopped session's uncommitted "Progress" lines go into the first commit after the fast-forward), and `:246-258`, "If a command fails or is declined", where the resumed session first reads `gh pr view <n> --json state,mergeCommit` or `gh pr list --base release --head main --state open --json number,url`. Here, rule 1 (`plan.md:81-88`) has no half-way clause, rule 7 (`plan.md:99-101`) is one sentence, and step 4 (`plan.md:166-180`) has no failure paragraph. A resumed session would not know to check whether GitHub had already merged, or where its unsaved "Progress" lines go.
- Suggested fix: carry over release 3's half-way sentence in rule 1, its rule 7 wording (written in terms of states, not command numbers, including the uncommitted-lines clause), and step 4's "If a command fails or is declined" paragraph with the two GitHub reads.

### L1-3 · MINOR · plan.md → Step 4, commands 1 and 3; rule 7
- The PR's `checks` will be the first CI run on today's tree, and nothing has proved it will pass. If it fails, rule 7 forbids the commit a fix would need, and the plan names no route.
- Evidence: `gh run list` shows no run since the `pull_request` run on `2714f9e` (2026-12-06), and no `push` run ever. `docs/deliverables/d0003-public-ci-and-marketplace/phase-1/closeout.md:122` says CI's pin "is unproved until the first CI run after the owner pushes main". Command 1 only reads "whether CI started on the push" (`plan.md:168`). Rule 7 bans commits on `main` from the first push (`plan.md:99`).
- Suggested fix: command 1 waits for the push run's `checks` and goes on to command 2 only once it passes. On a failure, stop and ask. A fix the owner agrees to is made by the vendor whose area it is, then committed and pushed on `main` before command 2. Say in rule 7 that its window opens at command 2.

### L1-4 · MINOR · plan.md → Rule 4 and Step 3's gate
- This release publishes 447 commits of history for the first time. The leak check before each push scans only the tracked files at the tip, so content added and later removed in those commits, and their messages, go out unchecked.
- Evidence: `tools/leak-check.sh:66-69` scans `git ls-files` and `git grep` over the working tree only. Release 4 pushed one parentless commit so that no history went public (`release-4-github-steps.md:71`). `git rev-list --count origin/main..main` gives 447. I ran the script's own patterns (the committed patterns plus the private-list, folder and user patterns, built as in lines 16-65) over `git log -p origin/main..main`: 0 hits in 20,794 added lines. Over `git log --format=%B origin/main..main`: 233 hits, all of them the Co-Authored-By attribution address. A sanity line containing the home path and a folder name was flagged as expected.
- Suggested fix: add one line to step 3's gate, repeated before command 1 for commits made since: the leak patterns over the added lines and messages of `origin/main..main` give 0 hits apart from the attribution address.

### L1-5 · MINOR · plan.md → Step 6, and the step-7 bullet for `AGENTS.md`
- Codex's README gives creating and configuring the bare destination to the owner. Step 6 and the new guide text give it to Codex, and neither names the remote the later `push origin` needs.
- Evidence: `codex/README.md:141-143`: "The owner initializes and configures an isolated bare destination under the ignored `codex/.package/` directory, with normal identity, signing and the intended remote". `docs/supporting/codex-d0003-phase-3/review.md:249-250` says the same. Against that, `plan.md:200` has Codex "creates the bare `codex/.package/release.git`…", and `plan.md:235-240` says "Codex does it … create it and fetch the published `codex-package` into it first".
- Suggested fix: step 6 (and `codex-session-2.md`) says who creates it: the owner by hand, or Codex at the owner's word, stated as that word because the README gives the job to the owner. It also names the remote (`origin`, the public repo's HTTPS URL) and says signing comes from the global config. The step-7 bullet says the same.

### L1-6 · MINOR · plan.md → Step 4, commands 7-8, and Step 6 (the release checkout)
- Command 8 checks only that `~/Projects/amc-release` is "clean on `release`", which also holds when the pull was declined. Step 6's reinstall installs from that checkout, so after a "not yet" at command 7 it would install release 4 again. Step 6 also does not say a declined reinstall is recorded as owed.
- Evidence: `plan.md:177-180` and `:206-207`. `~/.codex/config.toml` → `[marketplaces.amc-local]` has `source` = the release checkout's `codex/`. Release 3's command 8 checked "clean, on `release`, at the tag" (`release-3/plan.md:238`). Today `git -C ~/Projects/amc-release rev-parse HEAD` gives `9295d76` (release 4).
- Suggested fix: command 8 checks that the checkout is at the tag, or that the pull is recorded as owed. Step 6 reinstalls only from the checkout at the tag. An owed pull or reinstall is carried into `codex-session-2.md` and into step 7's "Released".

### L1-7 · MINOR · plan.md → Step 6
- Rule 4 asks for the leak check before every push, but step 6 lists Codex's push of `codex-package` without it. Codex follows its prompt over the plan, so the prompt will only include the check if step 6 does.
- Evidence: `plan.md:94` (rule 4) and `plan.md:199-208` (step 6 has no leak check). `codex-session-1.md:17` sets the pattern "Where this prompt and `plan.md` differ, this prompt holds".
- Suggested fix: step 6 and `codex-session-2.md` run `bash tools/leak-check.sh` (0 hits, private list read) right before the push.

### L1-8 · MINOR · codex-session-1.md → "Scope" item 4 against "Done when"
- Scope item 4 asks Codex to fix any other text of the same class under `codex/`. "Done when" lets the diff name only three files plus the records, so a fix under item 4 would fail "Done when" and Codex would have to stop.
- Evidence: `codex-session-1.md:56-57` against `:90-92`. Today `git grep -n -i "owner publishes" -- codex` finds only the three lines the prompt quotes, so the conflict may never be hit.
- Suggested fix: the `git diff --stat` line also allows "any other file of the class that the handback lists under item 4".

### L1-9 · MINOR · plan.md → Rule 6 and Step 1
- The plan uses `<check>` but never defines it, and `budget` exists only with a host. A fresh session would have to guess the command and which copy to run (this checkout or `~/Projects/amc-release`). It would also have to guess `<common-root>` for the Codex lap's schema, and how the lap's JSON reply is kept as `codex-plan-lap-<n>*.md` (claude/AGENTS.md:66-68: prompt plus reply, scratch paths replaced by `<review-dir>`).
- Evidence: `plan.md:97` and `:136`. `<check>` is defined only for a run, in `common/reference/session.md:10-11`. `python3 common/scripts/amc_check.py budget --help` fails with "invalid choice: 'budget'", exit 2. With `--host claude` it prints budget's usage.
- Suggested fix: add one line to the rules: from the repo root, `<check>` is `python3 common/scripts/amc_check.py --host claude` and `<common-root>` is `common/`. Step 1 names the two files each Codex lap keeps.

### L1-10 · MINOR · plan.md → Decisions this plan makes without you (4 and 5)
- Each of these two decisions sets aside a line of the guide without naming it, so the owner cannot overturn it knowingly.
  - Decision 5 skips the steps `claude/AGENTS.md` asks for at each new Claude Code or Codex release, and both CLIs have moved since 2026-12-07.
  - Decision 4 keeps B134 `open` with `Plan: none`, although its by-hand plan is approved and the guide's status for that case is `approved`. That status would trip the release condition. Release 3 kept B62 `open` with `Plan: none` in the same way.
- Evidence:
  - Decision 5: `claude/AGENTS.md:369-373` ("At each new Claude Code or Codex release … Re-check every fact in 'Verified tool facts'"). This machine has `claude --version` 2.1.345 and `@openai/codex` 0.175.0 (its package.json). The last re-check was at 2.1.337 / 0.174.0 (`claude/AGENTS.md:91`). "Re-check them at each release" (`:88-89`) is met by d0003's B30 re-check, run last over d0003's final content (`d0003 spec.md:43`).
  - Decision 4: `AGENTS.md:186`, the status definition, and `AGENTS.md:119`, the release condition. For B62: `git show 5f42ad55^:docs/BACKLOG.md` in a local clone of the pre-release-4 history.
- Suggested fix:
  - Decision 5 quotes `claude/AGENTS.md:369-373` and asks the owner once: re-check at 2.1.345 / 0.175.0 in this release, or a backlog entry. Under "Never parked" it cannot simply be left. B129 covers only CI's pins.
  - Decision 4 adds one sentence on why B134 stays `open`, citing the B62 precedent.

### L1-11 · MINOR · summary.md → "Where"
- "Where" leaves out four things the plan changes or writes:
  - `codex/tests/test_host_layer.py`
  - Codex's record folder
  - Codex's installed copy (`~/.codex/plugins/cache/amc-local/amc/0.2.0`, replaced in step 6 at the owner's word)
  - the trial-install folders under `~/Projects/amc-probes/release-5/`
- Evidence: `summary.md:17-20` against `plan.md:198-208` and `codex-session-1.md:47-55`. Release 3's summary listed "Codex's installed package" (`release-3/summary.md:17-19`).
- Suggested fix: add the four to "Where".

### L1-12 · MINOR · plan.md → Step 7 ("Released")
- `summary.md` already has 40 lines below its frontmatter, the template's maximum. Step 7 adds a "**Released.**" paragraph without saying what it replaces, so the summary would go over the limit.
- Evidence: an awk count of `summary.md` gives 40 lines below the frontmatter. The limit is in `docs/templates/plan-summary.md:3,6`. Step 7 says only "`summary.md` gains '**Released.**'" (`plan.md:249-250`). Release 3 replaced "The steps" (`release-3/plan.md:276`).
- Suggested fix: step 7 says the "Released" paragraph replaces "The steps".

## Checked and true
- The 447 commits on `main` (now 446 at `e96ebfa`, as the plan says): `git log --oneline origin/main..main | wc -l` gives 447, and `git rev-list --count origin/main..e96ebfa` gives 446.
- `e96ebfa` touches only `docs/BACKLOG.md`, `docs/ROADMAP.md` and `codex-check-2.md` (`git show --stat`).
- Suite counts (154, 96, 373, 39, all OK at `d404f4a`): `docs/supporting/after-d0003/codex-check-2.md:43-46`.
- The backlog check passes: "96 entries, 0 errors". All 96 statuses are `open` (`grep '^- Status: '`). `list` shows only B134 under Now.
- The release's `status` (run with `PYTHONDONTWRITEBYTECODE=1`) gives stage `done`, `next_deliverable` `/amc:intake`, deliverable d0003.
- Git state: one worktree, no stash, tree clean apart from the untracked `review/` folder.
- `docs/KNOWN-ISSUES.md` has 7 lines, and each names a decision record that exists (`test -f` on all 7). The B118 line is as quoted.
- The leak check passes: `bash tools/leak-check.sh` and `… docs/supporting/release-5` both give "0 hits; run-time names: read".
- `origin/release` (`9295d76`), `origin/main` (`e831518`) and PR #1's head (`2714f9e`) are all ancestors of `main` (`git merge-base --is-ancestor`).
- GitHub branches: `git ls-remote origin` shows only `main`, `release` and `d0003-intake-and-spec`. There are no tags, locally (`git tag -l`) or remote.
- Rulesets: two, both active, both on `refs/heads/main` and `refs/heads/release` (ids 28818966 and 28818965). Pushing `main` (commands 1 and 6) works through the owner's `always` bypass and is a fast-forward. The package branches and the tag match no ruleset. CI runs on `pull_request`, and its job name `checks` matches the required context. Pushes to `release` and the package branches start no CI.
- Manifest versions: `claude/.claude-plugin/plugin.json` is 0.1.0, and 0.1.0 on `origin/release` too. `codex/plugin.json` is 0.2.0.
- Catalogs: `.claude-plugin/marketplace.json` has a github source with `ref: claude-package`. `.agents/plugins/marketplace.json` is named `amc-codex`, with a url source and `ref: codex-package`. Neither file is on `origin/main` yet. `claude plugin validate claude` and `… marketplace.json --strict` both pass.
- `tools/test_marketplace.py:46-53` pins only the lines between "## Claude Code edition" and "## Codex edition".
- Tool versions: Claude Code 2.1.345 and Codex 0.175.0 on this machine. CI pins 2.1.337 and 0.174.0 (`ci.yml:26`).
- Projects on this machine, read from their own `AGENTS.md`/`CLAUDE.md` and `git branch --show-current`:
  - Two Claude projects, both on a phase branch with a commit today: one loads the release checkout, the other this checkout's `claude/`.
  - Five Codex projects name `~/.codex/plugins/cache/amc-local/amc/0.2.0`, and three of them are on a phase branch.
  - `~/.codex/config.toml`'s `amc-local` marketplace is the release checkout's `codex/`.
- `~/Projects/amc-release` is on `release`, clean, at `9295d76`, with origin the public repo.
- The interview is word for word: the five questions, their options and the answers match the AskUserQuestion calls and results in the session transcript of 2026-12-11. The typed request matches the session's first message.
- Step 3's "2 today" is right: `git diff --no-renames --diff-filter=D --name-only origin/release main` lists two files.
- Every fact in `codex-session-1.md` is right:
  - `codex/README.md:9`, `codex/reference/offerings.md:14` and `codex/tests/test_host_layer.py:107` (in `test_offerings_names_catalog_and_owner_publication`) read as quoted.
  - `git grep -n -i "owner publishes" -- codex` finds exactly those three.
  - The public `main` hash matches `git ls-remote`.
  - The release checkout is still at release 4.
- Nothing else under `codex/` belongs to the class: `git grep -i publish` outside the tests finds only README:18 (which stays) and the release-package section.
- The prompt asks only for what the owner decided, plus decision 6, and decision 6 is named as the plan's own.
- Step 7's texts match the sources:
  - The README commands match `codex/README.md:12-13`, and the "## Install locally" heading exists.
  - The AGENTS facts match `codex/README.md:141-160`, `amc_package_release.py` (its docstring; `validate_destination` uses the working folder as the source) and `codex/.gitignore` (`.package/`).
- Nothing pins the lines step 7 replaces: `git grep` in `*.py` for "amc@amc-local", "rebuilds its package", "Install locally" and "From a clone" finds only the catalog name at `codex/tests/test_shared_runtime.py:527,562`. The only test that reads the root `AGENTS.md` is `claude/tests/test_host_layer.py:530`, and it reads the opening paragraph.
- The Claude trial install's commands default to user scope (`claude plugin marketplace add --help`, `claude plugin install --help`), so `CLAUDE_CONFIG_DIR` decides where they write. `install` needs `-y` only for command-source installs or a headersHelper, and the package uses a github source.
- `gh pr checks --watch` and `gh pr merge --admin` both exist in gh 2.45.0.
- The decisions against the guide and records:
  - Decisions 1, 2 (areas, `AGENTS.md:29-30`), 3, 6 (the whole class) and 7 (`AGENTS.md:110-111`) hold.
  - Decisions 4 and 5 are covered in L1-10.
  - The release conditions in `AGENTS.md:116-121` are each checked by step 3's gate.
- The summary has 40 lines below its frontmatter, its decisions match the plan, and its "Why" quote is the owner's.

## Not checked
- Whether CI passes on today's tree, and whether pushing `main` marks PR #1 as merged: both need a push.
- Whether `CLAUDE_CONFIG_DIR` and `CODEX_HOME` fully isolate the plugin folders and work without a login: that needs a real install. Codex's `codex plugin …` syntax at 0.175.0 is also unchecked; I did not run the Codex CLI because it writes under `~/.codex`.
- Whether Codex's sandbox in step 6 needs the owner's approval for the network (marketplace add, push) and for writes under `~/Projects/amc-probes/` (`.codex/config.toml` extends `:workspace`). This was not probed.
- The exact message gh prints when it refuses a BLOCKED merge; no merge was attempted.
- The suites, not rerun because no finding depends on them; `docs/supporting/amc-notes.md` (step 3's job); and how `ON_INSTALL` in the Codex catalog's `policy.authentication` behaves.
