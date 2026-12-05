---
type: supporting
summary: Exact local packet proposed for external Claude plan review; transmission awaits explicit payload authorization.
---

# Proposed external review payload

Destination: Anthropic Claude through the existing Claude Code CLI subscription route.
Requested model/effort: `claude-opus-5-5` / `xhigh`. No tools; safe/restricted mode; empty external working directory.
Packet: 26 named repository files, 360,174 prompt bytes plus 1,497 review-schema bytes.
Prompt SHA256: `673740a711e6349590b558c564e02ba400e28e59ca60528b0b373b1b49e8e4ac`.
No credentials, environment values, Git history, native transcripts or live-project documents are included.
The packet includes the user feedback quoted in the planning record and the listed private AMC repository source.

The exact prepared prompt is local in `dump/prepared-plan-prompt.md`; the schema is `common/schemas/review.schema.json`.
Follow-up laps would send revised planning records, prior reviewer findings and bounded fix diffs within this same scope.

| File | Bytes | SHA256 |
|---|---:|---|
| `docs/supporting/codex-usage-feedback/interview.md` | 786 | `c52029cc463d56bb5a9460ce4056ede5fef4a7a81f2d75b2c7054eacb583c70d` |
| `docs/supporting/codex-usage-feedback/proposal.md` | 13343 | `aec919da052736fe1b37d1672341314bde24b754ac0a59a0b65d7cc27cb3d7d4` |
| `docs/supporting/codex-usage-feedback/plan.md` | 18760 | `eb0f48543f9b93e9daca1c646aeb15855d44dc01f3912a4429be46b6cd6529a0` |
| `docs/supporting/codex-usage-feedback/contracts.md` | 12719 | `2ace45aa46c56c412d73eb42174d45e98c283b942da17fa79c03ac368c384b91` |
| `docs/supporting/codex-usage-feedback/charter-proposal.md` | 3946 | `5edfd294d9a70483be002a66c77964afca9cf82b17dfda530ea5cea812db3d9e` |
| `docs/supporting/codex-usage-feedback/risks-and-validation.md` | 5191 | `18ad586fd132d8f53a4feecbae3928d762a0cc66c66f89ccbf0ab9df4df08d43` |
| `docs/supporting/codex-usage-feedback/claude-handoff.md` | 1838 | `164944652132e8000c506125234434dce73e83ceb6e3256eeb145fbde5afb701` |
| `AGENTS.md` | 3824 | `7590cfde8ee8a3772ae04913542ad4afe2e5acf5f6709aef9ba1b135d8abb118` |
| `codex/AGENTS.md` | 1574 | `db4969cdb6f456e26ac7558a10462403112fbcf860f0e52c8a46ebe23f789d03` |
| `common/CHARTER.md` | 19927 | `6c7876a8b579274d4b9a2536865e528734b418e3d70aff66717a01b3604c1e05` |
| `common/GLOSSARY.md` | 11469 | `044e5f2c25eeda426785051a4d6ac38d59e8b610bc470b5bf9922d8ed09e8701` |
| `codex/CHARTER.md` | 2823 | `698eef65d45183ecef24d3f1de0b0eed73a5fa24f1a4ffb4364143fd529c6ce3` |
| `claude/CHARTER.md` | 2657 | `bf6e3c728b76d68e17c47c203fe1c6d5557db352e4ff1eb31e44b03fd8f222d1` |
| `common/scripts/amc_check.py` | 54390 | `fee28ba16bd12116e429fb2a9e8888c7c2c5501df156d62ac466ed4a08479726` |
| `codex/scripts/amc_manage.py` | 25173 | `93afe740b9ed2e58a732779ffdf71a179f7801cd20832e609edcb687442aaf5e` |
| `codex/scripts/amc_state.py` | 10515 | `8dcccbfe03ccf6e13e72f851872e36494494ed8c694d747fc1fb096b6cf0069c` |
| `codex/scripts/amc_run.py` | 39517 | `dab0db745a8411c12005eabd34ec72443cef0d05c21dda3807cb5978bffdffba` |
| `codex/scripts/amc_pbbm.py` | 7834 | `89246de24d801fd1390da982ad115f6b10623aebd15988f65f17ba7ee317711b` |
| `codex/scripts/amc_review.py` | 20921 | `0acb258d7d205536f5342a6330d867832054d29fda8d2c30f24739d7d99356ab` |
| `codex/scripts/amc_evidence.py` | 6958 | `c7c02f27cadddf46cef789ba4625de2a45bd208b61cf8371dec37be8ca5a3b47` |
| `common/reference/session.md` | 10747 | `1452c2937f619717b740501b566d13b1f6dee2de1a5f8db75f511876076d6545` |
| `common/reference/stages/intake.md` | 5057 | `7787e8b9537c77a24e261f9baa41c025ab002570227bba2942db5e54b737e6c1` |
| `common/reference/stages/spec.md` | 3579 | `39cd69b6f69afbbdfacff16643607cbdae565e522e50b9da777f91a3e3764e34` |
| `codex/reference/host-codex.md` | 28235 | `ada13b47712330408758db4ef8c51c71e2b57cb853a66ead2e03758e670de91e` |
| `codex/codex-defaults.json` | 262 | `45c94009234f3105787423bbe89d0788b2c563dd9c3d63373756ec0cf91930fa` |
| `claude/reference/host-claude.md` | 20151 | `be9301dcfe111cec554502169bb777da07391bf245ea12b36fdd77a86399867a` |
