---
type: supporting
summary: R0 lap 3 cleared blocking findings and returned ready with edits; P1 basis accepted, remaining minor repairs await follow-up; P2 compatibility failed.
---

# P0 capability and baseline report — 2026-11-12

Authority: [maintainer approval](../approval.md) of [plan.md](../plan.md), recorded in
`eced6859`. Work stays on `codex/deliverable-plan`. No runtime or protected charter/addendum
bytes changed. R0 lap 2 resolved eleven original findings; lap 3 resolved the P1 entry blocker and
returned **ready with edits**. Remaining minor repairs require follow-up before P1.
P1 has not started.

## Baseline and retained compatibility fixtures

All suites ran as separate processes against unchanged source. Scratch and bytecode
were redirected outside the Claude source tree. [baseline.json](baseline.json) records
commands, durations, source-manifest hash and log hashes:

| Suite | Result | Tests |
|---|---|---:|
| Common | PASS | 79 |
| Claude | PASS | 69 |
| Codex | PASS | 138 |

The source manifest covers 128 tracked common/Claude/Codex files. All remained unchanged.
`dump/p0/baseline/` retains logs and the full manifest; no suite was replaced by a subset.

[capture_fixtures.py](capture_fixtures.py) used the current runtime to retain five synthetic
legacy checkpoints: draft intake, approved spec, draft revision, mid-wave build and a
completed deliverable. Their Git history and files remain in ignored scratch.
[fixtures-and-packets.json](fixtures-and-packets.json) records identities, derived stages
and four full old-assembler smoke packets (spec, plan, brief set and code with scoped diff).
Their complete prompt/schema sizes are 3,760, 3,777, 4,046 and 4,190 bytes. These small
fixtures establish shape and resumption baselines, not general large-packet qualification.

The expanded capture asserts the current common/Claude/Codex runtime is identical to
`eced6859` before invoking its actual writers. It additionally retains a v1 controller
pending state, legacy answer envelope consumed by Relay, Relay event log, written answer
and joined `label — description` decision, and answered controller state. Every artifact
has a path/hash/producer in `baseline_decision_records`; [baseline-records.md](baseline-records.md)
supplies their complete synthetic contents. The completed checkpoint now has
all tracked file hashes. Earlier scratch and committed fixture inventories remain intact.
The original pending controller ID was superseded unanswered: the other original decisions
are independent examples, not a resolution chain. The joined record drops the native
question ID and separate label/description. A further baseline EOF capture retains
Relay `pending.json` unchanged; actual `Controller.recover` on an isolated clone re-asks
the text using a new UUID. It does not preserve the old ID in its decision.
[capture_question_resumption.py](capture_question_resumption.py) and the inventory bind
those observations; the old controller behavior is a compatibility limit to test explicitly.

## Questions: observed contracts and proof limits

The installed Codex CLI is `0.167.2`. Its native `generate-json-schema --experimental`
command produced the committed [request](ToolRequestUserInputParams.json) and
[response](ToolRequestUserInputResponse.json) schemas. Options have label/description;
responses map question IDs to string arrays. They do not contain an option ID or
authenticated selection provenance. [Official App Server documentation](https://learn.chatgpt.com/docs/app-server#mcp-tool-call-approvals-apps)
also describes option-bearing questions; the local schemas establish this installed shape.

The current AMC relay joins label and description into one answer string. The existing
terminal returns raw free text. [question-probes.json](question-probes.json) records an
actual PTY call preserving `keep guided`, and synthetic relay EOF/reconnect preserving the
pending ID while rejecting an unrelated wrong ID. Consumed/expired/duplicate-ID replay
was not tested by that probe. These tests do not create project authority.
The complete baseline suite also covers the existing controller recovery cases.

The owning conversation exposes `request_user_input_async` with string options. The
colour question remains unanswered; no preselected answer was inferred. A subsequent
real usage question had selectable options and received the owner's plain-text answer
`Yes, extend the allowance`, without a question ID, option ID or selection-provenance field. It
establishes text delivery, not a UI-click claim. It does not equal either displayed option
label; [usage-question.md](usage-question.md) preserves them. The colour and usage questions
overlapped in this manual investigation, so content/context supplied attribution. P1 must
instead keep one outstanding pending question per relay and bind the response to that
record; ordinary incoming text cannot establish question correlation on its own. The
recorded P0 usage decision interprets that actual owner instruction; no synthetic
response grants project authority.

After R0 lap 2 dispatched, the owner answered the P1 sizing question with the exact
label `Accept bounded P1 review basis`. This time the actual delivery wrapper supplied
`questionItemId`, referencing the owning tool call and item index; its echoed question
was truncated. [p1-entry-decision.md](p1-entry-decision.md) retains the complete observed
wrapper and original question. The reply carries a host-asserted reference consistent with the one outstanding
question, not independent correlation proof: this manual ask did not retain an ask-side
tool-call reference. It also does not prove an option ID or physical UI click. P1 must
keep exactly one outstanding owning-chat question whatever response shape is expected,
retain any available tool-call/item reference when asking, and reject unmatched or
unbound supplied references as no decision. Preserve that response and use a supported
single-question fallback if the surface cannot bind references. Never use a truncated
question echo as identity. Both delivery shapes are observed; neither permits concurrent
owning-chat questions.

[probe_native_question.py](probe_native_question.py) additionally exercised the installed
app server in an isolated read-only protocol fixture. Exactly one native
`item/tool/requestUserInput` arrived with Blue/Green labels and descriptions. A synthetic
label-only answer round-tripped successfully and the turn completed. Actual model/effort,
request and fixture response are in [native-question.json](native-question.json). No product
work was delegated and no shell/file/subagent action ran in that fixture. Native backend
protocol is verified only in `plan` collaboration mode on Codex `0.167.2`. The schema is
EXPERIMENTAL; the actual request included `isOther: true`, and selected labels/free text
are indistinguishable in its string-array response. Zero or multiple strings require
explicit handling without selecting an authorizing option. Physical UI clicks and native
question availability in default mode are not proved. [capability-inventory.json](capability-inventory.json)
records the original schema inspection; this live probe adds evidence to that checkpoint.

## Counting route and provisional profile

Claude Code remains `2.1.322`; the measured request observes model `claude-opus-5-5`.
`xhigh` was requested through `--effort`/`CLAUDE_CODE_EFFORT_LEVEL` and confirmed by a
separate `/effort status` call with identical flags. The measured request's wire metadata
does not expose effort; all six synthetic calls report zero thinking tokens. This is
configuration/status evidence, not an observed per-request effort field.
CLI help and the [official command reference](https://code.claude.com/docs/en/commands)
show current-context inspection, not a documented arbitrary pre-dispatch counter on this
route. Anthropic documents [message token counting](https://platform.claude.com/docs/en/build-with-claude/token-counting)
as an API capability; that does not establish its availability through this subscription
CLI. No API credentials, undocumented endpoints or alternate authentication were used.

[probe_claude.py](probe_claude.py) ran the finite baseline/prose/code/hex/Unicode/structured
set, each complete visible prompt plus review schema <=8 KiB, through the existing
isolated tool-free CLI. The first attempt completed its baseline, then normal admission
stopped at 92% weekly use. That historical stop remains in [claude-probes.json](claude-probes.json).
The owner explicitly extended the allowance in [usage-authorization.md](usage-authorization.md).
A fresh attempt then completed all six probes, preserving original and scoped admission
per request with the unchanged committed decision hash. The first attempt-2 dispatch had
unknown/stale five-hour and weekly readings; no fresh short-window check was possible.
The normal host rule (`codex/reference/host-codex.md:176-186`, also supplied as source
context) warns and continues on unknown windows. Later known short-window stops remain
enforced and provider errors remain authoritative; unknown is not successful enforcement.
Persistent settings were not edited.

[claude-probes-attempt-2.json](claude-probes-attempt-2.json) binds actual CLI, model, package,
profile, schema, session and raw stream hashes. [probe-wire-evidence.json](probe-wire-evidence.json)
retains native usage/result/isolation fields, without private reasoning text.
Provenance annotations bind the execution source revision and retained script hashes;
they were reconstructed after R0 lap 1 and explicitly say when a script was uncommitted
at execution. Attempt 2 binds the exact committed probe/usage helper from `de22b34a`.
The initial stopped attempt lacks exact script bytes and is historical only.
[source-provenance.json](source-provenance.json) records an empty runtime diff against
approved `91661b9b` and the retained CLI-help capture hash. Analysis uses
per-request input + cache-read + cache-create counters once, not cumulative session totals:

| Case | Visible bytes including schema | Peak actual input | Added tokens vs baseline |
|---|---:|---:|---:|
| baseline | 1,764 | 3,292 | 0 |
| prose | 4,524 | 4,088 | 796 |
| code | 3,864 | 4,289 | 997 |
| hex | 5,663 | 5,841 | 2,549 |
| unicode | 4,354 | 4,309 | 1,017 |
| structured | 3,604 | 4,258 | 966 |

Every case reports a 1M window and 128k maximum output. Marginal input growth stays below
added UTF-8 bytes in these samples, and observed total input fits visible-byte estimate
plus the separate host reserve. Hidden CLI/schema context is not mistaken for visible
text. [analyze_probes.py](analyze_probes.py), whose hash is recorded in
[probe-analysis.json](probe-analysis.json), reproduces both predicates: total peak input
<= visible bytes + host reserve, and marginal input growth <= marginal visible bytes.
This does not claim total input <= visible bytes. These samples do not establish a
tokenizer theorem or qualify the profile against routine larger packets.

The candidate profile remains 1 token per visible UTF-8 byte, 128k output reserve,
100k host reserve and 100k safety margin: 672,000 visible bytes at a 1M window.
It admits the successful 361,671-byte AMC plan and rejects the historical overflow at
2,334,478 complete visible bytes (2,329,382 bundle bytes). **It also rejects project-p's
successful lap-1 retry at 1,864,149 complete visible bytes** (1,858,019 bundle bytes). Historical
native metadata reports input 2 + cache read 0 + cache creation 809,069 = **809,071**
input tokens for that completed request, plus 35,863 output tokens. All 81 input
file hashes are distinct, so whole-file deduplication does not fix this example.
[compatibility-failure.json](compatibility-failure.json) retains the locally inspected
source references, separate counters and locally recorded successful/failed packet sizes,
including full prompt/schema bytes. Failed-request zero/absent usage is not a context-size
measurement. Live-project contents were not uploaded or copied.

P0/C3's compatibility gate therefore fails. No profile was selected or qualified. P2
cannot land with this candidate. Raising a cap, changing estimation/reserves, accepting
the regression or forcing an in-flight subject to restart would change the approved
design and requires the prescribed review and maintainer decision. Completing the tiny
probes alone cannot fix the known historical incompatibility. A revision must demonstrate
an admissible bounded route for routine and in-flight evidence while rejecting unsafe
requests; supported counting and explicitly reviewed partitioning are investigation paths,
not capabilities this report claims to have qualified. An exact counter alone cannot
fix the current arithmetic: 1,000,000 - 809,071 - 128,000 = **62,929** tokens for host
plus safety, versus the candidate's 200,000. A revision must address reserves and/or
reviewed partitioning as well as counting.

The successful project-p retry lap 2 is tighter: **2,195,857 complete visible bytes**,
956,411 input tokens including cache, and 25,059 output tokens. Only **43,589** tokens
remain for output, host and safety combined, even with exact input counting. The 128k
output reserve alone cannot fit; other recorded xhigh reviews reached 64,248 output
tokens. The reviewed P2 revision must explicitly decide whether this packet class is
routine work to admit within that residual budget or unsafe work requiring reviewed
partitioning. P0 makes neither decision and does not waive the compatibility gate.

## Sites

The owning conversation exposes Sites tools; installed skill version `1.1.6` and its
hash are recorded. [sites-tools.json](sites-tools.json) retains eight exact advertised
tool declarations. They bind saved versions to pushed source commits, distinguish saved
versions from deployments and provide owner-private deployment operations. The installed
skill describes local source preparation and archive packaging.
[sites-dependencies.json](sites-dependencies.json) retains the exposed status, write-
credential, general deploy and site-list declarations. `list_available_access_groups`
is not exposed in this owning surface; its availability cannot be assumed.

P6/C4 must treat advertised `source_repository_credential.token` (create/get/list and
credential refresh) and `get_site.siwc_bypass_bearer_token` as credentials, excluding them
from committed bindings, receipts, projection and exported design records. The tool/skill
guidance publishes by default and can advertise publish-on-push; the approved AMC opt-in,
private-trial and publication boundaries must govern any future invocation. No response
containing actual credentials was requested for this inspection.

No tool/service or plugin version is advertised by these declarations; only the installed
skill version is known. Both retained declaration files now bind each exact declaration
with SHA-256 using the documented canonical serialization. C4 receipts must bind those
hashes and the skill hash, not an invented tool version. On `site_not_owner_only` or an
audience mismatch, AMC stops and reports; the advertised general `deploy_site_version`
fallback must not run without a recorded audience decision.

This is contract inspection only. No Site, credential, deployment, source upload or access
change was requested. Access/export/version/update/resume behavior still requires the
separately authorized synthetic private trial. CLI availability is not inferred from the
owning conversation. P6's native/local fallback remains the planned default.

## Next execution boundary

The finite local and native P0 checks are complete, with explicit limits above. R0 lap 1
returned not ready; the first blocking finding requires an explicit P1 review-sizing
basis because no qualified routine-packet profile exists. [p1-entry-proposal.md](p1-entry-proposal.md)
inventories the complete planned R1 evidence with actual numbered source/context:
314,283 estimated visible bytes for lap 1 and 344,283 for lap 2, under the accepted
350,000-byte ceiling for every lap. These remain below the historical 361,671-byte
success and provisional 672,000-byte estimate bound, without claiming qualification.
The composition supplies new files once in full and patches modified existing files;
lap-2 overhead and the actual preamble are included. Every actual R1 attempt must
record measured visible bytes and packet hash before dispatch. The maintainer
accepted this substitute basis in [p1-entry-decision.md](p1-entry-decision.md), after
the second R0 packet was dispatched. **P1 still awaits R0 passing**. The remaining minor repairs must
pass their required follow-up review before implementation starts; the actual P1
decision was already confirmed by R0 lap 3. No profile is
selected: the approved P0/C3 gate explicitly blocks P2 on a routine regression. R0 must
assess the evidence and its claimed P1 readiness without waiving that gate or treating
the failed profile as an accepted limitation.

The protected amendments remain a maintainer action before affected lifecycle/Sites
steps. Implementation-plan approval is already recorded and need not be repeated.
P0 usage permission covers R0 and its required follow-ups within five completed laps;
later implementation reviews continue to use normal settings.
