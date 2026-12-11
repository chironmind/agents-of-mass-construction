# Codex host terms

Shared terms are in `common/GLOSSARY.md`.

- **Relay**: the visible chat forwarding actual questions and answers for one PBBM invocation.
- **Stage thread**: an independent native context executing one shared stage procedure.
- **Wave renewal**: a clean saved build-wave checkpoint followed by a fresh build thread.
- **One-shot grant**: recorded authorization for named phases and local merges against one
  approved spec hash; never authorization to bypass user permissions or blockers.
- **Execution record**: a committed file in `docs/supporting/executions/` identifying an
  attempt and linking to private evidence in the main checkout's ignored `docs/supporting/temp/amc/`.
- **Common root**: shared runtime source, beside codex/ in the checkout and inside the
  generated cached package. Plugin root always denotes the Codex edition's own files.

## Deliverable context

A deliverable is one separately interviewed, specified and completed unit of work in a
continuing project. The shared resolver supplies its stable ID, fixed paths
and branch names. Each deliverable has its own folder under `docs/deliverables/`, a
fresh intake and spec, and independent phase numbering. Approvals and one-shot grants
apply only to the deliverable that received them.
