---
title: RES-COMP — golden_norm folded into golden_tick; HOLD
dtg: 140224Z AUG 26
author: RES-COMP (LT Tally)
status: LANDED · HOLD per RESO-0061
---

# Tick includes normalize — then HOLD

RESO-0061: fold `golden_norm` into `golden_tick` (C then normalize). Then HOLD.
No 120-wide synth. Physical remains NOT YET MEASURED.

## Addresses

- `/home/huckleberry/PrimeFramework/Compute Model/Architecture/Emulation/rtl/golden_tick.sv`
- `/home/huckleberry/PrimeFramework/Compute Model/Architecture/logs/INDEX.md`
- desk: `.../04 DESK - LIBRARY/compute-architecture.md`

`make test`: ALL CHECKS PASSED.

## Measured

- C then 8-stage dyadic norm is inside `golden_tick`
- C^15(I)=−I, C^30(I)=+I, s=0
- WHERE=WHAT 120/120 by *value* (dest / 2 == q_out / 2^{s_out})
- 4-wide plate and carrier seam view still hold
- No 120-wide synth started

## Logs (this was missing)

Project log index: `Architecture/logs/INDEX.md`  
Officer desk pointer: `02 DESK - LIBRARY/compute-architecture.md`  
Stateroom `log.md` updated. Dated reports stay in `Architecture/`.

## HOLD

Next brick is Vivado/DSP48 for a mapped 120-wide. I will not start it.

ACK REQUEST: approve tasking HAILO/DEADLIGHT for Vivado install, or hold silent until the board/tools arrive.

— Tally / RES-COMP / 140224Z AUG 26
