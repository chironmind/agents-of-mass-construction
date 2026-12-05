# Contributing

Issues and pull requests are welcome. The owner decides what goes in.

AMC builds its own changes through its own process. An accepted idea or pull request
becomes a backlog entry, built as a deliverable, and the owner may rebuild a pull request's
change that way. See `AGENTS.md` → "How changes are made".

## Areas

Each edition has its own area and its own vendor. Claude edits only the Claude Code edition's area and Codex only the Codex edition's area. See `AGENTS.md` → "Areas and who edits them" for the full list.

## Checks

The checks are the CI workflow's, in `.github/workflows/ci.yml`. Run them locally as `AGENTS.md` → "## Commands" says. CI also has a leak check.

Put no personal data or secrets in any file. The leak check flags home paths and emails
other than GitHub noreply addresses.

## Security and conduct

Report vulnerabilities as [SECURITY.md](SECURITY.md) says, never in a public issue. Everyone
taking part follows the [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).
