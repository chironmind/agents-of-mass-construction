---
type: log
summary: leak-binaries-and-image-review: the user's answers, word for word, on the banner commit, the social preview, a backlog entry for the leak check reading binary files, and one for reviewers that look at images.
---

Another project's name is given as its label, project-v.

**Asked:** 1. Should I commit the release close-out and the banner to local `main` as two commits, without pushing? 2. For the social preview, should I make a 1280×640 JPEG next to the original in Downloads, using Pillow through `uv run --with pillow`? That downloads Pillow into uv's cache once and installs nothing else. You'd then upload it at the computer. 3. The leak check reads binary files as text, so any image can hit a short private name by chance. Should I add that to the backlog?

**Options:** a chat question.

**Answer:** oh, that is a great point, I didn't know that, you'd have thought that chatgpt would have told me before it created them... 1. Yes 2. You can give it a try 3. yes please, and that reminds me, we also need to add to the backlog that reviewer agents need to be able to look at images and compare it to text spec, see ../project-v for example where AMC struggled because it only accepts text

**Asked:** Where does the entry 'The leak check reads binary files as text' go? (A short private name matched by chance in the banner's compressed bytes; skipping binaries would also skip real metadata leaks, so the fix needs design.)

**Options:** Next, by the push entry (Recommended): Priority Next, in 'Gates and merge' right after 'The leak check before every push', so the two leak-check items are planned together. | Later, in 'The rest': Priority Later, at the end of the roadmap. A chance hit is loud (the check fails), not silent, so it costs time rather than leaking.

**Answer:** Next, by the push entry (Recommended)

**Asked:** Where does the entry 'Reviewers look at images and compare them with the spec' go? (The Codex edition's Claude review is text-only by design and its Codex review route turns image features off; the Claude edition's texts don't mention images at all.)

**Options:** Next, under Review (Recommended): Priority Next, in the roadmap's 'Review' item, with the other reviewer entries (same-vendor reviewer, review inputs, risk per file). | Next, its own item: Priority Next, as a new roadmap item 'Visual review' right after the marketplace work, so it is a deliverable of its own sooner. | Later: Priority Later, in 'Review and context, smaller items'.

**Answer:** Next, under Review (Recommended)
