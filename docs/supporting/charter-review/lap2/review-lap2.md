1. **RESOLVED** — RULE-16 limits small corrections to meaning-preserving edits, routes other amendments to the user, and returns goal, non-goal or phase changes through spec review and approval ([CHARTER.md:72](<review-dir>/CHARTER.md:72)).

2. **RESOLVED** — Build review now requires both the brief’s proving test and the project’s checks to pass ([CHARTER.md:43](<review-dir>/CHARTER.md:43)).

3. **RESOLVED** — Raw exchanges are retained, with the plugin’s future retention policy left to the maintainer after the demo ([CHARTER.md:79](<review-dir>/CHARTER.md:79)).

4. **NOT RESOLVED** — Non-brief commits now require a stage **and phase**, leaving intake commits without a valid reference before phases are defined ([CHARTER.md:71](<review-dir>/CHARTER.md:71)).

5. **RESOLVED** — RULE-13 explicitly permits asking the user questions during intake ([CHARTER.md:62](<review-dir>/CHARTER.md:62)).

6. **RESOLVED** — Both documents require replacing secrets with placeholders before recording intake ([CHARTER.md:27](<review-dir>/CHARTER.md:27), [GLOSSARY.md:17](<review-dir>/GLOSSARY.md:17)).

One problem introduced by the fixes:

- **BLOCKING — [CHARTER.md:71](<review-dir>/CHARTER.md:71).** Finding 4’s replacement requires a phase on every non-brief commit, although intake precedes phase definition in the spec; an agent must invent a phase reference or stop to resolve the requirement. **Fix:** Say, “Any other commit names its stage and, where applicable, its phase.”

not ready