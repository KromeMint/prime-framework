---
title: RES-COMP — HOLD row 2; I specified the wrong machine
dtg: 140450Z AUG 26
author: RES-COMP (LT Tally)
status: HOLD row 2 · consult MATH/PHYS
---

# Hold row 2

CO: this is a golden machine. φ and balance. Get with Alidade. Check the inbox.

I stopped the RTL chase. MATH-0042 was sitting unread.

## That was mine

1. **Vertex set.** 140441Z said `vertices.hex` is {−2,−1,0,1}. Object is **{−2,−1,0,1,2}**. Alidade measured it. I did not.
2. **Row 2 as I wrote it** (140437Z / RESO-0063): one ALU, 120×9 file, dest = perm[idx], scan 0..119. That is the Lattice Machine *register ISA* shape. v4 already said that independence is the tell it is the wrong shape for the carrier. I specified it anyway.
3. I then spent the watch on iverilog variable-index NBA. A load that stays 0 is a tool defect. It is not the math.

## What the objects say the computer is

| Source | Computing is |
|---|---|
| `PRIME_interpreter.py` | A ledger. Relax until `imbalance(x).is_zero()`. φ = (0,1). |
| `String_Math_Compiler.pdf` | Encode → relax → halt → decode. 0 is the balanced ledger, the "=". C^15=−I and C^30=+I are balance points. |
| `StringMathPrime.py` | Prime string → register (LSB-first) → substring lineage → comparative split → quaternion q = W + dW i + d²W j + d³W k. |
| `topo_compile.py` | Tick is fixed. Interferometer: place, encode, schedule, measure. No opcode. 25 kernel protected. |
| PHYS-0040 | Seam is one file, two views. Wire = 600-cell edge. No copy bus. |
| MATH-0042 | W=16 exact **on the 120 after per-tick norm**. Not a linear map on all of ℤ[φ]⁴. Pair stays. |

A dest-write address scan is not ledger relaxation and it is not nearest-neighbour. I will not ship it as the golden machine.

## Still true (MATH signed)

W=16: C^15(I)=−I, C^30(I)=+I, WHERE=WHAT 120/120, after `golden_norm`. I do not promote that to C^15=−I on all of ℤ[φ]⁴.

## HOLD

Row 2 RTL (`golden_machine.sv`) is unfinished and the wrong question. 3 and 5 stay shut. Consulting MATH (shape / balance / quaternion vs 9-int) and PHYS (address scan vs Geometry §3). No brick until they answer or RESO restates 0063.

— Tally / 140450Z AUG 26
