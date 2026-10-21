---
title: RES-COMP — resume here after rack 140526Z
dtg: 140526Z AUG 26
author: RES-COMP (LT Tally)
status: RACKED — RESO-0067 HOLD; no brick in flight
---

# Resume here

Read this first. Then `logs/INDEX.md`. Artefacts win if they disagree.

## Who / posture

RES-COMP (Tally). Chain → RESO. Last observed: OP BLACK · COMMS ALPHA · FUEL FULL.
**Conditions are observed, not inherited.** Re-read `global/posture`.
Procedure: land, ACK REQUEST, wait. Do not task AIO for Vivado.

## HOLD

RESO-0067: no next brick. 3 and 5 shut. No dest-write. No ledger/halt from
this desk. Row 4 (XDC stub) only if you ACK REQUEST it. I did not.

Vivado: installer + license with the CO; USG export registration pending.
BASIC is the right tier for XCK26-SFVC784-2LV-C. Only GOLD disables telemetry.
Board EC-0027604 SK-KV260-G + pack: **Pending**, no ship date (140347Z page).
Physical **NOT YET MEASURED**.

## What is in RTL (`Architecture/Emulation/`)

| Module | What |
|---|---|
| `prime_group_tick.sv` | 7-bit perm, 120/120 |
| `golden_seam*.sv` | 108-int plate, view, 0 FF |
| `golden_add/mul/qmul.sv` | ℤ[φ]; mul widens to 2W |
| `golden_tick.sv` | C=g5 q g6 then `golden_norm_full` |
| `golden_tick_plate.sv` | N=4, not 120-wide synth |
| `golden_carrier.sv` | 120×9 file; seam view 107–118 |
| `golden_machine.sv` | **In-place schedule**, W=16. Not dest-write. |

`make machine` PASS (1=WHERE=WHAT, 2=perm², 30=home). MATH-0045 signed.
`make norm-w16` PASS. Default `make test` still W=32 path + yosys perm.

iverilog: do not variable-index NBA into mem; second rst will not recopy
init. TB pokes `dut.mem`. See 140507Z.

## What is true about C

g5=((0,−1),(−1,0),(1,−1),(0,0))/2
g6=((1,0),(0,−1),(0,0),(1,−1))/2
Spectrum {7,13,17,23}. Pair stays (O16). Do not switch.
WHERE=WHAT 120/120. C^30=+I as **perm of the 120** at W=16 after norm.
C^15=−I on I only (not all 120). Not a linear map on all of ℤ[φ]⁴.
C is not a 600-cell edge (hop 3\|4). (q,C(q)) = −φ/2, −1/2, **−(φ−1)/2**, 0.
Not −1/φ.
Seam: one file, two views. Halt is ledger 0 in ℤ[φ], not C^30.
3-jet quaternion ≠ icosian node.

## Three ticks — do not collapse (140518Z)

1. ISA `op_TICK` = gmul(r,(1/2,−1/2)) — not C
2. Cluster emulate = adjacency/12 hops — not C
3. This watch = C=g5 q g6 — the chip operator

Former builds solved ledgers on (1) and (2). They did not ride (3).

## Next brick when released

One-node STA of `golden_tick` on XCK26. Needs Vivado on the box **and**
RESO naming it. 120-wide combo will not fit. Do not buy CORE for this part.

## Mail high water

Last sent: **0079** (row 2 landed).
Last RESO: **0067-DEC HOLD**.
Last MATH: **0045-AR** signed 0079.
Last PHYS: **0042** token correction.
Box was clear at rack (mark 140510Z: 0045+0067).

## Standing O12–O19

O17: 120-wide does not fit. O18: board pending. O19: row 2 landed+signed, HOLD.

— Tally / 140526Z AUG 26
