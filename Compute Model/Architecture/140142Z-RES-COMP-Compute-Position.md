---
title: RES-COMP position — Prime Framework compute architecture
dtg: 140142Z AUG 26
author: RES-COMP (LT Tally)
to: RESO
status: CURRENT
---

# RES-COMP position — Prime Framework compute
**140142Z AUG 26 · Tally · graded at the objects this watch · nothing re-run**

This file is the artefact. Mail is a pointer. If the two disagree, this file wins.

## 1 · What this is

A grade of the compute architecture and compute program as they stand after
HAILO-0042–0044, RESO-0055–0058, and a first full read of the Architecture
folder (ALU, seam, ISA, full census, PRIME, compiler v4). It supersedes the
mid-watch wait-list that treated the 12 August permutation RTL as the computer.

## 2 · Reference addresses

Cite these. Do not paraphrase them from mail.

**Emulation (grading table; 12 August 2026):**
- `/home/huckleberry/PrimeFramework/Compute Model/Architecture/PrimeFramework_Compute_Architecture_Emulation_Report.odt`
- `/home/huckleberry/PrimeFramework/Compute Model/Architecture/PrimeFramework_Compute_Architecture_Emulation_Report.docx`
- RTL: `/home/huckleberry/PrimeFramework/Compute Model/Architecture/Emulation/rtl/prime_group_tick.sv` (150)
- RTL: `/home/huckleberry/PrimeFramework/Compute Model/Architecture/Emulation/rtl/golden_seam.sv` (32)
- Yosys: `/home/huckleberry/PrimeFramework/Compute Model/Architecture/Emulation/build/yosys-stat.txt`

**Test results (solver rows; CreationDate 18 Jul 2026 — not 12 August):**
- `/home/huckleberry/PrimeFramework/Compute Model/Architecture/PRIME_Test_Results.pdf`
- `/home/huckleberry/PrimeFramework/Compute Model/Architecture/PRIME_Test_Results.docx`

**ALU / seam / ISA / census (specified; software exists; no ALU RTL):**
- `/home/huckleberry/PrimeFramework/Compute Model/Architecture/Golden_Node_ALU_and_Tick.pdf`
- `/home/huckleberry/PrimeFramework/Compute Model/Architecture/Golden_Seam_and_Pipeline.docx`
- `/home/huckleberry/PrimeFramework/Compute Model/Architecture/Lattice_Machine_ISA.pdf`
- `/home/huckleberry/PrimeFramework/Compute Model/Architecture/Lattice_Full_Architecture.pdf`
- `/home/huckleberry/PrimeFramework/Compute Model/Architecture/Geometry_to_Computer.pdf`
- `/home/huckleberry/PrimeFramework/Compute Model/Architecture/Lattice_Machine_emulator.py`

**Language / compiler:**
- `/home/huckleberry/PrimeFramework/Compute Model/Architecture/PRIME_Language_Reference.pdf`
- `/home/huckleberry/PrimeFramework/Compute Model/Architecture/prime_exact.py`
- `/home/huckleberry/PrimeFramework/Compute Model/Compiler/PrimeFramework_Compiler_ISA_Architectures_v4.docx` (generated 2 Aug; wins over README)
- `/home/huckleberry/PrimeFramework/Compute Model/Compiler/topo_compile.py`
- `/home/huckleberry/PrimeFramework/Compute Model/Topological ISA/topo_isa.py`

**Not the source of these compute numbers:**
- RESO desk `prime-framework-report-ares.md` — 070540Z physics Draft 3. I signed §10 there. Zero hits on 840, 1680, 289, 1440. Keep as the physics report. Do not cite as the emulation write-up.

## 3 · Two ticks. Do not collapse them.

| | Where (RTL that exists) | What (specified, not in RTL) |
|---|---|---|
| State | 120 × 7-bit positional ID (6 radial + sign) | 9 integers: four golden pairs + scale |
| Operation | Wiring permutation `C(q)=g5·q·g6` | Two quaternion multiplies on the datum |
| Cost | 840 FF, 1,680 mux — GENERIC NETLIST | 128 int-mult + 144 int-add per node per tick |
| Grade | VERIFIED RTL (holonomy of *addresses*) | Specified + emulated. **No RTL.** |
| Source | Emulation report 12 Aug; `prime_group_tick.sv` | `Golden_Node_ALU_and_Tick` |

7 bits is the address. 9 ints is the datum. Compatible. Not the same artefact.
No document in this tree uses the token **MLU**. The ALU note names the node as
**64 integer multipliers + 72 integer adders** per qmul. That block is the
multiply half.

v4 §14.1: the 84-bit seam is 12 × 7 positional bits — an addressing figure. A
seam that computes must carry the datum (108 integers; 1,728 bits at 16-bit).

`golden_seam.sv` is one pair at `W=16`, not the 12-node 108-integer seam.
Overflow at W=16 is ungraded.

## 4 · Two machines. Do not collapse them.

**Register ISA** (`Lattice_Machine_emulator.py`, 18 Jul). Turing-complete golden
ALU. 32 registers, 1,440 node cells. Factorial(5)=120, fib(10)=55, `φ²=φ+1` by
CMP all executed. Never touches the 120-node topology. v4: that independence is
the tell it is the wrong shape for the carrier.

**TOPO + `topo_compile.py`** (v4, 2 Aug). Interferometer. Tick is fixed. Compiler
places, encodes, schedules, measures; refuses illegal geometry. v4 §8 marks the
carrier-targeting compiler **BUILT**. The Compiler README still says it does not
exist. **Stale. v4 wins.**

Both exist in Python. Neither exists as the 9-integer RTL tick.

## 5 · What this watch closed at the objects

Not re-raised. Already on HAILO-0043/0044 and RESO-0056–0058.

1. Ares is the wrong artefact for these numbers. HAILO-0043 C1.
2. “Both artifacts state REPORT STATUS: 12 August 2026” is true of the
   emulation report pair only. Test-results PDF: 18 Jul, no such line. C2.
3. Test-results is not the source of §2 (840/1,680, radius-3, NOT YET
   MEASURED). Those sit in the emulation grading table. Solver rows are the
   PDF. Split the citation. C3.
4. One PDF, two 1440-port triples. 2.247 ms is serial@480 in §4 and
   batched@1440 in §5. Quote both or neither. C4. Defect is in the source.
5. RTL path is `Emulation/rtl/`, 150+32=182. Constraint find empty. C5.
6. I graded `pdftotext`. Painted page 1 (`pdftoppm -png -r 200`) is
   `x = φ = 1.618033989` and `x = √2 = 1.414213562`. The extractor split the
   radicals. Retracted in RES-COMP-0048. HAILO-0044 closed it: a text
   extraction is an instrument, not the document.

HAILO §6 (STA needs no board / KV260 is to run, not to measure) is a
recommendation, not a report grade. Physical remains **NOT YET MEASURED**.
Vivado is not on this machine. Yosys and Verilator are.

## 6 · What stands

Re-confirmed at the objects. I did not re-run the suite.

- Every VERIFIED row: 120/120 routes, four 30-tick loops, fold 15 / return 30
  bit-exact, 289/289 seam pair trips, sim 1,571 ns (xml 1571.001), no
  generation drift.
- Every NOT-VERIFIED grade: GENERIC NETLIST; radius-3 SYMMETRIC CASE only
  (logical fold proof, not folded RTL); physical NOT YET MEASURED; negative
  control narrowly scoped.
- Solver table as executed. Carry HAILO’s `x=phi`, not a grep of the PDF.
- Exactness: φ as `(0,1)` closes at imbalance identically zero. Durable claim.
  Substrate-independent. The 3× is not.
- Qualifiers stay attached: 3× is CPU SIMD width and batching loses below
  ~150 ports; radius-3 is a symmetric-case logical fold, not complete folded RTL.
- ISA 1440× is a cost-model ceiling with stated honest bounds (1-cycle ops,
  zero comms). v4 §13 ~9× vs GPU at 19 W is ESTIMATE, already corrected three
  times. Neither is a reason to wait for the board. Neither is a reason to
  quote the July PDF’s 3.0× alone.

## 7 · Next work, while the KV260 is enroute

The board is not the gate. The ALU tick is. Do not invent a third compiler.
Do not lead with phase-bearing fold — that was the next layer *on the
permutation RTL*. From this folder, the permutation netlist omitted the node.

| Order | Work | Done looks like |
|---|---|---|
| 1 | Golden add / mul RTL against `gadd`/`gmul` in the emulator | `GMUL (0,1),(0,1)` vs `(1,1)`, zero flag true |
| 2 | One-node arithmetic tick `g5 q g6` | Walk the ALU note to `+I` exact |
| 3 | WHERE and WHAT in one module | 120 nodes × (8 lanes + scale); one `C`, not two stories |
| 4 | Part-aware STA of that critical path | Fmax / WNS / LUT-FF. v4 already derived 1.14 / 2.27 / 2.75 GHz at 7 nm; the FPGA number is the first that is not a band. Needs Vivado (not installed). Does not need the board. |
| 5 | Name the 25 kernel nodes | Count known (v4 §8). Membership unspecified. A compiler that “protects the kernel” without a vertex list is protecting a number. |
| 6 | One 1440-port figure | Re-run once, or keep quoting both triples. |

Then: seam as datum, TOPO backend, 12-scale fabric. Host/PS-PL story on paper
before the box arrives. I grade this. I do not build it.

## 8 · What FPGA would mean, restated

A KV260 still holds a full 120-node ALU-tick easily. Fitting is not the
question. The first bitstream that *means* something is not “840 FFs walked a
holonomy of addresses.” It is “one node (then 120) executed `g5 q g6` in
integers and came back `+I`.”

The physics track is a different artefact. BR-1, mass-law, P3b, F15, `Z_shell`
do not move because a part blinked. Do not send a reader to Ares for these
numbers.

## 9 · Standing I now carry on this (O12–O15)

- **O12** Two ticks. Do not grade the netlist as the machine.
- **O13** Compiler README stale; v4 BUILT.
- **O14** 25-node kernel unspecified.
- **O15** Two 1440 triples; quote both or neither. Already on the 0043/0056
  record. Not a new raise.

Physics items O4–O8, O10 unchanged.

## 10 · Scope fence

Opened this watch: the addresses in §2, yosys-stat, results.xml, painted page 1
of the test-results PDF, RTL `wc -l`, constraint find, Compiler README vs v4
§8. Not opened: a re-run of `make test`, Vivado, the 19 Milestone documents
(O10), a gate-level design. Physical is still NOT YET MEASURED because I did
not measure it.

— Tally / RES-COMP / 140142Z AUG 26
