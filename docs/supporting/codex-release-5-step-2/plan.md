---
type: plan
summary: State the public Codex install instructions directly for release 5 and test both places that describe the install.
backlog: B134
---

# Marketplace install wording for release 5

The maintainer chose “Codex drops it before the release” and started [Codex session 1](../release-5/codex-session-1.md). The release plan puts the publication and trial install in later steps. This step starts on clean local `main` at `286373a6544a1927da60ddcc88963c72aaa99597`. Its completion record is the [step 2 handback](../release-5/codex-handback-1.md).

1. Review the plan with Claude before editing. Search the starting tree with `git grep -n -i "owner publishes" "$start" -- codex` and `git grep -IinE 'marketplace|codex-package|catalog|publish|once |until |after publication' "$start" -- codex`. Check the surrounding text for installation instructions awaiting publication. Correct and list any additional passage. Give the search output or its retained log, the candidate paths and reasons for exclusions in the handback. State explicitly if the search finds no more of the class.
2. First rename the test to `test_marketplace_install_instructions` and change the assertions. Keep the three required literal facts in the Limit cell. Within `codex/`, the phrase `owner publishes` will occur only in the two absence assertions. Use separate subtests labelled by source, checking the cell and the whole README case-insensitively. Run the new test while the texts still equal their starting blobs. Expect both assertions to fail.
3. Replace the README opener with “Add the marketplace, install AMC, and check the plugin list.” Keep the commands and the sentence on line 18 verbatim. In the offerings row use “Install from a local build or use `.agents/plugins/marketplace.json` to install from the `codex-package` branch”. Rerun the same test and require it to pass. Each test run uses a checker temp directory and disables bytecode writes.
4. Run the full suite on the signed product commit, then have Claude review the implementation and results. Resolve any findings in scope and check again. Write `docs/supporting/release-5/codex-handback-1.md` with `type: supporting`, the starting commit and each commit made. Show every changed line in `codex/`, including the test, as it read and as it reads. Record each command's output and every plan and implementation review lap with its reviewer, verdict and disposition of each finding. State anything omitted and why, and disclose any out-of-scope fault or that none was found. Identify the handback commit by its unique subject and the Git command that resolves it.

## Commands for the handback

From the repository root, `start` is the starting commit above. The initial session transcript captured `git status --porcelain` (empty), `git rev-parse HEAD` and `git branch --show-current` before any tracked or untracked record was written. Transcribe those observations into the handback. For the suite use:

```sh
T="$(python3 common/scripts/amc_check.py temp --label release-5)"
TMPDIR="$T" PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s codex/tests >"$T/stdout" 2>"$T/stderr"
```

Read the actual test count and verdict from stderr. Run:

```sh
git grep -n -i "owner publishes" -- codex
git diff "$start"..HEAD -- codex/README.md
git diff --stat "$start"..HEAD
git ls-remote origin refs/heads/main
python3 tools/backlog.py check
bash tools/leak-check.sh
git status --porcelain
```

Compare README line 18 at both revisions. Verify the signed commits, whitespace, final scope and clean tree. If GitHub is unreachable, record the diagnostic for Claude's step 3 recheck. Otherwise require public main at `e831518e433ee8e64d7a40cd8f864c4cafb9f1f4`.

Commit the completed review record before writing the handback. Capture and label that clean commit's status, diff-stat and leak check. The handback is the final commit's only addition. Also record the staged handback tree's full diff-stat, labelled as a preview. After the handback commit, run the actual final diff-stat and compare it to that preview, run status and the leak check again, and report their observed outputs to the maintainer. The committed handback names these post-commit checks for Claude's step 3 recheck. It cannot attest to a command run after its own commit.

Local signed commits name release 5 step 2 as their source and carry `Backlog: B134`. Leak-check each record after committing. Stop at the committed handback for Claude's step 3. B134 stays open.
