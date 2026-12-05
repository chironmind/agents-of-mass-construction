---
type: log
summary: Codex PBBM now owns the continuous fresh-stage chain; source reviewed ready with 162 passing tests, while the installed demo package remains unchanged.
status: source ready; demo and actual user-reply probe pending
---

# PBBM continuation fix

The defect was a disconnected entry point: the PBBM skill ran one guided stage and
instructed the user to invoke it again, although a native fresh-thread controller
already existed. The skill now launches the packaged chat adapter and relays one
controller invocation through plan, briefs, build and merge. Product stages use fresh
native threads. Routine approval answers continue the same invocation.

Guided execution covers the active phase with configured approvals; one-shot reuses or
records explicit phase/spec/local-merge authority and stops at that scope. A newer
valid narrow grant is reused exactly. Actual stops, changed scope, blockers and host
permissions remain decisions. Individual stage commands retain their named-stage scope.
Spec-revision invocation text follows the existing spec route before phase execution.

The transport keeps matching question IDs, verbatim answers, provenance and private
events under `docs/supporting/temp/amc/`. Bad message wrappers can be corrected without
killing the stage; EOF preserves pending work. Recovery retains the original question
and requires actual recovery confirmation. The ignore rule must be committed on main
before logging, so a local merge stays clean while the adapter is open.

## Evidence

- [Exact task patch](implementation.patch), [final source hashes](source-hashes.json)
  and [verification](final-verification.json). Earlier uncommitted fixes are preserved.
- [Validation](validation.md): **162 tests pass**, skill validation passes and
  `git diff --check` passes. Real-Git fixtures cover both execution modes, all four
  stages, saved-plan reuse, recovery, authority changes and the actual adapter entry
  point. A real PTY test preserves a reply over 6,000 characters with framed stderr.
- [Claude implementation lap 3](reviews/implementation-lap-3/reply.json): **READY**,
  no findings, using `claude-opus-5-5` at verified `xhigh` effort. Two plan reviews and
  three implementation reviews, including all failures/fixes, remain available.
- [Preservation](preservation.json): all **74 installed Codex 0.1.1 files** and all
  **51 original Claude baseline files** retain their previous hashes.

## Delivery and remaining qualification

This is a source change. No installation, commit, push, project-t edit or project-t
model session was performed by this work. Run 6 still uses its unchanged installed
package. Refresh the package at the agreed demo boundary before testing this behavior.

Two independent live native threads and dynamic-tool fixture replies passed. The
separate real user-reply probe is waiting for the user's answer on the saved tool
handle; it has **not** passed yet. Do not fabricate or translate its answer. The exact
pending question and recovery location are in validation.md. Forced context compaction
and a complete refreshed-package demo remain untested; source review is not owner demo
acceptance.
