---
type: log
summary: Pre-review gate of phase-1/brief/build-the-leak-check: each round's checker notes, word for word.
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Commands before the checker: `frontmatter` ok, `caps` ok; the spec has no `doc_checks`; the orchestrator also decoded the `test` value with `json.loads` and parsed it with `bash -n -c` (both ok).

read: ~/Projects/amc/docs/deliverables/d0002-release-4-open-source/phase-1/wave-1/build-the-leak-check.md, ~/Projects/amc/docs/deliverables/d0002-release-4-open-source/phase-1/plan.md, ~/Projects/amc/docs/deliverables/d0002-release-4-open-source/spec.md, ~/Projects/amc/docs/GLOSSARY.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc/AGENTS.md (lines 125-143)

Extra checks 1-5 and 7-9 are clean. The writer's readings where the plan is open are consistent with it: no `--rewrite`, the `always` folder kept unused, function names left to the builder, and `--projects DIR`. One blocking note, on check 6.

notes:
G1-1 [blocking] ~/Projects/amc/docs/deliverables/d0002-release-4-open-source/phase-1/wave-1/build-the-leak-check.md:10 — The `test` value ends in a removal: `…; rc=$?; rm -rf ~/Projects/amc-probes/leak-1; test -f tools/leak_check.py && test $rc -eq 0`. Trigger: the build stage runs the brief's test. Consequence: the session refuses to run a test that ends in a removal (extra check 6; AGENTS.md → `## Commands` says the folder is "removed after", not inside the test). The builder then cannot prove the brief done, and brief 1 blocks every later brief. Evidence: code path, the `rm -rf` in the `test` field. Origin: new in this work. — Change `test` to drop `rm -rf` and `rc=$?`, for example `mkdir -p ~/Projects/amc-probes/leak-1 && TMPDIR=~/Projects/amc-probes/leak-1 python3 -m unittest discover -s tools -p test_leak_check.py -v && test -f tools/leak_check.py`. The session removes `leak-1` afterwards.

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 1 of 2, revision: draft
- Commands before the checker: `frontmatter` ok, `caps` ok; the spec has no `doc_checks`; the orchestrator also decoded the `test` value with `json.loads`, parsed it with `bash -n -c` and found no `rm` in it (all ok).

G1-1 [blocking] resolved

The diff drops `rm -rf` and `rc=$?` from `test`. It now reads `mkdir -p ... && TMPDIR=... python3 -m unittest ... && test -f tools/leak_check.py`, which matches the suggested fix. A body line says the folder is removed by hand after the last run. The test still fails before the build, because neither file exists. No new notes on the changed lines.

pass

## Round 3 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: user's edits
- Commands before the checker: `frontmatter` ok, `caps` ok; the spec has no `doc_checks`. The diff given is `git diff HEAD` (this revision, uncommitted), with the decision record `supporting/decisions/20261202T092856Z-briefs-phase-1-name-matching-ignores-case.md`.

read: diff, ~/Projects/amc/docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261202T092856Z-briefs-phase-1-name-matching-ignores-case.md, spec.md lines 74-84

The diff makes the change you described and nothing else. It touches line 34 and the Tests list of brief 1, and the `test` value is unchanged.

- **Matching rule:** line 34 now says names match ignoring case as whole words, with `ChironMind` never flagged in any case. This agrees with the spec and the plan's matching bullet.
- **Acceptance examples:** the brief's list is word for word the spec's new list. `exf` moved from not-flagged to flagged, and `EXFIL` and `example-forged` stay not-flagged.
- **Plan Tests list:** the plan's "a project name in lower case flagged" is covered by `exf` and by the added case-ignored test.
- **Expected values, worked out by hand under whole-word matching ignoring case:**
  - `exf` matches the always-flag `EXF`, with no `[A-Za-z0-9_]` neighbours, so it is flagged.
  - `EXAMPLE-Forge` matches `example-forge`, bounded by non-word characters, so it is flagged as `project-name`.
  - `LANTERN notes go to the backlog.` is a never-flag word in prose with no `/`, so it is not flagged.
  - `EXFIL` and `example-forged` are still not whole words, so they are not flagged.
- **Personal data:** none was added. The new examples use only synthetic names.

pass

## Round 4 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: user's edits
- Commands before the checker: `frontmatter` ok, `caps` ok; the spec has no `doc_checks`. The diff given is `git diff bb2ee4dd -- <the brief>` (this revision, uncommitted), with the decision record `supporting/decisions/20261202T113423Z-build-phase-1-c10-explicit-private-list-must-exist.md` and the plan's parallel change as boundary evidence.

read: docs/deliverables/d0002-release-4-open-source/phase-1/wave-1/build-the-leak-check.md (diff), docs/deliverables/d0002-release-4-open-source/phase-1/plan.md (diff), docs/deliverables/d0002-release-4-open-source/supporting/decisions/20261202T113423Z-build-phase-1-c10-explicit-private-list-must-exist.md, docs/deliverables/d0002-release-4-open-source/spec.md (lines 41-114)

- Scope: the diff makes exactly the decision's change. It has two body hunks and none in the frontmatter, so `files` and `test` are unchanged.
- Explicit `--private-list FILE`: a missing or unreadable file is now a setup error (exit 2). It prints `cannot read the private list`, names no path and scans nothing.
- Default path: an absent default (a hidden `~/.config` included) stays committed patterns only, the summary says so, and it is still CI's mode.
- Tests: the default-absent case is kept, now labelled "Absent default private list". The explicit missing-file case is added, with exit 2, the message, no hit lines and no path named.
- Agreement with the plan: the brief matches the plan's new wording on the explicit and default cases and on the tests. The brief's "no path named" is already required by the plan's behaviour line.
- Spec constraints: the change fits. The spec leaves the absent-file behaviour to the plan, with a test, and "CI runs the committed patterns only" holds for the default path.
- Stream for setup errors: neither the plan nor the brief fixes one. The only message wording is `message "cannot list the projects folder"` at brief line 38, with no stream named. The only stream mentioned anywhere is stdout, in the no-leak assertions (brief line 52 and plan line 124).
- Is "stdout or stderr" a problem for the builder? No. The builder may use either stream, and the test accepts either. It is consistent with the existing unlistable-folder message. The stdout-only assertion on leaked names is separate and still holds.

pass
