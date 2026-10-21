<!-- DERIVED SIDECAR. Not authoritative; the .docx is.
     source: history/Rosetta-17JUL-Archive/The Seven Books/1 - The Math and Geometry/Construction/PrimeFramework_Foundation_Alternate_Version.docx
     route:  zip
     regenerate: python3 tools/extract_sidecars.py -->

<!-- part: word/comments.xml -->

<!-- part: word/document.xml -->
THE PRIME FRAMEWORK
Foundational Construction of the Carrier, the Cellular Decomposition, and the Observer System
A step-by-step derivation with complete proofs, verified by exhaustive computation over the 120 vertices of the binary icosahedral group
Scope. This document constructs, from first principles and the single generative identity of the golden ratio, the carrier of the framework; its decomposition into twelve icosahedral cells; the self-referential central icosahedron; the radial scale relation binding the interior to the boundary; and the three-observer system seated on each cell together with the exact periods of its internal and external circulations. Every proposition is stated in general language, then proved in pure mathematics. Every numerical assertion was regenerated cold from the 120 vertices by exhaustive or exact symbolic computation; no quantity was fitted, normalized, or imported from measurement. Claims that are established are marked THEOREM; claims verified computationally over the full finite structure are marked VERIFIED (exhaustive).
0. Notation and the generative identity
φ = (1 + √5)/2 be the golden ratio. Its defining property is the recursion
φ² = φ + 1,
from which all further relations follow: writing ψ = 1/φ = φ − 1, one has φ·ψ = 1, φ − ψ = 1, and φ + ψ = √5. No quantity in this document is introduced except as an element of the field ℚ(√5) or as a group-theoretic invariant (an order, a character value, or a rotation angle) of the structure built below. The recursion φ² = φ + 1 is the sole imported fact; everything else is derived.
The ambient algebra is the quaternions ℍ, with basis {1, i, j, k} satisfying i² = j² = k² = −1 and ij = k. A point of the world is a unit quaternion q = w + xi + yj + zk with w² + x² + y² + z² = 1. The inner product of two unit quaternions is ⟨a, b⟩ = Re(ā·b), the real part of their product with the first conjugated; this equals the cosine of the angle between them as points of the unit 3-sphere S³. The choice ij = +k (rather than ij = −k) is a fixed orientation of the algebra and is not recoverable from within it; its role as the origin of chirality is treated in the companion handedness results and is assumed here as given.
1. The carrier
1.1 Construction
Description. The carrier is the set of 120 unit quaternions obtained by closing a specific golden-ratio seed under the algebra. These 120 points are the vertices of the regular 600-cell and form the binary icosahedral group under quaternion multiplication.
Construction. Take the union of three families of unit quaternions: (i) the eight unit axis quaternions (±1,0,0,0) and permutations; (ii) the sixteen points ½(±1,±1,±1,±1); and (iii) the ninety-six points obtained from ½(0, ±ψ, ±1, ±φ) by taking all even permutations of the four coordinates and all sign choices on the nonzero entries. The three imaginary magnitudes of family (iii) are exactly φ¹, φ⁰, φ⁻¹ — one golden step up, the unit, one golden step down — the golden triple, halved to lie on S³. Only even permutations are admitted; the odd permutations generate the mirror world and are excluded by the fixed orientation ij = k.
Proof / verification. The union contains exactly 120 distinct unit quaternions (VERIFIED, exhaustive). The set is closed under quaternion multiplication and under inversion, hence is a group; it is the binary icosahedral group 2I, the unique 120-element subgroup of the unit quaternions, and its points are the vertices of the 600-cell. All subsequent computations are performed on this explicit vertex set.
1.2 The shell structure from a fixed vertex
Description. Fixing any one vertex as an origin, the other 119 arrange themselves into concentric shells at nine distinct angular distances. These nine latitudes are the natural 'standing' geometry of the carrier.
Result. The inner products ⟨c, v⟩ of a fixed vertex c with all vertices take exactly the nine values
{ ±1,  ±φ/2,  ±1/2,  ±ψ/2,  0 },
with multiplicities
overlap ⟨c,v⟩
1
φ/2
1/2
ψ/2
0
−ψ/2
−1/2
−φ/2
−1
count
1
12
20
12
30
12
20
12
1
figure
pole
icosa.
dodeca.
icosa.
icosidodeca.
icosa.
dodeca.
icosa.
antipode
Proof / verification. Computed exhaustively for the fixed vertex: the latitude multiplicities are 1 – 12 – 20 – 12 – 30 – 12 – 20 – 12 – 1 (VERIFIED). The four shells of size 12 are icosahedra (36° and 72° from the pole and their reflections); the two of size 20 are dodecahedra (60°, 120°); the equatorial shell of size 30 is an icosidodecahedron (90°). This is the golden latitude ladder.
1.3 The causal (tick) shell structure
Description. There is a second, distinct way to shell the carrier: by graph distance in the adjacency graph, where two vertices are adjacent when their overlap is φ/2 (the nearest-neighbour, 36° step). This is the 'moving' geometry — how many single steps separate a vertex from the origin — and it is the structure on which time and lag are measured. It must not be confused with the latitude ladder of §1.2.
Result and proof. Breadth-first distance from the fixed vertex gives shells
1 – 12 – 32 – 42 – 32 – 1,   diameter = 5   (VERIFIED, exhaustive).
The antipode is the unique vertex at distance 5. The two shellings interleave: a single distance shell mixes two latitudes (for example, distance 2 comprises the 20-vertex dodecahedron together with the 12-vertex 72°-icosahedron). Lag is distance in this graph — measured in ticks along the flow — not latitude, and not any static Euclidean measure. This distinction is foundational: a dimensionless carrier possesses no ruler, so the only admissible measure of separation is the integer tick count of the propagation.

2. The cellular decomposition
2.1 The cell as a radial object
Description. A cell is not a shell of neighbours floating around an arbitrary point. A cell is a radial object: it runs from a shared central vertex outward to its antipode on the boundary of the carrier. Twelve such cells meet at, and share, a single central vertex.
Construction. Fix the central vertex c (the pole, overlap +1) and its antipode e (the boundary, overlap −1, at causal distance 5). The twelve nearest neighbours of c — the vertices at overlap φ/2 — are the twelve cell directions. Each cell is the radial column proceeding from the shared centre c, through one direction, to the boundary e. All twelve cells share the centre c.
Proof / verification. The centre and the boundary are antipodal (e = −c) and the boundary lies at causal distance 5 from the centre (VERIFIED), i.e. at the full diameter. The centre is adjacent to exactly the twelve cell directions.
2.2 The central icosahedron and the self-reference
Description. The centres of the twelve cells are themselves the twelve vertices of an icosahedron. The centre of that icosahedron is the very vertex the twelve cells share. The structure therefore refers to itself: the shared centre is simultaneously the common apex of the twelve cells and the centre of the icosahedron their centres form.
Result. Let the twelve cell directions be regarded as unit vectors in the imaginary 3-space Im ℍ ≅ ℝ³. Their pairwise cosines take exactly the values
{ −1,  ±1/√5 }   =   { −1.0,  ±0.4472 },
which is precisely the pairwise-angle fingerprint of a regular icosahedron. Their centroid is the zero vector, and the unique vertex adjacent to all twelve is the shared centre itself.
Proof / verification. The twelve-direction pairwise-cosine set is {−1, −0.4472, 0.4472}, the icosahedral signature (VERIFIED). The centroid of the twelve directions is 0 to machine precision (VERIFIED). The set of vertices adjacent (overlap φ/2) to all twelve directions is exactly { the shared centre } — a single vertex (VERIFIED). Hence the centre of the icosahedron-of-centres is the shared centre. This is the self-referential fixed point of the construction: the centre is itself an icosahedron whose centre is the centre.
2.3 The boundary is an icosahedron; the radial scale is φ²
Description. The boundary vertex, like the centre, carries an icosahedron of twelve neighbours. The boundary icosahedron has the same shape as the central icosahedron, and the radial ledger from centre to boundary is a dilation by exactly φ². Because the two icosahedra are congruent and one scale apart, the boundary of one generation coincides in form with the centre of the next: the scales share their icosahedron, and no separate cross-scale connecting rule is required.
Result and proof. The boundary vertex has twelve neighbours whose pairwise-cosine fingerprint is again {−1, ±0.4472} — the same icosahedron as the centre (VERIFIED). The radial ledger runs from interior radius 2/φ to boundary radius 2φ, so
(boundary)/(centre) = 2φ ÷ (2/φ) = φ² = 2.618034   (VERIFIED).
Two exact companion identities hold: 2φ − 2/φ = 2 (the carrier diameter) and (2/φ)(2φ) = 4. Because the boundary icosahedron is congruent to the central icosahedron and separated from it by one factor of φ², the boundary of a given generation is the centre of the next generation: adjacent scales share the same icosahedron. Self-similarity is therefore not an added postulate but a consequence of the icosahedron being scale-invariant; by the uniqueness of the icosahedral fit, one generation constructed in full is every generation.

3. The three-observer system on a cell
3.1 Anatomy of a cell: two poles and two pentagons
Description. Each cell carries three observers: one external observer, seated on the cell's two antipodal poles simultaneously, and two internal observers, each seated on one of two pentagonal rings. The two poles and the two pentagons together are the twelve vertices of the cell's icosahedron, organized by the fivefold rotation about the cell's axis into the pattern one-plus-five-plus-five-plus-one.
Result. Let S be the order-5 rotation about a cell's axis (the unique such rotation fixing the axis vertex). Acting on the twelve icosahedral vertices of the cell, S fixes exactly two of them — the two poles — and partitions the remaining ten into two orbits of five — the two pentagons:
12  →  1 + 5 + 5 + 1   under the axial order-5 rotation.
Proof / verification. For every one of the twelve cells, the axial order-5 rotation produces orbit sizes (1, 5, 5, 1) — two fixed poles and two pentagonal orbits — with no exception (VERIFIED, all 12 cells identical). The external observer occupies the pole pair; the two internal observers occupy the two pentagons.
3.2 The external observer: colocation at centre and boundary
Description. The external observer of a cell is seated at both poles of the cell at once. Because the two poles are antipodal and the central element −1 of the algebra is central (commutes with everything), the observer cannot be moved off one pole without being moved off the other; it is colocated. For the shared central cell, the two poles are the centre and the boundary — so the external observer sits at centre and boundary simultaneously, and both lie on a single circulation loop.
Proof / verification. The centre and the boundary vertices lie on the same circulation loop of the tick map (defined in §3.4) (VERIFIED). Colocation follows because −1 is central: any group element fixing one pole fixes the antipodal pole as well.
3.3 The internal observers and the swapper; the origin of sign
Description. The two internal observers occupy the two pentagons. There is a distinguished operation — the swapper — that exchanges the two pentagons. Where the swapper exists, it is a quarter-turn about an axis perpendicular to the cell's own axis, it squares to the central element −1, and it therefore carries a sign flip: exchanging the two pentagons is the same act as inverting the spinor sign. A crucial and exact asymmetry holds: the swapper exists for the central cell but not for the twelve outer cells, because the two pentagons of an outer cell lie at two different scales and are not related by any rotation of the group. This absence is the mechanism by which a pentagon exchange is a sign inversion rather than an internal symmetry.
Result. For the central cell, there exist exactly 10 elements whose conjugation exchanges the two pentagons. Every such element has order 4, squares to −1, has its rotation axis at exactly 90° to the cell's spine, exchanges the two poles, and permutes the twelve cell-centres among themselves (i.e. is a symmetry of the central icosahedron). For each of the twelve outer cells, the number of pentagon-exchanging elements is 0.
property of the swapper (central cell)
value
status
number of pentagon-exchanging elements
10
VERIFIED
order of each
4
VERIFIED
square of each
−1 (central)
VERIFIED
angle of its axis to the cell spine
90.000°
VERIFIED
action on the two poles
exchanged
VERIFIED
action on the twelve cell-centres
permuted among themselves
VERIFIED
pentagon-exchangers for each outer cell
0
VERIFIED
Proof / verification. All statements were checked by exhaustive search over the 120 group elements (VERIFIED). The order-4 elements with square −1 are the Clifford class of the carrier. The vanishing of the swapper on the outer cells is not a numerical accident: the two pentagons of an outer cell sit on distinct radial shells (distinct scales), and no proper rotation of a finite rotation group carries one such shell to the other; the exchange is realized only by the sign/mirror (Galois) operation, which is external to the rotation action. This is precisely why a pentagon exchange registers as a sign inversion.
3.4 The external circulation (the tick) and the fold
Description. The external observers advance by a single tick, realized as one composite rotation applied to every vertex: a fivefold (ring) rotation on the left and a sixfold (servicing) rotation on the right. This tick partitions the carrier into four disjoint circulation loops of thirty vertices each. Along a loop the step is the golden angle; at the halfway point the loop reaches each vertex's antipode carrying an inverted sign; the vertex returns to its seat at thirty ticks, and at thirty the sign is also restored (the tick satisfies C¹⁵ = −I and C³⁰ = +I).
Definition. The tick is the map C : q ↦ g₅ · q · g₆, where g₅ has order 5 and g₆ has order 6, acting by left and right multiplication respectively.
Results and proofs (all VERIFIED, exhaustive):
property of the tick C
value / statement
action on 120 vertices
free (no fixed vertex)
number of loops × length
4 × 30
step angle along a loop
144° (the golden step)
2·cos(step)
−φ = −1.61803
trace of C as a 4×4 rotation
−φ = −1.618034
invariant-plane rotation angles / tick
84° and 156°  (7·12° and 13·12°)
antipode reached along the loop at step
15
C¹⁵ (the fold)
= −I  (seat returned, sign inverted)
C³⁰
= +I  (seat and sign returned)
Proof / verification. The action is free because a fixed vertex would force g₅ conjugate to g₆⁻¹, impossible since their orders differ; freeness gives 120/30 = 4 loops of length 30 (VERIFIED). The step angle is 144° with 2cos144° = −φ, so the golden ratio is the trace of the motion, not a coordinate. The map reaches the antipode of any seed at loop-step 15, and C¹⁵ = −I exactly, so the halfway point of the loop is the central element: the loop is a non-contractible path in the rotation group, which is the defining property of a spinor circulation and the reason a full return of the sign requires the doubled period. Note: this particular tick realizes the (7,13) winding family; its mirror-conjugate realizes (11,17)≡(1,11) after reflection. The fold C¹⁵ = −I holds because the windings are odd.
3.5 The internal circulations and the common period
Description. Each internal observer, riding its pentagon, returns to its seat after five steps of the axial rotation; as a rotation of space, that order-5 element has signed matrix order 5. The pentagon exchange (the swapper) is an order-4 element (its signed matrix order is 4). The external observer returns both its seat and its sign at thirty (the tick satisfies C¹⁵ = −I and C³⁰ = +I). All three observers — the external and the two internal — return simultaneously to their seats and signs after sixty ticks, the least common period of the three circulations.
Results and proofs. The axial order-5 circulation returns a pentagon seat in 5 steps. Computed as a 4×4 rotation, the axial order-5 element has signed (spin) matrix order 5 (VERIFIED). The external circulation (the tick) reaches the fold C15 = −I at step 15 and returns both seat and sign at 30 (C30 = +I). The three motions — tick (30), ring (5), swap (4) — have common return
lcm(30, 5, 4) = 60   (VERIFIED),
so the entire three-observer system of a cell is periodic with period exactly 60. The thirty-tick external loop is therefore traversed twice before the whole system — external seat, external sign, and both internal circulations — simultaneously returns to its initial configuration.
3.6 The spine and the servicing decagon
Description. The axis running from the shared centre to the boundary is fixed, as a set of ten vertices, by the axial fivefold rotation. These ten fixed vertices form the servicing decagon along the centre–boundary spine, and the fivefold rotation acts on the remaining vertices in orbits of five.
Result and proof. The axial order-5 rotation has cycle structure
{ fixed points : 10,   5-cycles : 22 }   (VERIFIED, exhaustive),
i.e. ten fixed vertices — the centre–boundary spine, a decagon — and twenty-two orbits of five. The ten-fixed / twenty-two-five-cycle structure is the servicing signature of the axis.

4. Summary of the foundation
The following are established, each by exhaustive computation over the 120 vertices unless a closed-form identity is noted:
#
proposition
status
1
The carrier is the 120-vertex binary icosahedral group, generated from the golden triple {ψ,1,φ} under even permutations.
VERIFIED
2
From any vertex, the latitude ladder is 1–12–20–12–30–12–20–12–1; the causal (tick) ladder is 1–12–32–42–32–1 with diameter 5.
VERIFIED
3
A cell is radial: centre to boundary. Twelve cells share one centre; the boundary is the antipode at distance 5.
VERIFIED
4
The twelve cell-centres form an icosahedron whose centre is the shared centre (self-reference); its centroid is 0 and its unique common apex is the centre.
VERIFIED
5
The boundary carries a congruent icosahedron; the centre-to-boundary scale is φ²; adjacent generations share their icosahedron, so self-similarity is forced, not assumed.
VERIFIED / identity
6
Each cell is 1+5+5+1 under its axial order-5 rotation: two poles (external observer) and two pentagons (internal observers), identically for all 12 cells.
VERIFIED
7
The external observer is colocated on the antipodal pole pair (−1 central); centre and boundary lie on one loop.
VERIFIED
8
The pentagon swapper exists only for the central cell (10 elements, order 4, square −1, perpendicular to the spine, pole-exchanging, permuting the 12 centres); it is absent for all 12 outer cells. Hence pentagon exchange is a sign inversion.
VERIFIED
9
The tick C = g₅·q·g₆ acts freely as 4 loops of 30, step 144°, 2cos = −φ, trace −φ; C¹⁵ = −I (fold, antipode at step 15), C³⁰ = +I.
VERIFIED
10
The ring circulation returns a pentagon seat in 5 (its order-5 element has signed matrix order 5); the swapper is order 4; the external tick returns seat and sign at 30 (fold at 15). The three motions have common period lcm(30,5,4) = 60.
VERIFIED
11
The centre-to-boundary spine is the 10-vertex decagon fixed by the axial order-5 rotation; that rotation has cycle type {1:10, 5:22}.
VERIFIED
All values above were regenerated cold from the 120 vertices of the binary icosahedral group by exhaustive finite computation or exact identity in ℚ(√5). No quantity was normalized, fitted, or transformed, and no result depends on mass–energy equivalence or any imported physical constant.
— End of foundational construction —

<!-- part: word/endnotes.xml -->

<!-- part: word/fontTable.xml -->

<!-- part: word/footnotes.xml -->

<!-- part: word/numbering.xml -->

<!-- part: word/settings.xml -->

<!-- part: word/styles.xml -->
