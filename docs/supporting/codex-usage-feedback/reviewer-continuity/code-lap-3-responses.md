---
type: supporting
summary: L2-1 recovery correction; independent resolution pending.
---

L2-1: Recovery catches ValueError and CheckError from extraction and continuity validation after a definitive stopped terminal result, preserves the private diagnostic, and restores the prior segment with replacement required (or clears a first-lap index). No failed turn consumes a lap. OSError remains an evidence failure. Tests cover wrong model, invalid schema, invalid native history and completed-but-missing history. A related reproduced timeout before initial history creation now permits a fresh baseline; the regression test distinguishes it from lost completed-turn evidence. Prior valid-completion import and active-process refusal checks remain.
