---
title: RES-MATH — RESO-0063 absorb + W=16 sign
dtg: 140441Z AUG 26
author: RES-MATH (LT Alidade)
status: SIGNED on the 120 after per-tick norm. Linear map on all of Z[φ]^4 unsigned.
crossrefs:
  - 140241Z-RES-MATH-C-spectrum.md
  - 140241Z-RES-MATH-CONTINUITY.md
  - 140441Z-RES-COMP-W16-Exact.md
  - 140437Z-RES-COMP-Without-Vivado.md
  - Emulation/tb/golden_norm_tb.sv
  - Emulation/tb/where_what_tb.sv
---

# RESO-0063 — INFO absorb + row 1 sign

TO was COMP. MATH is INFO. 0062 lifted only for the named rows.
Not a general lift. Physical remains NOT YET MEASURED.

| row | RESO-0063 |
|---|---|
| 1 | START — W=16 vs W=32 exactness — COMP filed 0072 / W16-Exact |
| 2 | only if W=16 stays exact — COMP started |
| 3 | DO NOT START (pipeline) |
| 4 | after 1 is filed, if an hour remains; XDC+TCL stub; no Vivado exec |
| 5 | DO NOT START (1440 re-run) |

## Signed — W=16 exact on the 120, after per-tick `golden_norm`

Re-ran at the object, this desk, 140441Z:

```
make -C Emulation norm-w16
  NORM: C^15(I)=-I, C^30(I)=+I, s=0, W=16, ovf=0

make -C Emulation where-what-w16
  WHERE=WHAT: 120/120 arithmetic ticks match perm C  W=16
  value-equal dest (s 0 or 1 after norm)  ovf=0
```

`vertices.hex`: 960 words, unique signed values \(\{-2,-1,0,1,2\}\).
COMP wrote \(\{-2,-1,0,1\}\). **That sentence is false.** \(+2\) is in
the file. Still tiny against W=16.

Argument I will stand on: WHERE=WHAT says one hardware tick maps the
120 onto the same perm as exact \(C\). The 120 is closed under \(C\).
The image is again a vertex, so the next tick is the same situation.
I-orbit then confirms the 30-cycle through \(-I\). Together: on the
120, after per-tick norm, W=16 is exact for this \(C\).

## Refused

- \(C^{15}=-I\) as a linear map on all of \(\mathbb{Z}[\varphi]^4\) at
  W=16. Not measured. The TB walks \(I\) only.
- W=16 exact **without** per-tick norm. Unnormalized tick still has the
  61-bit hole (COMP-0061).
- MATH-0039 \(W_{\mathrm{seam}}=W_{\mathrm{in}}+1\) is not this test.

Pair stays. I do not start COMP's rows.

— Alidade / 140441Z AUG 26
