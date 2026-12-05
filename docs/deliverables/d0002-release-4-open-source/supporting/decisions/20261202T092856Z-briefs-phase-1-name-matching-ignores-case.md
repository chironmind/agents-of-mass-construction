---
type: log
summary: briefs-phase-1-name-matching-ignores-case: the user's answer, word for word.
---

**Asked:** Your recorded answers already give `never project-o` and `always project-a project-a` for ~/.config/amc/leak-check-private.txt. I measured AMC's tracked files for other short names; all hits are in folders the cleanup briefs cover. Which of these should the list also flag? (Each flagged word is replaced by its project's label. "project-t", 5 files, can't be listed: an entry is one word, and "AI" and "digest" are ordinary words. It stays as plain words.)

**Options:** project-p — Recommended. `always project-p project-p`: the display name "project-p", 347 times in 102 files; it becomes "<label>". | project-a (lowercase) — Recommended. `always project-a project-a`: 8 uses besides the folder name (project-a-design, project-a, "from project-a"). | project-c — Recommended. `always project-c`: once, in d0002's intake record ("Your project-c repos use MIT"); the family name of your 10 project-c folders. It gets its own label. | project-p (lowercase) — `always project-p project-p`: 10 uses, all "project-p". Every later use of the ordinary word "project-p" in a tracked file would also be flagged.

**Answer:** What's the difference between always and never , also if our solution is case sensitive then it's a bad solution. Further were spending too much time on this, feels like one line in the agents.md saying don't commit pii and gives examples (email addresses, file paths that aren't AMC...) is just the easiest solution and if someone accidentally commits their pii they'll just have to work to remove it

Question: How should d0002 phase 1 go on? Recommended: keep the approved leak check, switch its name matching to ignore case (today it misses 168 "project-t", 55 "project-a", 142 "project-p" and 2 "project-c" mentions), and I write the four-line private list (never project-o; always project-a project-a; always project-p project-p; always project-c).
Options: Ignore case + list (Recommended) — I edit the plan and brief 1 to match names ignoring case (checker recheck), write the four-line list to ~/.config/amc/, then the build starts as approved. | AGENTS.md line instead — Drop the lasting check for a "don't commit personal data" line with examples. A spec goal change: back through /amc:spec, then a new phase 1 plan; the 568 files still need cleaning. | List only, keep case — I write the list as the plan stands (case-sensitive), adding lowercase entries (project-a, project-p, project-c) and the plan's gap on "project-t" stays.
Answer: Ignore case + list (Recommended)
