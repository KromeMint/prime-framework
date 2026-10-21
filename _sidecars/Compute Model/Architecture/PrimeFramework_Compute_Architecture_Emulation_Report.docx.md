<!-- DERIVED SIDECAR. Not authoritative; the .docx is.
     source: Compute Model/Architecture/PrimeFramework_Compute_Architecture_Emulation_Report.docx
     route:  zip
     regenerate: python3 tools/extract_sidecars.py -->

<!-- part: word/document.xml -->

PRIME FRAMEWORK
Compute Architecture Emulation
Carrier RTL, Exact Golden Seam, and the Single-Plate Radius-3 Fold Proof
REPORT STATUS  Built and run on 12 August 2026. Verified digital results are separated from modeled and measured reference results.

Compute Model / Architecture / Emulation Free toolchain: Verilator · cocotb · Icarus · Yosys · GTKWave

1. Executive Summary
A free, reproducible hardware-emulation layer has been added beneath the existing Prime Framework mathematics. The first layer is a complete 120-node carrier group implemented as synthesizable SystemVerilog. The second is the exact golden-ring seam transform used to hand state between scales. A bounded single-plate radius-3 logical fold proof has also been run to test whether repeated outer structure can be represented compactly.
The result is not a fabricated chip and does not measure silicon frequency, power, or area. It does establish a reviewable path from the cold carrier geometry and integer mathematics into clocked hardware logic, with exact invariants tested at the boundary.
Layer
What was built
Status
Carrier tick
120 seven-bit node registrations; exact C(q)=g₅·q·g₆ permutation
VERIFIED RTL
Holonomy
Four 30-tick loops; antipodal fold at 15; return at 30
VERIFIED RTL
Golden seam
Conjugate + φ² scale, with exact inverse
VERIFIED RTL
Single-plate radius 3
6 full slots + 3 folded logical buckets; 1,728 descendants
SYMMETRIC CASE VERIFIED
Physical performance
Foundry timing, watts, area, thermal behavior
NOT YET MEASURED

2. Architecture Under Test
The carrier is the 120-vertex binary icosahedral group (the 600-cell). In the hardware model, each node carries a seven-bit registration state: six radial bits and one fold/sign bit. The state word for one complete group is therefore 120 × 7 = 840 bits. The RTL tick is a fixed wiring permutation generated from the existing exact carrier generator; all nodes update concurrently on one clock edge.
Quantity
Value
Meaning
Carrier nodes
120
One complete computational group
Node state
7 bits / 128 states
Six radial bits + fold/sign
Group state
840 bits
120 node registrations
Clock loops
4 × 30
Four disjoint 30-step cycles
Fold
tick 15
Every node reaches its antipode
Return
tick 30
Every node returns exactly

3. Carrier RTL Implementation
generate_carrier.py executes the architecture's existing Lattice_geometry_generator.py in an isolated directory, extracts the exact 120-entry permutation and antipode map, validates the four 30-cycles, and emits reviewable SystemVerilog plus a JSON oracle. The generated RTL contains no floating point, no approximate geometry, and no hand-entered routing table.
One synchronous 840-bit state register.
One combinational permutation network mapping each source node to its exact destination.
Load and enable controls; reset to a known zero state.
Python/cocotb differential test compares the RTL state against the generated oracle after every required phase.
VERIFIED  120/120 one-tick routes match; arbitrary independent seven-bit payloads fold to the antipode at tick 15 and return bit-exactly at tick 30.

4. Exact Golden Seam
The seam document defines the boundary of one scale as the twelve shared nodes of the next scale. For one golden coefficient pair (a,b), representing a + bφ, the forward map is conjugation followed by multiplication by φ². Using φ² = φ + 1, the map reduces to exact integer operations:
FORWARD  (a,b) → (a, a − b)

INVERSE  (u,v) → (u, u − v)

The complete seam is twelve nodes × nine integers = 108 integers. The RTL module currently instantiates one pair as a parameterized signed integer datapath; the same transform is replicated across the 108-integer interface.
Test
Result
Input range
a,b ∈ [-8, 8]
Cases
17 × 17 = 289
Round trip
Every case returned bit-for-bit
Simulation
Icarus SystemVerilog
Synthesis
Yosys parses and synthesizes the module

MEANING  The seam is not a lossy send/receive buffer in this model. It is a shared/transformable exact registration boundary.

5. Single-Plate Logical Radius-3 Fold
The bounded fold experiment represents a radius-3 tree without allocating all of its outer groups. A full radius-3 tree contains 1 + 12 + 144 + 1,728 = 1,885 groups, with 1,728 leaves at the third generation. The compact test uses the requested six full slots and three folded slots; the three folded buckets collectively represent all 1,728 descendants by multiplicity when the branches are equivalent and coherent.
Property
Result
Full depth-3 leaves
1,728
Logical packing
6 full slots + 3 folded slots
Folded multiplicity
1,728 represented descendants
Symmetric coherent readout
Exact; returned 1.000000000000
Independent phase negative control
Naive common-value buckets lose detail (expected)

The negative control is important but narrowly scoped: it only shows that a naive common-value bucket cannot preserve arbitrary independent phase. It does not disprove Prime's intended relational/holonomic fold. The missing layer is a phase-bearing folded seam that preserves the required relationships while remaining compact.
CURRENT SCOPE  The single-plate radius-3 result is a logical symmetric-fold proof, not yet a complete folded RTL implementation.

6. Verification Results
Test surface
Measured result
Grade
Carrier RTL simulation
1,571 simulated ns; all holonomy checks passed
VERIFIED
Carrier synthesis
840 enabled flip-flops; 1,680 generic mux cells
GENERIC NETLIST
Golden seam RTL
289/289 exact round trips
VERIFIED
Generated-oracle check
No carrier-generation drift
VERIFIED
GPU answer control
CPU and RTX 3060 both found 3,408 roots
MEASURED

The free toolchain is installed and reproducible. make test runs carrier simulation, seam simulation, Verilator lint, and Yosys synthesis. GTKWave can inspect the emitted waveform.
7. Workload Comparison Reference
A separate one-pass cubic-ledger workload was run on the installed RTX 3060 and on the CPU. This is a control benchmark, not a claim that the current carrier RTL has already implemented the complete ledger compiler.
System / model
4M candidates
Interpretation
CPU NumPy, one pass
19.85 ms
Measured host baseline
RTX 3060 kernel only
0.0502 ms
Measured; excludes readback/reduction
RTX 3060 end-to-end
3.0592 ms
Measured; includes readback/reduction
Prime radius 1
3.11 ms
Modeled topology time
Prime radius 2
0.26 ms
Modeled topology time
Prime radius 3
0.02 ms
Modeled topology time

DISCIPLINE  The Prime values are architectural projections; only CPU and GPU values are physical measurements on this host. The GPU control matched the CPU answer count exactly.

8. What the Results Mean
The carrier's holonomic state transition is implementable as ordinary clocked digital logic.
The fold and 30-step return are not numerical approximations; they are exact routing invariants in the RTL model.
The golden seam has an explicit, invertible integer datapath and passes exhaustive bounded round trips.
The radial architecture has a compact symmetric-fold path, but the full phase-bearing fold remains to be encoded.
The current evidence supports further engineering; it does not yet establish fabricated-silicon performance.
9. Remaining Work
Priority
Next layer
Acceptance test
1
Phase-bearing folded seam RTL
Round-trip arbitrary allowed relational state without naive averaging loss
2
Single-plate radius-3 RTL wrapper
Six full + three folded slots match the logical reference
3
Radial fanout/fanin
Coherent and classical controls reproduce the documented 12× ratio
4
Compiler/readout integration
Problem → registration → balance → answer in RTL
5
Physical target
Open PDK or FPGA timing/area/power report

10. Reproduction
Carrier and seam regression: cd "Compute Model/Architecture/Emulation" make test Single-plate logical fold: python3 single_plate_radius3.py GPU control benchmark: cd "Compute Model/Compiler" /home/huckleberry/.cache/prime-gpu/venv/bin/python benchmark_gpu_opencl.py
11. Source and Grading Notes
The carrier oracle is generated from Compute Model/Architecture/Lattice_geometry_generator.py. The golden seam is derived from Golden_Seam_and_Pipeline.docx and Golden_Node_ALU_and_Tick.docx. Structural geometry and exact integer round trips are graded VERIFIED. Generic synthesis counts are implementation outputs, not physical measurements. All clock, area, power, and silicon-cost claims remain estimates until a real FPGA target, open PDK, or fabricated ASIC is used.
BOTTOM LINE  The digital foundation is real and reproducible: exact carrier motion, exact seam return, and a bounded compact radius-3 fold proof. The phase-bearing folded RTL is the next decisive build.

<!-- part: word/fontTable.xml -->

<!-- part: word/footer1.xml -->

Prime Framework · Compute Architecture Emulation · Internal Engineering Report

<!-- part: word/numbering.xml -->

<!-- part: word/settings.xml -->

<!-- part: word/styles.xml -->

<!-- part: word/stylesWithEffects.xml -->

<!-- part: word/theme/theme1.xml -->

<!-- part: word/webSettings.xml -->
