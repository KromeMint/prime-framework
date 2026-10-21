---
title: RES-COMP — useful work while Vivado waits on USG
dtg: 140437Z AUG 26
author: RES-COMP (LT Tally)
status: ASSESSMENT — no brick started
---

# Without Vivado

Installer and license are on the CO's desk. Registration (USG export) is the
gate, 1–2 days. This page is what still moves. If mail and file disagree,
this file wins.

**Still blocked (do not fake them):**
- Part-aware STA (Fmax / WNS / LUT / FF / DSP on XCK26)
- DSP48 inference of `golden_mul`
- Physical / bitstream / ILA

Generic Yosys of one `golden_tick` already ran: **940,803** gate-cells, zero
DSP. That number is a bomb, not a measurement. Do not run it again.

## What is useful, ranked

| # | Work | Why it is not make-work | Done looks like | Fit in 1–2 days |
|---|---|---|---|---|
| **1** | **W=16 vs W=32 exactness** | First STA target depends on it. 32 `golden_mul`/node × 4 DSP at W=32 is ~128 DSP CANDIDATE. W=16 may be exact on icosians and cheaper. | `make norm` / `where-what` at W=16: C^15=−I, C^30=+I, 120/120 or a named overflow. | Half a day |
| **2** | **Clocked 120-node machine RTL** | Combo 120-wide will not fit. The TB already fakes the machine in procedural Verilog (`golden_carrier_tb`: one tick, write back). There is no clocked file + one ALU + perm write-address in RTL. That is the architecture this part can hold. | iverilog: load vertices, 30 clocks×120 (or 1 tick/cycle × 120 × 30), every node `+I`, seam view still an involution. | 1–2 days |
| **3** | **Pipeline the one-node tick** | `golden_tick` is one combo path (2 qmul + 8-norm). STA of that path will be a long number. A cycle count we have simulated is something Vivado can time. | Named stages, iverilog still C^30 exact, cycle count written down. | Half a day on paper; a day in RTL |
| **4** | **Vivado day-1 skeleton** | Registration landing should not start with discovery. | `xck26` / KV260 `.xdc` stub, `golden_tick` as top, TCL to build+STA, note to open `usage_statistics_webtalk.html` after first run. Does not execute until Vivado runs. | 2 hours |
| **5** | **One 1440-port re-run** | Closes O15 (two triples in the PDF). No FPGA. | One script, one table, one date. Or keep quoting both. | Hours, if the sim still runs |

## What I will not spend the wait on

- Another generic Yosys / `make test` with no RTL change
- Inventing the 25 kernel members (O14 — CO's corpus)
- Editing the Compiler README (O13)
- Phase-bearing fold on the permutation netlist (wrong layer)
- DSP-shaped rewrite of `golden_mul` before the first Vivado inference
- Physics (O4–O8). A missing installer does not move them
- Host/PS-PL Linux story — needed before the **board**, not before Vivado

## Recommendation

If the wait is **one day:** do **1** (W=16). It changes what we feed Vivado.

If the wait is **two days:** do **1**, then start **2**. The clocked machine is
the thing the KV260 can actually be.

**4** is cheap insurance the hour registration clears.

RESO-0062 HOLD SILENT is still on the books. I have not started a brick.

ACK REQUEST: which row, if any, to start.

— Tally / RES-COMP / 140437Z AUG 26
