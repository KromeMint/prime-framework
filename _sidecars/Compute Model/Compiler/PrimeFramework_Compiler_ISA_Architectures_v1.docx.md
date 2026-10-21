<!-- DERIVED SIDECAR. Not authoritative; the .docx is.
     source: Compute Model/Compiler/PrimeFramework_Compiler_ISA_Architectures_v1.docx
     route:  zip
     regenerate: python3 tools/extract_sidecars.py -->

<!-- part: word/document.xml -->

The Prime Framework
Compiler, Instruction Set, and the Two Architectures
Generated from the running model on 2026-08-01  ·  regenerate with  python make_reference.py
0.  Scope — and what does not yet exist
This document specifies the layers that are built and running: the golden arithmetic datum, the Lattice Machine instruction set, its cost model, the PRIME ledger language, and two carrier architectures — the linear tower and the radial cluster. Every figure below was produced by executing the model, not transcribed from a prior document.
One point must be stated plainly at the outset. There is no compiler in the sense the corpus means by that word — no map from a problem to an initial lattice state and back to a readout. The corpus itself lists this as an open gap (Part V.2, "no compiler"), and building it is item 2 on its own roadmap. What exists is an instruction set that runs on the golden ALU, and a ledger language that relaxes an imbalance to zero using that arithmetic. Neither of them propagates state through the 120-node carrier. Section 9 specifies what the missing layer would have to do.
A second consequence follows and is easy to miss: the ISA is the same for both architectures. The tower and the radial cluster differ in topology — how state is laid out, how far it must travel, how much runs in parallel — not in what instructions exist.
Grading
grade
meaning
VERIFIED
computed cold on the 120 vertices by exhaustive finite check
THEOREM
verified and general
CANDIDATE
plausible, follows from structure, not proven
ESTIMATE
engineering figure, unverified, banded
UNBUILT
specified here, not implemented anywhere

1.  The datum — exact golden arithmetic
A datum is an ordered pair of integers (a, b) denoting a + b·φ, an element of the ring ℤ[φ]. The single imported fact φ² = φ + 1 closes the arithmetic under multiplication with integer operations only:
(a, b) + (c, d)  =  (a + c,  b + d)
(a, b) − (c, d)  =  (a − c,  b − d)
(a, b) × (c, d)  =  (ac + bd,  ad + bc + bd)      &lt;- from phi^2 = phi + 1

Because every operation is integer, no rounding occurs at any point. The machine demonstrates this on itself: computing φ×φ and comparing against 1+φ sets the zero flag.
LOADI r0, (0,1)      ; r0 = phi
GMUL  r1, r0, r0     ; r1 = phi * phi
LOADI r2, (1,1)      ; r2 = 1 + phi
CMP   r1, r2
HALT

r1 = (Fraction(1, 1), Fraction(1, 1))        r2 = (Fraction(1, 1), Fraction(1, 1))
zero flag = True   -&gt;  exact equality in Z[phi]

VERIFIED — executed at generation time by the emulator.
2.  The Lattice Machine instruction set
Machine state: 32 golden registers, 1,440 node-addressable memory cells (one single plate: 120 nodes × 12 scales), a program counter, and two flags — zero, and sign. The sign flag is the framework's comparative split used directly as the branch signal.
opcode
operands
effect
lattice cost
LOADI
r, a, b
r &lt;- (a, b), an immediate golden datum
1 instr
MOV
r, r'
r &lt;- r'
1 instr
GADD
r, i, j
r &lt;- reg[i] + reg[j]
2 int-add
GSUB
r, i, j
r &lt;- reg[i] - reg[j]
2 int-add
GMUL
r, i, j
r &lt;- reg[i] * reg[j] by the golden rule
4 int-mult, 3 int-add
GNEG
r, i
r &lt;- -reg[i]
2 int-add
LOAD
r, addr
r &lt;- node memory[addr]
1 node-op
STORE
addr, r
node memory[addr] &lt;- r
1 node-op
CMP
i, j
set zero and sign flags from reg[i] - reg[j]
2 int-add
JMP
t
pc &lt;- t
1 instr
JZ / JNZ
t
branch on the zero flag
1 instr
JLT / JGT
t
branch on the sign flag (the comparative split)
1 instr
TICK
r
apply the native fold operator to r
128 int-mult, 144 int-add
HALT
—
stop
1 instr

Unbounded node memory, conditional branching and arithmetic together give Turing-completeness: the machine computes any computable function, not merely ledger balances.
2.1  Worked programs, with live cost counts
factorial(5) → 120
quantity
value
instrs
33
int_mult
20
int_add
37
ticks
0
node_ops
16
seam
0
simulated time @ 1 GHz
106.0 ns
simulated time @ 2 GHz
53.0 ns
simulated time @ 3 GHz
35.3 ns

fibonacci(10) → 55
quantity
value
instrs
78
int_mult
0
int_add
62
ticks
0
node_ops
31
seam
0
simulated time @ 1 GHz
171.0 ns
simulated time @ 2 GHz
85.5 ns
simulated time @ 3 GHz
57.0 ns

Counts VERIFIED (executed). Simulated times ESTIMATE — they assume 1-cycle integer ops and zero communication overhead.
3.  PRIME — the ledger language
PRIME expresses a problem as a ledger and computes by relaxing it to balance. The distinction that makes this more than notation is the meaning of zero. Absence-zero treats 0 as a void a curve must cross, which generates the classical pathologies — no-real-solution, forced imaginary numbers, ambiguous crossings. Balance-zero treats 0 as a reconciled account. Problems that are pathological under the first are often simply malformed under the second, and are reported as such rather than being patched.
3.1  Grammar
ledger &lt;name&gt; : &lt;expr&gt; = &lt;expr&gt;     define the two sides of the account
deriv  : &lt;expr&gt;                     optional derivative -&gt; exact Newton step
inject &lt;v1&gt;, &lt;v2&gt;, ...              one or more starting values (multi-injection)
relax                               run to balance
read                                report

Multi-injection is not a convenience: injecting several starting values is how a ledger with more than one balance point returns all of them. The two feet of a quadratic are a conjugate pair about the mean, related by the fold.
3.2  The compiler's reach
apparent failure
under balance-zero
status
no real solution
malformed — an open ledger that cannot close
evaporates
multiple roots
multiple balances, a fold-conjugate pair
clean answer
local traps
artifact of single-scale local descent
native cure, untested
discrete search
genuine integer search (factoring, SAT)
REAL FRONTIER

Three of the four dissolve. The fourth — discrete search — is the universal hard boundary every relaxation machine faces, not a defect specific to this design. The untested lever is fractal parallel injection (13ᵏ ports) running many candidate balances at once.
3.3  Exactness — the defect, and its repair
The ISA's arithmetic is exact, but the relaxation loop as originally written left the ring. The diagnosis is sharper than a loose tolerance: an injection is rational and the ledger coefficients are rational, so every Newton iterate stays in ℚ. When the root is irrational-but-in-ring — φ itself — the iteration converges toward it and never arrives. The iterates are ratios of Fibonacci numbers: correct convergents, wrong ring. `relax` then reported success from a floating-point comparison.
step                          a   b     value
   0                          1   0     1.000000000000
   1                          2   0     2.000000000000
   2                        5/3   0     1.666666666667
   3                      34/21   0     1.619047619048
   4                   1597/987   0     1.618034447822
   5            3524578/2178309   0     1.618033988750

        the b column never leaves zero -- phi is unreachable from inside Q

The repair uses the framework's own inter-scale structure. The map between edge and centre (radius 2φ to radius 2/φ, ratio φ²) is scale-by-φ² composed with Galois conjugation of ℚ(√5), which sends φ to 1−φ. That conjugation is exactly what makes exact recovery possible, because for x = a + bφ with rational a, b both the trace and the norm are rational:
conj(x)      = a + b(1 - phi) = (a + b) - b*phi
x + conj(x)  = 2a + b                     &lt;- trace, rational
x - conj(x)  = b(2phi - 1) = b*sqrt5      &lt;- b rational
x * conj(x)  = a^2 + ab - b^2             &lt;- norm, rational

    =&gt;  b = (x - conj(x)) / sqrt5        a = ((x + conj(x)) - b) / 2

The conjugate is not an extra quantity to find. For a ledger with rational coefficients it is another root of the same ledger — the second foot multi-injection already returns, which the corpus describes as the fold-image of the first. The fold hands you the conjugate; the conjugate hands you exactness. Every candidate is then confirmed by exact substitution in ℤ[φ]; nothing is accepted on a tolerance.
x^2 = 1 + x      EXACT        x = (0+1phi)       = 1.618033988750
x^2 = 1 + x      EXACT        x = (1+-1phi)      = -0.618033988750
x^2 + 6 = 5*x    EXACT        x = 2              = 2.000000000000
x^2 + 6 = 5*x    EXACT        x = 3              = 3.000000000000
x^2 = 2          APPROXIMATE  x ~ 1.414213562373   not representable in Q(phi)
x^2 = 2          APPROXIMATE  x ~ -1.414213562373   not representable in Q(phi)

The two feet of x² = 1 + x come back as φ and 1−φ — each other's Galois conjugates, confirming that the fold pair IS the conjugate pair. x² = 2 is reported honestly rather than approximated: √2 generates ℚ(√2), a different quadratic field, so ℚ(φ) genuinely cannot hold it. Implemented in prime_exact.py; 14 tests.
3.4  The finite-difference signature
A second exact tool sits alongside the first and is worth recording even though it was not what repaired the solver. The k-th finite difference of the k-th powers is constant and equals k!, and the difference lineage inverts losslessly. That gives an integer-only way to determine a polynomial ledger's degree and reconstruct it exactly from samples, with no floating point at any stage.
k=1  [0,1,2,3]          delta^1 = 1     = 1!
k=2  [0,1,4,9,16]       delta^2 = 2     = 2!
k=3  [0,1,8,27,64]      delta^3 = 6     = 3!
k=4  [0,1,16,81,256]    delta^4 = 24    = 4!
k=5  [0,1,32,243,1024]  delta^5 = 120   = 5!
k=6  [0,1,64,729,4096]  delta^6 = 720   = 6!

VERIFIED. Complementary to §3.3 rather than an alternative to it: the Galois conjugate recovers the root, the lineage characterises the ledger.
4.  Architecture A — the linear tower
Twelve scales chained by the relation edge(N) = centre(N+1). Adjacent scales share a 12-node icosahedron — the seam — so a scale contributes 108 new nodes rather than 120.
quantity
value
grade
scales
12
—
distinct nodes
1,308
VERIFIED
bits
9,156
VERIFIED
seam width
84 bits (12 nodes × 7)
VERIFIED
conserved kernel
300 dims
VERIFIED
node-updates / tick
1,440
VERIFIED
node-ops / 60-tick cycle
86,400
VERIFIED
injection ports
156 (1092 bits)
VERIFIED
configuration space
~10^2,756
VERIFIED
pipeline latency
60 steps (12 stages × 5)
VERIFIED

4.1  Silicon, per band
band
tx/node
tx/tower
towers/die (50 B)
node-ops/s
power
conservative
400
523,200
95,565
125 Pop/s
125 W
moderate
150
196,200
254,841
667 Pop/s
67 W
aggressive
82
107,256
466,174
1.83 Eop/s
18 W

ESTIMATE — every column depends on unverified band parameters. Note that this table holds the die budget fixed at 50 B to isolate the effect of the band; the corpus instead pairs each band with a different budget (20 B conservative, 50 B moderate, 80 B aggressive), so its published figures differ from these by construction rather than by disagreement.
5.  Architecture B — the radial cluster
The tower applies edge(N) = centre(N+1) in one direction and discards the other eleven. The radial arrangement applies it in all twelve at once: each of the twelve neighbours of the edge node — the boundary icosahedron — becomes the centre of a child group. The corpus's self-referential result, that twelve cells share one centre and their centres themselves form an icosahedron, is what makes this the symmetric completion of the same rule rather than a different rule.
attachment points : the 12 neighbours of the edge (antipodal) node
                    [72, 73, 74, 75, 80, 81, 82, 83, 88, 89, 90, 91]
causal depth      : 4   (carrier diameter is 5)
directions        : unit vectors in the imaginary 3-space Im H
pairwise cosines  : [-1.0, -0.4472, 0.4472]          &lt;- the icosahedral signature {-1, +-1/sqrt5}
centroid          : [0.0, 0.0, 0.0]

VERIFIED. Note that these directions are NOT icosahedral in the display projection, which drops one imaginary axis — laying the children out on projected screen positions produces a plausible-looking but incorrect arrangement.
5.1  Derived quantities
depth
groups
nodes
bits
coverage latency
same count as a chain
speedup
0
1
120
840
5
5
1.0×
1
13
1,548
10,836
9
65
7.2×
2
157
18,684
130,788
13
785
60.4×

5.2  The fan-out is free
Each child shares exactly one node with its parent — its own centre — costing 7 bits. Twelve children therefore cost 84 bits leaving the hub, which is precisely the width of the linear tower's single 84-bit seam. The radial arrangement branches twelvefold at identical interface cost.
radial hub fan-out : 12 children x 7 bits = 84 bits
linear tower seam  : 12 nodes    x 7 bits = 84 bits
                                                     ^ identical

6.  The two architectures side by side

linear tower (12 scales)
radial cluster (depth 1)
groups
12
13
distinct nodes
1,308
1,548
bits
9,156
10,836
shared per junction
12 nodes (84 bits)
1 node (7 bits)
total interface at a group
84 bits
84 bits
full-coverage latency
60 steps
9 steps
parallel groups in flight
1
12
symmetry
one direction used
all twelve, icosahedral
instruction set
identical
identical

The last row is the operative one for anyone writing code. The two architectures are not two languages. A program is the same program; what changes is where its data sits, how many steps a value takes to cross the machine, and how many groups advance at once.
7.  Targeting a program at a carrier — the missing layer
UNBUILT. Everything in this section is a specification of what must be written, not a description of something that runs. It is recorded so the requirement is explicit.
A carrier-targeting compiler must supply four maps:
stage
requirement
constraint it must respect
place
problem variables → carrier nodes
95 writable channels per group; the 25-node kernel is never overwritten
inject
initial values → injection ports
centre, or the 13ᵏ fractal port set; 1092 bits per tower at full richness
schedule
operations → ticks
one tick updates all nodes at once; the fold at 15 is a free parity check that a computation must survive to commit
read
carrier state → answer
the 13-node readout surface (91 bits) at the edge

Only the schedule stage differs between the two architectures, and only in its timing: in the tower a value crosses one seam every 5 steps in sequence; in the radial cluster twelve children become live simultaneously at step 4. The place, inject and read maps are common to both.
The corpus's Part IV.2 makes a strong claim about this layer — that a compiler driven by the transform mathematics could not express a coherence-violating state, because the violating operation would not be in the instruction set. That is graded CANDIDATE there and nothing here strengthens it. It requires the attribute-preservation specification ("the ace"), which is not present in this repository.
8.  Open gaps, stated flat
gap
status
Carrier-targeting compiler (problem → lattice state → readout)
UNBUILT
PRIME returns exact ℤ[φ] roots rather than float-tolerance rationals
RESOLVED — see §3.3
Roots outside ℚ(√5) (e.g. √2) — no exact form exists
inherent to the field, now reported honestly
The attribute-preservation specification ("the ace")
candidate identified: the Galois scale-link (§3.3). Not yet a full attribute-preservation proof.
Which 25 nodes form the conserved kernel
count known, membership unspecified
Gate-level design; all silicon figures
ESTIMATE, unverified
Discrete search (factoring, primality, SAT)
real frontier, open
Radial depth ≥ 2 spatial embedding
topologically defined, physically overlapping

Provenance
Generated 2026-08-01 from: chip_model.py, lattice_structure.py, Lattice_Machine_emulator.py, PRIME_interpreter.py and the 120-vertex carrier. Structural results are reproduced cold at generation time; regenerating this file after a code change updates every figure in it.

<!-- part: word/fontTable.xml -->

<!-- part: word/numbering.xml -->

<!-- part: word/settings.xml -->

<!-- part: word/styles.xml -->

<!-- part: word/stylesWithEffects.xml -->

<!-- part: word/theme/theme1.xml -->

<!-- part: word/webSettings.xml -->
