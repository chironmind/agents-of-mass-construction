---
type: log
summary: R3 evidence selection retains every changed common/root source body and complete change while excluding unrelated feature documents and unchanged generic reference tests.
---

# R3 evidence selection

Every changed common file since 7ed28b90 and the changed root hook contract are
supplied in full. The original zero-context diff is retained as `r3-change.diff`;
`r3-change.json` losslessly aliases additions to those full current source bodies.
All removed lines stay literal, and reconstruction is checked byte for byte.
No new subject, split, allowance or ceiling is introduced.

Plan/contract inputs are exact revision/range-labelled applicable sections: P3,
authority/outcomes, P7 verification, the inventory and all of C1. The approved
protected-patch input is its complete common-charter portion; other editions'
wording belongs to their subjects. The full changed charter is also present.

All changed tests and the readiness dependency tests are supplied in full.
`common/tests/test_common_layer.py` is unchanged and contains generic reference
and previously reviewed session-metadata checks; it is not an R3 change or a
required boundary source. Its passing suite result remains in the supplied
validation. This is an explicit relevance selection, not truncated changed code.
