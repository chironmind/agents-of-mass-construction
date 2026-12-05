# R6 source selection and boundary

Product pin: `9ff7fe2a50043d8be078f63ab3652463de98768c`; diff baseline:
`25622dc5e0656c9b950f9aa9215730b594f75b57`.

The approved P6 plan row names the 18 paths enumerated in `prepare.py` under `P6`.
The raw `change.diff` is the complete zero-context diff over those paths from the baseline
to the product pin and is retained as an archive. The packet includes `change.json` under
the existing lossless line-alias format, together with all referenced full changed source
bodies. Its reconstruction is verified byte-for-byte against `change.diff`.

The P6 implementation landed in commit `ea4325b60579e1750f238939cab0da35eed8e7b7`,
whose own message identifies a combined P3/P4/P6 source change. The packet therefore
reviews the full selected-path delta from that commit's parent; it does not claim that
shared-file hunks can be attributed to P6 in isolation. This is the narrowest complete
source boundary supported by the recorded plan inventory and history. Do not silently
split the shared-file changes into inferred slices.

All 18 plan-listed P6 files are included in full at the source pin, including the three
unchanged test files. Full unchanged interface context is also included for `amc_host.py`,
`amc_manage.py`, `amc_paths.py`, `amc_core.py`, `test_deliverables.py`, `test_runtime.py`,
and `test_shared_runtime.py`. Plan, C4, subject schedule, review instructions, R3
validation records and the local native-only implementation evidence are supplied as
separate inputs. R3 is independently ready at the unchanged product source; its raw reply,
attributed triage and closeout are supplied. Separate integration and release gates remain open.

The final packet adds the complete question helper, full shared context resolver and
complete shared interface definitions used by Sites. It replaces the obsolete original
plan-review instructions with this implementation request and the adopted review policy.
The three unchanged plan-listed tests and their runtime fixtures remain supplied.
