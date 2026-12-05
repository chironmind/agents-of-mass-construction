---
type: supporting
summary: Complete independent baseline question examples and explicit EOF/resumption lineage.
---

# Baseline question records

All answers below are fixtures, not owner authorization. Source paths and SHA-256s
identify unchanged retained bytes. The first controller pending ID was superseded
unanswered in the original capture; answered and joined records are independent
examples, not its resolution chain. The joined decision drops native question ID
`synthetic-joined` and stores only joined label/description, not separate fields.

The added Relay EOF capture preserves that original pending ID. The separate clone
runs actual baseline `Controller.recover`: it re-asks the same text with a new UUID;
the original ID is not in the resulting decision. Same-ID controller resume is thus
not supported by this baseline path; the retained files show that limitation.


## controller-pending-v1.json

Source: `docs/supporting/codex-usage-feedback/dump/p0/baseline-decisions-expanded/controller-pending-v1.json`  
SHA-256: `17faf98faf32e700562337b8d3ccc2a20f9bcfa84ee1bb0ff464c5691ae2a9a8`  
Producer: baseline Controller.question

````text
{
  "state": "pending",
  "pending": {
    "id": "ddb7d43e-462f-43da-b357-18d9b7cf72f4",
    "kind": "stage",
    "question": "Synthetic baseline choice; no authority",
    "options": [
      "approve",
      "stop"
    ],
    "durable": true,
    "context": null
  }
}
````


## legacy-answer-envelope.json

Source: `docs/supporting/codex-usage-feedback/dump/p0/baseline-decisions-expanded/legacy-answer-envelope.json`  
SHA-256: `6d6413a6cced890f47ff545069530eff61439e5e358d4a74c2e2fe38935de8c1`  
Producer: synthetic client serialization consumed by unchanged baseline Relay

````text
{"id": "ddb7d43e-462f-43da-b357-18d9b7cf72f4", "answer": "stop"}
````


## legacy-relay-events.jsonl

Source: `docs/supporting/codex-usage-feedback/dump/p0/baseline-decisions-expanded/legacy-relay-events.jsonl`  
SHA-256: `565cfac091907e01f9d4868d0215ff08ae3ab63027886020a637579868746313`  
Producer: baseline Relay.question

````text
{"type": "question", "id": "ddb7d43e-462f-43da-b357-18d9b7cf72f4", "kind": "stage", "question": "Synthetic baseline choice; no authority", "options": ["approve", "stop"], "durable": true, "context": null}
{"type": "answer", "id": "ddb7d43e-462f-43da-b357-18d9b7cf72f4", "answer": "stop", "relay_session": null}
````


## answered-decision-v1.md

Source: `docs/supporting/codex-usage-feedback/dump/p0/baseline-decisions-expanded/answered-decision-v1.md`  
SHA-256: `fd2528cd1cd8a4a0e133ed37c5adc6e6d86e753906ffdad442fb67015ba6da05`  
Producer: baseline Controller.question and decision

````text
---
type: log
summary: Recorded user decision for AMC execution (RULE-13).
---

**Asked:** Synthetic answered baseline choice; no authority

**Options:** ["approve", "stop"]

**Answer:** stop

```amc-provenance
{
  "question_id": "b3cb9dc3-0464-4b81-bef0-8d8506056635",
  "kind": "stage"
}
```
````


## joined-label-decision-v1.md

Source: `docs/supporting/codex-usage-feedback/dump/p0/baseline-decisions-expanded/joined-label-decision-v1.md`  
SHA-256: `6d65b754ea543ffb40a0a29c6596ea275d5668e7c941177de2d9292836ea8c9f`  
Producer: baseline Controller._request joined label/description

````text
---
type: log
summary: Recorded user decision for AMC execution (RULE-13).
---

**Asked:** Synthetic joined label; no authority

**Options:** ["Blue sample — Synthetic blue", "Green sample — Synthetic green"]

**Answer:** Blue sample — Synthetic blue

```amc-provenance
{
  "question_id": "63d09ab6-b4e3-4727-903e-1b04eb9a76a7",
  "kind": "stage"
}
```
````


## controller-answered-v1.json

Source: `docs/supporting/codex-usage-feedback/dump/p0/baseline-decisions-expanded/controller-answered-v1.json`  
SHA-256: `8a3fd4241373cb6f8fe1e32adfcb897323cd1d30b9ca8e7bcef50b7732586616`  
Producer: baseline Controller after both answered decisions

````text
{
  "state": "running",
  "pending": null,
  "answers": [
    "docs/supporting/decisions/1794516131049673533.md",
    "docs/supporting/decisions/1794516131082099762.md"
  ]
}
````


## relay-eof-pending.json

Source: `docs/supporting/codex-usage-feedback/dump/p0/question-resumption/relay-eof-pending.json`  
SHA-256: `4a5deeb682a5d37d1bcfba5e40ba83aea5d15765482018b14de041e4b56bb591`  
Producer: unchanged baseline Relay.question after EOF

````text
{
  "id": "ddb7d43e-462f-43da-b357-18d9b7cf72f4",
  "kind": "stage",
  "question": "Synthetic baseline choice; no authority",
  "options": [
    "approve",
    "stop"
  ],
  "durable": true,
  "context": null
}
````


## relay-eof-events.jsonl

Source: `docs/supporting/codex-usage-feedback/dump/p0/question-resumption/relay-eof-events.jsonl`  
SHA-256: `8ec02d7f1af418e0647aace0df005907ab8e85e3a3dba78b78366f6723762fca`  
Producer: unchanged baseline Relay.question after EOF

````text
{"type": "question", "id": "ddb7d43e-462f-43da-b357-18d9b7cf72f4", "kind": "stage", "question": "Synthetic baseline choice; no authority", "options": ["approve", "stop"], "durable": true, "context": null}
````


## controller-recovered-state.json

Source: `docs/supporting/codex-usage-feedback/dump/p0/question-resumption/controller-recovered-state.json`  
SHA-256: `16003b1362be932b1aebcce2fa725fd10f8c60f4047f7658ebb3b36fada118b9`  
Producer: unchanged baseline Controller.recover

````text
{
  "state": "running",
  "pending": null,
  "archive_baseline": {},
  "answers": [
    "docs/supporting/decisions/1794517443234330689.md"
  ]
}
````


## controller-recovered-decision.md

Source: `docs/supporting/codex-usage-feedback/dump/p0/question-resumption/controller-recovered-decision.md`  
SHA-256: `693828121481d272b5b1688d2e74c0a7a5484d03721bae707ae50b7cd8306c59`  
Producer: unchanged baseline Controller.recover re-asks with a new UUID

````text
---
type: log
summary: Recorded user decision for AMC execution (RULE-13).
---

**Asked:** Synthetic baseline choice; no authority

**Options:** ["approve", "stop"]

**Answer:** stop

```amc-provenance
{
  "question_id": "ddd7df8f-fe59-48de-a9e1-390d2739d61a",
  "kind": "stage"
}
```
````
