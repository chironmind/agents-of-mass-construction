1. **BLOCKING — [CHARTER.md:69](<review-dir>/CHARTER.md:69).** RULE-16 provides no route for substantive changes to constraints, checks, dependencies or allowed files that leave goals and phases unchanged. An agent could treat these as “small corrections” and bypass approval. **Fix:** Define small corrections as changes that preserve meaning, and send other changes through the affected document’s review and approval.

2. **BLOCKING — [CHARTER.md:41](<review-dir>/CHARTER.md:41).** The build gate requires the project’s checks but never explicitly requires the brief’s proving test to pass; that test need not be among the spec’s commands. A change could therefore pass the stated gate without demonstrating that its task is complete. **Fix:** Require both the project’s checks and the brief’s proving test to pass before review.

3. **BLOCKING — [CHARTER.md:74](<review-dir>/CHARTER.md:74).** “Dropped if they are never queried” provides no point at which deletion becomes valid and encourages query tracking without establishing whether the rationale has been preserved. **Fix:** Allow raw exchanges to be dropped once their decision rationale and finding dispositions, including spec and plan reviews, are captured in committed records.

4. **BLOCKING — [CHARTER.md:67](<review-dir>/CHARTER.md:67).** Every commit must name its brief, but intake, spec and plan records must be committed before briefs exist. These ordinary documentation commits cannot satisfy the rule. **Fix:** Require brief paths for commits implementing briefs, and stage or phase references for other record commits.

5. **BLOCKING — [CHARTER.md:61](<review-dir>/CHARTER.md:61).** RULE-13’s exhaustive list of occasions for asking the user excludes intake, directly conflicting with RULE-5’s interview. **Fix:** Add intake to RULE-13’s permitted occasions.

6. **BLOCKING — [CHARTER.md:25](<review-dir>/CHARTER.md:25), [GLOSSARY.md:17](<review-dir>/GLOSSARY.md:17).** Both require verbatim intake records, while RULE-17 forbids recording keys or tokens in that same location. An answer containing a secret makes those requirements incompatible. **Fix:** Explicitly permit secret values to be replaced with `[REDACTED]` before recording intake, and reflect that exception in the glossary.

not ready