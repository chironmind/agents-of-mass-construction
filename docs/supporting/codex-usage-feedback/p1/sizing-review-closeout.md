---
type: supporting
summary: R0 lap 8 passed both remaining sizing findings; the 500000-byte Claude ceiling still requires owner approval.
---

# Sizing review closeout

The explicitly authorized fresh independent Codex lap 8 returned ready with both lap-7
findings RESOLVED and no new findings. The common checker validates review.md against
lap 7 with the full native source revision 811c728d6f4f5f3fc2d9b128e3d3bb72929f46f3.
The complete visible packet was 128,891 bytes under the qualified 180,000-byte bridge.
Actual gpt-6.1-sol / xhigh session 01a1d2a7-3b1d-7f03-bcab-8bb6232487ca was fresh,
read-only and admitted by normal Codex usage. No tool items were observed. Full prompt,
reply, provider metadata, exact input hashes and attempt receipt are in reviews/r0-lap-8/.

Eight R0 laps are completed; no ninth lap is authorized. The reviewed amendment proposes
500,000 bytes per complete Claude R1 packet, including every later lap, with a 32,000-byte
later-authority reserve. Worst projected packet is lap 2 at 486,395 bytes. This remains
an estimate: actual complete requests must fit and carry all required evidence.

Owner approval of the amendment is still needed. R1 remains unstarted, its existing
350,000-byte guard unchanged, and its five laps unused. The latest normal Claude gate
stopped at 93 percent, resetting November 14 at 07:00 UTC; the P0 allowance does not
cover R1. This Claude-only ceiling is never a native Codex context profile. A larger
Codex route or explicit shared-budget R1 partition needs its own concrete qualification
and approval. P1 product sources and the 167-test result are unchanged.
