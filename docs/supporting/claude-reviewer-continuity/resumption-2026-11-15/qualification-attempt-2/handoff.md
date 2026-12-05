# RC2 native qualification attempt 2 — existing step 8

Resume Claude author session ccf6b9d7-594c-4b5b-b2ca-f79abe6f0cb6 after root signs the corrected candidate. Check ../fixture-correction/implementation-validation.json and its exact source hashes against HEAD before any model call. The fixed common-baseline fixture is the only production correction. The old failure is retained byte-for-byte in ../qualification-attempts/attempt-1/; do not change its records, attempts, fixture or logs.

Execute the existing N1-N7 handoff ../qualification-authoring/handoff.md with these new attempt paths:
- Work script: this folder's native_cases.py (identical to the prior driver except path separation).
- Synthetic fixture: ~/.local/share/amc/rc2-native-qualification-attempt-2/fixture.
- Private logs: docs/supporting/codex-usage-feedback/dump/rc2-native-qualification-attempt-2/ (work/ for the driver).
- Canonical final record: docs/supporting/claude-reviewer-continuity/rc2-native-qualification.json (the failed original is signed and archived).
- Work result, validation, and any receipt builder: this folder only.

Use the existing driver instead of rediscovering the cases or rewriting the adapter. Setup once; gate n1 for 7 calls; n1 once. Verify actual results and independent per-thread problems. After N1 PASS commit its real qualified receipt in the synthetic fixture before N2. Gate n2 for 1; n2 once; fix the synthetic arithmetic; gate n3 for 1; n3 once; gate n4 for 2; n4 once; gate n5 for 1; n5 once; n6 and n7 need no model calls. Twelve fresh native threads maximum in this attempt. Check each result before proceeding. Do not silently repeat a failed case or add retries. Any usage gate stop preserves progress and returns. No admission/reserve/ceiling changes.

No production code corrections, refactors, plan/sizing review or independent implementation review. A demonstrated case failure stops the batch for root's triage. Native reasoning content remains unread: inspect only metadata, counters, allowed events, tool activity and final replies. Kill only the driver-owned helper at its documented N4/N5 boundaries. Do not inspect or edit unrelated docs/supporting/claude-usage-feedback/.

On all seven cases passing, record each actual outcome, source binding, all thread/turn IDs, admission and counters, per-thread boundary proof and hashes of retained native/private evidence in the existing <=25000-byte canonical record. No invented cases or omitted failures. Do not arbitrarily trim evidence to fit: summarize with path/hash references to retained full evidence. Save actual per-case detailed records durably in this folder if useful; raw native streams remain private. The record format may be compact while retaining every required fact. The previous build_record.py is specifically for FAIL evidence and must not be reused to assert PASS.

Only after success may you add the narrowly verified facts to claude/AGENTS.md, already in approved inventory. No other product edits. Root signs the AMC checkout; do not mutate its Git. You may commit the synthetic fixture as the existing driver requires. Save result.md and validation.json with actual outcomes and commands, source hashes, receipt SHA, native versions and the AGENTS change. No need to rerun the three suites if product source remains unchanged beyond the permitted documentation entry; source checks and plugin validation on that entry are sufficient. Return promptly after the finite cases; no further investigation or audits beyond their requirements.
