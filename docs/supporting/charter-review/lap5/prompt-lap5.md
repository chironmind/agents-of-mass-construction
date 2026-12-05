You are reviewing two short documents for a Claude Code plugin called AMC: CHARTER.md and
GLOSSARY.md, in this folder. This is a FIFTH lap. Read only CHARTER.md, GLOSSARY.md,
lap4/review-lap4.md (your fourth lap's result), and lap4/CHARTER.md and lap4/GLOSSARY.md
(the versions lap 4 reviewed). Do not look anywhere else.

Since lap 4, only RULE-10 changed, to answer your lap-4 finding: the phase branch's checks
must pass before the user is asked to approve the merge into main, and a failure is fixed
by a new brief, added to the plan as a change under RULE-16 and built under RULE-9. The
orchestrator re-read both documents whole after the change. The glossary is unchanged.

AMC's previous attempt failed through review loops that never converged and every edge
case becoming a rule. Same bar as before.

Your task:
1. State whether your lap-4 finding is RESOLVED or NOT RESOLVED, with one sentence of
   evidence and the line.
2. Read both documents whole and report any remaining contradiction or gap: BLOCKING if it
   would change how the plugin or an agent behaves, otherwise MINOR. No prose style,
   formatting or wrapping. Do not re-raise a choice the documents state deliberately, and
   do not repeat anything lap 4 already accepted. At most 5 findings, each with file and
   line, the problem in one or two sentences, and a one-sentence fix.

End with a one-line verdict: "ready", "ready with edits" or "not ready".
