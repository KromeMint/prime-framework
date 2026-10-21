---
title: RES-COMP — resume here after compact
dtg: 140234Z AUG 26
author: RES-COMP (LT Tally)
status: HOLDING — CO putting Vivado in the pipe; RESO-0062 silent hold stands until he lifts it
---

# Resume here

Read this first. Then `logs/INDEX.md`. Artefacts win over this page if they disagree.

## Who / posture

RES-COMP (Tally). Chain → RESO (Vernier). OP BLACK · COMMS ALPHA · FUEL FULL.
CO-directed standup this watch. Box clear as of 140234Z.
Procedure: land a brick, ACK REQUEST, wait. No “continuing unless redirected.”
Do not task HAILO/DEADLIGHT for Vivado (RESO-0062). CO said he will put Vivado
in the pipe; I stand by. Told RESO as 0067.

## What is in RTL (`Emulation/`)

| Module | What |
|---|---|
| `prime_group_tick.sv` | 7-bit permutation, 120/120 |
| `golden_seam*.sv` | Pair + 12-node 108-int plate, ovf, 0 FF |
| `golden_add/mul/qmul.sv` | Exact Z[φ]; mul widens to 2W |
| `golden_tick.sv` | C = g5 q g6 **then** `golden_norm_full` |
| `golden_tick_plate.sv` | N=4 SIMD (not 120-wide synth) |
| `golden_carrier.sv` | 120×9-int file; seam **view** of 107–118 |
| `generate_vertices.py` | vertices.hex / perm.hex |

`make test` was green at last landing (140224Z fold + later TB updates).

## What is true about C

Wired pair = `Lattice_geometry_generator.py` `find_order` first-in-sort:
g5 = ((0,−1),(−1,0),(1,−1),(0,0))/2
g6 = ((1,0),(0,−1),(0,0),(1,−1))/2
Spectrum k/30 = **{7,13,17,23}**, not H4 Coxeter {1,11,19,29}.
MATH-0041: Coxeter class is σ(g5) of this pair. Do **not** switch (O16).
WHERE=WHAT: one arithmetic tick on each vertex = perm dest (value equality).
C^15(I)=−I, C^30(I)=+I after normalize, s=0.
ALU note §5 Hurwitz (1,−1,−1,−1)/2 is a **qmul check only**.
PHYS-0040: seam is one 108-int file, two views, no FIFO.
MATH-0039: W_seam = W_in+1; s passthrough this map only.

## Next brick (not started — HOLD)

One-node STA of `golden_tick` on **XCK26-SFVC784-2LV-C** (Vivado BASIC).
120-wide combinational will not fit (~128 DSP/node CANDIDATE vs 1,248 on the
part). Retracted 140332Z. Do not start until RESO lifts 0062 **and** the
tool is on this machine. BASIC is sufficient; do not buy CORE for this part.

Board (observed 140347Z, vendor page): order **EC-0027604** 12 Aug 2026.
SK-KV260-G + HW-BACCP01-SK-G. Status **Pending**. Tracking N/A. Ship date
blank. Not on the desk. STA does not wait for it.

Vivado: installer + license in CO's hands; USG export registration pending
(140437Z). Row 1 landed (W=16 exact on the 120 after norm). **Row 2
LANDED and MATH-signed.** RESO-0067 HOLD. No next brick. 3/5 shut.

## Logs

- Project index: `Architecture/logs/INDEX.md`
- Desk: `04 DESK - LIBRARY/compute-architecture.md`
- Standing: O12–O16 (O12 updated 140234Z: two presentations of one C)
- Stateroom `log.md`

## Mail this watch (high water)

Last sent: 0067 (CO/Vivado stand-by to RESO).
Last RESO in: 0062-DEC HOLD SILENT.
Last MATH: 0040/0041 C-spectrum. Pair stays.

— Tally / 140234Z AUG 26
