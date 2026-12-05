---
type: log
summary: Pre-review gate of phase-1/brief/add-the-rewrites-labels-file-and-link-check: each round's checker notes, word for word.
---

## Round 1 (full)

- Checked: this commit
- Send-backs: 0 of 2, revision: draft
- Commands before the checker: `frontmatter` ok, `caps` ok; the spec has no `doc_checks`; the orchestrator also decoded the `test` value with `json.loads` and parsed it with `bash -n -c` (both ok).
- Candidate C7 given to this checker; its answer is in the reply (settled within the brief's scope by G1-2).

C7: already mostly fixed within brief 3's scope. A stale `.lock` cannot block a run: an `flock` is released by the kernel when its process ends, and the lock file's contents are never read. Concurrent first writes are handled by the `os.link` plus `FileExistsError` re-read. What remains is a read-only `~/.config` or an unopenable lock file. G1-2 below extends the brief's exit 2 to cover that. With G1-2, C7 needs no owner decision; it is inside the plan.

Extra checks 1 to 9 hold, apart from G1-1 and G1-2.
- Check 1: the `wave`, title and `files` match the plan's row.
- Check 2: the brief creates nothing that brief 1 or 2 creates under another name.
- Check 3: every check in `test` fails on brief 2's result. The smoke exits 2 on the absent labels file, and the new unit cases fail. Expected values are written out by hand, with no `git diff` or `git status` comparison.
- Check 4: only the plan's brief-3 tests are added.
- Check 5: the plan's `python3 tools/leak_check.py tools` check and the "`tools/test_leak_check.py` unedited" rule are in both the text and `test`.
- Check 6: `TMPDIR` and the probe folder are under `~/Projects/amc-probes/`, and `test` ends with no removal.
- Check 7: the text the builder writes still holds once briefs 4 to 9 merge, and wave 4 can rely on the labels step.
- Check 8: the brief holds no personal data. `Lantern`, `Zeta` and `Yak` match no folder in `~/Projects`.
- Check 9: the labels path, form, order, lock, link rule, summary lines and exit codes match the plan.

The writer's readings 1 to 6 are all acceptable against the plan. Readings 1, 3 and 4 fill gaps the plan leaves open in the simplest way. Reading 2 follows the plan's "first". Gap (a), on absolute links, is the plan's own rule and is left as it stands. Gap (b) is the plan's "replaced". Gap (c) is addressed by G1-2.

The expected blocker stays: `~/.config/amc/leak-check-private.txt` does not exist yet, so the `python3 tools/leak_check.py tools` step of `test` cannot pass until the owner writes it.

read: ~/Projects/amc/docs/deliverables/d0002-release-4-open-source/phase-1/wave-3/add-the-rewrites-labels-file-and-link-check.md, ~/Projects/amc/docs/deliverables/d0002-release-4-open-source/phase-1/plan.md, ~/Projects/amc/docs/deliverables/d0002-release-4-open-source/spec.md, ~/Projects/amc/docs/deliverables/d0002-release-4-open-source/phase-1/wave-1/build-the-leak-check.md, ~/Projects/amc/docs/deliverables/d0002-release-4-open-source/phase-1/wave-2/add-the-leak-checks-rewrite-mode.md, ~/Projects/amc/docs/GLOSSARY.md, ~/Projects/amc-release/common/GLOSSARY.md, ~/Projects/amc-release/claude/GLOSSARY.md, ~/Projects/amc-release/common/CHARTER.md, ~/Projects/amc-release/claude/CHARTER.md, ~/Projects/amc/AGENTS.md (lines 125-143)

notes:
G1-1 [minor] docs/deliverables/d0002-release-4-open-source/phase-1/wave-3/add-the-rewrites-labels-file-and-link-check.md:28 — Line 28 says "no label changed or reused", but line 30 makes an `always <name> <folder>` name take its folder's label, so two names share one label. Trigger: a builder implements or tests a "never reused" rule and it fails on the always-with-folder case. Consequence: a rejected valid file or a wrong test. Evidence: code path (the brief's own text, lines 28 and 30). Origin: new in this brief. Change: read "reused" as "given to a different project", or say an `always <name> <folder>` name is the one exception.
G1-2 [minor] docs/deliverables/d0002-release-4-open-source/phase-1/wave-3/add-the-rewrites-labels-file-and-link-check.md:31 — Exit 2 is given only for a labels file that cannot be read, parsed or written. Creating the labels folder and opening or locking `<labels file>.lock` can also fail (a read-only `~/.config`), and the brief does not say what happens. Trigger: parallel wave-4 runs on a fresh machine with an unwritable `~/.config/amc`. Consequence: the builder chooses, and may let a traceback end the run. Evidence: unverified (from C7). Origin: new in this brief. Change: add that a failure to create the folder, to open or lock the lock file, or to write the temp file is also exit 2 naming the labels file's `~/…` path. Add a unit case with an unwritable labels folder, and note that this settles C7.

## Round 2 (recheck)

- Checked: this commit
- Send-backs: 0 of 2, revision: minor fix of lap 1
- Commands before the checker: `frontmatter` ok, `caps` ok; the spec has no `doc_checks`.

G1-1 [minor] resolved
G1-2 [minor] resolved

The diff settles both. Line 28 now reads "given to a different project" and names the `always <name> <folder>` shared label as the one allowed share. Line 31 now makes a failure to create the labels folder, open or lock the lock file, or write the temp file exit 2 naming the `~/…` path. The same line also says no unit case is added, and the C7 gap line says C7 is settled. No new note on the changed lines.

pass
