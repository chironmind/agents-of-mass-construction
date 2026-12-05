---
type: supporting
summary: Exact attributed current contract and unchanged Claude boundary excerpts for the RC plan review.
---


SOURCE docs/supporting/codex-usage-feedback/contracts.md
revision 840d0db67e3fc1ffa1b260c85610d6bf4004a2d4; original SHA256 b3e0527c839577f443b11c7ee2e122e23e1811b683476a7a839f458b4f74ec77; lines 212-326

## C3 — Review admission

New host setting `review_budget` is a closed object: profile version, reviewer model,
context window, visible-input budget, output reserve, host reserve, safety margin and
count mode. Validate positive integers and total <= context window. Shipped defaults
contain candidate profile parameters, not a claim that a CLI version is qualified.
Qualification receipts bind actual CLI version, model, profile hash, package identity,
counter method and execution evidence. Changing any binding requires requalification.
Counts never alter review subject, provider, required evidence or review-lap accounting.

Prefer a supported exact counter from the already-authorized CLI route if P0 establishes
one. Treat API-only token counting as unavailable without separate authorization. Count
the serialized visible prompt and schema, reserve hidden host/tool context and output,
and retain method/version/input digest in the attempt. Provider counts remain authoritative.

Fallback profile for P0 qualification: estimate one token per UTF-8 byte for the full
visible prompt plus schema; reserve 128,000 output tokens, 100,000 host tokens and
100,000 safety tokens. Candidate visible budget is window minus those reserves: 672,000
estimated tokens/bytes for the recorded 1,000,000-token window. This admits the successful
361,671-byte planning packet while rejecting the original 2,329,382-byte overflow packet.
Use this candidate only with a verified context window >= 1,000,000 tokens.
These are deliberately conservative estimates, not a tokenizer theorem or guaranteed fit.
The effective visible budget is window-output-host-safety; there is no extra 200,000 cap.
P0 records successful-packet sizes alongside that arithmetic. Smaller/unknown
windows need a reviewed qualified profile; do not assume all Claude models have 1M context.
P0 compares estimates with actual synthetic request usage, including high-entropy text,
and records the qualified version. A measured underestimate blocks this fallback.

Runtime requalification is part of `amc_preflight.py --review-budget --root PROJECT`.
When a binding changes, preflight runs the same finite synthetic qualification set via
the already-authorized CLI route, subject to the usage gate. This bootstrap uses fixed
tiny inputs (each <=8 KiB), no project data and no normal review admission recursion.
It measures native input usage including cache counters without double-counting, retains
the baseline host/schema overhead and verifies the configured reserves and model window.
Actual window evidence must be present; an unknown window does not pass. Commit a safe
execution record and receipt referencing the private probe streams; success resumes the
original unfinished lap with its subject/findings/budget unchanged. Failure checkpoints
with `Review profile unqualified` and that exact preflight resume command. A normal CLI
upgrade therefore needs a new receipt, not a new AMC release. Do not retry indefinitely.

Before P2 lands, admission must pass representative baseline spec, plan,
brief-set and code packets built from synthetic fixtures using the old assembler.
Compare recorded real packet sizes/shapes locally; do not upload live-project
contents for this test. Prove safe admission of routine previously successful
packets under a qualified route, including an in-flight subject. Historical
success does not override verified context limits or configured reserves. Classify
the recorded near-window project-p retries and original overflow as unsafe for
unsplit dispatch under the retained reserves, and demonstrate their preserved
in-flight partition path using synthetic evidence. Such a refusal must retain the
original subject, completed laps, findings and exact resume information. It consumes
no completed lap. Before dispatching a split, require the existing explicit parent,
child, cross-part and finding-ownership declaration and its owner approval; total
allocations cannot exceed the parent's remaining budget without explicit added-lap
authority. The compatibility gate fails if routine safe packets regress, required
unique evidence is lost, a subject silently restarts, or the preserved partition
path cannot be demonstrated. Provider-specific qualification remains mandatory;
there is no automatic cap increase or reserve reduction.

If neither counter nor fallback is qualified, stop before review with a specific
unsupported-profile diagnostic. Do not weaken the profile automatically. Even admitted
requests can hit provider limits; retain the exact failure and require new preparation
before retry. Feedback from real usage may motivate a reviewed profile change.

All resource guards still apply. Admission includes instructions/schema/line numbers,
not only evidence files. Refusal reports method, totals, budget, largest contributors,
and required reduction. No completed lap/false reviewer verdict is recorded. Deduplication
stores one full canonical text plus aliases; omitted unique evidence cannot be replaced
by a hash or reference that the tool-free reviewer cannot open. The preplanned subjects
and their timing/budgets are in `review-subjects.md`. A later split requires a recorded
user decision naming parent, children, each starting lap, allocated remaining quota and
every carried finding ID's single owning child. Resolved/accepted history is preserved.
Children plus their cross-part subject share the parent's remaining completed-lap budget;
their allocations cannot sum above it without explicit additional-lap authorization.
Cross-part review is a RULE-12 `change` for code, `document` for document splits and
`brief set` for brief-set splits, with its allocation recorded before dispatch. It checks integration
of the parts and cannot erase another child's open finding. Invalid or exhausted
allocations block dispatch; regression tests cover split after lap 2 and no orphaned IDs.
P2 adds a shared committed split declaration linked to the user decision: parent subject,
completed parent laps, each child/cross-part subject type, starting lap, allocated quota
and owned finding IDs. Common admission and `cmd_review` validate it before dispatch or
recording; the Codex wrapper still calls the common command. Both editions use that check.
`_reviews` reports last effective lap = starting_lap + completed_child_laps - 1, alongside
completed_child_laps, allocation, child_remaining and shared_parent_remaining; an unstarted
child has no last lap. Unsplit legacy subjects keep their existing output. Counting
completed siblings consumes the shared parent budget even if a local filename starts at
lap 3. The shared stage procedure uses these budget fields, never directory length alone.
A declared parent reports `status: split`, shared_parent_remaining, all child/cross-part
statuses and a derived aggregate_verdict plus gate_complete. Preserve its historical
laps/verdict unchanged as history, not as the current stage gate. Required child and
cross-part reviews must each finish under RULE-12: every finding settled and no follow-up
due. Settled means reviewer-resolved, explicitly accepted, or fixed with passing required
checks after the child's quota or shared remainder is exhausted. A blocking finding uses
that last path only after the user's recorded apply-fix choice. A checked fix while both
budgets permit another lap still requires that lap; checker success cannot replace it.
For each exhausted-budget fix, child and parent status report its ID, fix commit, check
evidence and `not re-reviewed: lap limit reached`; retain that disclosure in the outcome
and any approval question. Do not label such a fix reviewer-resolved or accepted, alter
the reviewer's verdict, or waive any still-required child/cross-part review. An explicitly
authorized extra lap makes its follow-up due again until completed. Only when every
required review has finished is gate_complete true and aggregate_verdict ready; accepted
findings retain their decisions and original reviewer verdicts. Missing,
unstarted, blocked or follow-up-due reviews keep gate_complete false and aggregate_verdict
not ready; otherwise unaccepted minor findings yield ready with edits and a false gate.
The stage gate consumes this aggregate, including cross-part completion; it cannot pass
on one ready child or remain blocked solely by the parent's pre-split verdict. Once a
split is declared, common admission and `cmd_review` refuse any new parent lap at both
dispatch and recording, so only declared allocations consume the shared remainder.
Common tests cover brief-set splitting after lap 2, correct child/parent status, an
unstarted cross-part review, aggregate completion after all required reviews settle,
accepted findings/follow-up rules, direct-parent dispatch/record refusal and refusal
beyond either the child quota or shared remainder. Exhausted-quota/shared-remainder cases
complete after checked minor fixes (or blocking fixes with the recorded apply-fix choice),
report not-re-reviewed coverage and preserve verdicts; missing checks/decisions or required
cross-part reviews still block, and a newly authorized follow-up must complete.



SOURCE claude/reference/host-claude.md
revision 840d0db67e3fc1ffa1b260c85610d6bf4004a2d4; original SHA256 be9301dcfe111cec554502169bb777da07391bf245ea12b36fdd77a86399867a; lines 43-55

## Review lap (RULE-3, RULE-12, RULE-17)

- Preflight: `codex --version` and `codex login status`; both must succeed.
- A lap, with the filled prompt in `$P`, from `<dir>` (the project root, or the brief's
  worktree for a change):
  `codex exec --json -s read-only -C <dir> --output-schema <common-root>/schemas/review.schema.json -o "$P.json" - < "$P" > "$P.events"`
  The reply is `$P.json`. The Codex session id is the output of
  `head -1 "$P.events" | python3 -c 'import json,sys; print(json.load(sys.stdin)["thread_id"])'`.
  Then the lap's metadata: `<check> codex-meta --session <id> --out "$P.meta.json"`, which
  reads the model and effort the lap ran with from Codex's session file (RULE-31); on `FAIL`,
  ask the user (a blocker) with that line. This host keeps no other lap records.
- A preflight result is never reused: it runs at the start of every run.



SOURCE claude/scripts/amc_host.py
revision 840d0db67e3fc1ffa1b260c85610d6bf4004a2d4; original SHA256 2d4c0455661b5158c1be5f8378015cecd830738824e25f1ceaa8916985cbe6c6; lines 523-554

def codex_lap_meta(sessions, session_id):
    """The model and effort a Codex lap actually ran with, from its session file: the first
    `turn_context` records them (checked 2026-11-06, Codex CLI 0.166.0). Never guessed."""
    if not re.fullmatch(r"[0-9a-f-]{8,}", session_id or ""):
        raise CheckError(f"--session must be a Codex thread id, got {session_id!r}")
    files = sorted(Path(sessions).rglob(f"rollout-*-{session_id}.jsonl"))
    if not files:
        raise CheckError(f"no Codex session file for {session_id} under {sessions}")
    meta = {"provider": "codex", "session_id": session_id}
    for d in _json_lines(files[-1]):
        payload = d.get("payload") if isinstance(d.get("payload"), dict) else {}
        if d.get("type") == "session_meta" and isinstance(payload.get("cli_version"), str):
            meta.setdefault("cli_version", payload["cli_version"])
        if d.get("type") == "turn_context":
            for key in ("model", "effort"):
                if isinstance(payload.get(key), str) and payload[key]:
                    meta.setdefault(key, payload[key])
        if "model" in meta and "effort" in meta and "cli_version" in meta:
            break
    missing = [k for k in ("model", "effort") if k not in meta]
    if missing:
        raise CheckError(f"{files[-1]}: the session file records no {' or '.join(missing)}")
    return meta


def cmd_codex_meta(args):
    meta = codex_lap_meta(_usage_paths(args)["codex_sessions"], args.session)
    Path(args.out).write_text(json.dumps(meta, indent=1) + "\n")
    print(args.out)
    return []


