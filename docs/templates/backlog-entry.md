---
type: template
summary: One docs/BACKLOG.md entry - the owner's words, priority, status, what is known and still missing. Copy the block below the line, fill every field, and run `python3 tools/backlog.py check`.
---

# Backlog entry template

Rules, in brief (`AGENTS.md` → "Backlog" has the whole of them):
- **Ids** are `B<n>`, the next number, never reused. Entries never move; `tools/backlog.py list` sorts them.
- **Your words** are copied, never retyped. Copy them from a plan or record in the repo; that file must hold no backlog entries. `check` refuses a quote that is not word for word in the file it cites. An option the owner picked in a dialog is labelled `option you chose`; it is not the owner's words beyond the question it answered.
- **Only AMC's own problems.** A project's run is evidence, never the design. Write the entry as what AMC's texts or scripts do or fail to say. If the fix would live in the project (its checks, caches, settings or code), it is not an entry.

---

## B<n> · <title, a few words>

- Priority: <Now | Next | Later | Known gap>
- Status: <open | paused | planned | approved | built | done | closed>
- Date: <YYYY-MM-DD, the first time the owner raised it>
- Source: <repo path> (<label>); <repo path> (<label>)
- Area: <common | claude | codex | shared | repo | charter>
- Plan: <none | repo path to the plan>

### Your words
- <YYYY-MM-DD> · <repo path> · <label, or "option you chose">
  > <the quote, copied>
- none recorded · <where the idea came from>

### What is known
- <facts, measured or read, with where they come from>

### What is still missing
- <what planning must find out, or "nothing">
