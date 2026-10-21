<!-- DERIVED SIDECAR. Not authoritative; the .docx is.
     source: history/Rosetta-17JUL-Archive/The Seven Books/1 - The Math and Geometry/First Pass/2 - Twelve_Decagons_Hopf_Fibration_2I.docx
     route:  zip
     regenerate: python3 tools/extract_sidecars.py -->

<!-- part: word/comments.xml -->

<!-- part: word/document.xml -->
The Twelve Decagons of the 600-Cell
The Discrete Hopf Fibration of 2I: Part II of the Program
With a Corrigendum to Part I and a Verified Left–Right Asymmetry
Contents
TOC \h \o &quot;1-2&quot;

1. Corrigendum to Part I — A Chirality Correction Caught by Exhaustive Verification
The honesty protocol of this program requires that errors be recorded, not erased. In discharging the first deferred debt of Part I — the exhaustive closure check of all 120 × 120 = 14,400 products — the verification succeeded: every product of two elements of the Type 1 ∪ Type 2 ∪ Type 3 set lands back in the set. The construction of Part I is a group. Machine verification at nine decimal places confirms it.
However, the same verification exposed an inconsistency in Part I&apos;s choice of generator. The element t = ½(φ + φ⁻¹i + j) named in Part I is an odd arrangement of the coordinate multiset (0, 1, φ, φ⁻¹) relative to the even-permutation convention that defines Type 3. It belongs to the mirror copy of 2I, not to the copy constructed. The corrected generator, verified to lie in the constructed group, is:
t = ½( φ + φ⁻¹ i + k )
All properties claimed of t in Part I hold verbatim for the corrected t: it has order 10, t⁵ = −1, its real part is φ/2 = cos 36°, and ⟨s, t⟩ = 2I. Machine verification: t ∈ 2I (exact membership), order 10, t⁵ = −1, and s·t = ½(φi + φ⁻¹j + k) ∈ 2I — which, notably, is the same product value Part I computed by hand; the hand computation of §5.3 was performed correctly on the wrong generator and lands, by coincidence of the mirror symmetry, on an element of the correct copy. The lesson is recorded: chirality is unforgiving, conventions must be fixed once and checked by machine, and the even/odd distinction that seemed a bookkeeping detail in Part I is in fact the difference between two mirror-image groups. This foreshadows everything below.
2. Object of Study
Part I established: 2I is a group of 120 unit quaternions; these are the vertices of the 600-cell; each vertex has 12 nearest neighbors at inner product φ/2 = cos 36°, so the 720 edges of the 600-cell are exactly the vertex pairs at spherical distance 36°.
This document proves that the 120 vertices decompose into 12 disjoint regular decagons, each lying on a great circle of S³, each traversing 10 vertices by consecutive 600-cell edges — and that this decomposition is the discrete restriction of the Hopf fibration S³ → S². The 12 decagons project to 12 points on the 2-sphere, and those 12 points are the vertices of a regular icosahedron. The icosahedron is thus present in the 600-cell twice over: locally, as the vertex figure at every vertex (Part I, Prop. 9.1), and globally, as the shadow of its fibration. Both facts are proved and machine-verified below.
3. Step I — The Circle Subgroup
Proposition 3.1. The corrected generator t = ½(φ + φ⁻¹i + k) generates a cyclic subgroup ⟨t⟩ ≤ 2I of order 10 lying on a great circle of S³.
Proof. Write t in polar form. Its real part is φ/2 = cos(π/5); its imaginary part (φ⁻¹i + k)/2 has norm √(φ⁻² + 1)/2 = √(3 − φ)/2 = sin(π/5). So t = cos(π/5) + u sin(π/5), where
u = ( φ⁻¹ i + k ) / ( 2 sin(π/5) ),   u² = −1
The powers of t remain in the commutative subalgebra ℝ + ℝu ≅ ℂ, and by de Moivre, tⁿ = cos(nπ/5) + u sin(nπ/5). These are 10 distinct points (n = 0, …, 9), returning to 1 at n = 10; hence ⟨t⟩ is cyclic of order 10. Geometrically, ℝ + ℝu is a 2-plane through the origin of ℝ⁴, and its intersection with S³ is a great circle; the 10 points sit on it at equal spacing of 36°. Machine verification: ⟨t⟩ has exactly 10 elements, is closed under multiplication, and all 10 lie in 2I. ∎
Note what the 36° spacing means: consecutive powers tⁿ, tⁿ⁺¹ have inner product cos 36° = φ/2 — the edge length of the 600-cell. The subgroup ⟨t⟩ is already a decagon of edges. It is the template fiber; the remaining eleven are its cosets.
4. Step II — The Hopf Map and Its Fibers
Definition 4.1. With u as above, the Hopf map along axis u is
h : S³ → S²,    h(q) = q u q⁻¹ = q u q̄
The image is a purely imaginary unit quaternion (Part I, Prop. 7.1: conjugation preserves the imaginary 3-space and the norm), so h indeed lands on the unit 2-sphere in ℝ³ = span{i, j, k}.
Theorem 4.2 (fibers are left cosets). Two unit quaternions p, q satisfy h(p) = h(q) if and only if p and q lie on the same left translate q·C of the great circle C = { cos θ + u sin θ }. The fibers of h are exactly the left cosets of C in S³.
Proof. (⇐) If p = q·c with c = cos θ + u sin θ, then h(p) = q c u c⁻¹ q⁻¹. Since c commutes with u (both lie in the commutative algebra ℝ + ℝu), c u c⁻¹ = u, so h(p) = q u q⁻¹ = h(q).
(⇒) If h(p) = h(q), then (q⁻¹p) u (q⁻¹p)⁻¹ = u, so c := q⁻¹p commutes with u. A quaternion commutes with u if and only if it lies in ℝ + ℝu (write c in components along 1, u, and the two directions orthogonal to both; the orthogonal components anticommute with u and must vanish). Since c is a unit quaternion in ℝ + ℝu, c = cos θ + u sin θ ∈ C, and p = q·c. ∎
Mark the asymmetry now, because it is structural and it is the reason left and right will diverge in Section 7: the map q ↦ q u q̄ is constant on left cosets q·C. The mirror map q ↦ q̄ u q is constant on right cosets C·q. The Hopf fibration comes in two chiralities, and the choice between them is precisely a choice of multiplication order.
5. Step III — The Twelve Decagons
Theorem 5.1. The 120 elements of 2I decompose into exactly 12 disjoint left cosets of ⟨t⟩. Each coset lies on a great circle of S³ and forms a regular decagon whose 10 consecutive vertex pairs are edges of the 600-cell (inner product φ/2). The 12 decagons account for 120 of the 720 edges.
Proof.
(a) Count. ⟨t⟩ is a subgroup of order 10 in a group of order 120. By Lagrange&apos;s theorem the left cosets g⟨t⟩ partition 2I into 120/10 = 12 disjoint classes of 10 elements each. This is pure group theory; no geometry yet.
(b) Each coset is a planar decagon. The coset g⟨t⟩ = { g·tⁿ } = { g(cos(nπ/5) + u sin(nπ/5)) } = { g·cos(nπ/5) + (gu)·sin(nπ/5) } lies in the 2-plane spanned by the orthonormal vectors g and gu (orthonormal because left multiplication by the unit quaternion g is an isometry of ℝ⁴ carrying the orthonormal pair (1, u) to (g, gu)). A 2-plane through the origin meets S³ in a great circle; the 10 points sit at angles nπ/5 on it — a regular decagon.
(c) Consecutive pairs are 600-cell edges. ⟨g·tⁿ, g·tⁿ⁺¹⟩ = ⟨tⁿ, tⁿ⁺¹⟩ (left multiplication is an isometry) = cos 36° = φ/2, which is precisely the nearest-neighbor inner product of Part I, Prop. 9.1. Each decagon contributes 10 edges; the 12 decagons are disjoint, giving 120 edges of the 720. ∎
Machine verification. All claims checked exhaustively at tolerance 10⁻⁸.
Number of left cosets: 12. Every coset: rank of its 10×4 coordinate matrix equals 2 (planar, hence great circle). Every coset: sorting its 10 points by angle in the plane, all 10 consecutive inner products equal φ/2 = 0.809017 exactly. Every coset element confirmed to lie in 2I. No claim in Theorem 5.1 rests on the proof alone; each was independently confirmed by computation.
6. Step IV — The Base Icosahedron
Theorem 6.1. The Hopf map h sends each of the 12 decagons to a single point of S², and the resulting 12 points are the vertices of a regular icosahedron.
Proof. Constancy on each decagon is Theorem 4.2: each decagon is a left coset g⟨t⟩ ⊂ g·C, and h is constant on left cosets of C. So h(2I) consists of at most 12 points; they are distinct because the 12 cosets lie in 12 distinct left translates of C (distinct fibers map to distinct base points, again by Theorem 4.2).
For the icosahedral claim, observe that the image points are h(g) = g u g⁻¹ for coset representatives g — that is, the orbit of the unit vector u under the rotation group R(2I) = A₅ acting on ℝ³ (Part I, Thm. 7.2). The stabilizer of u in the icosahedral rotation group contains the image of ⟨t⟩, a cyclic group of rotations of order 5 about the axis u; so u is a 5-fold axis point, and its orbit is the orbit of a 5-fold axis of the icosahedral group. The 5-fold axes of the icosahedron pass through its 12 vertices in 6 antipodal pairs; the orbit of one vertex under the full rotation group is all 12 vertices. Hence the image is a regular icosahedron inscribed in S². ∎
Machine verification. The 12 image points were computed directly.
Each fiber maps to a single point (constancy confirmed pointwise across all 10 elements of each coset). The 12 images are unit vectors. The complete set of pairwise inner products among them is exactly { −1, −1/√5, +1/√5, +1 } = { −1, −0.447214, 0.447214, 1 } — the inner-product spectrum of the regular icosahedron, and of no other 12-point configuration. Each image point has exactly 5 neighbors at arccos(1/√5), matching the icosahedron&apos;s vertex degree, and the 12 points form 6 antipodal pairs. The identification is exact.
The result deserves a sentence of plain speech. The 600-cell is 12 rings of 10, and the pattern of the rings is an icosahedron. The icosahedron generates the group; the group builds the 600-cell; the 600-cell, fibered, projects back down to the icosahedron. The structure is self-referential in a precise, theorem-grade way — no numerology required, though one can see why the numbers 12, 10, 120 have attracted it.
7. Step V — The Left–Right Asymmetry (Verified)
Theorem 4.2 assigned the fibration to left cosets. The mirror construction — right cosets ⟨t⟩g, fibers of the opposite-chirality Hopf map q ↦ q̄uq — is equally available. It is natural to ask: do the two constructions give the same 12 decagons? The answer, proved and machine-verified, is no, and the size of the disagreement is exactly computable.
Theorem 7.1. The right cosets of ⟨t⟩ also partition 2I into 12 great-circle decagons. The left partition and the right partition are different partitions, and they share exactly 2 decagons: the fiber ⟨t⟩ itself and its antipodal fiber.
Proof. A left coset g⟨t⟩ equals a right coset of ⟨t⟩ as a set if and only if g⟨t⟩ = ⟨t⟩g, i.e. g normalizes ⟨t⟩. So the number of shared decagons equals the number of cosets of ⟨t⟩ inside its normalizer N(⟨t⟩), which is |N(⟨t⟩)| / 10. In 2I the normalizer of a cyclic subgroup of order 10 is the binary dihedral group of order 20 (the lift of the dihedral stabilizer D₅ of a 5-fold axis in A₅: the axis stabilizer in the icosahedral rotation group is dihedral of order 10, and its preimage under the double cover has order 20). Hence |N(⟨t⟩)|/10 = 2 shared decagons. Which two: ⟨t⟩ itself, and the coset w⟨t⟩ for any w ∈ N(⟨t⟩) ∖ ⟨t⟩ — the lift of a half-turn perpendicular to the axis u, whose decagon is the fiber over the antipodal point −u. Every one of the remaining 10 decagons is split differently by the two fibrations. ∎
Machine verification. Both partitions computed in full.
Right-coset count: 12. Left partition equal to right partition as set-systems: false. Number of common decagons: exactly 2, and ⟨t⟩ is confirmed to be one of them. Ten of the twelve rings are chirality-dependent.
This is the first theorem of the program in which the order of quaternion multiplication is not a bookkeeping convention but the entire content of the result. The 600-cell carries two distinct discrete Hopf fibrations through the same subgroup — a left-handed one and a right-handed one — agreeing only at the poles. Any future claim about holonomy on S³/2I will have to declare its chirality, and Theorem 7.1 is the exact measure of what that declaration costs. This is the doorway to the ordering study, found and quantified before the holonomy machinery has even been switched on.
8. Ledger of What Is Proved and What Is Owed
Proved in full and machine-verified: closure of 2I under all 14,400 products (discharging Part I&apos;s first debt); the corrected generator t = ½(φ + φ⁻¹i + k) with order 10 (Prop. 3.1); the Hopf fibers as left cosets (Thm. 4.2); the 12-decagon decomposition with all metric claims (Thm. 5.1); the icosahedral base (Thm. 6.1); the left–right asymmetry with exactly 2 shared fibers (Thm. 7.1).
Corrected: Part I&apos;s generator t was of odd parity, belonging to the mirror group; the correction is recorded in Section 1 and changes no downstream statement of Part I.
Still owed from Part I: the exhibition of −1 as an explicit commutator (perfectness of 2I), and the Schur-multiplier argument for 2I ≅ SL(2,5). One new debt incurred here: the identification of the second shared decagon&apos;s representative w as the lift of the perpendicular half-turn was argued via the normalizer count; exhibiting w explicitly in coordinates is deferred to the holonomy phase, where it will be needed anyway — that element is precisely a holonomy generator of the fibration.
The geometry is now assembled: the group (Part I), its rings, and its shadow (Part II), with the left–right divergence located and measured. The holonomy study can begin on ground that has been checked twice — once by proof, once by machine.

<!-- part: word/endnotes.xml -->

<!-- part: word/fontTable.xml -->

<!-- part: word/footnotes.xml -->

<!-- part: word/numbering.xml -->

<!-- part: word/settings.xml -->

<!-- part: word/styles.xml -->
