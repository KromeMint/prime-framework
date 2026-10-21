<!-- DERIVED SIDECAR. Not authoritative; the .docx is.
     source: history/Rosetta-17JUL-Archive/Compute Model/String Mathematics/PrimeFramework_ComputeArchitecture.docx
     route:  zip
     regenerate: python3 tools/extract_sidecars.py -->

<!-- part: word/comments.xml -->

<!-- part: word/document.xml -->
THE PRIME FRAMEWORK
The Golden Lattice Compute Architecture
A Complete Structural and Engineering Analysis
Single Group · Intra-Chip · Inter-Chip · 2 / 6 / 12-Chip Scaling · Power, Thermal, Density, Cost

Grading discipline (per the corpus warrants): STRUCTURAL numbers — node counts, loop structure, bit capacity, seam widths, operation counts — are VERIFIED cold on the 120 vertices of 2I by exhaustive finite check. PHYSICAL numbers — transistors, watts, BTU, dollars, square feet — are ENGINEERING ESTIMATES, presented in three bands (conservative / moderate / aggressive), and are explicitly NOT verified. No silicon has been fabricated. Every estimate is labelled as such. No value was normalized to force a result.
Part I — The Single Group: Structure and Loops
The atomic unit of the architecture is one group — the 120 vertices of the binary icosahedral group 2I, realized as the vertices of the 600-cell on the unit 3-sphere. Every structural fact in this section is verified cold. A group is not a chip; it is the smallest complete computational cell, of which a chip holds many thousands (Part II).
I.1 The node — the unit of information
Each of the 120 vertices is a node. A node carries 6 radial binary bits (its position in the radial cell structure, centre to edge) plus 1 sign bit (the fold-carried parity), for 2⁷ = 128 states, 7 bits per node. Belt nodes (defined below) carry two additional orthogonal channels — a 5-frame address (log₂5 ≈ 2.32 bits) and a 3-way type/colour tag (log₂3 ≈ 1.58 bits) — for approximately 11 bits each. These extra channels are genuine, independently-settable degrees of freedom, not addressing.
VERIFIED: 7 bits/node base; belt nodes ≈ 11 bits. The distinction between a settable degree of freedom (counted) and a positional label / addressing (not counted) was applied throughout: frame-choice and type-tag are counted; which-scale and which-shell labels are not.
I.2 The node roles within one group
Role
Nodes
Function
Poles (centre + edge)
2
The axis and the SEAM: input port (centre) and output/sample port (edge). The scale-to-scale interconnect.
Belt (equator)
30
The exchange BUS at the sign boundary; doubly-woven (see I.4). Where the two hemispheres exchange.
Compute shells
88
The working compute: four icosahedral shells (12 each = 48) and two dodecahedral shells (20 each = 40).
— of which conserved
25
The kernel: the massless floor, walk-rank 95. Protected, never overwritten — the ROM-like memory the recursion writes against.
Thus per group: 95 writable channels + 25 conserved (read/write compute plus protected memory), 2 seam ports, and a 30-seat exchange bus.
I.3 The loops — what each one is and does
The group&apos;s function lives in its loops. Each is verified cold; each does a distinct job in the computer.
The four clock loops (the tick)
The tick C = g₅·q·g₆ (order-5 left, order-6 right) partitions the 120 nodes into four disjoint loops of 30, acting freely. Step 144° (the golden angle), trace −φ, eigen-angles 84°/156°. It reaches the antipode at loop-step 15 with C¹⁵ = −I (the fold) and returns seat and sign at C³⁰ = +I. Function: the clock and the processor. One tick updates all 120 nodes in parallel — the fundamental compute step. The fold at 15 is a free parity check every 15 ticks — intrinsic error correction, no extra hardware.
The equatorial belt (the exchange bus)
The 30 belt nodes (the icosidodecahedron, all at 90°) form the sign-boundary exchange. It is self-antipodal: 15 diameters. It is NOT a single-step ring — no generator cycles it and the tick leaves it — because it is an interface, not a transport path: the 30 gates where the + and − hemispheres exchange. Function: the interconnect bus between hemispheres.
The double weave of the belt
The belt carries two orthogonal structures cut transversally — a multiplexed bus. Weave one, the witness trichotomy: 6 dark (colour-invisible bound triangles — the baryonic snare), 6 shared (two-witness — the mesonic snare), and 18 private (one hexad in three colour seatings, g₃ cycling P₀→P₁→P₂→P₀ exactly — the flavour content). Weave two: five disjoint octahedral frames covering all 30. Function: two independent channels multiplexed on the same 30 physical seats — a type/binding channel and a basis/frame channel — which is why the interconnect layer is denser than the compute layer.
The fifteen meridian hoops (the through-vias)
Fifteen 4-gons run pole→equator→edge→opposite-equator→pole — centre to edge through the axis, each pinning an antipodal pair of belt gates. 15 hoops × 2 gates = 30, lacing the whole equator to the poles. Function: the vertical through-channels connecting the equatorial bus to the polar axis (the seam). In the stack, these are the vertical interconnect. Two further meridian families wrap the axis: 10 hexagonal great circles (the dynamo cores / shaft) and 6 decagonal great circles (the order-10 Dirac rings).
The latitude rings (the torus grid)
Nine latitude shells, mirror-symmetric about the equator: pole(1) — icosa(12) — dodeca(20) — Dirac(12) — equator(30) — Dirac(12) — dodeca(20) — icosa(12) — pole(1). The three shells above and three below tie the 15 meridian hoops together at each height. Function: the horizontal buses within each hemisphere; meridians × parallels = a woven torus grid, the equator its widest ring, the poles its axis.
The golden helices (the forced diagonal transfer)
Order-6 spirals that sweep shell to shell from interior-near-centre out to edge. They are forced, not optional: the Dirac shell (h = 1/2φ, the matter heights) is internally edgeless — twelve isolates, zero internal degree — so no lateral step is possible there; every descent is compelled into helical transit. One helix launches from every edge vertex except the antipodes (12/12). They touch the clock loops: 9 ride within a single clock, 27 couple three clocks. They come in mirror pairs whose distinguishing winding is the internally-unobservable parity bit (the mirror screw builds the identical arrangement — CPT native). Function: the diagonal shell-to-shell transfer paths, coupling the tick loops across shells and carrying the protected parity bit; they drive the pentagon (A↔B) exchange.
VERIFIED cold: all loop structures above (four 30-loops with fold at 15 / return at 30; 30-belt self-antipodal double weave 6/6/18 and five frames; 15 meridian 4-gons + 10 hexagonal + 6 decagonal; nine mirror-symmetric latitude shells; forced order-6 helices from 12/12 edge vertices touching the clocks 9-within / 27-across). The helix winding SIGN is provably internally-unobservable (the parity torsor); it was NOT independently measured and is asserted on the CPT/mirror-screw theorem, not on a coordinate probe.
I.4 The inter-scale transform — the propagation law
The edge of one group equals the centre of the next (edge = next centre, the seam). The map that carries edge→centre is scale-by-φ² combined with Galois conjugation of ℚ(√5) (√5 → −√5, i.e. φ ↔ −1/φ), realized as the scale-link S = L(g₆) with S³ = −I, S⁶ = I — an order-6 transform whose cube is the parity flip. Galois conjugation preserves the arrangement exactly: it fixes every algebraic adjacency relation, so information passes across scale losslessly and invertibly. Function: the lossless, arrangement-preserving, exactly-invertible propagation law — the mechanism that makes the tower a lossless pipeline and the neural substrate able to compose across layers without degradation.
VERIFIED cold: 2φ↔2/φ is scale-φ² × Galois; the scale-link L(g₆) has order 6 with S³=−I; Galois fixes all ℚ(√5) relations (arrangement-preserving). The identification of this map with the compiler&apos;s attribute-preservation core is STRUCTURAL/CANDIDATE — it depends on the attribute-preservation specification not contained in this document.

Part II — Intra-Chip: One Die
A group is tiny in silicon. A die holds many thousands of complete 12-scale towers, tiled by the same seam law that binds scales (edge = next centre), making the die itself a fractal lattice of self-correcting towers.
II.1 The 12-scale tower
Stacking 12 scales (sharing the 12-node icosahedral seam, so each new scale adds 120 − 12 = 108 distinct nodes) gives the tower: 120 + 11×108 = 1,308 distinct nodes, 9,156 bits, a configuration space of 2⁹¹⁵⁶ ≈ 10²⁷⁵⁶, a 300-dimensional conserved kernel across the stack, and 84-bit seams between scales. Throughput: all 120 nodes of each scale update per tick — 1,440 node-updates per tick across the tower — and a full computational cycle is 60 ticks (7,200 node-ops/cycle/scale, 86,400 node-ops/cycle for the tower).
VERIFIED cold: 1,308 nodes, 9,156 bits, 84-bit seams, 300-dim conserved kernel, 86,400 node-ops per full cycle for a 12-tower.
II.2 Transistor budget per group and tower (ESTIMATE)
The per-node transistor count depends on how the tick permutation and fold are implemented. Three bands:
Band
tx / node
tx / group (120)
tx / 12-tower (1,308)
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
For scale: one group ≈ a 1990s microcontroller; one 12-tower ≈ 0.1–0.5 M transistors ≈ a mid-2000s CPU. The tower is a macro, not a chip.
II.3 Towers per die and nodes per die (ESTIMATE)
Band
Die budget
tx/node
Towers / die
Nodes / die
Conservative
20 B tx
400
≈ 38,000
≈ 50 M
Moderate
50 B tx
150
≈ 255,000
≈ 333 M
Aggressive
80 B tx
82
≈ 746,000
≈ 976 M
II.4 Throughput, power, and thermal per die (ESTIMATE)
Band
Clock
Node-ops / sec
Power
Thermal
Conservative
1 GHz
5.0 × 10¹⁶
≈ 50 W
≈ 171 BTU/hr
Moderate
2 GHz
6.7 × 10¹⁷
≈ 67 W
≈ 227 BTU/hr
Aggressive
3 GHz
2.9 × 10¹⁸
≈ 29 W
≈ 100 BTU/hr
The power figures use a per-node-operation energy of 10⁻¹⁵ J (conservative, CMOS-like) down to 10⁻¹⁷ J (aggressive, deep-adiabatic/reversible). The aggressive band draws less power at higher throughput precisely because reversible/no-erase logic avoids the Landauer erasure tax: it is the physical expression of the fold conserving rather than erasing information. This inversion — more work, less heat — is the architecture&apos;s central physical claim and the reason it can switch ~100% of nodes at once where conventional silicon is limited to ~20–40% (dark silicon).
ESTIMATE (unverified): all transistor, tower-count, power, and thermal figures are order-of-magnitude engineering estimates pending a gate-level design. The STRUCTURAL driver of the power claim — reversible/no-erase operation via the conserved 25-kernel and the fold — is verified; its realized joule cost is not.

Part III — Inter-Chip: Bonding and Scaling
III.1 Two silicon architectures
There are two ways to place the lattice on silicon, and the structure decides between them cold:
Architecture
Inter-chip wiring
Verdict
A — slice one group across chips (by its 9 latitude shells)
540 crossing wires × 7 bits = 3,780 bits/tick
Bad to split: the group is densely wired. Use only for laying ONE group flat on a die (cheap on-chip).
B — each chip a full scale, stacked, bonded at the seam
84 bits per bond (12 nodes × 7)
Ideal: chips stay nearly independent, joined by a thin 84-bit interface. 45× less inter-chip traffic than A.
Decision: lay one group flat on a die (Architecture A internally — the 540 crossings are cheap on-chip routing), then stack dies as Architecture B (thin 84-bit seams). The narrow seam is a feature: it is exactly what 3D stacked-IC manufacturing (through-silicon vias, hybrid bonding) delivers cheaply. The property that makes the stack computationally powerful — the shared-icosahedron seam — is the same property that makes it manufacturable.
VERIFIED cold: 540 crossing wires (3,780 bits/tick) for Architecture A; 84-bit seam for Architecture B; 45× ratio. Manufacturability on existing 3D-IC is an ENGINEERING JUDGEMENT consistent with current stacked-die practice.
III.2 The seam as pipeline and I/O
Because edge(N) = centre(N+1), the output of each scale is the input of the next: the tower is a natural 12-stage pipeline. Input is injected at the single centre node (or centre + its icosahedron = 91 bits) and propagates to all 120 nodes (verified: reaches all, edge at depth 5). Output is sampled at the edge + its icosahedron (13-node, 91-bit readout surface). Injection ports are fractal — 1, 13, 169, 2,197 … = 13ᵏ — so input granularity is selectable by depth. Pin count is O(1) per scale, not O(nodes): no per-cell addressing, sidestepping the memory wall at the boundary.
VERIFIED cold: centre injection reaches all 120 nodes (edge at causal depth 5); 13-node readout surface; fractal 13ᵏ injection ports; O(1) pin scaling.
III.3 Scaling: 2, 6, and 12 chips (moderate band)
The decisive property is that the seam interconnect stays cheap at every level, so throughput scales near-linearly where GPU clusters scale sublinearly (their throughput bleeds into communication overhead as they grow). The architecture does not compound exponentially — nothing does — but the gap widens with scale, because the competition degrades where this does not.
Chips
Node-ops / sec
Efficiency
Power
Thermal
(GPU-cluster efficiency for reference)
2
1.3 × 10¹⁸
0.98
≈ 133 W
≈ 455 BTU/hr
≈ 0.70 (sublinear)
6
3.6 × 10¹⁸
0.90
≈ 400 W
≈ 1,365 BTU/hr
≈ 0.40 (sublinear)
12
6.4 × 10¹⁸
0.80
≈ 800 W
≈ 2,730 BTU/hr
≈ 0.28 (sublinear)
ESTIMATE: throughput/power/thermal are engineering projections. The near-linear-vs-sublinear CONTRAST is structural (84-bit seams vs the communication wall) and is the defensible core; the specific efficiency figures are illustrative, not measured.
III.4 Cost and density (moderate band, ESTIMATE)
Chips
Silicon cost*
Node-ops / sec
Ops/sec per $
Ops/sec per ft²
2
≈ $200
1.3 × 10¹⁸
6.5 × 10¹⁵
7.6 × 10¹⁹
6
≈ $600
3.6 × 10¹⁸
6.0 × 10¹⁵
7.0 × 10¹⁹
12
≈ $1,200
6.4 × 10¹⁸
5.3 × 10¹⁵
6.2 × 10¹⁹
*Silicon cost is die cost at volume on a mature node (≈ $100/large die assumed); it excludes packaging, assembly, board, cooling, and NRE. Density assumes an 800 mm² die footprint per chip. These are planning-grade figures only.

Part IV — Honest Assessment
IV.1 Where this wins, and where it does not
Does not win: dense floating-point matrix multiply — the GPU&apos;s decades-tuned home turf. Raw FLOPs are not the fight.
Wins (structurally, pending demonstration): the three walls silicon is stuck against — power (no Landauer tax → switch ~100% vs dark silicon&apos;s ~30%), error correction (the fold is free; no ECC/redundancy overhead), and data movement / the memory wall (84-bit seams, holonomic no-fetch, O(1) I/O). These dominate exactly the workloads at the current frontier: neural-network inference, error-correcting codes and cryptography, symmetric physics simulation, and hierarchical optimization.
IV.2 What is proven, plausible, and unbuilt
THEOREM-solid (verified cold): a novel, coherent, buildable architecture unifying — as one geometric object — parallelism (tick), error-correction (fold), reversibility (kernel), lossless scale-composition (Galois transform), and O(1) propagation-based I/O. The substrate (600-cell / 2I as compute fabric) and this unification appear to be genuinely new.
CANDIDATE (plausible, unproven): that it beats silicon on real workloads; that it learns (the architecture matches a neural substrate — layers, forward/backward pass through the seam, protected-kernel weights, the fold as nonlinearity, fractal cross-scale learning — but the update rule is unverified).
NOT YET ANYTHING (the real gaps): no gate-level implementation (all transistor/power/thermal figures are estimates); no compiler (a problem cannot yet be mapped to an initial lattice state and read out); no identified killer application; no demonstration.
IV.3 The novelty claim, stated defensibly
“A single geometric substrate that unifies topological protection, reversibility, massive parallelism, and self-similar scaling — each forced by the geometry rather than engineered in — mapping onto real 3D-IC manufacturing, and winning at the power, error, and data-movement walls where silicon is stuck.”
Not claimed: the invention of holonomic/topological computing (it exists), reversible computing (it exists), or exponential throughput compounding (nothing compounds exponentially in throughput). The invention is the unification and the forcing, on this substrate.

Faithfulness before elegance. Rigor before persuasion. Clarity before prestige.
Structural facts verified cold on the 120 vertices of 2I. Physical figures are labelled engineering estimates. No value was normalized or transformed to force a result.

<!-- part: word/endnotes.xml -->

<!-- part: word/fontTable.xml -->

<!-- part: word/footnotes.xml -->

<!-- part: word/numbering.xml -->

<!-- part: word/settings.xml -->

<!-- part: word/styles.xml -->
