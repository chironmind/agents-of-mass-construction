SOURCE docs/supporting/codex-usage-feedback/contracts.md at 4459a6f36b90db3cea3f83f9a7a9f6c348009bed, lines 212-326
212: ## C3 — Review admission
213: 
214: New host setting `review_budget` is a closed object: profile version, reviewer model,
215: context window, visible-input budget, output reserve, host reserve, safety margin and
216: count mode. Validate positive integers and total <= context window. Shipped defaults
217: contain candidate profile parameters, not a claim that a CLI version is qualified.
218: Qualification receipts bind actual CLI version, model, profile hash, package identity,
219: counter method and execution evidence. Changing any binding requires requalification.
220: Counts never alter review subject, provider, required evidence or review-lap accounting.
221: 
222: Prefer a supported exact counter from the already-authorized CLI route if P0 establishes
223: one. Treat API-only token counting as unavailable without separate authorization. Count
224: the serialized visible prompt and schema, reserve hidden host/tool context and output,
225: and retain method/version/input digest in the attempt. Provider counts remain authoritative.
226: 
227: Fallback profile for P0 qualification: estimate one token per UTF-8 byte for the full
228: visible prompt plus schema; reserve 128,000 output tokens, 100,000 host tokens and
229: 100,000 safety tokens. Candidate visible budget is window minus those reserves: 672,000
230: estimated tokens/bytes for the recorded 1,000,000-token window. This admits the successful
231: 361,671-byte planning packet while rejecting the original 2,329,382-byte overflow packet.
232: Use this candidate only with a verified context window >= 1,000,000 tokens.
233: These are deliberately conservative estimates, not a tokenizer theorem or guaranteed fit.
234: The effective visible budget is window-output-host-safety; there is no extra 200,000 cap.
235: P0 records successful-packet sizes alongside that arithmetic. Smaller/unknown
236: windows need a reviewed qualified profile; do not assume all Claude models have 1M context.
237: P0 compares estimates with actual synthetic request usage, including high-entropy text,
238: and records the qualified version. A measured underestimate blocks this fallback.
239: 
240: Runtime requalification is part of `amc_preflight.py --review-budget --root PROJECT`.
241: When a binding changes, preflight runs the same finite synthetic qualification set via
242: the already-authorized CLI route, subject to the usage gate. This bootstrap uses fixed
243: tiny inputs (each <=8 KiB), no project data and no normal review admission recursion.
244: It measures native input usage including cache counters without double-counting, retains
245: the baseline host/schema overhead and verifies the configured reserves and model window.
246: Actual window evidence must be present; an unknown window does not pass. Commit a safe
247: execution record and receipt referencing the private probe streams; success resumes the
248: original unfinished lap with its subject/findings/budget unchanged. Failure checkpoints
249: with `Review profile unqualified` and that exact preflight resume command. A normal CLI
250: upgrade therefore needs a new receipt, not a new AMC release. Do not retry indefinitely.
251: 
252: Before P2 lands, admission must pass representative baseline spec, plan,
253: brief-set and code packets built from synthetic fixtures using the old assembler.
254: Compare recorded real packet sizes/shapes locally; do not upload live-project
255: contents for this test. Prove safe admission of routine previously successful
256: packets under a qualified route, including an in-flight subject. Historical
257: success does not override verified context limits or configured reserves. Classify
258: the recorded near-window project-p retries and original overflow as unsafe for
259: unsplit dispatch under the retained reserves, and demonstrate their preserved
260: in-flight partition path using synthetic evidence. Such a refusal must retain the
261: original subject, completed laps, findings and exact resume information. It consumes
262: no completed lap. Before dispatching a split, require the existing explicit parent,
263: child, cross-part and finding-ownership declaration and its owner approval; total
264: allocations cannot exceed the parent's remaining budget without explicit added-lap
265: authority. The compatibility gate fails if routine safe packets regress, required
266: unique evidence is lost, a subject silently restarts, or the preserved partition
267: path cannot be demonstrated. Provider-specific qualification remains mandatory;
268: there is no automatic cap increase or reserve reduction.
269: 
270: If neither counter nor fallback is qualified, stop before review with a specific
271: unsupported-profile diagnostic. Do not weaken the profile automatically. Even admitted
272: requests can hit provider limits; retain the exact failure and require new preparation
273: before retry. Feedback from real usage may motivate a reviewed profile change.
274: 
275: All resource guards still apply. Admission includes instructions/schema/line numbers,
276: not only evidence files. Refusal reports method, totals, budget, largest contributors,
277: and required reduction. No completed lap/false reviewer verdict is recorded. Deduplication
278: stores one full canonical text plus aliases; omitted unique evidence cannot be replaced
279: by a hash or reference that the tool-free reviewer cannot open. The preplanned subjects
280: and their timing/budgets are in `review-subjects.md`. A later split requires a recorded
281: user decision naming parent, children, each starting lap, allocated remaining quota and
282: every carried finding ID's single owning child. Resolved/accepted history is preserved.
283: Children plus their cross-part subject share the parent's remaining completed-lap budget;
284: their allocations cannot sum above it without explicit additional-lap authorization.
285: Cross-part review is a RULE-12 `change` for code, `document` for document splits and
286: `brief set` for brief-set splits, with its allocation recorded before dispatch. It checks integration
287: of the parts and cannot erase another child's open finding. Invalid or exhausted
288: allocations block dispatch; regression tests cover split after lap 2 and no orphaned IDs.
289: P2 adds a shared committed split declaration linked to the user decision: parent subject,
290: completed parent laps, each child/cross-part subject type, starting lap, allocated quota
291: and owned finding IDs. Common admission and `cmd_review` validate it before dispatch or
292: recording; the Codex wrapper still calls the common command. Both editions use that check.
293: `_reviews` reports last effective lap = starting_lap + completed_child_laps - 1, alongside
294: completed_child_laps, allocation, child_remaining and shared_parent_remaining; an unstarted
295: child has no last lap. Unsplit legacy subjects keep their existing output. Counting
296: completed siblings consumes the shared parent budget even if a local filename starts at
297: lap 3. The shared stage procedure uses these budget fields, never directory length alone.
298: A declared parent reports `status: split`, shared_parent_remaining, all child/cross-part
299: statuses and a derived aggregate_verdict plus gate_complete. Preserve its historical
300: laps/verdict unchanged as history, not as the current stage gate. Required child and
301: cross-part reviews must each finish under RULE-12: every finding settled and no follow-up
302: due. Settled means reviewer-resolved, explicitly accepted, or fixed with passing required
303: checks after the child's quota or shared remainder is exhausted. A blocking finding uses
304: that last path only after the user's recorded apply-fix choice. A checked fix while both
305: budgets permit another lap still requires that lap; checker success cannot replace it.
306: For each exhausted-budget fix, child and parent status report its ID, fix commit, check
307: evidence and `not re-reviewed: lap limit reached`; retain that disclosure in the outcome
308: and any approval question. Do not label such a fix reviewer-resolved or accepted, alter
309: the reviewer's verdict, or waive any still-required child/cross-part review. An explicitly
310: authorized extra lap makes its follow-up due again until completed. Only when every
311: required review has finished is gate_complete true and aggregate_verdict ready; accepted
312: findings retain their decisions and original reviewer verdicts. Missing,
313: unstarted, blocked or follow-up-due reviews keep gate_complete false and aggregate_verdict
314: not ready; otherwise unaccepted minor findings yield ready with edits and a false gate.
315: The stage gate consumes this aggregate, including cross-part completion; it cannot pass
316: on one ready child or remain blocked solely by the parent's pre-split verdict. Once a
317: split is declared, common admission and `cmd_review` refuse any new parent lap at both
318: dispatch and recording, so only declared allocations consume the shared remainder.
319: Common tests cover brief-set splitting after lap 2, correct child/parent status, an
320: unstarted cross-part review, aggregate completion after all required reviews settle,
321: accepted findings/follow-up rules, direct-parent dispatch/record refusal and refusal
322: beyond either the child quota or shared remainder. Exhausted-quota/shared-remainder cases
323: complete after checked minor fixes (or blocking fixes with the recorded apply-fix choice),
324: report not-re-reviewed coverage and preserve verdicts; missing checks/decisions or required
325: cross-part reviews still block, and a newly authorized follow-up must complete.
326: 

SOURCE docs/supporting/codex-usage-feedback/plan.md at 4459a6f36b90db3cea3f83f9a7a9f6c348009bed, lines 97-124
97: ## P2 — Review admission and bounded evidence
98: 
99: Owner: Codex. Depends on P0; serialized after P1 because tests/host guidance overlap.
100: 
101: - Add `amc_review_budget.py`, C3's validated settings, and deterministic pre-dispatch
102:   admission. Assemble the exact visible request including numbered files, diff, review
103:   prompt and schema before budgeting. Account for reserved output and CLI overhead.
104:   Runtime preflight can requalify changed CLI/model bindings using finite synthetic
105:   probes and committed receipts; unknown/failing profiles checkpoint with a resume command.
106: - Keep current resource byte guards. Report measured versus estimated tokens, model,
107:   context/budget profile, overhead reserve and largest input contributors. Budget refusal
108:   creates a safe attempt record without launching the reviewer or completing a lap.
109: - Deduplicate identical supplied files by content with all original path/revision labels;
110:   canonical text remains in the packet. Do not summarize unique required evidence or drop
111:   changed files/diffs/findings. Generated large manifests are split upstream into reviewable
112:   subjects with an explicit dependency/coverage map, through the approved plan process.
113:   Implement split declarations, common dispatch/record admission and status accounting
114:   in the shared checker/procedure, including brief-set subjects; all three suites apply.
115:   Aggregate child/cross-part completion at the parent; refuse new laps on a split parent.
116: - Retain complete private raw packets and concise safe metadata. Categorize provider
117:   `prompt_too_long` distinctly. Retry with changed preparation gets a fresh attempt within
118:   the unfinished lap; unchanged overflow packets are not automatically resubmitted.
119: - Prove a synthetic sub-4-MB hash packet is blocked, prompts/schemas count, model changes
120:   invalidate qualification, required inputs survive deduplication, and failure/timeout
121:   streams and strict actual-model/effort/JSON validation remain intact.
122:   Routine previously successful/in-flight packets must remain reviewable. Verify that
123:   splitting a subject cannot reset laps or orphan carried findings (C3).
124: 
