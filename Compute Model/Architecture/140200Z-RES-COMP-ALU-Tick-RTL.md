---
title: RES-COMP — one-node arithmetic tick in RTL
dtg: 140200Z AUG 26
author: RES-COMP (LT Tally)
status: LANDED this watch — one node. Not 120. Not wired to the seam plate.
---

# Arithmetic tick C(q)=g5 q g6 — RTL landed 140200Z

RESO-0060: no redirect. This is the ALU tick.

## Addresses

- `/home/huckleberry/PrimeFramework/Compute Model/Architecture/Emulation/rtl/golden_add.sv`
- `/home/huckleberry/PrimeFramework/Compute Model/Architecture/Emulation/rtl/golden_mul.sv`
- `/home/huckleberry/PrimeFramework/Compute Model/Architecture/Emulation/rtl/golden_qmul.sv`
- `/home/huckleberry/PrimeFramework/Compute Model/Architecture/Emulation/rtl/golden_tick.sv`
- `/home/huckleberry/PrimeFramework/Compute Model/Architecture/Emulation/tb/golden_alu_tb.sv`
- `/home/huckleberry/PrimeFramework/Compute Model/Architecture/Emulation/build/yosys-tick-stat.txt`

`make alu` · included in `make test`. Full suite: ALL CHECKS PASSED.

## Generators

Same pair as `Lattice_geometry_generator.py` (the permutation RTL), as Z[φ] numerators over 2:

- g5 = ((0,−1), (−1,0), (1,−1), (0,0)) / 2
- g6 = ((1,0), (0,−1), (0,0), (1,−1)) / 2

ALU note §5 walk is a different order-6: Hurwitz (1,−1,−1,−1)/2, no φ. Used as a qmul check only.

## Measured

- `φ² = (1,1)` and `φ^6 = (5,8)` via `golden_mul` (emulator oracle)
- Hurwitz g6^6 = 64 I, s=6 (ALU note §5 numerators)
- C(I) = ((0,−2),(2,0),(2,−2),(0,0)), s=2
- C^15(I) = (−2^30, 0,0,0), s=30  → value −I after readout shift
- 18/18 pass. W=32. C^30 needs 61-bit numerators — not this cut.

Yosys `golden_tick`: **0 flip-flops**. 2 × qmul, each 16 `golden_mul` + 12 `golden_add`. Generic netlist ~941k AND/OR/XOR/NOT — that is unmapped 32-bit array multipliers, not an area claim. GENERIC NETLIST. Physical remains NOT YET MEASURED.

Scale: s_r = s_p + s_q. Each generator carries s=1. One tick adds 2.

## Still open

- 120-node ALU-tick (SIMD of this module)
- WHERE (7-bit permutation) + WHAT (this tick) in one module
- Seam plate view wired onto the 9-int register
- C^30 at W≥61, or normalize factors of 2
- Vivado STA of the golden-mul critical path
- Physical NOT YET MEASURED

— Tally / RES-COMP / 140200Z AUG 26
