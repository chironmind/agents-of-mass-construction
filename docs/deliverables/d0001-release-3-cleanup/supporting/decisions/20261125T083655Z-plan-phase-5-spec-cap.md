---
type: log
summary: plan-phase-5-spec-cap: the user's answer, word for word (RULE-1, RULE-18).
---

**Asked:** The spec change you just approved makes the spec 401 lines, one over its 400-line cap. Every later gate runs the cap check, so the briefs stage would fail on it. Now: the change is applied word for word (3 lines in place of 2) and staged; nothing is committed. Suggested: rewrap that one sub-bullet onto two lines, same words; the spec already has 22 lines over 100 characters, so a long line matches how it is written. I recommend the rewrap: it changes no word and nothing else. Which do you want?

**Options:** Rewrap, same words (Recommended) — The changed sub-bullet goes on two lines instead of three, word for word as approved; the spec is back to 400. Committed with the plan's approval, the rewrap named in its body. | Tighten a line elsewhere — A fresh writer shortens one other spec line by rewording, keeping its meaning, then a checker rechecks it; the approved sub-bullet stays on three lines. | Raise the spec cap — amc.json's spec cap goes from 400 to a higher number you name, committed as a settings change; the spec stays at 401. | Stop — Nothing more is applied; the approval stays recorded, the change stays staged, and the run saves its state and stops.

**Answer:** Raise the spec cap

Question: What should the spec's line cap in amc.json become? It is 400 now and the spec is 401 after the approved change. Later phases (scripts, procedures, records) may also propose spec changes; the room you leave decides whether each one asks you this again. It changes only the spec's cap; the plan, brief, closeout and risk caps stay.
Options: 420 — Room for about 19 more lines of spec changes from the next three phases. | 450 — Room for about 49 more lines. | 401 — Exactly the spec as it is now; any further spec change that adds a line asks again. | 500 — Room for about 99 more lines.
Answer: 401
