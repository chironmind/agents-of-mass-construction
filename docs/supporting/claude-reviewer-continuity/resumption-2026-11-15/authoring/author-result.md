I've prepared the rebased RC2 work mechanism and draft adoption material for you to inspect; nothing is adopted, committed or signed yet. The pre-code forecast passes, but transport L2 sits only 718 bytes above the HIGH threshold (lap 7 had 3,320), and my first forecast run failed. No model, reviewer or qualification call was made, and no product, common, codex, charter or Git file was edited.

**What changed** (all new files under `docs/supporting/claude-reviewer-continuity/resumption-2026-11-15/`; lap-7 and lap-4b originals and all review history are untouched):
- **Rebase:** `rc2-code/` is the successor to the lap-7 mechanism, pinned to `d10bf7bd`. The declaration changes only its pinned base and type label. The selection changes only its pinned revision, product trees, paths and two short labels. The product inventory, the Astra profile, N1–N7, the gpt-6.1-sol/xhigh route (588,000 + 12,000 = 600,000), normal usage and the 2+2+1 code laps are unchanged, with no reset.
- **Frozen producers:** the producers now load from the frozen `f885d693` copy. Every file is checked against `frozen-driver.json` before import. `mechanism.json` binds the live work files, the current readiness reader and the frozen producers as three separate groups. A producer loaded from anywhere else, or the live reader imported into the same process, is refused. Package identity is `4dbbee7b…`, which matches the committed receipt. The live package (`aaa07837…`) matches no receipt.
- **Settlement:** a lap now settles on effective readiness, read by the current `amc_check.py readiness` in its own process, at HEAD. Raw verdicts and finding IDs are reported alongside. A deferred MINOR finding settles without another lap; a real blocker still blocks.
- **L6-1 recovery** is byte-identical. The controller only gains a new default adoption path and a `settle` mode.
- **Reviewer instructions:** the three drafts replace the old severity sentence with the adopted release-readiness rule. This changes reviewer prompts, so you may want to look at it.
- **Records:** `requirements-delta.diff` shows exactly nine wording replacements against lap 7. `rebase_inputs.py` rederives everything from the lap-7 originals and reproduces identical bytes.

**Outcomes:**
- **Tests:** 29 pass (`test_rc2.py`): 24 lap-7 tests adapted, plus 5 new cases for the changed behaviour.
- **Forecast:** PASS at `d10bf7bd`. Transport L2 is 579,282 bytes context-limited. The first run failed, 999 bytes inside HIGH: of the 4,296 bytes of growth, 1,747 came from the approved charter amendment and the rest from my own over-long successor text. I shortened only that text. No evidence, reserve, allowance or threshold changed.
- **Simulated adoption:** with the drafts committed as `adopted` in a scratch repo, the real `--mode adopted` gate passes. Using the actual decision and adoption sizes, transport L2 is 3,084 bytes above HIGH, and the product trees equal the pinned base.
- **Route check (read-only):** the frozen route resolves to receipt `codex-72fea0a2…` and the qualified profile, and usage settings match.

**Prepared for you:**
- `decision.draft.md` (`534613e2…`, 1,347 bytes) is attributed to your application of the existing approvals, not a new owner answer.
- `adoption.draft.json` (`63024ac0…`, status `draft`) has bindings computed against the final file names.

Full hashes are in `validation.json`; the handoff is in `result.md`.

**Next:**
1. Commit the decision unchanged as `decision.md` and the adoption as `adoption.json` with status `adopted`, then sign.
2. Run `measure_rc2.py --mode adopted --revision <adoption-commit>` plus the tests, and record `pre-code-validation.json`.
3. Launch RC2 product implementation.
4. Dispatch the code laps with `rc2_code_review.py dispatch --child transport --lap 1 …` and settle with `rc2_code_review.py settle --revision HEAD`.

**Limits:**
- Every test uses a stub app-server and stub `codex --version`. The first real dispatch will be the first time this sequence runs against the frozen package for real.
- These successor changes are not independently reviewed, because of your review stop; L6-1 remains locally checked only.
- Settlement must run at HEAD. Later-lap packets carry raw findings, so you'll need to state each finding's triage outcome in that lap's `responses.md`.
- Usage figures are planning values, not readings.
- HEAD moved to `a5ee65f6` while I worked. That commit only adds unrelated `codex-usage-feedback` records and touches no input.
- `launch_product_author.py` and `product-authoring/` appeared in this folder during the session; they aren't mine and I left them alone.
