---
type: reference
summary: Act on document approvals, walkthrough requests and one-shot grants in Codex.
---

# Codex approval procedure

## Approval

Ask as `<host>` → "Ask" directs. Act on the answer here, following
`<common-root>/reference/stage-documents.md` → "Approval".
For spec and plan include a `Walk me through it` option beside approval and changes.
On walkthrough, run the writer usage gate and a read-only writer on the exact document
revision and review facts. Take a snapshot and require no stray paths; return an inline
explanation with source links, choices and what approval authorizes. Save that explanation
in the next question's decision record. Ask the original approval question again; neither
walkthrough nor silence is approval. Reuse its brief only while revision/review facts match.
Normal approval commits here, then Clear saves the handoff and ends this stage. The
controller continues its authorized invocation; ordinary single-stage chat ends.

Before a no-stop approval or local phase merge in one-shot mode, run
`python3 <plugin-root>/scripts/amc_manage.py --root <project> grant-check --phase <N>`.
Only exit 0 with valid true authorizes the grant label. Append
`Authorized by one-shot grant <approval_record from that result>` to the existing body
file B, preserving any spec-change proposal or decision text; allocate B with `<check> temp`
if none exists. Pass exactly one `--body-file "$B"` to `<check> approve`, never combine
--body and --body-file. The local phase merge takes that same body as its second `-m`.
On failure reload `<check> settings --raw` and use its stops: ask at a configured stop,
and never fall through to a grant-authorized no-stop approval. For scope changes follow
`<common-root>/reference/stage-common.md` → "Changes to approved documents". Never label a generic
no-stop approval as owner consent or extend a grant to a PR.
