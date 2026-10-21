<!-- DERIVED SIDECAR. Not authoritative; the .docx is.
     source: history/Rosetta-17JUL-Archive/Compute Model/Architecture/Lattice_Machine_ISA.docx
     route:  zip
     regenerate: python3 tools/extract_sidecars.py -->

<!-- part: word/comments.xml -->

<!-- part: word/document.xml -->
 The Lattice Machine Instruction set, emulator, and cost model of the Prime Framework computer
1. What this is, and where we are
The Prime Framework machine is a general-purpose computer whose native datum is a golden value a+bφ and whose native operation is the tick. Earlier work specified the substrate: the node ALU, the tick, the seam, the twelve-scale pipeline, and the injection ports. This document closes the loop by defining the instruction set that runs on that substrate, an emulator that executes it correctly, and a cost model that measures what each program would cost on the real hardware.
Where we are: the machine is Turing-complete and executes arbitrary programs (loops, branches, functions), demonstrated below on factorial and Fibonacci — not merely equation-solving. The emulator is exact and runs today; the physical hardware is designed but unbuilt, so performance is given as a cost-model estimate.
2. The datum and the golden ALU (with proof of exactness)
A datum is a pair of integers a,b meaning a+bφ, φ=1+52. The arithmetic is closed and exact because φ satisfies
φ2=φ+1.
Addition: a,b+c,d=a+c, b+d. Multiplication:
a+bφc+dφ=ac+ad+bcφ+bdφ2=ac+bd+ad+bc+bdφ,
so a,b⋅c,d=ac+bd, ad+bc+bd — integer operations only.
Proof of exactness (verified by the machine). The identity φ2=φ+1 holds in the datum ring: computing φ⋅φ with φ=0,1 gives
0,1⋅0,1=0⋅0+1⋅1, 0⋅1+1⋅0+1⋅1=1,1=1+φ.
The emulator executes GMUL on φ and CMP against 1,1; the zero-flag returns true. Because all operations are integer +,−,×, no rounding ever occurs: every value the machine computes is exact. This is the machine proving its own arithmetic closed and exact.
3. The instruction set (ISA)
Opcode
Form
Effect
LOADI
r, a, b
r←a,b=a+bφ (immediate)
MOV
r, r’
r←r′
GADD
r, i, j
r←regi+regj
GSUB
r, i, j
r←regi−regj
GMUL
r, i, j
r←regi⋅regj (golden rule)
GNEG
r, i
r←−regi
LOAD
r, addr
r←mem[addr] (node memory)
STORE
addr, r
mem[addr]←r
CMP
i, j
set flags (zero, sign) from regi−regj
JMP
t
pc←t
JZ / JNZ
t
branch if zero / not-zero flag
JLT / JGT
t
branch on sign flag (the comparative-split axis)
TICK
r
apply the native fold/tick operator to r
HALT
—
stop
The machine has 32 golden registers and 120×12=1440 node-addressable memory cells (the single plate). Branching is driven by the comparative split: CMP sets the sign flag on its own axis, and JLT/JGT read it — the framework’s native sign is the machine’s branch signal.
3.1 Turing-completeness
The ISA has: unbounded memory (node cells, extensible across scales), conditional branching (JZ, JLT), and arithmetic. These three suffice for Turing-completeness — the machine computes any computable function, not merely balances. This is the difference between the general machine and the earlier ledger-solver (PRIME), which is now one language that targets this ISA.
4. The emulator and cost model
The emulator executes ISA programs on a standard CPU with exact golden arithmetic. Its wall-clock is irrelevant; alongside execution it runs a cost model that counts, per program, the lattice-hardware operations: integer multiplies, integer adds, node operations, ticks, and seam crossings, using the derived costs (golden multiply =4 int-mult +3 int-add; tick =128 int-mult +144 int-add; seam =432 int-add).
Simulated hardware time is then
t = n× c×+n++ninstr+nmemp⋅f,
where n×,n+ are integer op counts, c× is multiply latency in cycles, p is the parallel width (1 serial, up to 1440 on the plate), and f is clock frequency. Bands: f∈{1,2,3} GHz.
5. Executed programs (verbatim)
5.1 Factorial (control flow, serial).
LOADI r0,5 ; LOADI r1,1 ; LOADI r2,1 ; LOADI r3,0 loop: CMP r0,r3 ; JZ end ; GMUL r1,r1,r0 ; GSUB r0,r0,r2 ; JMP loop end:  HALT   -&gt; factorial(5) = 120   (correct)   counts: 33 instr, 20 int-mult, 37 int-add, 16 node-ops   sim time: 106 ns (1GHz) / 53 ns (2GHz) / 35 ns (3GHz)
5.2 Fibonacci (control flow, two accumulators).
  -&gt; fibonacci(10) = 55   (correct)   counts: 78 instr, 0 int-mult, 62 int-add, 31 node-ops
5.3 The golden identity (exactness).
LOADI r0,(0,1)  ; GMUL r1,r0,r0 ; LOADI r2,(1,1) ; CMP r1,r2 ; HALT   -&gt; phi^2 = (1,1) ; phi+1 = (1,1) ; zero-flag = True  (EXACT)
The machine computes φ2=φ+1 exactly, in integers, confirming its arithmetic is closed and drift-free.
6. Simulated performance — two regimes
Serial workloads (dependent chains, e.g. factorial): tens of nanoseconds, comparable to a normal integer CPU at the same clock. The lattice’s parallelism gives no benefit here; golden multiply costs 4× a plain multiply, so on pure serial code the machine is ordinary or slightly slower.
Parallel workloads (1440 independent tasks): the whole plate ticks at once.
Band
Normal CPU (serial)
Lattice (1440-wide)
Speedup
Conservative (1 GHz)
2367 μs
1.64 μs
1440×
Moderate (2 GHz)
1184 μs
0.82 μs
1440×
Aggressive (3 GHz)
789 μs
0.55 μs
1440×
The machine’s character is that of a wide parallel processor: ordinary on serial code, up to 1440× (single plate) on independent-parallel code. The win is width, not per-op speed.
6.1 Honest bounds
The 1440× is a ceiling under optimistic assumptions: 1-cycle integer ops (real multiply is ∼3–4 cycles), zero communication overhead (real seam/routing reduces it), and ideal 1440-way parallelism. Discounted for these, the realistic parallel win is smaller but remains large (hundreds-fold) on suitable workloads. All figures are cost-model estimates, not hardware measurements.
7. Summary
The Lattice Machine is a general-purpose, Turing-complete computer on the Prime Framework substrate, with a defined ISA, a working exact emulator, and a cost model.
Its arithmetic is exact and closed (φ2=φ+1 in integers), proven by the machine itself — no rounding, no drift.
It runs arbitrary programs (factorial, Fibonacci verified), not just ledger solves; PRIME is one language targeting this ISA.
Simulated performance: ordinary on serial code, up to 1440× a serial CPU on parallel code (single plate), under stated banded assumptions.
The hardware is designed and cost-modelled but unbuilt; all speeds are estimates.
general ISA+exact golden ALU+1440-wide parallelism = a computer, emulated and cost-modelled today

<!-- part: word/fontTable.xml -->

&#9;
&#9;&#9;
&#9;&#9;
&#9;&#9;
&#9;&#9;
&#9;&#9;
&#9;
&#9;
&#9;&#9;
&#9;&#9;
&#9;&#9;
&#9;&#9;
&#9;&#9;
&#9;
&#9;
&#9;&#9;
&#9;&#9;
&#9;&#9;
&#9;&#9;
&#9;&#9;
&#9;
&#9;
&#9;&#9;
&#9;&#9;
&#9;&#9;
&#9;&#9;
&#9;&#9;
&#9;
&#9;
&#9;&#9;
&#9;&#9;
&#9;&#9;
&#9;&#9;
&#9;&#9;
&#9;
&#9;
&#9;&#9;
&#9;&#9;
&#9;&#9;
&#9;&#9;
&#9;&#9;
&#9;
&#9;
&#9;&#9;
&#9;&#9;
&#9;&#9;
&#9;&#9;
&#9;&#9;
&#9;

<!-- part: word/footnotes.xml -->

<!-- part: word/numbering.xml -->

<!-- part: word/settings.xml -->

<!-- part: word/styles.xml -->

      &gt;

<!-- part: word/theme/theme1.xml -->

<!-- part: word/webSettings.xml -->
