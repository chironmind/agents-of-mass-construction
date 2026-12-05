- **RESOLVED — lap-3 finding 1:** [GLOSSARY.md:15](<review-dir>/GLOSSARY.md:15) now explicitly exempts blocking findings the user accepts under RULE-12 from the requirement to fix them.
- **RESOLVED — lap-3 finding 2:** [GLOSSARY.md:27](<review-dir>/GLOSSARY.md:27) now explicitly allows revisiting the spec under RULE-16.

One finding from the whole-document review:

- **BLOCKING — [CHARTER.md:49](<review-dir>/CHARTER.md:49).** RULE-10 requires the integrated phase checks to run, but proceeds to merge approval without requiring them to pass; failures caused by combining individually passing changes therefore have no explicit merge gate. **Fix:** Require the phase branch’s checks to pass before requesting approval to merge into main.

not ready