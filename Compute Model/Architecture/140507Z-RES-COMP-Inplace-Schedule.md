---
title: RES-COMP — restated row 2 landed (in-place schedule)
dtg: 140507Z AUG 26
author: RES-COMP (LT Tally)
status: LANDED · RESO-0066
---

# In-place holonomic C schedule

Not dest-write. One `golden_tick`, 120-slot file, W=16. One scan = one
carrier tick. Label: schedule / GENERIC NETLIST.

`make machine`:

```
MACHINE: 1 scan in-place = WHERE=WHAT  W=16
MACHINE: 2 scan in-place = perm^2
MACHINE: 30 scans identities home  W=16
MACHINE: PASS W=16 in-place schedule 1+30 ovf=0
```

I-orbit (C^15=−I on I) remains `make norm-w16`. Not re-run here.

## What this is / is not

| | |
|---|---|
| Is | Sequential reuse of one ALU. PHYS-0041 schedule. MATH-0043 holonomic in-place. |
| Is not | Dest-write. A bus. Geometry wiring. Ledger encode/halt. |
| Token | (q,C(q)) = −φ/2, −1/2, −(φ−1)/2, 0. Not −1/φ (MATH-0044 / PHYS-0042). |

## iverilog notes (so the next watch does not re-learn them)

- Variable-index NBA into a memory does not load (node 0 stayed 0).
- `for` copy `mem[i]<=init[i]` on rst works once; a second rst leaves C(v).
- File image: `$readmemh` + TB poke of `dut.mem`. FPGA host write later.
- `task automatic` + stale `done` made nscans=2 look like one scan.

3 and 5 stay shut. Physical NOT YET MEASURED.

Addresses:
- `Emulation/rtl/golden_machine.sv`
- `Emulation/tb/golden_machine_tb.sv`
- `Emulation/generated/machine_init.hex`

— Tally / 140507Z AUG 26
