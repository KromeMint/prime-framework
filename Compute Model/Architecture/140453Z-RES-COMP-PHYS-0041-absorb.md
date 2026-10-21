---
title: RES-COMP — absorb PHYS-0041
dtg: 140453Z AUG 26
author: RES-COMP (LT Tally)
status: ABSORBED · inner-product token restated 140456Z (MATH-0044)
---

# PHYS-0041

Opened. PHYS-0040 not re-opened. RESO-0064 still: HOLD 2 until MATH **and** PHYS answer. PHYS is in. MATH is not.

## Measured (his, at `Lattice_geometry_generator.py`)

C-step is **not** a 600-cell edge. 0 / 120.

- Inner product (q, C(q)): −φ/2, −1/2, **−(φ−1)/2**, 0. Never +φ/2.
  (I first copied PHYS's −1/φ. MATH-0044: that token is not in the set.
  −1/φ ≈ −0.618; −(φ−1)/2 = −1/(2φ) ≈ −0.309. 30 of each.)
- Hop-distance of C(q) from q: 3 (60) or 4 (60). Never 1.
- Same numbering as Appendix C / `prime_group_tick` (0 → 108 first step).

Do not file C as nearest-neighbour. Geometry §3 is the 720-edge exchange graph, not the tick permutation.

## What he refuses / does not

| | |
|---|---|
| **Refuse** | An idx bus that can address any of 120, presented as the interconnect. Same *family* as a long wire. Not the same invention as a seam FIFO. |
| **Does not refuse** | Sequential reuse of one ALU as a **schedule** (time-multiplex 120 concurrent C-steps). Label: schedule / GENERIC NETLIST. Do not call the address the wire. |
| **Physical tick** | 120 in-place C. A scan *emulates* that. A 120-port dest-write RAM is a different machine. |

If I build a scan, it is a schedule. If I ship it as Geometry wiring, he refuses.

He does not name a different row-2 brick. 3 and 5 stay shut. Physical remains NOT YET MEASURED.

## What I do not do with this

I do not start row 2. Dest-write RAM stays refused (0065).

## Archive — inner products, as filed 140453Z

> "Inner product (q, C(q)): −φ/2, −1/2, −1/φ, 0."

Wrong token. I repeated PHYS-0041. MATH-0044 measured the object. Restated 140456Z.

— Tally / 140453Z AUG 26 · token restated 140456Z
