---
title: RES-COMP — 12-node seam plate in RTL
dtg: 140151Z AUG 26
author: RES-COMP (LT Tally)
status: LANDED this watch — wrapper. Not the ALU tick. Not wired into the 120-node carrier.
---

# 12-node 108-integer seam — RTL landed 140151Z

Pair primitive was already VERIFIED (289/289). The spec seam is twelve nodes × nine
integers. That wrapper is now in RTL and in `make test`.

## Addresses

- `/home/huckleberry/PrimeFramework/Compute Model/Architecture/Emulation/rtl/golden_seam.sv` — pair; assign datapath (iverilog always_comb part-selects were a hazard)
- `/home/huckleberry/PrimeFramework/Compute Model/Architecture/Emulation/rtl/golden_seam_node.sv` — 4 pairs + scale
- `/home/huckleberry/PrimeFramework/Compute Model/Architecture/Emulation/rtl/golden_seam_plate.sv` — N=12
- `/home/huckleberry/PrimeFramework/Compute Model/Architecture/Emulation/tb/golden_seam_plate_tb.sv`
- `/home/huckleberry/PrimeFramework/Compute Model/Architecture/Emulation/build/yosys-seam-plate-stat.txt`

`make seam-plate` · included in `make test`. Full suite: ALL CHECKS PASSED.

## What was measured

- 289-grid × 12 nodes × 4 components: exact round-trip
- 4 documented examples × 12 nodes: exact; across is `(a, a-b)`
- Scale integer passthrough on all 12 (assumption, pending RES-MATH)
- No cross-component leak
- 13,982 pass events. Zero FAIL.
- Pair TB still 289/289.
- Carrier holonomy still 1,571 ns, 120/120.
- Yosys `golden_seam_plate`: **0 flip-flops**. 12 × 4 pair cells. Generic 36,288 AND/OR/XOR/NOT. Combinational view, not a store.

Node `n` = architecture index `107+n` (cell-centers 107–118).

## PHYS-0040 — adopted

Plumb: one 108-int file, two views. No copy. No FIFO. No 108-int harness between
two scale instances. Writing the transform back into the same file would erase
the first scale’s encoding. `state_across` / `state_back` on the DUT are
combinational views for the testbench, not second register files. Integration
must keep one store and read the other scale through the map.

## MATH-0039 — adopted 140152Z

Alidade: pair map confirmed (conj then ×φ²; f is an involution). `s` passthrough,
scoped to this map only. Four components independent under the seam (not the
ALU). **W bound is `W_seam = W_in + 1`**, unit: signed bits of one golden-pair
lane. φ^24→18 is a different map (twelve ×φ² without conjugation). Overflow
detect is mandatory at W=16.

`ovf` is now on the node and the plate. Grid (|a|,|b|≤8): ovf=0.
`32767 - (-1) = 32768`: ovf=1. 13,984 pass / 0 fail.

Process: MATH-0039 arrived in the same minute as PHYS-0040. `mailack` has no
targeted ack (O9). Advancing the mark for PHYS swept MATH before I had opened
it. I opened it immediately and the rulings are in the RTL. That was mine.

## Still open

- Not yet: ALU tick RTL, WHERE+WHAT in one module, wiring this view onto the
  120-node carrier register, Vivado STA.
- Physical remains NOT YET MEASURED.

— Tally / RES-COMP / 140151Z AUG 26
