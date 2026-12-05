---
type: log
summary: The 12 project-t proposals demo run 1 wrote into AMC's IDEAS.md by mistake; step 11 moves them to project-t's archive/amc-v1.1/PROPOSALS.md.
---

# Run 1's project-t proposals

Written by run 1's agents into the plugin's `IDEAS.md` (a fault RULE-24 now forbids). Kept
here, word for word, until v1.2 step 11 moves them into project-t's archive.

- 2026-11-01 — project-t: a per-topic minimum of slots in the daily selection so one busy
  topic cannot crowd out the others — the spec fixes the selection as curation's ranking
  alone; revisit only if a morning page shows the problem.
- 2026-11-01 — project-t: a shared HTML-strip-and-cut helper in `model.py` so the Hacker
  News fetcher can use a text-only post's `text` as its feed excerpt — the plan's Hacker
  News bullet gives stories no excerpt, and two wave-2 briefs cannot share a file.
- 2026-11-01 — project-t: honour the HTTP-date form of `Retry-After` in `HttpxTransport` —
  the plan asks only for a capped wait; the brief waits the cap for anything but whole
  seconds, and no phase 1 source is known to send a date.
- 2026-11-01 — project-t: fetch article bodies for the LLM steps' item summaries — the
  phase 2 plan summarises from title and feed excerpt; the spec allows bodies but does not
  require them, and a body per candidate is one more request per candidate each morning.
- 2026-11-01 — project-t: cut candidates by keyword scoring before the LLM steps to bound
  calls per run — the spec has the chain judge every candidate; `curation.batch` and
  `curation.timeout` bound the cost; revisit only if a morning run takes too long.
- 2026-11-01 — project-t: a lower reasoning effort or cheaper model for codex's curation
  calls — the phase 2 plan runs each CLI at the user's defaults and bounds cost with
  `curation.timeout` alone; the probe that set the defaults used 7,272 tokens for a trivial
  reply, so revisit if the subscription's quota is felt.
- 2026-11-01 — project-t: a morning-run warning when `~/.codex/config.toml` names an MCP
  server the codex command does not disable — codex has no generic switch that clears the
  table, so the phase 2 plan's default names this machine's two servers by hand; a check
  would read a file outside the repo for a one-machine project, and the plan says a new
  server needs its own line.
- 2026-11-01 — project-t: a jump link from each top of the day entry to its full entry in
  the topic section below — the phase 2 plan's short form links the headline to the article;
  a jump needs a per-entry `id`, and a page of about 30 items is short enough to scroll.
- 2026-11-01 — project-t: a run command flag that skips the LLM steps so a by-hand run can
  check the fetchers and the page without starting `claude` or `codex` — the spec's run
  command takes only `--config` and no phase asks for a run without curation; the phase 2
  run brief has the builder rely on the proving test instead of a live run.
- 2026-11-02 — project-t: read Reddit's `top/.rss?t=day` instead of, or beside, `new/.rss`,
  so a busy subreddit's best posts are seen rather than only the newest 100 (about ten
  hours at the probe's volume) — the probe record fixed `new/.rss` and did not probe `top`,
  and a second Reddit request per run meets the one-per-minute limit.
- 2026-11-02 — project-t: one Mastodon request for several hashtags through the tag
  timeline's extra-tag parameters instead of one source per hashtag — not probed; the
  phase 3 plan uses one entry per hashtag, which the instance's 300 per 5 minutes allows.
- 2026-11-02 — project-t: have `tests/test_systemd.py`'s verify test skip, not fail, where
  `~/.local/bin/uv` or `/usr/bin/nm-online` is absent, since `systemd-analyze verify` checks
  that `ExecStart`'s program exists (probe record) — the spec makes this a one-machine
  project and the phase 3 plan names only the two skips (no `systemd-analyze`, no
  `XDG_RUNTIME_DIR`); revisit only if the tests ever run elsewhere.
