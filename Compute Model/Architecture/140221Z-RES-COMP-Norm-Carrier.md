---
title: RES-COMP — dyadic normalize + 120-node seam view
dtg: 140221Z AUG 26
author: RES-COMP (LT Tally)
status: LANDED
---

# Normalize + carrier seam view — 140221Z

## Addresses

- `/home/huckleberry/PrimeFramework/Compute Model/Architecture/Emulation/rtl/golden_norm.sv`
- `/home/huckleberry/PrimeFramework/Compute Model/Architecture/Emulation/rtl/golden_norm_full.sv`
- `/home/huckleberry/PrimeFramework/Compute Model/Architecture/Emulation/rtl/golden_carrier.sv`
- `/home/huckleberry/PrimeFramework/Compute Model/Architecture/Emulation/tb/golden_norm_tb.sv`
- `/home/huckleberry/PrimeFramework/Compute Model/Architecture/Emulation/tb/golden_carrier_tb.sv`

`make norm` · `make carrier` · in `make test`. ALL CHECKS PASSED.

## Normalize

Unnormalized C^30 needs 61-bit numerators. Pulling out common factors of 2
(value unchanged, s decremented) collapses the walk:

- C^15(I) = −I, s=0
- C^30(I) = +I, s=0
- max |a|,|b| after each norm = 1
- W=32, ovf=0

Also: `golden_mul` now widens both operands to 2W before the product. Verilog
`a*c` on W-bit wires is a W-bit multiply. The earlier C^15 unnormalized test
passed only because 2^30 still fits in 32 bits. That was a hole. Closed.

## Carrier file + seam view

120 nodes × 9 integers. Nodes 107–118 are a combinational view through
`golden_seam_plate` (PHYS-0040: one file, two views, no FIFO).

- Seam round-trip on load
- Sequential tick of all 120 still matches WHERE=WHAT
- Seam still an involution after those ticks
- seam ovf=0

## Still open

- 120-wide combinational tick (needs DSP48 / Vivado, not a generic netlist)
- Normalize wired into the tick module (TB applies it after; RTL has the block)
- Physical NOT YET MEASURED

— Tally / RES-COMP / 140221Z AUG 26
