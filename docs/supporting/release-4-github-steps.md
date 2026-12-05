---
type: plan
summary: Release 4's by-hand GitHub steps, run from the CLI one at a time on the owner's go-ahead - rename today's repo to agents-of-mass-construction-archive and make it private, push d0002's history there, create the fresh public repo from one commit of main's files, then rulesets and re-clones.
---

# Release 4: the by-hand GitHub steps

d0002's spec leaves these to the release, after the last phase merges (`## Non-goals`; `## Decisions`: a fresh public repo; branch rules; intake Q2, Q12, Q13). Owner's answers, 2026-12-05: run them from the CLI, each step only on the owner's go-ahead; the private repo is named `agents-of-mass-construction-archive`.

## Facts checked (2026-12-05)

- `gh` 2.45.0, logged in as `chironmind` over HTTPS; token scopes `repo`, `workflow`, `user`, `read:org`, `gist`.
- `chironmind/agents-of-mass-construction` is public: 0 stars, 0 watchers, 0 forks, no releases, wiki off, no description. Going private loses nothing.
- Its one ruleset, `main`, is disabled, and holds CodeQL (dropped by d0002's spec) and 2 reviews.
- Private vulnerability reporting is off (`{"enabled":false}`): the known issue of 2026-12-03.
- All 55 tags are on GitHub. Local `main` is 514 commits ahead of `origin/main`: d0002's history, cited by its records, exists only on this machine. 16 other local branches were never pushed (d0002 and d0001 phase branches, merged into `main`, plus old fix and build branches).
- CI (`.github/workflows/ci.yml`) runs job `checks` on every push to `main` and every PR; it uses no secrets.
- `~/Projects/amc-release` tracks `release` from the same repo.

Let `OLD=chironmind/agents-of-mass-construction-archive`, `NEW=chironmind/agents-of-mass-construction`.

## 0. Before anything

From `~/Projects/amc` on `main`, clean: the six spec checks pass and `bash tools/leak-check.sh` gives 0 hits.

## 1. Rename today's repo

```
gh repo rename agents-of-mass-construction-archive --repo chironmind/agents-of-mass-construction --yes
git -C ~/Projects/amc remote set-url origin https://github.com/$OLD.git
git -C ~/Projects/amc-release remote set-url origin https://github.com/$OLD.git
```
Check: `gh repo view $OLD --json nameWithOwner,visibility`. Repointing both checkouts now matters: once step 4 reuses the old name, a remote still on it would push the old history to the public repo.

## 2. Make it private

```
gh repo edit $OLD --visibility private
```
Check: `visibility` is `PRIVATE`. Do not go on until it is.

## 3. Push d0002's history to the archive

```
git -C ~/Projects/amc push origin main
```
Check: `git ls-remote origin main` gives local `main`'s hash. (`git push origin --all` would also keep the 16 local-only branches there; only if the owner asks.)

## 4. Create the public repo

```
gh repo create $NEW --public --disable-wiki
```
Empty: no README, licence or ignore file.

## 5. Private vulnerability reporting, before the first push

```
gh api -X PUT repos/$NEW/private-vulnerability-reporting
gh api repos/$NEW/private-vulnerability-reporting
```
Check: `{"enabled":true}`. Then the known issue of 2026-12-03 is settled: a commit on `main` removes its line from `docs/KNOWN-ISSUES.md` (the owner's go-ahead for this step is the decision), the checks pass, and `git push origin main` takes it to the archive too.

## 6. One commit of main's files

```
S=$(git -C ~/Projects/amc commit-tree -S -F <message file> 'main^{tree}')
git -C ~/Projects/amc ls-tree -r --name-only "$S" | wc -l    # equals: git ls-files | wc -l
git -C ~/Projects/amc push https://github.com/$NEW.git "$S:refs/heads/main" "$S:refs/heads/release"
```
No parent: none of the history goes. The message says what the commit is and that the history is in the private archive; the owner sees it before the push.
Check: `gh run list --repo $NEW --limit 1` until the `checks` run ends; it must pass.

## 7. Branch rules on the public repo

Two rulesets on `refs/heads/main` and `refs/heads/release`, `enforcement: active`, by `gh api -X POST repos/$NEW/rulesets --input <file>`:
- `no deletion or force-push`: rules `deletion`, `non_fast_forward`; no bypass, so they bind everyone.
- `PRs need CI and the code owner`: `pull_request` (1 approval, `require_code_owner_review: true`, merge method `merge` as in today's ruleset) and `required_status_checks` with context `checks`; bypass `User 7516045`, `always`, so the owner keeps direct pushes and local merges.
No CodeQL. Check: `gh api repos/$NEW/rulesets`.

## 8. Re-clone, after this session

Close Claude Code and Codex in these folders first. Nothing is deleted: the old folders keep the full history and the ignored files.
```
cd ~/Projects
git clone -b release https://github.com/$NEW.git amc-release.new
mv amc-release amc-release.old-history && mv amc-release.new amc-release
git clone https://github.com/$NEW.git amc.new
mv amc amc.old-history && mv amc.new amc
```
Then copy from `amc.old-history` any ignored file still wanted (`docs/supporting/temp/` is scratch). Projects that load the plugin from `~/Projects/amc-release` keep the same path.
