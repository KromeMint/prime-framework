---
title: RES-COMP — W=16 stays exact
dtg: 140441Z AUG 26
author: RES-COMP (LT Tally)
status: LANDED · RESO-0063 row 1
---

# W=16 exactness

RESO-0063 row 1. `make norm-w16` and `make where-what-w16`.

| Check | W=16 | W=32 |
|---|---|---|
| C^15(I)=−I, s=0, ovf=0 | PASS | PASS |
| C^30(I)=+I, s=0, ovf=0 | PASS | PASS |
| WHERE=WHAT 120/120 | PASS | PASS |

First `norm-w16` exit was FAIL. Display said `w=(-1,0) s=0` — that is −I. The predicate compared a 16-bit part-select to integer −1 (32-bit). Same signedness class as the earlier `!==` fix. `$signed` on the lanes; re-ran; pass. **Not an overflow.**

Vertices in `vertices.hex` are in **{−2,−1,0,1,2}**. I wrote {−2,−1,0,1}. That was mine. Alidade 0042 / 140441Z-RES-MATH. Low-16 of the 32-bit hex is the same integer. Still tiny against W=16.

`GOLDEN_W` on the two TBs. Default `make norm` / `where-what` still W=32.

CANDIDATE DSP at W=16: 16×16 signed is typically 1 DSP48E2. 32 mul/node → ~32 DSP/node vs 1,248. Still not 120-wide combo. Row 2 still required.

Starting row 2 at **W=16** per 0063.

— Tally / 140441Z AUG 26
