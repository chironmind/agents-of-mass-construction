---
type: supporting
summary: Authorized Claude plan and implementation reviews, resolved findings, passing checks and offline installs for the signed Codex d0003 phase 3 companion integrated to main.
---

# Codex d0003 phase 3 review and verification

## Authority and reviewer

The maintainer answered **“Approve Claude review for phase 3”** to:

> May I send the phase 3 plan and implementation review packets to the logged-in Claude Code reviewer? They’ll include the approved marketplace brief, relevant packaging and discovery excerpts, public documentation findings, scoped diff, and test results. The earlier approval covered phase 2.

Authority: `docs/deliverables/d0003-public-ci-and-marketplace/phase-3/codex-brief.md`
→ `## Task`, `## Context`, `## Tests that pin this behaviour`, `## New names`;
`docs/supporting/codex-d0003-phase-3/plan.md` → `### Package and discovery decisions`,
`### Project files after update`, `### Evidence sequence`, `### Maintainer wording and boundaries`.
Deliverable: `d0003`. The owner's build request authorizes execution of the reviewed
companion and local commits. Reviewer readiness does not grant publication authority.

Both plan laps used logged-in Claude Code 2.1.341 in fresh tool-free sessions,
requesting `claude-opus-5-5` / `xhigh`. Both result JSON files confirm that model in
`modelUsage`, report success and contain no permission denials. Verdicts and finding
dispositions below come from `structured_output`.

Evidence root: `docs/supporting/temp/codex-marketplace-20261210T120846Z-1/`.
Each `planN.txt` is the supplied packet; `planN.json` contains the result and session ID.
The packets supply the brief, plan and relevant source/test context; the second
rechecks the four prior findings and material errors introduced by their corrections.

## Baseline and signed plan

Source baseline: `eae26a73500ffdcd563cbecbcd3269524acb9118`.
Reviewed plan commit: `2f4e2f1cb0bd1a4cca32cb5fbefa46bd3c1e4660`.
The record writer independently checked both signatures (`%G?` = `G`), the plan
commit's sole parent (the baseline), its sole changed path
(`docs/supporting/codex-d0003-phase-3/plan.md`), and local `main` at that plan commit.
Current and committed `docs/deliverables.md` both have SHA-256
`dc30e826e610aa04f642061c526934168e563a8ef7a01f5d79f8d168f7631b83`.
Current and committed companion plan both have SHA-256
`a2d6673c5ea4367fe9165b072e6eabea02692eb2c72f30e8955624933c6fc0fd`.
These are record-time checks, before implementation verification.

## Plan review findings and corrections

Lap 1 returned **ready with edits**, with four **MINOR** findings. All four were
corrected in the signed plan; lap 2 returned **ready**, explicitly marking each
**RESOLVED** and reporting no new findings.

| Finding | Correction confirmed by lap 2 |
| --- | --- |
| 1. Setup lacked an observable distinction between stable checkout roots and removable installed roots. | `### Project files after update` gives child-common-first precedence: a valid `common/` child means bundle/install with symbolic tokens and current-skill lookup; only a missing child plus valid sibling `../common` permits absolute checkout roots. Neither layout means stop. `### Evidence sequence` step 5 tests both branches, precedence and stop. |
| 2. Missing-identity fixtures could inherit environment values or Git's host-derived identity. | `### Evidence sequence` step 2 isolates global/system config, removes `EMAIL`, `GIT_AUTHOR_*` and `GIT_COMMITTER_*`, and sets `user.useConfigOnly=true` with no name/email in that destination. Failure becomes independent of the host. |
| 3. Destination rejection could contradict the documented bare destination inside the ignored worktree folder. | `### Package and discovery decisions` item 5 rejects the source top-level and paths equal to or inside source Git/common directories, while allowing an independent bare destination in an ignored worktree folder. `### Evidence sequence` step 3 tests acceptance and unchanged source refs. |
| 4. Bare icon paths could be ignored by the manifest loader. | `### Package and discovery decisions` item 4 uses `./assets/amc.png` for both `logo` and `composerIcon`. `### Evidence sequence` step 3 pins both exact literals and their resolution to the same mode-`100644` package-tree blob. |

The first lap reviewed the proposed plan broadly. The second reviewed the complete
corrected plan against those findings and checked whether the edits introduced further errors; it was not
an implementation review. Final plan-review verdict: **ready**.

## Plan packet provenance

SHA-256 values below were computed from the actual evidence files; session IDs
were read from their result JSON.

| Lap | Session ID | Input SHA-256 | Result SHA-256 |
| --- | --- | --- | --- |
| 1 | `aa4d8918-b617-45eb-a521-8039dcf69835` | `f5fd98bf053ac824a1a7fab544e8df7dbf73f361a865f2d053256a444d7aa0a3` | `619891975b58afa69befccd3f22184700f83457a86d57b9c92f54767482c83c8` |
| 2 | `c709f79d-ff8c-4540-a065-a2efc866bdd1` | `13cc4aad6a468cc57176ed3400da4b528ea01dc07e5393e70aa6c8afe06ed9b3` | `12140269d4abd868ea4b0e1cd53c86fa0a15917e014eaa4912847bea6e9a5cba` |

## Initial implementation and local checks

Evidence remains under the root in `## Authority and reviewer`;
`impl1-evidence.txt` summarizes the initial submission. Signed product candidate:
`951b38005f911fa3be7f61aadd9df7d7b10c64cf`. The record writer independently
verified its good signature (`G`), sole parent (the signed plan), and scoped diff
SHA-256 `d1cd5f0d3eb42d9f9923b428494d39702c0ec8075432c44fa3a631c64bb28acd`.
The submission covers nine product paths; the existing local marketplace catalog
is unchanged. Earlier baseline/main checks above remain point-in-time observations.

`red.log` records 10 tests before product edits: 9 failures and 1 error, including
roots subtests, with missing builder/metadata, discovery and root instructions;
the nested-only negative control already passed. `feature-green.log` records all
10 passing. Three additional cases first failed in `edges-red.log`, then passed
in `edges-green.log`: a bare-repository subdirectory, symbolic package branch and
invalid signing setting must be rejected. These are retained before/after results.

| Initial submitted check | Observed result |
| --- | --- |
| Approved brief, `brief.log` | 21 tests, 6.800s, OK |
| Full Codex, `codex-suite.log` | 359 tests, 167.419s, OK |
| Common, `common.log` | 154 tests, OK |
| Claude, `claude.log` | 96 tests, OK |
| Tools, `tools-host.log` | 39 tests, OK |
| Claude plugin validator, `validate-host.log` | Validation passed |
| Backlog, `backlog.log` | 91 entries, 0 errors |
| Leak check, `leak.log` | 0 hits; runtime names read |

The retained submission summary reports passing staged `git diff --check`. Tools and the Claude
validator initially could not start the validation check under the sandbox;
the approved host retry passed. Those start failures are not suite failures.

## Offline signed-source rehearsal

`rehearsal1.log` records packaging the actual signed initial product commit into
a separate disposable bare destination using normal signing. The resulting package
commit was `b1dd64b8341f1e513bb03fda4d222979ae94c27d`, signature `G`, tree
`87ee0936eec6642eacf3b97d4ac0af49b9c81a99`, with 100 payload files. Rehearsal
verification checked marker/file hashes, modes, matching local/installed identity
(`98b0e24028a4892faa603f49e7e255b463a6db601110e09cf337aa7c4ab99df7`),
installed imports and exported host CLI. An identical rerun retained the tip;
source and unrelated refs remained identical (snapshot SHA-256
`24efab4614e5919fa1d725b9f009d101d00f118ddcb43c1a030c6e2001e2bf26`).
The printed owner push command was an instruction, not an executed publication.

## Static checker finding G1-1

The local static checker identified **BLOCKING G1-1**: destination validation
accepted symlinked loose-object fanout directories. The targeted validation-only
fixture in `g1-red.log` failed before correction (1 test, 1 failure); the same
fixture in `g1-green.log` passed against the candidate/staged fix (1 test, OK).
This records local before/after correction evidence. The initial product's broad
suite and rehearsal results above do not establish full verification of this fix.
The later correction and external review are recorded below; these targeted
results alone did not establish final readiness.

## Initial implementation evidence digests

SHA-256 values were independently computed from the retained files.

| Evidence file | SHA-256 |
| --- | --- |
| `red.log` | `588e1c63ab2751986abdac275dbb116d92df45e4f776da232216f6c3075da86e` |
| `feature-green.log` | `41100a2fa02c7335e70f06b3f06c7af83b163aad0162cc1b4446e039933243b1` |
| `edges-red.log` | `187e9869d3d497a6c51a9190df09215a57160cda0a06169c3fbff7745f74ec8e` |
| `edges-green.log` | `93c2c481a293be642771b77096bf2b009597b5a7df68b02eb4bdaa0c4ceb449c` |
| `brief.log` | `fdac9741a7900e51c5d8201053b40c7e919ce86f9f5925ca2dc8e3e92b8d03a9` |
| `codex-suite.log` | `2acc0b294291f1e226d2a66b4840609b1bccc0d76b85fae288651dd94b758a6b` |
| `common.log` | `05700be8782e707efa7163d2c96f73366c0cd1f90864765ac95efe6fd2025720` |
| `claude.log` | `90eab28da87367d707bc91a873924ccf4b43bcf754054996385fbd8bdfdafa19` |
| `tools-host.log` | `5150f92f336b3963c8c2ca2c8d2971e1635adfef1b0ff126e122475649b1d3f9` |
| `validate-host.log` | `d25ca6c2d7f84808d4b0c7349d618ca8cb7cddafabc7c0c891d379ba4396f406` |
| `backlog.log` | `76b4f6ec09b71557e75f6de7976de64bfef625254bb0669728bbb83549a6cce0` |
| `leak.log` | `98edc37f0b64645c95a3d1da6d19e6f99a61a28fdb1b8594cbb40b9a221ba67b` |
| `rehearsal1.log` | `fbeaa584405523031c532e29bcdfa15a06d42ee500d2d44b04e61b7e6466948e` |
| `g1-red.log` | `0c87f305f1e5e50143d29e8ac8b9f8d76163e8192ddaebd120115c5f9e12eb28` |
| `g1-green.log` | `708feba68f2d954bffaf77ffd887b10b9a9b074c696163446c774053bf176a32` |
| `impl1-evidence.txt` | `b209f795a5ca05acbdcb1658af38c78286ce4f04d7bea18b8d4f9b8a213ea712` |

## Implementation lap 1 and correction

External lap 1 returned **ready with edits**, with four **MINOR** findings
(`impl1.json` → `structured_output`), session
`c63a7d87-59fe-4fed-8b98-d227e67a0bfd`. It used the authorized fresh, logged-in,
tool-free reviewer route. Input `impl1.txt` SHA-256:
`76d3eec71362eff4e3e8ca5f808380763ea8c9cf0de289145392a7128e13f4d8`;
result `impl1.json` SHA-256:
`183d79b4356dd485cbb380f510a6cac9b313002a55ad26adc3092e69acdb9fe9`.

| Finding | Local correction, subsequently resolved by external lap 2 |
| --- | --- |
| L1-1. Absolute substitution in source-checkout setup could rewrite lookup prose into contradictory guidance. | Host and template now restrict substitution to command lines and retain literal lookup prose; wording pinned by roots tests. |
| L1-2. A `/home/` check did not cover other absolute roots or lost status-command tokens. | Tests pin the exact symbolic invocation and reject `/` or `~/` roots with regex checks; mutations cover lost tokens and permitted relative examples. |
| L1-3. Linked-worktree tests did not separately exercise a bare common directory. | Added CLI invocation from a bare fixture's linked worktree, rejecting both its common directory and an independently bare descendant, with unchanged refs and no traceback. Existing guard retained. |
| L1-4. Actual Codex loading of portable metadata and catalog remained unverified. | Exercised both local and real-catalog routes using CLI 0.175.0, disposable state and file-only transport, as below. |

`l1-before.log` records 4 tests with 2 failures; `l1-after.log` records 5 passing.
`impl2-evidence.txt` records the local checker recheck **PASS**, closing G1-1 and
L1-1 through L1-4 locally. External lap 2's separate verdict follows below.

Signed correction `9b7ae59782e8b8689d07cbdaaa2b01b5b28dadcb` has the initial
product as sole parent and signature `G`, independently checked by the record writer.
The retained correction summary reports complete product diff SHA-256
`3d4871e8f692758aedbcb28f48aa468ced7f00f66b06aa46b51728db03c458e8`.
Final exact brief: **25 tests, 6.936s, OK** (`brief-final.log`); full Codex:
**363 tests, 168.360s, OK** (`codex-final.log`). Final common/Claude/tools logs
record **154/96/39 passing**; `backlog-final.log` reports 91 entries/0 errors,
`validate-final.log` passes, and the correction summary reports clean whitespace
and leak check 0 hits.

## Final-source rehearsal and offline Codex installs

`rehearsal-final.log` packages that signed correction into disposable bare history:
package commit `d094431ad82a651050b8163400455d9cd82065e7`, signature `G`, tree
`893cde231e71ad426ab4cba56f19a934fc635c1c`. Its 100 files have portable identity
`a17228b5732b366b3ed085628ad9798ec239f625edae6190a8b50d80b1a1340b`.
Marker/file hashes, modes, exported host CLI, imports, local/installed identity and
identical rerun were verified. Source/unrelated ref snapshot remained unchanged,
SHA-256 `70ed90fb1494db974a75c7725fb50ac9c13094d23e457b3b4eaa37b9ed978a2d`.

Actual CLI commands were `codex --version`,
`codex plugin marketplace add <local-fixture> --json`,
`codex plugin add amc@<fixture-marketplace> --json`, and
`codex plugin list --json`. Each route used a separate temporary `CODEX_HOME`
and `GIT_ALLOW_PROTOCOL=file`, without credentials or network. The local route
used `amc-smoke` with `source.local` path `./plugins/amc` to the exported package.
The catalog route used the real root catalog byte-for-byte, marketplace
`amc-codex`, with a per-process exact Git URL `insteadOf` rewrite to the temporary
repository carrying `codex-package`. The rewrite was limited to this local test.
Both routes returned 0 for marketplace add/install/list and reported installed,
enabled `amc` version `0.2.0`, with the same final 100-file identity above and
verified packaged icon/manifest. Temporary PATH helper aliases were unavailable;
the validation commands succeeded. Logs: `loader-local-final.log` and
`loader-catalog-final.log`. Real installation/configuration and distribution refs
were untouched; this is offline loader evidence, not public-install evidence.

Necessary new evidence SHA-256 values: `impl2-evidence.txt`
`f201a87cf058364e1da465ebd741843d5d2981c7e3ecea3587ffcab27c4ab383`;
`brief-final.log` `2792c14a3e53497a85a453a1b04b1302400c272fc6f1171733e244883298d43f`;
`codex-final.log` `cabaf59c435f9902c021454ef48a51c51cb3f23914e6b0b31a5e551db87c867f`;
`rehearsal-final.log` `59a994102224ec4e492f20c1867300b1a79b3509d0f0c8549c746d00a9ea56f3`;
`loader-local-final.log` `a7c43d9ee16db2df0dd66e3b783ef3895846b30202831b62e4f58835fcaa4c27`;
`loader-catalog-final.log` `3b716025a8c561c41e2be0b6bc1a96dcfa6e9b365db9346bd6d84d8e93839eac`.

## Final review and integration

External implementation lap 2 returned **ready**, all four prior findings
**RESOLVED**, zero new findings (`impl2.json` → `structured_output`), session
`1ccb607b-8100-41bb-9dc0-c36c53f3ffa4`. It confirmed command-only root substitution,
preserved literal lookup prose, mutation-tested symbolic status/root assertions,
bare-common-directory isolation from a linked worktree, and both actual offline
Codex loader routes. The result confirms `claude-opus-5-5` in `modelUsage`; this
used the same authorized fresh, logged-in, tool-free review route. Input
`impl2.txt` SHA-256 is
`89a05abd19c6a7e7021870737de3e27eecb99d061396385bc51d841cad8d3392`;
result SHA-256 is
`55e2758415fd7eb9df3b9bdd4dfe6d1e6413d20bdee264d16301c570401ed4c6`.
Both digests and the structured verdict were independently read by the record writer.

The reviewed correction was fast-forward integrated to local `main` at
`9b7ae59782e8b8689d07cbdaaa2b01b5b28dadcb`. Record-time checks independently
confirmed `HEAD` and `main` at that signed correction, only this untracked record
remaining, and the root marketplace's committed/on-disk blob both
`146d76a9a294dc91eb89d26e83b8875cde284077`. The integration report confirms the
remote-ref snapshot hash stayed unchanged. Final gate evidence is the external
**ready** verdict, local checker **PASS**, final exact brief **25 passing** and
full Codex **363 passing**, plus **154/96/39** common/Claude/tools passing and
the backlog, validator and leak results above. This completes the companion's
reviewed local implementation; it does not publish the package.
After the fast-forward, the brief's test field was decoded at the repository root
and executed verbatim on `main`: all 25 tests passed in 6.612s (`brief-main.log`);
the clean temporary build worktree and merged work branch were removed.

## Maintainer wording and remaining boundaries

Proposed root README wording: once published, add the remote marketplace with
`codex plugin marketplace add chironmind/agents-of-mass-construction`, then install
with `codex plugin add amc@amc-codex`; link `codex/README.md` for local-clone setup.
Proposed root AGENTS wording: at release, initialize/configure a persistent isolated
bare destination under `codex/.package/`, then run
`python3 codex/scripts/amc_package_release.py --from <released-commit> --destination codex/.package/release.git`.
Commit version metadata before packaging; preserve destination history between
releases and prepare any existing published history there first. The builder does
not fetch, push or tag; the owner publishes `codex-package` from that destination.
These are proposals for the maintainer, not root-file edits. No charter amendment
is needed.

Public installation, directory acceptance, release checkout refresh and publication
remain separate owner actions. The root README/AGENTS proposals above remain for
the maintainer. No push, directory submission or real installation change was made.
