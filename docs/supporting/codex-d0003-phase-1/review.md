---
type: supporting
summary: Claude plan and implementation review laps, baseline pins and local verification for the Codex d0003 phase 1 adaptation.
---

# Codex d0003 phase 1 review and verification

## Authority and reviewer

The maintainer answered **“Approve Claude review for this brief”** to:

> The Codex guide calls for independent Claude review. May I send this phase’s plan, brief requirements, relevant source excerpts, five-file diff and test results to the logged-in Claude Code reviewer? The prior review permission covered B119. Git commits stay local.

The adaptation plan pins source baseline `564652a87499d2c7b04aee13d2a984f9f2de3750`. After plan lap 4 returned ready, signed plan commit `ad6ee75c1f3009ef58878cd459a0c1421a7c1baa` added only `docs/supporting/codex-d0003-phase-1/plan.md`; its sole parent is that source baseline. Each plan lap used logged-in Claude Code 2.1.341 in a fresh safe-mode/restricted session, with no file or shell tools and empty MCP. The requested model and effort were `claude-opus-5-5` / `xhigh`; every lap’s JSON reports `claude-opus-5-5` in `modelUsage`. Verdicts and findings below come from each lap’s `structured_output`.

## Plan, lap 1

**not ready**. One blocking finding: the baseline AgentRules run could stop at the first assertion in a method, leaving other new expectations unobserved, while an existing writer format line should pass as a preservation check. Two minor findings: the baseline command needed the same temporary-directory and bytecode environment as later runs, and the scout’s outside-project sentence needed to sit within its Inspect bullet.

The revision required separate subTests for each expectation, distinguished new-behaviour failures from preservation passes, kept missing anchors from suppressing later checks, recorded the baseline command’s environment, and anchored the scout sentence to the Inspect slice.

Session `bccff8f6-cee3-4285-86e6-c1547ba910e6`. Input packet `plan1.txt` SHA-256 `351b3955bf6dcbe3fb8953fbdbae2fbd2b8617f496e09f251ae888144f2adf50`.

## Plan, lap 2

**ready with edits**. Claude marked all three lap 1 findings resolved. One minor finding remained: typed note numbers could be mistaken for numbered-menu choices. The revision required reading note numbers from the raw verbatim answer, separately from menu matching and the selected option ID, while preserving native selections and existing authorization behaviour.

Session `6b9aa9b6-f529-4d6b-b6d5-2148c1656468`. Input packet `plan2.txt` SHA-256 `a9db768407e9c2b6393fa383b83a054469ffb38e859a5bd286b1c09ae6c6d937`.

## Plan, lap 3

**ready with edits**. Claude marked lap 2’s finding resolved, then identified a related minor ambiguity: displaying a numbered “all” menu choice would still mislead terminal users whose bare numbers now select notes. The revision numbered only the notes, offered none/all/some by name or native selection, and required the question to explain that bare numbers select notes.

Session `cfceb3aa-8b76-4e20-b006-2851231dfec8`. Input packet `plan3.txt` SHA-256 `c4d359348b145f60befce2a264f903fe31e7efec4c18c046cb7cc8c195682298`.

## Plan, lap 4

**ready**. Claude marked lap 3’s finding resolved and returned no findings. It confirmed that only notes are numbered, none/all/some use named choices or native selection, terminal instructions explain bare numbers, and typed picks are read from the raw verbatim answer apart from numbered-menu matching.

Session `b1867551-fe83-4bac-8dfe-c229a70334ed`. Input packet `plan4.txt` SHA-256 `c776cfc3f77ae7d0e74144470b1a94ccf850ffdf60aa708170eb67b9fdcda69c`.


## Baseline and scope checks

Authority: `docs/deliverables/d0003-public-ci-and-marketplace/phase-1/codex-brief.md`
→ `## Task`, `## Context`, `## New names`; `docs/supporting/codex-d0003-phase-1/plan.md`
→ numbered steps 1–6. Deliverable: `d0003`; index: `docs/deliverables.md`, SHA-256
`dc30e826e610aa04f642061c526934168e563a8ef7a01f5d79f8d168f7631b83`.
The maintainer approved the exact review packet scope quoted above.

The controller and builder both checked the d0003 index before edits. Before writing
`AgentRules`, the builder rechecked `main` and worktree `HEAD` as
`ad6ee75c1f3009ef58878cd459a0c1421a7c1baa`, and the index hash as the value above.
The controller later reverified the plan commit's parent, both worktrees' index hashes,
and unchanged product diff and index. Before integration, the writer independently confirmed that
`main`/`HEAD`, parent, good signature (`git show -s --format='%H%n%P%n%G?' ad6ee75`),
plan-only commit paths (`git show --format= --name-only ad6ee75`) and index hash.
Plan lap 4's ready verdict preceded the signed plan commit and implementation.

## Local implementation verification

Raw evidence root: `docs/supporting/temp/codex-agent-rules-20261210T093528Z-1/`.
`verification.txt` records the builder's results. Five product paths only:
`codex/agents/amc-builder.md`, `codex/agents/amc-writer.md`,
`codex/agents/amc-scout.md`, `codex/reference/host-codex.md` and
`codex/tests/test_host_layer.py`. Product diff SHA-256:
`3bd101d8121ca5725841127d92e4570d86af380793750b0af486e5c72b07bae5`.
This evidence describes the tested builder diff on the signed plan commit; the
reviewed implementation was subsequently committed and integrated locally as below.

Commands ran from the builder worktree root. Every test/check used repository-local
`<check> temp` storage for `TMPDIR`. Python processes received
`PYTHONDONTWRITEBYTECODE=1`; unittest honored it, while the isolated text check
ignored Python environment variables as described below. `<check>` was
`python3 common/scripts/amc_check.py --host codex` unless the exact brief field
used its supplied invocation without `--host`.

- Before Markdown edits:
  `TMPDIR="$(python3 common/scripts/amc_check.py --host codex temp --label agent-rules-before)" PYTHONDONTWRITEBYTECODE=1 python3 -m unittest codex.tests.test_host_layer.AgentRules`.
  Exit 1: 33 new-behaviour subtests failed; all 21 preservation checks passed.
  Raw `agent-rules-before.log`: `Ran 1 test in 0.003s`, `FAILED (failures=33)`;
  SHA-256 `a190e70fee236ea216d019cf8ccc7d3e14b0617320aa8f251094e45c1839c2f6`.
- After edits: the approved brief's exact frontmatter `test` field ran, including
  `T="$(python3 common/scripts/amc_check.py temp --label brief-test)"`,
  `TMPDIR="$T" PYTHONDONTWRITEBYTECODE=1 python3 -m unittest codex.tests.test_host_layer.AgentRules`
  and its complete independent `python3 -I - <<'PY'` text check. The decoded
  approved field ran through `bash -c` with outer environment
  `TMPDIR="$PWD/docs/supporting/temp/brief-test-20261210T094033Z-1" PYTHONDONTWRITEBYTECODE=1`.
  That supplied worktree-local folder applied to the independent script; the
  unittest used the distinct inner `TMPDIR="$T"` created by the exact field.
  Both processes received that environment; `python3 -I` ignores `PYTHON*`
  variables. A direct probe returned `isolated=1`, `ignore_environment=1`,
  `dont_write_bytecode=False`; bytecode disabling is not claimed for that inline
  text check. Exit 0:
  all 54 subtests passed and the independent script printed `text ok`.
  Raw `brief-test.log`: `Ran 1 test in 0.001s`, `OK`, `text ok`;
  SHA-256 `f950d09020c5f015b54b693d8ba77887f9fa408e7d5b010b74414824271f6e4e`.
- Full Codex suite, once:
  `T="$(python3 common/scripts/amc_check.py --host codex temp --label agent-rules-full)" && TMPDIR="$T" PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s codex/tests`.
  Exit 0: `Ran 316 tests in 157.341s`, `OK`.
  Raw `codex-full.log` SHA-256
  `b9798d7ce23f9bfe07a04c0181e921b5fb6b52dad07c6aa75447948be56c77b2`.
- Leftovers:
  `git grep -n -e 'amc_statusline' -e 'amc-usage.json' -e 'AMC_CLAUDE_USAGE' -- codex`.
  Exit 1, no matches. `git diff --check` exited 0. `bash tools/leak-check.sh`
  checked all tracked files under outer environment
  `TMPDIR="$PWD/docs/supporting/temp/brief-test-20261210T094033Z-1" PYTHONDONTWRITEBYTECODE=1`
  and returned 0 hits with runtime names read (`leak-check.log`). An independent local
  checker reviewed all five product changes and reported no findings.

`AgentRules` and the independent brief script check documented text, placement and
preserved report structure. No live host workflow run was performed; these results
establish text conformance and local suite results, not observed host execution.

## Implementation, lap 1

**ready with edits**. One **MINOR** finding: the supplied implementation packet did
not include the plan-review verdict or baseline/index recheck evidence required by
plan steps 1 and 5. Claude explicitly classified this as a record gap, not a behaviour
defect: supplied shared-source excerpts matched the implementation and all reported
checks passed. Its requested correction was to record plan approval, the signed plan
commit's parent and the unchanged index pin, distinguishing earlier checks from later
verification.

The preceding baseline section records those facts and chronology. Neither product
code nor tests changed for this finding. Lap 2 below confirms its resolution.

The same logged-in Claude Code 2.1.341 reviewer route used a fresh safe-mode/restricted
session, no file or shell tools and empty MCP. Requested model/effort:
`claude-opus-5-5` / `xhigh`; `impl1.json` reports `claude-opus-5-5` in `modelUsage`.
Verdict/finding source: `impl1.json` → `structured_output`.
Session `16581c23-ae8a-4138-8e23-f9e43120173f`. Input packet `impl1.txt` SHA-256
`7995dd80d5537e6e37ccf838e48258d766ee749f1a0e0a2821fab8b0c20e2a1b`.


## Implementation, lap 2

**ready**. Claude marked prior finding 1 **RESOLVED** and returned no new findings.
The packet included the corrected baseline and plan-review record and the same
tested five-file product diff. Fresh session, same restricted reviewer route and
requested model/effort `claude-opus-5-5` / `xhigh`; `impl2.json` reports that model.
Verdict and resolution: `impl2.json` → `structured_output`.
Session `141c2dc2-dd81-4e69-a3c8-9c7cebf262b8`. Input packet `impl2.txt` SHA-256,
verified from the final packet:
`2b1831292d69111317c9ebf78474f0efab64162a5f5dce441e9b378b99bfec73`.

## Local integration

Builder signed product commit `cff33375430c171b4e9191487f9ac2d0429ff4b8`, parent
`ad6ee75c1f3009ef58878cd459a0c1421a7c1baa`, and verified its signature and committed
diff digest against the tested diff above. Local `main` fast-forwarded to this
commit. The writer confirmed `main`/`HEAD` and good signature (`%G?` = `G`).
No push, release or installation is recorded.
