---
type: handoff
summary: Actual committed RC2 child evidence preparation using the adopted inventory and existing lossless assembler. No new review, authority or product change.
---

# Actual RC2 review packets

`prepare.py` is an unbound work helper. The existing `rc2-code/measure_rc2.py` is a
pre-code estimator: it deliberately creates allowance placeholders and refuses new
product files that already exist. Do not use it to prepare the actual review.

The helper reuses its quote/interface functions, the existing `select_sources.py`,
the adopted `required_inputs`, `findings_extract`, `bind` and `assemble` functions,
and its serialized-request projection. It never calls the estimator's placeholder
builder. Bound mechanism files, authority, route and allocations remain unchanged.

`prepare` reads source and evidence from one explicit committed revision. It
generates only the adopted child's exact generated inputs and a preparation record.
It never copies planning padding, manufactures check outcomes or qualifies a
reviewer. It refuses different existing prepared inputs, existing admission or
attempt records, unresolved selection roots, an oversized selection, and missing
or stale mandatory evidence. It reads the existing lap allocation without writing
a ledger or admission. Root still applies the adopted review sequence.

After root signs the generated files, `measure` verifies the same product trees,
recomputes every generated input from its recorded source revision, compares all
committed bytes and uses `split.assemble` to obtain the exact dispatch packet. It
also compares the existing sizing assembler's packet byte for byte with that packet.
The packet and measurement stay in ignored scratch under
`docs/supporting/codex-usage-feedback/dump/rc2-resumption-2026-11-15/review-preparation/`.
The projection retains the existing context assumptions and reports its risk; it
does not replace the real request guard or the native usage/qualification gates.

Local preparation checks: syntax passed; the missing-receipt preparation command
stopped without output files. An in-memory source-generation smoke at `72201619`
matched transport's exact 15 fixed + 9 generated inputs, with a 4,788-byte host
surface and the host child's 15,360-byte transport selection. This smoke made no
packet and did not claim qualification or exercise dispatch. The post-qualification
prepare/sign/measure sequence below remains necessary.

## Prerequisites after native qualification

Root must inspect and sign the actual `rc2-native-qualification.json`, its evidence,
and any permitted Claude-authored verified-facts update in `claude/AGENTS.md`.
All N1–N7 must PASS at the candidate's current bound sources. The receipt currently
does not exist at `72201619`: the helper's attempted preparation stopped before
writing any child inputs, as intended.

The raw receipt has no previously prescribed JSON schema. Its format boundary is
isolated in `qualification()`. It directly understands `status: PASS`, a `cases`
mapping with N1–N7 each `PASS` or an object with `status: PASS`, and `source_files`
mapping repository paths to SHA-256 strings. The source map must include both
transport modules, `claude/scripts/amc_host.py` and the common review schema;
every additional supplied source binding is checked too.

If the real receipt uses another shape, **do not rewrite it**. After inspecting its
actual results and source binding, root may commit a small normalization record,
for example `review-preparation/native-qualification-verification.json`. It must
contain those verified `status`, `cases` and `source_files` fields, plus `receipt`
with exactly the raw record's `path` and `sha256`. Pass its path using
`--qualification-verification`. This record is root's evidence verification, not a
replacement receipt, new qualification or waiver. Missing or ambiguous evidence
must remain a stop.

The default checks are the real committed `implementation-validation.json` from
the signed candidate: its command outcomes, nonzero suite counts and
`product_files` hashes. Each child requires matching hashes for every product file
it receives or uses for a surface. Transport and host do not consume AGENTS.md;
docs does. If qualification updates AGENTS.md, root must provide a refreshed real
check record for the docs child, recording any justified check reuse and the
verified final documentation bytes. The helper does not relabel stale evidence.
`--checks` can name that committed record. No tests run in the preparer.

## Transport L1 only: next commands

First sign the completed qualification evidence, any Claude AGENTS.md change, and
this helper/handoff through the normal root commit process. Then, from the repo root:

```sh
python3 -I -B docs/supporting/claude-reviewer-continuity/resumption-2026-11-15/review-preparation/prepare.py prepare --child transport --lap 1 --revision HEAD
```

If normalization was needed, add this argument to that same command:

```text
--qualification-verification docs/supporting/claude-reviewer-continuity/resumption-2026-11-15/review-preparation/native-qualification-verification.json
```

Inspect the generated files and sign precisely those inputs and their preparation
record. The record binds the source commit and all input hashes; adding this
documentation-only commit must leave the product trees unchanged.

```sh
git add -- docs/supporting/claude-reviewer-continuity/reviews/rc2-code-transport-lap-1/inputs docs/supporting/claude-reviewer-continuity/resumption-2026-11-15/review-preparation/transport-lap-1.json
git commit -S -m "RC2 step 9: prepare transport L1 actual evidence (docs/supporting/claude-reviewer-continuity/astra-model-amendment/lap-7/candidate.md)"
python3 -I -B docs/supporting/claude-reviewer-continuity/resumption-2026-11-15/review-preparation/prepare.py measure --child transport --lap 1 --revision HEAD
```

Only after that measurement fits and the ordinary qualification, independence,
usage and sequence gates are satisfied, root dispatches the already allocated lap:

```sh
python3 -I -B docs/supporting/claude-reviewer-continuity/resumption-2026-11-15/rc2-code/rc2_code_review.py dispatch --child transport --lap 1 --revision HEAD
```

Supply the controller's existing `--forbid` option for any author/orchestrator
Codex session not already in its discovered forbidden-session list. The frozen
work producer remains **gpt-6.1-sol / xhigh**, with **588,000 request bytes + 12,000
reserve = 600,000**, normal usage and **five total laps (transport 2, host 2, docs 1)**.
The product's separate Astra qualification profile is unchanged.

Do not dispatch host or docs in parallel with this first transport lap. The helper
supports their exact input inventories when the adopted sequence reaches them.
Host owns cross-part review; docs runs once at the frozen final candidate after
both code children are effectively ready there. A second child lap also requires
real committed author responses via `--responses`; its earlier findings extract
is recomputed from the actual committed ledger/reply/record. No lap is added or reset.

No helper invocation sends a review, changes an allowance/adoption, writes product
files, writes ledger/admission records or commits. The controller retains all those
existing dispatch checks. This preparation is not another plan or sizing-review cycle.
