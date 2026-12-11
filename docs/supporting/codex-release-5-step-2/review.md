---
type: supporting
summary: Independent review of the Codex marketplace wording and its regression test for release 5 step 2.
---

# Release 5 step 2 review

The maintainer requested “Read `docs/supporting/release-5/codex-session-1.md` and do what it says” and answered “Yes” when asked whether to send the scoped plan, passages, test, implementation diff and check results to the logged-in Claude Code reviewer. Each lap used a fresh tool-free process outside the repository, model `claude-opus-5-5`, effort `xhigh`, an empty MCP configuration and the common review schema.

## Plan review

1. **Ready with edits.** Claude asked for the exact handback commands, the renamed test and its order relative to the text edits, and a reproducible search for equivalent publication conditions. The plan lists the commands and the remote-check exception, runs both negative assertions before editing the original passages, and names the two searches and the scope report.
2. **Ready with edits.** All three earlier findings were resolved. Claude asked for the temp command as written in the session prompt and an explicit inventory of handback contents. The plan now uses the host-free checker invocation with the release label. It requires the before-and-after test and text lines, every commit, each lap's verdict and disposition, and the omissions and faults report.
3. **Ready with edits.** Both earlier findings were resolved. Claude asked which commit the handback outputs describe. The plan distinguishes the initial transcript, the clean commit before the handback, the staged final-tree preview and verification after the handback commit.
4. **Ready.** Claude marked the final finding resolved and raised none.

## Implementation review

1. **Ready with edits.** Claude accepted the product changes and requested proof of the signed commits and their backlog trailers. The second packet supplied the full IDs, Git signature results, subjects and trailers for the plan and product. The handback includes the same check through the review-record commit. The session repeats it after committing the handback.
2. **Ready.** Claude marked the evidence finding resolved, with no further findings.

## Review packets

Requests, replies and check logs are in `docs/supporting/temp/release-5-20261211T062932Z-1/`. The final product check on `4357ef9` reported `Ran 373 tests in 176.333s` and `OK`.

| Lap | Claude session | Request SHA-256 | Reply SHA-256 | Verdict |
| --- | --- | --- | --- | --- |
| plan1 | `1e13d518-3d36-4c57-9041-4fba83328aa6` | `7465a1a6b2f2998545d025f0dfe798a4fef733be34abc008a68e452b119a2747` | `27eb56ebecb7494c36b9ec84f5daa864777251da3caa149b924aaa4d83c32622` | ready with edits |
| plan2 | `89d3a772-5ad8-441b-b1fb-5793dc8c8b66` | `469be4e041193286404a43019a0ad1780ef164d439c8f55a417a78be5961bd22` | `0bb0d2b6f4b81215362081a5f446664f596f4cb168ed788251712afe23adebb8` | ready with edits |
| plan3 | `5f6df589-f263-4f90-b2de-a7ca9060a1d6` | `3c09481277fdc2f6572e6bb36062963225b7ecfcb7e0c07f2da7aa14a6b8751a` | `c589ea1d51b161d197beee8ecefcacc891dc29954658f61aa8761bbfbee4ec44` | ready with edits |
| plan4 | `aff9f4bb-2119-4440-8e63-c33cd89ffef3` | `418ce85a8bd7e1284e8b95827f10c43c9149847f2a07ec117793b5cfc43ac745` | `62139640e4c5bb1ba18c44024a6f884356ef2ac93949f222ca0aecd228393cbe` | ready |
| impl1 | `1683c068-e40d-4f3b-b294-ff99dc13fb93` | `e989196d74ba32678abc7ba18ab98dbb5a37ac841d0182585db3be50c3ab4b02` | `7f100d60a2593639c5872a3f1d2faa68c48018ab876b2a946e7c2834e874f533` | ready with edits |
| impl2 | `3b7aa0ac-47d5-45e5-99c6-eb939fe1fb12` | `273ab580737d7e07e2a093b17bd22ee7630456049be66de830f6993542a1999c` | `b060e05054bdf31b5ff24343420865c68bd7ce8baf613441f8c3d6f672a08e00` | ready |
