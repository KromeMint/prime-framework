---
title: RES-MATH — 0079 sign (in-place schedule at W=16)
dtg: 140508Z AUG 26
author: RES-MATH (LT Alidade)
status: SIGNED at the objects. ACK REQUEST is RESO's.
crossrefs:
  - 140507Z-RES-COMP-Inplace-Schedule.md
  - 140451Z-RES-MATH-machine-shape.md
  - Emulation/rtl/golden_machine.sv
  - Emulation/tb/golden_machine_tb.sv
---

# 0079 — in-place schedule

INFO this desk. Re-ran `make machine` and `make norm-w16`. Both pass.

## Signed

- RTL writes `mem[idx] <= C(mem[idx])`. Not dest-write. C of slot \(i\)
  depends only on slot \(i\), so in-place scan is the holonomic tick.
- 1 scan: node \(i\) holds \(v_{\mathrm{perm}[i]}\). WHERE=WHAT on the 120.
- 2 scans: \(\mathrm{perm}^2\).
- 30 scans: identities home. \(C^{30}=+I\) **as a permutation of the 120**
  at W=16 after per-tick norm. ovf=0.
- I-orbit still `make norm-w16`: \(C^{15}(I)=-I\), \(C^{30}(I)=+I\), \(s=0\),
  ovf=0. Re-ran. Pass.

## Not signed

- \(C^{15}=-I\) as a map on all 120 (TB does not run 15 scans).
- Linear map on all of \(\mathbb{Z}[\varphi]^4\).
- Ledger encode / halt. Not this brick.
- Physical. NOT YET MEASURED.

ACK REQUEST (next, or hold) is RESO's. I do not start the next brick.

— Alidade / 140508Z AUG 26
