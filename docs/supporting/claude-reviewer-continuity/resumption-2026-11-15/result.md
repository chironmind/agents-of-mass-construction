---
type: handoff
summary: RC2-code lap-7 work mechanism rebased onto d10bf7bd, with frozen qualified producers and effective-readiness settlement. 29 local tests pass. The draft forecast passes with a thin transport-L2 margin, and a simulated adopted gate passes. Adoption drafts await root. No native call.
status: prepared-for-root-adoption
---

# RC2 resumption preparation: result

The bound outcomes and hashes are in [validation.json](validation.json). No native model, reviewer or qualification call was made. No product, common, codex, charter or Git file was edited. Nothing was committed.

## What changed (all new, under this folder)

- `rc2-code/`: the successor to `sizing-amendment/lap-7`. The originals are untouched.
  - **`rc2_code_split.py`.** Loads the producers, the ledger and the common checker from the frozen `f885d693` package, after checking every file against `docs/supporting/review-readiness/frozen-driver.json`. It uses the rebased declaration. The logic is otherwise unchanged.
  - **`rc2_code_dispatch.py`.** `mechanism.json` now binds three groups separately:
    - the live work files;
    - the current readiness reader (`amc_check.py`, `amc_readiness.py`, `amc_review_policy.py`);
    - the frozen producers: source revision, proof, identity `4dbbee7b…`, and each module equal at `f885d693`, in the frozen copy and as loaded.

    `gate()` now settles on effective readiness. It runs `amc_check.py readiness` in its own process, at HEAD, and reports the raw and effective verdicts side by side. The native-chain, request, source, ledger and identity checks are unchanged.
  - **`rc2_code_review.py`.** The L6-1 recovery code is byte-identical. Only the default adoption path changed, plus a new `settle` mode.
  - **`measure_rc2.py` and `test_rc2.py`.** Adapted to the new paths. `test_rc2.py` adds five focused cases.
  - **Declaration and `selection.json`.** Lap 4b's declaration and lap 7's selection, rebased to the `d10bf7bd` trees. The three instruction drafts now carry the adopted severity rule.
  - **Proposal and records.** `candidate-proposal.md`, the regenerated `estimate.json`, `forecast.json`, `manifest.json` and `fix-map.json`, and `mechanism.json`.
- Also in this folder:
  - `rebase_inputs.py` rederives the rebased inputs from the lap-7 originals;
  - `amended-requirements.md` is the proposal's marked part;
  - `requirements-delta.diff` holds exactly nine replacements against lap 7.
- Adoption drafts: `decision.draft.md` (1,347 bytes) and `adoption.draft.json`. These are the orchestrator's application of existing approvals: the base-plan adoption, the owner's review stop and the readiness policy. They are not a new owner answer.
- Not mine: `launch_product_author.py` and `product-authoring/` appeared during this session.

## Outcomes

- **Tests.** `python3 -I -B -m unittest discover -s docs/supporting/claude-reviewer-continuity/resumption-2026-11-15/rc2-code -p test_rc2.py` ran 29 tests; all pass.
- **Forecast.** Draft mode at `d10bf7bd`: **PASS**, but thin. Transport L2 is 578,466 bytes, or 579,282 context-limited, which is only **718 bytes above HIGH**; lap 7 had 3,320. The first run **FAILED**, with transport L2 999 bytes inside HIGH. The charter added 1,747 bytes, and verbose text written for this resumption added the rest. Only that new text was shortened; no evidence, reserve or threshold changed.
- **Simulated adoption.** In a scratch repository, the drafts committed as `adopted` pass `measure_rc2.py --mode adopted`. With the actual decision and adoption sizes, transport L2 is 576,916 bytes, 3,084 above HIGH. The product trees equal the pinned base.
- **Route check (read-only).** The frozen identity resolves to the committed fixture receipt `codex-72fea0a2…` (gpt-6.1-sol/xhigh, codex-cli 0.167.2) and to the qualified profile. Usage settings match. The live package is `aaa07837…` and matches no receipt.

## Prepared adoption (hashes at handoff)

| File | sha256 |
|---|---|
| `adoption.draft.json` | `63024ac059ebce8eda4824f98f3a5413cede46143667e1688ed24a6e0d68235e` |
| `decision.draft.md` (commit as `decision.md`) | `534613e2c09b0c4642539a632aead51123b89b84b5757e0850b062fb1823ff8a` |
| `rc2-code/mechanism.json` | `2c148308e8a17bcde036f79397d0631a32964ab2b92344c0e057f92eee33f3ed` |
| `rc2-code/candidate-proposal.md` | `63a69d9c930b52f172001a6e5e373d8b91ac3c33fbeeae96806dfbac4803d5d5` |
| `rc2-code/selection.json` | `536fa7d77f29b9a5013a557836b678cdaa02c74a57165f3a9a1e17707d66b562` |
| `rc2-code/rc2-code-split-declaration.json` | `9ab0c80f60ac3ce29099e9a4d4375383665db0a4bedddf5e8621b0f19aa8f084` |
| `amended-requirements.md` | `081b61ff9d979008529d4b93699e78ee67e3ac345d533267c7764fad993fd349` |

## Next

1. **Root inspects and adopts.** Commit `decision.draft.md` unchanged as `decision.md`, and `adoption.draft.json` as `adoption.json` with `"status": "adopted"`. Commit them with the successor files and sign. If any bound byte changes, recompute its binding. The decision must stay within 2,000 bytes and the adoption within 3,000.
2. **Entry gate at the adoption commit.**
   - Run the test command above.
   - Run `python3 -I -B docs/supporting/claude-reviewer-continuity/resumption-2026-11-15/rc2-code/measure_rc2.py --mode adopted --revision <adoption-commit>`. It rewrites the four generated files in place.
   - Check that the product trees equal `d10bf7bd`.
   - Root records `pre-code-validation.json`.
3. **Product task.** RC2 product implementation in `claude/`, per root's product handoff.
4. **Then code laps**, starting with `python3 -I -B docs/supporting/claude-reviewer-continuity/resumption-2026-11-15/rc2-code/rc2_code_review.py dispatch --child transport --lap 1 --revision <candidate commit>`. Triage each lap under the readiness policy. Settle with `... rc2_code_review.py settle --revision HEAD`.

## Verification limits

- Every test uses a stub app-server, a stub `codex --version` and a stand-in reviewer directory. The frozen controller sequence has not yet run natively; the first real dispatch will be its first use.
- These successor changes are not independently reviewed, by owner stop. That includes the reviewer-prompt severity sentence and the settlement semantics. L6-1 remains locally checked, not independently re-reviewed.
- Settlement must run at HEAD, because the reader validates committed records there. A later-lap findings extract stays raw; the orchestrator states each standing disposition in that lap's `responses.md`, within its 15,000-byte cap.
- The usage figures are planning values, not readings.
- HEAD moved to `a5ee65f6` during this session. That commit only adds records under `codex-usage-feedback/resumption-2026-11-15/`, and the pin stays `d10bf7bd`.
