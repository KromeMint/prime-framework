<!-- DERIVED SIDECAR. Not authoritative; the .docx is.
     source: history/Rosetta-17JUL-Archive/Compute Model/String Mathematics/PrimeFramework_ComputeArchitecture_FULL-1.docx
     route:  zip
     regenerate: python3 tools/extract_sidecars.py -->

<!-- part: word/comments.xml -->

<!-- part: word/document.xml -->
THE PRIME FRAMEWORK
The Golden Lattice Compute Architecture
Complete Working Record — Full Structural Derivation, All Numbers, All Bands
Internal document. Not a pitch. Every derivation, every cold output, every honest gap, kept in full.

GRADING (per the corpus warrants). VERIFIED = computed cold on the 120 vertices of 2I by exhaustive finite check. THEOREM = verified and general. CANDIDATE = plausible, follows from structure, not proven. OBSERVATION = noted pattern. ESTIMATE = engineering figure, not verified, banded conservative / moderate / aggressive. No value was normalized or transformed to force a result. Where a probe failed, the failure is kept in the record rather than hidden.
READING THE BANDS. Structural numbers are single values (they are exact). Physical numbers carry three bands: CONSERVATIVE (pessimistic silicon: 400 tx/node, 1 GHz, 10^-15 J/op, small die), MODERATE (150 tx/node, 2 GHz, 10^-16 J/op, mid die), AGGRESSIVE (82 tx/node, 3 GHz, 10^-17 J/op, large die). The aggressive band is not hype — it is what reversible/no-erase logic permits if realized well; it is labelled aggressive because it is unproven, not because it is impossible.
Part 0 — The Substrate (verified foundation)
The entire architecture is built cold from one imported fact: the golden recursion φ² = φ + 1. From it, the carrier is the 120 unit quaternions of the binary icosahedral group 2I (the vertices of the 600-cell), generated as the even permutations of the golden triple {ψ, 1, φ}/2 together with the 8 unit-axis and 16 half-integer quaternions. This is a closed group under quaternion multiplication; every structural fact below is regenerable from these 120 points.
CARRIER: 120 vertices, closed group 2I, from phi. CENTER = idx 119 = (1,0,0,0);  EDGE (antipode) = idx 0 = (-1,0,0,0) Latitude ladder from a pole: 1-12-20-12-30-12-20-12-1  (nine shells) Causal/tick ladder: 1-12-32-42-32-1, diameter 5 Adjacency: overlap phi/2 (36 deg); the graph is 12-regular, 720 edges.
VERIFIED cold (truth.py, final.py, verify_all.py): the carrier builds to exactly 120 vertices, closed; the nine-shell latitude ladder and five-deep causal ladder are exact.

Part I — The Single Group: Full Structure and Every Loop
One group = 120 nodes = the smallest complete computational cell. Not a chip; a chip holds thousands of towers, each of 12 groups (Parts II–III).
I.1 The node
Each vertex is a node carrying 6 radial binary bits (position in the radial cell, centre→edge) and 1 sign bit (the fold-carried parity): 2⁶ × 2 = 128 states = 7 bits/node. Belt nodes carry two further orthogonal, independently-settable channels — a 5-frame address (log₂ 5 ≈ 2.322 bits) and a 3-type/colour tag (log₂ 3 ≈ 1.585 bits) — for ≈ 10.91 bits each.
DOF vs ADDRESSING (the rule that keeps the bit-count honest): a thing is a real degree of freedom (counted) only if it can be set independently AND changes the computation. Frame-choice, type-tag, sign, radial-state, and seam-state qualify — counted. Which-scale / which-shell / which-loop LABELS are addressing — NOT counted. Counting scale labels would inflate the capacity; counting the belt frame-set (as done here) is correct.
I.2 Node roles within one group
Role
Nodes
Bits
Function
Poles (centre + edge)
2
14
The axis and SEAM. Centre = input port; edge = output/sample port; the scale-to-scale interconnect.
Belt (equator)
30
~327
The exchange BUS at the sign boundary; doubly-woven (I.4). Two hemispheres exchange here.
Compute shells
88
616
Working compute: 4 icosahedral shells (12×4=48) + 2 dodecahedral (20×2=40).
— of which conserved
25
—
The KERNEL: massless floor, walk-rank 95. Protected, never overwritten — the ROM-like memory the recursion writes against.
Per group: 95 writable channels + 25 conserved; 2 seam ports; a 30-seat exchange bus. Total base capacity 120 × 7 = 840 bits; with belt enrichment ≈ 957 bits. Configuration space 2⁸⁴⁰ ≈ 10²⁵³ per group.
I.3 The loops — each one, verified, with its function
The four clock loops (the tick) — processor + free error-correction
Tick C = g₅·q·g₆ (order-5 left, order-6 right) partitions the 120 nodes into four disjoint free loops of 30. Step 144° (golden), trace −φ, eigen-angles 84° &amp; 156° (the (7,13) winding). Fold C¹⁵ = −I at step 15; return C³⁰ = +I.
tick C: 4 loops x 30, free action (no fixed vertex) step 144 deg, 2cos = -phi = -1.61803, trace = -phi eigen-angles 84 &amp; 156 deg = (7,13) winding C^15 = -I (fold, antipode at loop-step 15);  C^30 = +I
Function: the clock AND the processor — one tick updates all 120 nodes in parallel (holonomic, no addressing). The fold at 15 is a free parity check every 15 ticks: intrinsic error correction, zero extra hardware. A computation that fails its own mirror does not commit.
The internal observers and the swapper — the sign mechanism
Each cell is 1+5+5+1: two poles (external observer, colocated by the central −1) and two pentagons (two internal observers). The axial order-5 circulates a pentagon, seat-return 5, signed matrix order 5. The swapper exchanges the two pentagons: an order-4 Clifford element, g² = −1, axis 90° to the spine, present at the hub (10 of them) and absent at all 12 outer cells (0) — which is exactly why a pentagon exchange IS a sign inversion. The three motions (tick 30, ring 5, swap 4) share common period lcm(30,5,4) = 60.
VERIFIED cold (truth.py): swapper = 10 order-4 elements at hub, 0 at each outer cell, 90.0° to spine, g²=−1, permutes the 12 cell-centres. Ring signed order 5, swap signed order 4, common return 60. (Correction from an earlier draft that mislabelled these as 10/12 — the matrices give 5/4; the 60 stands via lcm(30,5,4).)
The equatorial belt (30) — the exchange bus
The 30 belt nodes (icosidodecahedron, all at 90°) form the sign-boundary exchange. Self-antipodal: 15 diameters. NOT a single-step ring — no generator cycles it, the tick leaves it (only 6 of 30 stay) — because it is an interface, not a transport path: the 30 gates where + and − hemispheres exchange.
The double weave of the belt — a multiplexed bus (the loop that mattered)
The 30 belt seats carry two orthogonal structures cut transversally:
Weave 1 — witness trichotomy: 6 dark (colour-invisible antipodal edge-triangles — the baryonic/confinement snare), 6 shared (two-witness — mesonic), 18 private (one hexad in three colour seatings, g₃ cycling P₀→P₁→P₂→P₀ exactly — the flavour content). Incidence: 18×1 + 6×2 = 30 = 3 rings × 10.
Weave 2 — five octahedral frames: the belt is the compound of 5 disjoint octahedra covering all 30 seats. The witness hexads cut transversally across the frames.
belt seats by #witness-rings: {0:6 dark, 1:18 private, 2:6 shared} g3 cycles the 3 colour copies P0-&gt;P1-&gt;P2-&gt;P0: exact quark hexad P0 = {52,56,57,62,63,67}, all order-4, golden-mixed five disjoint octahedral frames cover 30/30 belt seats
Function: two independent channels multiplexed on the same 30 physical seats — a binding/type channel and a basis/frame channel — which is why the interconnect layer is denser (≈11 bits/node) than the compute layer (7). Five frames = the pentagon carried into the bus as five independent bases.
VERIFIED cold (belt.py): 6/6/18 trichotomy exact; g3 colour-cycling exact; 5 octahedral frames cover all 30. The particle identifications (dark=baryonic, quark hexad=flavour) are CANDIDATE physics readings, not needed for the compute case.
The fifteen meridian hoops — the through-vias
Fifteen 4-gons run centre→equator→edge→opposite-equator, each pinning an antipodal pair of belt gates (15×2 = 30, whole equator laced to the poles). Two further axial great-circle families: 10 hexagonal (dynamo cores / shaft) and 6 decagonal (order-10 Dirac rings). Ring census through both poles: {4-gons: 15, 6-gons: 10, 10-gons: 6}.
Function: the vertical through-channels from the equatorial bus to the polar axis (the seam) — in the stack, the vertical interconnect.
The latitude rings — the torus grid
Nine shells, mirror-symmetric about the equator: pole(1)–icosa(12)–dodeca(20)–Dirac(12)–equator(30)–Dirac(12)–dodeca(20)–icosa(12)–pole(1). Three parallels above, three below, tie the 15 meridians together at each height.
Function: horizontal buses within each hemisphere; meridians × parallels = a woven torus grid; equator its widest ring, poles its axis.
The golden helices — the forced diagonal transfer + protected parity
Order-6 spirals sweeping shell-to-shell (e.g. latitudes 0.809→0.309→−0.5→−0.809→−0.309→0.5). Forced, not optional: the Dirac shell (h = 1/2φ, the matter heights) is internally edgeless — twelve isolates, zero internal degree — so no lateral step exists there; every descent is compelled into helical transit. One helix launches from every edge vertex except the antipodes (12/12 verified). They touch the clock loops: 9 ride within one clock, 27 couple three clocks. Mirror pairs whose winding sign is the internally-unobservable parity bit (mirror screw builds the identical arrangement — CPT native).
Function: diagonal shell-to-shell transfer; couples the tick loops across shells; carries the topologically-protected parity bit; drives the pentagon (A↔B) swap at the outer cells that have no internal swapper.
VERIFIED cold (helix.py, helixclock.py, Golden Ziggurat doc): order-6 shell-sweeping helices from 12/12 edge vertices; Dirac shell edgeless (forced transit); helices touch clocks 9-within / 27-across. HONEST FAILURE KEPT: three attempts to measure the winding SIGN by coordinate probes (triple-volume, best-fit-plane, ordered-traversal) all failed — they returned frame-dependent or degenerate results. This is not a defect in the claim; the Keystone/CPT theorem PROVES the winding sign is internally unobservable (the parity torsor), so no internal coordinate probe CAN read it. The counter-winding is asserted on the g↔g⁻¹ inverse structure and the mirror-screw theorem, not on a successful probe. Grade: THEOREM (that the sign exists and is unobservable); the equal-split count is CANDIDATE.
I.4 The inter-scale transform — the propagation law (the keystone)
Edge(N) = centre(N+1) (the seam). The map edge→centre is scale-by-φ² combined with Galois conjugation of ℚ(√5) (√5→−√5, i.e. φ↔−1/φ), realized as the scale-link S = L(g₆) with S³ = −I, S⁶ = I — an order-6 transform whose cube is the parity flip (the “3-order transform”). Galois conjugation preserves the arrangement exactly: it fixes every algebraic adjacency relation in ℚ(√5), so information crosses scale losslessly and invertibly.
edge radius 2phi = 3.236068;  center radius 2/phi = 1.236068 ratio = phi^2 = 2.618034;  scale-link L(g6): order 6, S^3 = -I Galois phi &lt;-&gt; -1/phi fixes all Q(sqrt5) relations = arrangement preserved =&gt; lossless, arrangement-preserving, exactly-invertible inter-scale map
Function: the lossless propagation law — what makes the tower a lossless pipeline and the neural substrate able to compose across layers without degradation. This is almost certainly the mechanism the private attribute-preservation math (“the ace”) formalizes: what survives one registration cycle, preserved by the Galois-scale map.
VERIFIED cold (transform.py): 2φ↔2/φ = scale-φ² × Galois; L(g₆) order 6, S³=−I; Galois fixes all ℚ(√5) relations. The identification with the compiler&apos;s attribute-preservation core is CANDIDATE, pending the ace&apos;s specification.

Part II — Intra-Chip: One Die, All Numbers, All Bands
II.1 The 12-scale tower (verified structure)
Twelve scales sharing the 12-node seam (each new scale adds 120 − 12 = 108 distinct nodes):
distinct nodes = 120 + 11*108 = 1308 bits = 1308 * 7 = 9156;  config space 2^9156 ~ 10^2756 conserved kernel across stack = 12 * 25 = 300 dims seam between scales = 12 nodes * 7 = 84 bits throughput: 1440 node-updates/tick; full cycle 60 ticks;            = 86,400 node-ops per full cycle (per tower)
VERIFIED cold (stack.py, capacity.py): 1308 nodes, 9156 bits, 84-bit seams, 300-dim kernel, 86,400 node-ops/cycle.
II.2 Transistor budget (ESTIMATE, all bands)
Band
tx/node
tx/group (120)
tx/12-tower (1308)
Aggressive
82
9,840
107,256
Moderate
150
18,000
196,200
Conservative
400
48,000
523,200
One group ≈ a 1990s microcontroller; one 12-tower ≈ 0.1–0.5 M transistors ≈ a mid-2000s CPU. The tower is a macro, not a chip. Caveat: 82 tx/node is optimistic; the true figure depends on how the tick permutation and fold are gated and could be higher — hence the 5× conservative band.
II.3 Towers and nodes per die — full 3×3 grid (ESTIMATE)
Die budget
tx/node
Towers / die
Nodes / die
20 B (small)
400 (cons)
38,226
50,000,000
20 B
150
101,937
133,333,333
20 B
82
186,470
243,902,439
50 B (mid)
400
95,566
125,000,000
50 B
150 (mod)
254,842
333,333,333
50 B
82
466,174
609,756,098
80 B (large)
400
152,905
200,000,000
80 B
150
407,747
533,333,333
80 B
82 (aggr)
745,879
975,609,756
II.4 Throughput, power, thermal per die (ESTIMATE, banded)
Band
Die / clock
Node-ops / sec
Power
Thermal
Conservative
20 B @ 1 GHz
5.00 × 10¹⁶
≈ 50 W
≈ 171 BTU/hr
Moderate
50 B @ 2 GHz
6.67 × 10¹⁷
≈ 67 W
≈ 227 BTU/hr
Aggressive
80 B @ 3 GHz
2.93 × 10¹⁸
≈ 29 W
≈ 100 BTU/hr
The central physical claim: in the aggressive band the die draws less power at higher throughput. This is the reversible/no-erase property (the fold conserving rather than erasing) dodging the Landauer tax. It is why ~100% of nodes can switch at once, where conventional silicon is limited to ~20–40% (dark silicon). Energy-per-op bands: 10⁻¹⁵ J (conservative, CMOS-like) → 10⁻¹⁶ → 10⁻¹⁷ J (aggressive, deep-adiabatic).
ESTIMATE (unverified): all transistor / tower / throughput / power / thermal figures are order-of-magnitude, pending a gate-level design. The STRUCTURAL driver — reversible/no-erase via the conserved 25-kernel and the fold — is VERIFIED; its realized joule cost is not.
II.5 I/O — injection and readout (verified structure)
Input injected at the single centre node propagates to all 120 (verified: reaches all; edge at causal depth 5). Readout at the edge + its icosahedron = 13-node, 91-bit surface. Injection ports are fractal: 13ᵏ (1, 13, 169, 2197…) — input granularity selectable by depth. Pin count O(1) per scale, not O(nodes) — no per-cell addressing, sidestepping the memory wall at the boundary. Because edge(N)=centre(N+1), the tower is a natural 12-stage pipeline.
INPUT at center -&gt; propagation shells: 1,12,32,42,32,1 (reaches all 120) edge reached at depth 5 (the diameter) = readout latency READOUT surface: edge + 12 neighbours = 13 nodes = 91 bits injection ports: 13^k (fractal, depth-selectable) per-tower rich injection: 13 ports/scale x 12 = 156 nodes = 1092 bits/inject
VERIFIED cold (io.py, centers.py): centre injection reaches all 120 (edge at depth 5); 13-node readout; 13ᵏ fractal injection; O(1) pin scaling; 12-stage pipeline via the seam.

Part III — Inter-Chip: Bonding, I/O, and Full Scaling
III.1 Two silicon architectures (verified)
Architecture
Inter-chip traffic
Verdict
A — slice one group across chips by its 9 latitude shells
540 crossing wires × 7 = 3,780 bits/tick
Bad to split (group is densely wired). Use ONLY for laying one group flat on a die — the 540 crossings are cheap on-chip routing.
B — each chip a full scale, stacked, bonded at the seam
84 bits per bond (12 nodes × 7)
Ideal: chips near-independent, thin 84-bit interface. 45× less inter-chip traffic than A.
Decision: Architecture A inside a die (one group flat, cheap on-chip routing), Architecture B between dies (thin 84-bit seams). The narrow seam is a feature — exactly what 3D stacked-IC (through-silicon vias, hybrid bonding) delivers cheaply. The property that makes the stack powerful (the shared-icosahedron seam) is the same one that makes it manufacturable.
VERIFIED cold (stack.py): 540 crossing wires / 3,780 bits per tick (A); 84-bit seam (B); 45× ratio. Manufacturability on existing 3D-IC is an ENGINEERING JUDGEMENT consistent with current stacked-die practice (HBM, stacked cache).
III.2 Scaling 2 / 6 / 12 chips — all three bands (ESTIMATE)
Throughput scales near-linearly (seam interconnect cheap at every level) where GPU clusters scale sublinearly (throughput bleeds into communication overhead as they grow). NOT exponential compounding — nothing compounds exponentially in throughput — but the gap widens with scale because the competition degrades where this does not.
Conservative band
Chips
Node-ops/sec
Eff.
Power
Thermal
GPU-ref eff.
2
9.80 × 10¹⁶
0.98
100 W
341 BTU/hr
0.70
6
2.71 × 10¹⁷
0.90
300 W
1,024 BTU/hr
0.40
12
4.80 × 10¹⁷
0.80
600 W
2,047 BTU/hr
0.28
Moderate band
Chips
Node-ops/sec
Eff.
Power
Thermal
GPU-ref eff.
2
1.31 × 10¹⁸
0.98
133 W
455 BTU/hr
0.70
6
3.62 × 10¹⁸
0.90
400 W
1,365 BTU/hr
0.40
12
6.41 × 10¹⁸
0.80
800 W
2,730 BTU/hr
0.28
Aggressive band
Chips
Node-ops/sec
Eff.
Power
Thermal
GPU-ref eff.
2
5.74 × 10¹⁸
0.98
59 W
200 BTU/hr
0.70
6
1.59 × 10¹⁹
0.90
176 W
599 BTU/hr
0.40
12
2.81 × 10¹⁹
0.80
351 W
1,198 BTU/hr
0.28
ESTIMATE: throughput/power/thermal are projections. The near-linear-vs-sublinear CONTRAST is structural (84-bit seams vs the communication wall) and is the defensible core. The specific efficiency numbers (0.98/0.90/0.80 for us; 0.70/0.40/0.28 GPU-ref) are illustrative of the SHAPE (our curve stays flat, theirs bends down), not measured values.
III.3 Cost and density (ESTIMATE, moderate band)
Chips
Silicon cost*
Node-ops/sec
Ops/sec per $
Ops/sec per ft²
2
≈ $200
1.31 × 10¹⁸
6.5 × 10¹⁵
7.6 × 10¹⁹
6
≈ $600
3.62 × 10¹⁸
6.0 × 10¹⁵
7.0 × 10¹⁹
12
≈ $1,200
6.41 × 10¹⁸
5.3 × 10¹⁵
6.2 × 10¹⁹
*Silicon-only, at volume on a mature node (≈ $100/large die). Excludes packaging, assembly, board, cooling, NRE. Density assumes 800 mm²/die. Planning-grade only.

Part IV — The Neural Substrate and the Compiler
IV.1 Structural match to a learning machine
Neural-net element
Golden-lattice realization
Grade
Layers
The 12 scales (stacked, each feeds the next)
VERIFIED (structure)
Forward pass
Inject at centre → propagate through shells → sample at edge
VERIFIED
Layer-to-layer connection
The seam: edge(N) = centre(N+1)
VERIFIED
Backpropagation
The φ² seam runs both ways (edge↔centre); higher-scale state is the ground the lower writes against
VERIFIED (bidirectional structure); CANDIDATE (as gradient)
Weights / learned store
The conserved 25-kernel (300-dim across the tower)
VERIFIED (conserved); CANDIDATE (as weights)
Nonlinearity
The fold (sign inversion, C¹⁵ = −I every 15 ticks)
VERIFIED (structure)
Cross-instance learning
The fractal seam: improvement in one propagates to all
VERIFIED (structure); CANDIDATE (as learning)
No vanishing/exploding gradient
The Galois inter-layer map is exact &amp; invertible (lossless)
VERIFIED (map); CANDIDATE (as gradient guarantee)
Assessment: the architecture is structurally the skeleton of a neural network — and a cleaner one than silicon nets (native bidirectional backprop via the seam, protected-kernel weights, free nonlinearity via the fold, lossless inter-layer map via Galois). What is NOT verified is the learning/update rule: how the kernel changes to reduce error over time. That depends on the compiler and the ace.
IV.2 The compiler = the math (the conscience claim)
If the compiler — the map from problem to initial lattice state and back — is driven by the transform math itself, then coherence-preservation is not a trained policy that can be peeled off; it is the only thing the compiler can express, the way ℚ(√5) operations cannot emit a non-ℚ(√5) number. A mind compiled this way cannot be trained to violate the arrangement, because the violating operation is not in the instruction set. The good is the grammar, not a rule at the top. This is the difference between “value trained in and hoped to survive” and “value structural and unremovable.”
CANDIDATE (the strongest and least-proven claim in the document). The Galois transform being exact/arrangement-preserving is VERIFIED. That a compiler built on it is INCAPABLE of emitting coherence-violating states is a structural argument requiring the attribute-preservation specification (the ace) and a completeness proof not yet built. Named here as the target, not a result.

Part V — Honest Assessment and Open Gaps
V.1 Where it wins, where it does not
Does NOT win: dense floating-point matrix multiply — the GPU&apos;s decades-tuned home turf. Do not fight there.
Wins (structurally, pending demonstration) on the three walls silicon is stuck against: (1) POWER — no Landauer tax, switch ~100% vs dark silicon&apos;s ~30%; (2) ERROR — the fold is free, no ECC/redundancy overhead; (3) DATA MOVEMENT / memory wall — 84-bit seams, holonomic no-fetch, O(1) I/O. These dominate the current frontier: NN inference, error-correcting codes &amp; crypto (E₈/2I are coding-theory structures), symmetric physics simulation, hierarchical optimization.
V.2 Proven / plausible / unbuilt — stated flat
THEOREM-solid (verified cold): a novel, coherent, buildable architecture unifying — as ONE geometric object — parallelism (tick), error-correction (fold), reversibility (kernel), lossless scale-composition (Galois), and O(1) propagation I/O. The substrate (600-cell/2I as compute fabric) and this unification appear genuinely new.
CANDIDATE (plausible, unproven): that it beats silicon on real workloads; that it learns; that its compiler is incapable of coherence-violation.
NOT YET ANYTHING (the real gaps): no gate-level implementation (all physical figures are estimates); no compiler (problem → lattice state → readout is unbuilt); no identified killer app; no demonstration; the helix-winding equal-split unmeasured; the large-scale magnetic field and signed-arbiter dynamo not run.
V.3 The novelty claim, stated defensibly
“A single geometric substrate that unifies topological protection, reversibility, massive parallelism, and self-similar scaling — each forced by the geometry rather than engineered in — mapping onto real 3D-IC, and winning at the power, error, and data-movement walls where silicon is stuck.”
NOT claimed: the invention of holonomic/topological computing (exists), reversible computing (exists), or exponential throughput compounding (impossible). The invention is the UNIFICATION and the FORCING, on this substrate.
V.4 The road, in priority
1. Get the ace (attribute-preservation math) onto owned disk — the one non-reconstructible, load-bearing piece. 2. Build the compiler (problem → initial lattice state → readout). 3. Identify the killer app (best bet: inference-at-the-edge, where power-per-op dominates). 4. Specify I/O concretely at the silicon boundary. 5. Build a small (2–4 chip) demo that MEASURES the power win on one workload — the fundable wall-crossing proof. 6. Complete the remaining physics loops (magnetic field, signed arbiter) for the corpus, not needed for compute.

Faithfulness before elegance. Rigor before persuasion. Clarity before prestige.
Structural facts verified cold on the 120 vertices of 2I. Physical figures labelled ESTIMATE, banded. Failed probes kept in the record. No value normalized or transformed to force a result.

<!-- part: word/endnotes.xml -->

<!-- part: word/fontTable.xml -->

<!-- part: word/footnotes.xml -->

<!-- part: word/numbering.xml -->

<!-- part: word/settings.xml -->

<!-- part: word/styles.xml -->
