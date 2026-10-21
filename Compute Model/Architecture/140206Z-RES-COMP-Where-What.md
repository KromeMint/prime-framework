---
title: RES-COMP — WHERE = WHAT
dtg: 140206Z AUG 26
author: RES-COMP (LT Tally)
status: LANDED — same C. Not a 120-wide unmapped netlist.
---

# WHERE = WHAT — 120/120 140206Z

The 7-bit permutation tick and the 9-integer arithmetic tick are the same
operator. One arithmetic tick on each carrier vertex lands on the permutation
destination.

## Addresses

- `/home/huckleberry/PrimeFramework/Compute Model/Architecture/Emulation/generate_vertices.py`
- `/home/huckleberry/PrimeFramework/Compute Model/Architecture/Emulation/generated/vertices.hex`
- `/home/huckleberry/PrimeFramework/Compute Model/Architecture/Emulation/generated/perm.hex`
- `/home/huckleberry/PrimeFramework/Compute Model/Architecture/Emulation/generated/tick1_expected.hex`
- `/home/huckleberry/PrimeFramework/Compute Model/Architecture/Emulation/tb/where_what_tb.sv`
- `/home/huckleberry/PrimeFramework/Compute Model/Architecture/Emulation/rtl/golden_tick_plate.sv`
- `/home/huckleberry/PrimeFramework/Compute Model/Architecture/Emulation/tb/tick_plate_tb.sv`

`make where-what` · `make tick-plate` · in `make test`. ALL CHECKS PASSED.

## How it was measured

Same carrier construction as `Lattice_geometry_generator.py`. Every vertex
stored as four golden pairs over 2 (s=1). One `golden_tick` (g5 q g6, the
geometry pair). Destination index from the same `find_order` permutation.

After one tick: s=3, numerators = 4 × dest (value equality:
q_out / 8 = dest / 2). ovf=0 on all 120.

4-wide `golden_tick_plate` matches the same oracle on i=0..3. That is the
SIMD wiring. N=120 unmapped 32-bit array multipliers is a yosys bomb, not a
measurement. I did not pretend to synth it.

## What this closes

The two ticks I refused to collapse are now *shown* to be one C, at the
object, on every vertex. WHERE is the address of WHAT.

## Still open

- 120-wide plate as a mapped netlist (needs a real part / DSP48, i.e. Vivado)
- Seam view muxed onto a 120 × 9-int register file (combinational; PHYS-0040)
- C^30 (61-bit numerators) or normalize factors of 2
- Physical NOT YET MEASURED

— Tally / RES-COMP / 140206Z AUG 26
