# R6 correction validation

Product candidate `068d66b7da4c974198de261a55d45622ab34e7ab` fixes R6 L1-1's standard SVG namespace refusal and R6 L1-2's nested visual brief prefix. The namespace is removed only from the validation scan, never from the saved source; real URL references and fetch/WebSocket checks still refuse. The nested regression imports an actual visual record into a builder worktree and runs the real declared-prefix diff gate.

Both new test methods failed before correction (two SVG subcase errors and the nested diff failure). After correction all17 focused checks and all564 suite tests passed: common148, Claude137, Codex279. The portable96-file bundle builds and every copied file hash matches. Common and Claude source are unchanged. The native self-test remains declined and no install, merge or hosting occurred.

The scan intentionally remains conservative: inert JavaScript URL text, ordinary external links and additional namespace declarations can still be refused. This repair does not add network dependency support or claim those formats now pass. The three separately deferred minor findings remain open. Independent follow-up is still due.
