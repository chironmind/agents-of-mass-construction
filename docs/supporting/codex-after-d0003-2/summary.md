---
type: plan-summary
summary: Fix five remaining items from the maintainer's check of B133.
backlog: B135
status: approved
---

# Second d0003 Codex follow-up

On 2026-12-10 the maintainer chose “Second handover (Recommended)”, “Remove it (Recommended)” and “Host file only (Recommended)”. The [handover](../after-d0003/codex-handover-2.md) records those decisions.

- Two preflight tests will check the reviewer bindings named in the specification. The budget test will exercise the qualification call the host actually makes.
- The private executable lookup record will drop an unused field. The lap checker will reject a configured Codex review naming Claude as preferred.
- Projects will keep instructions for finding AMC after an update. The version-specific cache observation belongs in the Codex host reference.

The plan uses controlled faults to test the preflight expectations and a fresh synthetic receipt to check rejection. The implementation stays in `codex/`. The last commit closes B135 on the two work lists.

The owner requested implementation and authorized Claude review. Claude marked the plan ready on lap 2 after both findings were addressed. A list-price estimate is unavailable from the local evidence.
