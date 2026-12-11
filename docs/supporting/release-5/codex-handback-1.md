---
type: supporting
summary: Release 5 step 2 handback for the Codex marketplace install wording, with the review decisions, product diff and checks.
---

# Release 5 step 2 handback

## Commits

Before any edits, `git status --porcelain` produced no output, `git rev-parse HEAD` printed `286373a6544a1927da60ddcc88963c72aaa99597` (the `start` below), and `git branch --show-current` printed `main`.

At the clean review-record commit, the command below verified the source, signature and trailer of each commit available before the handback. `G` is Git’s good-signature result.

```sh
git log --reverse --format='%H %G? %s%n%(trailers:key=Backlog)' "$start"..HEAD
```

```text
30eb55dcbb73632c8cd716ca167d2af434b24eb6 G Plan the Codex marketplace wording for release 5 step 2
Backlog: B134

4357ef91ec708e03f58b1b8368bca6163f5d62d7 G State the Codex marketplace install directly for release 5 step 2
Backlog: B134

625e6742b43ee98249c36a9e411589edca5008f6 G Record the Codex implementation review for release 5 step 2
Backlog: B134
```

The final commit is **Release 5 step 2: hand back the Codex marketplace instructions**. Its ID is available with `git log -1 --diff-filter=A --format=%H -- docs/supporting/release-5/codex-handback-1.md`. Every commit carries `Backlog: B134`.

## Scope and review

The initial literal search found the README opener, the offerings row and the old test assertion. The broader search covered all 83 tracked files in `codex/` and returned 88 lines in 24 paths. No other passage makes installation wait for publication. The search reached:

- `codex/README.md` and `codex/reference/offerings.md` for the two edits. The other README matches describe catalog configuration, local install and preservation of published package history. The other offerings match concerns Sites authorization.
- `codex/reference/host-codex.md`, `codex/tests/test_host_layer.py`, `codex/scripts/amc_package_release.py` and `codex/tests/test_shared_runtime.py` for a past cache update, its test, branch selection and marketplace discovery. Only the old offerings assertion required an edit.
- `codex/CHARTER.md`, `codex/reference/sites.md`, `codex/reference/visuals.md`, `codex/scripts/amc_assets.py`, `codex/scripts/amc_sites.py` and `codex/tests/test_iteration.py` for evidence retention, asset writes and Sites permissions.
- `codex/agents/amc-builder.md`, `codex/skills/pbbm/SKILL.md`, `codex/templates/project-agents.md`, `codex/reference/host-review.md`, the scripts `amc_audit.py`, `amc_manage.py`, `amc_review.py`, `amc_review_codex.py`, `amc_run.py`, `amc_state.py`, `amc_usage.py` under `codex/scripts/`, and `codex/tests/test_review_policy.py` for workflow timing, tool and usage catalogs, and review records.

The literal search at the starting commit gave the three lines below. The broader command was `git grep -IinE 'marketplace|codex-package|catalog|publish|once |until |after publication' "$start" -- codex`. The complete output is in `docs/supporting/temp/release-5-20261211T062932Z-1/broad-audit.txt`.

```text
codex/README.md:9:Once the owner publishes the default-branch catalog and `codex-package` branch:
codex/reference/offerings.md:14:| Native skills/local cache | Eight explicit workflow commands plus status and visual assistance | Install from a local build, or through `.agents/plugins/marketplace.json` once the owner publishes the catalog and the `codex-package` branch |
codex/tests/test_host_layer.py:107:        for fact in ('local build', '.agents/plugins/marketplace.json', 'codex-package', 'owner publishes'):
```

1. **Ready with edits.** Claude asked for the exact handback commands, the renamed test and its order relative to the text edits, and a reproducible search for equivalent publication conditions. The plan lists the commands and the remote-check exception, runs both negative assertions before editing the original passages, and names the two searches and the scope report.
2. **Ready with edits.** All three earlier findings were resolved. Claude asked for the temp command as written in the session prompt and an explicit inventory of handback contents. The plan now uses the host-free checker invocation with the release label. It requires the before-and-after test and text lines, every commit, each lap's verdict and disposition, and the omissions and faults report.
3. **Ready with edits.** Both earlier findings were resolved. Claude asked which commit the handback outputs describe. The plan distinguishes the initial transcript, the clean commit before the handback, the staged final-tree preview and verification after the handback commit.
4. **Ready.** Claude marked the final finding resolved and raised none.

## Implementation review

1. **Ready with edits.** Claude accepted the product changes and requested proof of the signed commits and their backlog trailers. The second packet supplied the full IDs, Git signature results, subjects and trailers for the plan and product. The handback includes the same check through the review-record commit. The session repeats it after committing the handback.
2. **Ready.** Claude marked the evidence finding resolved, with no further findings.

The reviewer for every lap was a fresh, tool-free Claude Code process on `claude-opus-5-5` at `xhigh`. The [review record](../codex-release-5-step-2/review.md) identifies each request and reply.

## Changed lines

The README output below is from `git diff "$start"..HEAD -- codex/README.md`. Blank context lines are displayed empty. The remaining diff uses zero lines of context to show every old and new test and table line.

```diff
diff --git a/codex/README.md b/codex/README.md
index 814d62d..cade7d9 100644
--- a/codex/README.md
+++ b/codex/README.md
@@ -6,7 +6,7 @@ Codex and Claude Code CLIs.

 ## Install from the public marketplace

-Once the owner publishes the default-branch catalog and `codex-package` branch:
+Add the marketplace, install AMC, and check the plugin list.

 ```sh
 codex plugin marketplace add chironmind/agents-of-mass-construction
```

```diff
diff --git a/codex/reference/offerings.md b/codex/reference/offerings.md
index 61933e6..a25b1b5 100644
--- a/codex/reference/offerings.md
+++ b/codex/reference/offerings.md
@@ -14 +14 @@ with the package development record; runtime projects keep `docs/supporting/capa
-| Native skills/local cache | Eight explicit workflow commands plus status and visual assistance | Install from a local build, or through `.agents/plugins/marketplace.json` once the owner publishes the catalog and the `codex-package` branch |
+| Native skills/local cache | Eight explicit workflow commands plus status and visual assistance | Install from a local build or use `.agents/plugins/marketplace.json` to install from the `codex-package` branch |
diff --git a/codex/tests/test_host_layer.py b/codex/tests/test_host_layer.py
index 0764ae6..eb99c67 100644
--- a/codex/tests/test_host_layer.py
+++ b/codex/tests/test_host_layer.py
@@ -103 +103 @@ class CodexProjectRoots(unittest.TestCase):
-    def test_offerings_names_catalog_and_owner_publication(self):
+    def test_marketplace_install_instructions(self):
@@ -107 +107 @@ class CodexProjectRoots(unittest.TestCase):
-        for fact in ('local build', '.agents/plugins/marketplace.json', 'codex-package', 'owner publishes'):
+        for fact in ('local build', '.agents/plugins/marketplace.json', 'codex-package'):
@@ -108,0 +109,4 @@ class CodexProjectRoots(unittest.TestCase):
+        with self.subTest(source='offerings'):
+            self.assertNotIn('owner publishes', limit.casefold())
+        with self.subTest(source='README'):
+            self.assertNotIn('owner publishes', (REPO / 'README.md').read_text().casefold())
```

README line 18 in both revisions reads `Source changes alone do not publish either the catalog or package.`

## Test and command results

The focused command was `PYTHONPATH=codex/tests python3 -m unittest -v test_host_layer.CodexProjectRoots.test_marketplace_install_instructions`. The process used a checker temp folder and disabled bytecode. The revised test failed for both `offerings` and `README` on their starting blobs. With the text edits applied it passed.

```text
Starting texts
Ran 1 test in 0.001s
FAILED (failures=2)

Edited texts
Ran 1 test in 0.000s
OK
```

The full suite used the signed product commit and its own checker temp directory.

```sh
T="$(python3 common/scripts/amc_check.py temp --label release-5)"
TMPDIR="$T" PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s codex/tests >"$T/stdout" 2>"$T/stderr"
```

```text
Ran 373 tests in 176.333s
OK
```

Final literal search in the Codex tree, `git grep -n -i "owner publishes" -- codex`:

```text
codex/tests/test_host_layer.py:110:            self.assertNotIn('owner publishes', limit.casefold())
codex/tests/test_host_layer.py:112:            self.assertNotIn('owner publishes', (REPO / 'README.md').read_text().casefold())
```

At `625e674`, the clean commit immediately before this handback, `git status --porcelain` produced no output. The checks below refer to that commit.

```text
git diff --stat "$start"..HEAD
 codex/README.md                                   |  2 +-
 codex/reference/offerings.md                      |  2 +-
 codex/tests/test_host_layer.py                    |  8 +++--
 docs/supporting/codex-release-5-step-2/plan.md    | 41 +++++++++++++++++++++++
 docs/supporting/codex-release-5-step-2/review.md  | 33 ++++++++++++++++++
 docs/supporting/codex-release-5-step-2/summary.md | 14 ++++++++
 6 files changed, 96 insertions(+), 4 deletions(-)

git ls-remote origin refs/heads/main
e831518e433ee8e64d7a40cd8f864c4cafb9f1f4	refs/heads/main

python3 tools/backlog.py check
97 entries, 0 errors

bash tools/leak-check.sh
leak check: 0 hits; run-time names: read
```

The full diff-stat preview below includes this handback as the final addition. After committing it, Codex compares the actual `git diff --stat "$start"..HEAD` to the preview, verifies signatures, reruns the leak check and checks clean status. The final session message reports the results for Claude to recheck in step 3.

```text
 codex/README.md                                   |   2 +-
 codex/reference/offerings.md                      |   2 +-
 codex/tests/test_host_layer.py                    |   8 +-
 docs/supporting/codex-release-5-step-2/plan.md    |  41 +++++
 docs/supporting/codex-release-5-step-2/review.md  |  33 ++++
 docs/supporting/codex-release-5-step-2/summary.md |  14 ++
 docs/supporting/release-5/codex-handback-1.md     | 177 ++++++++++++++++++++++
 7 files changed, 273 insertions(+), 4 deletions(-)
```

## Release boundary

B134 stays open for step 7. The package build, release repository, reinstall and public trial belong to later steps. The plugin version is `0.2.0`. This session made no push, release change or user-installation change and found no new out-of-scope fault. The next session is Claude’s step 3.
