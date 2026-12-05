---
type: brief
summary: Adds LICENSE (MIT, hash-checked), CODEOWNERS (one rule), SECURITY.md (private reporting) and CODE_OF_CONDUCT.md (Contributor Covenant 3.0, edited, hash-checked) at the repo root; no existing file changes.
phase: 2
wave: 1
model: sonnet
effort: medium
depends_on: []
files: [LICENSE, CODEOWNERS, SECURITY.md, CODE_OF_CONDUCT.md]
test: "[ \"$(sha256sum < LICENSE)\" = '12a40d65177dbbb68620ef070e187eef61e9582f925518032eea3e84b7517e74  -' ] && [ \"$(sha256sum < CODE_OF_CONDUCT.md)\" = '7ad24dcd146efd3b7019b56be309cbac41d40957b246ca360c73ef65123a66d0  -' ] && [ \"$(grep -v -E '^[[:space:]]*(#|$)' CODEOWNERS)\" = '* @ChironMind' ] && grep -q 'Report a vulnerability' SECURITY.md && grep -q 'private vulnerability reporting' SECURITY.md && o=$(claude plugin validate claude 2>&1) && echo \"$o\" | grep -q 'Validation passed' && ! echo \"$o\" | grep -q LICENSE_MISSING && python3 tools/leak_check.py LICENSE CODEOWNERS SECURITY.md CODE_OF_CONDUCT.md | grep -qx 'leak check: 4 files, 0 hits; run-time names: read'"
status: merged
---

# Add the licence, code owners, security policy and code of conduct

## Task

Create four new files at the repo root: `LICENSE`, `CODEOWNERS`, `SECURITY.md` and `CODE_OF_CONDUCT.md`. Change no existing file. Commit them in your worktree: the leak check reads tracked files only.

## Context

Plan: `docs/deliverables/d0002-release-4-open-source/phase-2/plan.md` → `### Brief 1: the licence, code owners, security policy and code of conduct`; its `### Every brief` and `### Facts looked up` bind this brief. Spec: `docs/deliverables/d0002-release-4-open-source/spec.md` → `## Constraints` (licence, code owners), `## Decisions` (security policy, Contributor Covenant).

- `LICENSE`: the MIT text from `github/choosealicense.com`, `_licenses/mit.txt`, body after its front matter, `[year] [fullname]` as `2026 ChironMind` (spec → `## Constraints`: `Copyright (c) 2026 ChironMind`). Write from the hash-checked upstream text: it is byte for byte `git show archive/chore/oss-readiness:LICENSE`, so take it from there. Required sha256 `12a40d65177dbbb68620ef070e187eef61e9582f925518032eea3e84b7517e74`. Copy nothing else from the archive tag.
- `CODEOWNERS`: the one rule `* @ChironMind`, no other non-comment line.
- `SECURITY.md`: report a vulnerability privately through GitHub's private vulnerability reporting, **Security** → **Report a vulnerability**, never a public issue. Supported: the latest release, the `release` branch, tagged `release-YYYY-MM-DD` (`AGENTS.md` → `## How changes are made`, "Branches and releases"). No email, no response time. The text must hold the words `Report a vulnerability` and `private vulnerability reporting`. It names no check command and no `tools/leak_check.py` (plan → `### Every brief`). Phase 2's other briefs add `CONTRIBUTING.md`, the issue forms (which point here) and the README (which links here): write nothing that depends on them beyond the file names.
- `CODE_OF_CONDUCT.md`: Contributor Covenant 3.0, fetched from `https://www.contributor-covenant.org/version/3/0/code_of_conduct/code_of_conduct.md` (93 lines, sha256 `ed3f8089262ea04de59d089a267bfa0822b93c96ac5a65d0647fd767a25c8422`; check it before editing, and stop and report if it differs). Never use the archive tag's copy (version 2.1). Fetch into a probe folder `~/Projects/amc-probes/d0002-p2-b1/` (`mkdir -p`), outside the repo, never `/tmp`. Three edits, nothing else:
  1. remove the leading and trailing blank lines, ending in one final newline;
  2. in the line beginning `When an incident does occur`, replace `**[NOTE: describe your means of reporting here.]**` with exactly
     `contact the maintainer, @ChironMind, privately through this repository's private vulnerability reporting (**Security** → **Report a vulnerability**) or through GitHub's [report abuse](https://github.com/contact/report-abuse) form.`
  3. remove the paragraph beginning `**[NOTE: The remedies` and the blank line after it.
  Result: 89 lines, sha256 `7ad24dcd146efd3b7019b56be309cbac41d40957b246ca360c73ef65123a66d0` (plan → `### Facts looked up`, "Code of conduct"). If the hash differs, fix the edit; do not edit the text to match. The wording above holds once the rest of the phase merges: private vulnerability reporting is turned on in the release's by-hand plan, not here.
- No file holds an absolute path, the user name, an email or an other project's name (plan → `### Every brief`).
- Add no `AGENTS.md` change, no `ISSUE_TEMPLATE/config.yml`, nothing under `codex/`.
- Test: `claude plugin validate claude` needs `claude` on `PATH` and exits 0 with warnings only; `ICON_MISSING` stays (B116). Run it with `TMPDIR` outside `/tmp` and outside this repo if it writes temporary files.
- When done, remove `~/Projects/amc-probes/d0002-p2-b1/` by hand.

## Tests that pin this behaviour

none: plan → `### What the tests pin, what is renamed`; a `git grep` of `LICENSE_`, `CODEOWNERS`, `CODE_OF_CONDUCT` and `SECURITY.md` over `common`, `claude`, `tools` and `codex/tests` finds no test that reads these root files.

## New names

- `LICENSE`: the MIT licence, copyright 2026 ChironMind.
- `CODEOWNERS`: code owners, `* @ChironMind` for every path.
- `SECURITY.md`: the security policy, private reporting.
- `CODE_OF_CONDUCT.md`: Contributor Covenant 3.0 with the maintainer's reporting channel.
