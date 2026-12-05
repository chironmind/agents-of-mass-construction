---
type: supporting
summary: RF1 shared/Codex fallback passes all suites, native qualification and independent RF-code lap 3; integration remains pending.
---

# RF1 implementation

The maintainer approved the reviewed plan and exact common/Codex authority wording.
The qualified work-record route and complete five-lap estimates preceded product edits.
RF1 is a separate change based on 0ad533e4; it does not review or approve P1.

The shared closed fallback setting defaults to usage-only. Provider selection is pure and
works in either direction: retain the preferred provider for admitted/unknown usage;
select the other configured provider only on a usage stop or explicit native quota error;
stop when disabled or both providers stop. A negative verdict, authentication failure,
invalid reply or overflow cannot trigger vendor shopping. Codex keeps its Claude binding
and adds a separate native Codex binding, qualified per source/model/effort/CLI.

Both routes record policy/usage/binding evidence, preserve explicit source hashes, and
reject known author/orchestrator sessions. Native Codex uses fresh unforked read-only
sessions, effective isolation checks, no exposed MCP tools or observed tool calls, complete
staged packets, native per-turn admission and a single final verdict. Normal usage is
checked before every turn. Every failed attempt retains its evidence. Requalification
is an explicit command after a source/CLI change; first use qualifies a missing profile.

Canonical subject lap/metadata pairs are the shared provider-neutral ledger, with legacy
Claude support. Dispatch locks serialize reviews. Missing/order-reset laps, unrecorded
completed results and still-running attempts block dispatch. Retries retain the same
pending subject/lap. Completed immutable record bytes are hashed while later normal
Outcome/User decision appendices remain permitted. Common recording checks continuity.

Testing exposed two boundary issues and both were repaired: temporary cwd can be inside
Git, so the native adapter uses the existing checked external reviewer directory; a
provider could emit output before its PID was durable, so the existing launcher now waits
on a local startup pipe until its PID is recorded. Killing the parent beforehand closes
the pipe and prevents provider execution. The existing killed-helper recovery test passes.
Native Claude rate windows are now retained from failed and preflight attempts too.

All three suites pass separately: common 80, Claude 69, Codex 179. Of those, 12 new Codex
contracts cover provider choices, quota-vs-verdict errors, shared legacy/mixed ledgers,
forged metadata/author-session rejection, source-profile invalidation, full Unicode
reconstruction, native counters, tools/context refusal and durable usage stops.
Exact files/hashes and log digests are in implementation-validation.json.

The work-record staged driver is being requalified in an explicitly outside-Git cwd;
its first large probe already demonstrated lossless transport, but did not check that
/tmp itself was outside Git. That limitation is retained, not retroactively upgraded.
The product adapter's own native qualification and RF-code review are still pending.
Claude's RF2 adaptation remains its vendor-owned work; no shared landing, installation,
push, publication or merge has occurred. The standalone single-packet bridge is unchanged.

## RF-code lap 1 fixes

Independent lap 1 identified six blocking and one minor finding. All were corrected at
02b1ca4f; the disposition and fix diff retain each finding. All suites pass (80 common,
69 Claude, 185 Codex). Native product-probe-2 passed first-use source requalification,
linked parent/probe evidence, actual fallback, native submission binding and canonical
record validation. This synthetic exercise consumes no RF-code or R1 review lap. The
corrected source now goes to independent RF-code lap 2, preserving the five-lap total.

## Final RF1 result

RF-code lap 3 returned ready with every remaining finding resolved and no new findings.
Final product source f5c4c9d7 passes 80 common, 69 Claude and 186 Codex tests, plus real
native product-probe-3. See code-review-closeout.md and implementation-validation.json.
RF2 adoption and shared landing remain gated; installed plugins are unchanged.
