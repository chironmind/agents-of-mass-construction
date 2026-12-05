---
type: supporting
summary: Verbatim owner request and accepted direction for continuing independent reviewer sessions.
---

# Reviewer continuity request — 2026-11-13

User:

> I'm confused as to why the size keeps growing

The preceding explanation separated the measured next-packet increase (1,822 bytes)
from 36,000 bytes of planned repair/qualification/record growth and 32,000 bytes of
proposed ceiling-amendment evidence. Those measured records remain at 840d0db6.
This paragraph is context, not a quotation or an owner decision.

User:

> Is there a way to keep a reviewer sub agent alive until it returns ready? That way we only ask it to review the diff which should alleviate my concerns, right?

Assistant:

Yes—we can reuse the same independent reviewer across review laps. Both Claude and
Codex support resuming a saved session, so the process needn’t stay running continuously.

I’d recommend this workflow:

1. First review: give a fresh reviewer the relevant baseline, requirements and complete change.
2. Follow-up reviews: send that reviewer the exact diff since its last review, responses to its findings, new test results and any necessary additional context.
3. Finish: stop when ready, or when the agreed review/context limit is reached. Record each lap separately.

The reviewer stays independent because it never writes the implementation. Independence
does not inherently require forgetting its previous review.

The caveat is that a small follow-up message does not mean a small total context. The
original evidence and subsequent conversation still count toward the model’s context
window. Cached history also occupies that window. This would reduce repeated packet
construction, but wouldn’t by itself eliminate context overflow or guarantee quota savings.

AMC currently enforces fresh reviewer sessions, so this requires changing its review
rule and adapters. My recommendation is one fresh reviewer per subject, retained across
correction laps, combined with leaner evidence selection. That addresses the underlying
problem more directly than another ceiling increase.

User:

> Let's do that

The assistant wording above preserves the prose and list wording; presentation emphasis
and citation links are omitted. The owner's three messages are verbatim. No response to
the separate 672,000-byte ceiling question is inferred.
