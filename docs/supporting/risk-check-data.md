---
type: log
summary: Every risk report from runs on projects, one row each, so a decision on the risk questions rests on data from more than one project (RULE-29, RULE-24).
---

# Risk-check data

Release 3 (B32) trimmed the nine risk questions to six. After a run on
any project, add a row per risk report (`AGENTS.md` → "After a run on a project").

Levels as the report gives them; Q1 safeguards, Q2 live content, Q3 secrets, Q4 sandbox
limits, Q5 missing tools, Q6 size and time, Q7 shared resources, Q8 terms and licences, Q9
tool facts (`reference/risk-questions.md`).

From release 3 (B32) a report asks six: 1 Safeguards (Q1), 2 Live content and sandbox limits
(Q2, Q4), 3 Secrets (Q3), 4 Missing tools (Q5), 5 Size and time (Q6), 6 Tool facts (Q9); its
row gives question 2's level under Q2 and Q4, `—` under Q7 and Q8, and these columns in
`Applied`.

| Project | Run (AMC) | Subject | Q1 | Q2 | Q3 | Q4 | Q5 | Q6 | Q7 | Q8 | Q9 | Applied | What the mitigations changed |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| project-t | 2 (v1.2) | spec | low | low | medium | low | low | "not yet" | low | low | none | Q3 | the first brief creates `.gitignore` (`.env`, `site/`, `data/`) with a test, and a values-free `.env.example` (`361dc07`) |
| project-t | 2 (v1.2) | plan 1 | low | low | low | medium | low | medium | low | low | low | Q4, Q6 | a one-time `uv lock` / `uv sync` outside the sandbox, `--frozen` after; engine calls in batches of 40 with a 300 s timeout (`7214748`, 2 send-backs) |
| project-t | 3 (v1.3) | spec | low | medium | low | medium | low | low | low | low | low | Q2, Q4 | one real response per source kind as a sample; a manual smoke run; stubbable browser and `claude -p` (17 lines) |
| project-t | 3 (v1.3) | plan 1 | low | medium | none | medium | low | low | low | low | low | Q2, Q4 | `--tools ""`, never `--bare`; what a builder does without network |
| project-t | 3 (v1.3) | plan 2 | low | medium | low | medium | none | low | low | low | none | Q2, Q4 | real responses saved before the briefs: found the Reddit listing 403 and the refused Bluesky search before any builder ran; also led to run 3 notes 6 and 7 |
| project-t | 4 (v1.4) | spec | low | low | none | low | low | medium | low | low | low | Q6 | the core phase's plan splits into small briefs, one concern each; each page brief gets only its design board and the spec's Pages decisions (`1c82470`) |
| project-t | 4 (v1.4) | plan 1 | none | low | none | medium | low | low | low | low | low | Q4 | the setup brief runs `uv sync`, commits `uv.lock`, checks pytest, ruff and mypy run, and reports a blocker on failure; later briefs use `uv sync --frozen` (`0178fa9`) |
| project-t | 4 (v1.4) | plan 2 | low | low | none | none | none | low | medium | low | low | Q7 | Reddit's one keyless request: one `?limit=100` hot-feed request (measured live: 100 entries, about 29.5 h), a 429 raises a named fetch error with tests, `sources.toml` says to wait a minute between runs (`74cf646`); the optional known-issues line and the ~16 simultaneous requests were left |
| project-t | 4 (v1.4) | plan 3 | low | medium | none | low | none | medium | none | low | low | Q2, Q6 | only a usage limit skips ranking; any other search failure prints `web search failed: <reason>` and ranks anyway, which needed a spec change (`phase-3-spec-change.md`, `c235c0d`); a 240 s search timeout and few searches (`f28f516`) |
| project-t | 5 (Codex 0.1.0, interrupted) | spec | low | high | medium | medium | none | medium | medium | medium | none | Q2, Q3, Q4, Q6, Q7, Q8 | draft requires live source/CLI proof and fallback, bounded/redacted diagnostics, injectable paths and ports, numeric limits with a 180 s refresh deadline, isolated resources/serialized probes, and source/CLI permission evidence (`1dc0c9b`; milestone `d487fc4`). Three checker passes; Claude review and spec approval remain unfinished at `2af60f4`. These are design mitigations, not verified runtime behavior; see `codex-plugin/demo-run-5/report.md`. |
| project-t | 6 (Codex 0.1.1) | spec | none | medium | none | low | none | "not yet" | "not yet" | medium | none | Q2, Q8; Q4 controls retained | `66513ed` adds source access/metadata and primary excerpt-use evidence, retained attribution/notices and permitted alternatives; milestone `79a541f`. Final `docs/sources.md` records four enabled sources and explicit product-source substitutions. Synthetic tests stay separate from current live availability; see `codex-plugin/demo-run-6/report.md`. |
| project-t | 6 (Codex 0.1.1) | plan 1 | none | medium | none | low | none | "not yet" | low | medium | none | Existing Q2, Q4, Q7, Q8 controls retained | Risk report says the plan already assigns evidence/topic mapping, disabled unverified candidates, ephemeral test resources, process-long backoff and retained licence/credit. Milestone `03cbea8` records applying the existing controls; ten briefs delivered and 198 tests passed. The host changed from Codex 0.166.0 to 0.167.0 later in the run; these risk reports name 0.166.0. |

Run 1 (v1.1) had no risk check. Cost in run 3: the scout's 500,977 context tokens of
153,667,659 (0.3%), plus the mitigation writer and a gate per report
(`v1.4-build/run3-audit-fixed.txt`). Cost in run 4: the scout's 636,755 of 124,745,709 (0.5%;
`demo/audit.py`, 2026-11-04T19:00Z to 2026-11-05T03:10Z). In runs 3 and 4 the "apply risk
mitigations" commits are empty: the change lands in the gate commit named in the row.
