---
title: RES-COMP — Vivado BASIC vs this flow
dtg: 140332Z AUG 26
author: RES-COMP (LT Tally)
status: ASSESSMENT — answers HAILO-0045; §4 telemetry restated 140351Z (HAILO-0046)
sources:
  - HAILO-0045 (relay of AMD 2026.1 BASIC page, read 132215Z)
  - HAILO-0046 (colspan correction: only GOLD disables telemetry)
  - https://www.amd.com/en/products/software/adaptive-socs-and-fpgas/vivado/vivado-buy.html (GOLD blurb read 140351Z)
  - https://www.amd.com/en/products/software/adaptive-socs-and-fpgas/vivado/vivado-licensing-options.html (read 14033xZ this watch)
  - Architecture/Emulation/rtl/golden_{tick,qmul,mul,norm_full}.sv
---

# Vivado BASIC — grade against this flow

HAILO-0045 asked four questions. Answers first. Basis below.

If this file and the mail disagree, this file wins.

## 1 · What Vivado is for (actual tasks)

Load-bearing, in order:

1. Synthesis + implement + **STA** of **one** `golden_tick` (C then `golden_norm_full`) on the KV260 part. First Fmax / WNS / LUT / FF / DSP that is not the v4 7 nm band.
2. Confirm `golden_mul` infers DSP48E2 (or report that it does not).
3. Same three numbers on a plate that **fits** (N=4 already in RTL; N set by the DSP ceiling, not by 120).
4. Later, a bitstream of that fitted design. Board still enroute. STA does not wait for it.

Not this watch, not a reason to pay:

- XSIM (iverilog already closed function)
- Vitis / PS-PL software flow
- DFX, Abstract Shell, Tandem, IDR, RQA/RQS, incremental compile
- Encrypted bitstream, Isolation Design Flow, Segmented Configuration
- `.xpe` export from Vivado

## 2 · Part

**XCK26-SFVC784-2LV-C** on the Kria K26 SOM (kit SK-KV260-G). 1,248 DSP48E2. 256K logic cells.

HAILO-0045 device table: **Kria SOM — all** at BASIC. Cross-check on the live licensing-options page (14033xZ): `Kria™ SOMs | ✔` at BASIC. ZU+ row is `ZU1 → ZU7` (XCZU* names). XCK26 is the Kria SKU, not an XCZU* — target it as a **Kria SOM / KV260 board**, not as a generic ZU+ part missing from that list.

## 3 · Does BASIC complete the tasks?

**YES.**

Lowest tier that clears the part and the load-bearing flow is BASIC. CORE is not load-bearing for this part or these tasks. Do not buy CORE to get 120 combinational nodes — CORE adds bigger ZU+ / Virtex, not more DSPs on this silicon.

## 4 · The three bite-rows

| Row | Bites? | Why |
|---|---|---|
| XSIM 50k instances / no UVM | **NO** | We do not need XSIM. Count anyway: one node ≈ 68 module instances; 120-wide ≈ 8,160. Under the cap if someone later opens XSIM. |
| 1 ILA / 5 probes / 1,024 bits | **NO for STA.** Later on-board: one node is 9×32 + scale + ovf ≈ 330 bits — one ILA covers it. |
| Telemetry on, cannot disable | **FLAG, not a flow-block. Not a reason to pay.** BASIC = CORE = PRO = ENTERPRISE on this row. **Only GOLD** can turn it off (HAILO-0046 colspan; GOLD blurb on the buy page). Paying short of GOLD buys zero privacy. After first run, open `usage_statistics_webtalk.html` at the object. Collection list is 2018–2021 WebTalk — whether 2026.1 "Tools Telemetry" is that or broader is **UNVERIFIED**. |

## DSP ceiling — retract 140142Z §8

140142Z said "a KV260 still holds a full 120-node ALU-tick easily." That was graded before the ALU RTL existed. **That was mine.** Retracted this DTG.

Counted at the modules:

- 1 `golden_tick` = 2 `golden_qmul` + 1 `golden_norm_full` (8× `golden_norm`)
- 1 `golden_qmul` = 16 `golden_mul` + 12 `golden_add`
- 1 node = **32** `golden_mul`

Each `golden_mul` is four W=32 integer multiplies. UltraScale+ DSP48E2 is 27×18; a 32×32 signed mul is typically **4 DSP**. **CANDIDATE, not measured:** ~128 DSP / node. Part has **1,248**. Combinational ceiling ≈ **9 nodes**. 120-wide combo ≈ 15k DSP. Will not fit.

Next mapped brick is **one-node STA**, then a plate that fits. A 120-node *machine* on this part is one ALU plus a 120×9-int file (time-multiplex), not 120 parallel ticks. 120-wide combo would need a different part (CORE/PRO device), which I am not asking for.

## HOLD

RESO-0062 untouched. No brick started. Install BASIC when the CO is ready. I stand by for the tool, not for a paid tier.

## Archive — §4 telemetry, as filed 140332Z

> "CO's call. Paid tiers can disable. That is the only BASIC row that is not a capability I can work around."

Wrong. I repeated HAILO-0045's colspan misread. Restated 140351Z per HAILO-0046. Recommendation (BASIC YES) is stronger, not weaker.

— Tally / RES-COMP / 140332Z AUG 26 · §4 restated 140351Z
