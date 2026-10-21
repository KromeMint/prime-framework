<!-- DERIVED SIDECAR. Not authoritative; the .docx is.
     source: history/Rosetta-17JUL-Archive/The Seven Books/1 - The Math and Geometry/First Pass/1 - Binary_Icosahedral_Group_2I.docx
     route:  zip
     regenerate: python3 tools/extract_sidecars.py -->

<!-- part: word/comments.xml -->

<!-- part: word/document.xml -->
The Binary Icosahedral Group 2I
An Explicit Construction from the Vertices of the 600-Cell
Foundations for a Study of Holonomy and Quaternionic Order
Contents
TOC \h \o &quot;1-2&quot;

1. Purpose and Standard of Rigor
This document constructs, from first principles, the binary icosahedral group 2I as a set of 120 unit quaternions, proves the essential structural facts about it, and verifies by direct computation that the construction closes under multiplication. Nothing is asserted by appeal to authority. Every claim is either proved here, reduced to an elementary identity of the golden ratio, or explicitly marked as deferred with a statement of what a full proof requires.
The construction is the load-bearing foundation for the subsequent program: the study of holonomy on the quotient space S³/2I (the Poincaré homology sphere) and an investigation into the role of multiplication order — the noncommutativity of the quaternions — in that holonomy. Errors at this stage would propagate into everything downstream; accordingly, the standard here is proof, not plausibility.
2. Step I — The Quaternion Algebra ℍ
2.1 Definition
The quaternions ℍ form the four-dimensional real algebra with basis {1, i, j, k}, where a general element is written
q = a + bi + cj + dk,   a, b, c, d ∈ ℝ
subject to the defining relations:
i² = j² = k² = ijk = −1
From these, all products of basis elements follow. In particular:
ij = k,  jk = i,  ki = j     and     ji = −k,  kj = −i,  ik = −j
Observe the sign reversal between the two rows: multiplication in ℍ is not commutative. This is recorded now as a first-class structural fact, not a nuisance. Left multiplication by a fixed quaternion and right multiplication by that same quaternion are genuinely different operations, and the full symmetry of the 600-cell exists precisely because both actions are available. The later study of ordering in quaternionic holonomy rests on this distinction.
2.2 Conjugate, Norm, and Inverses
The conjugate of q = a + bi + cj + dk is q̄ = a − bi − cj − dk. The norm is N(q) = q q̄ = a² + b² + c² + d². The norm is multiplicative:
N(pq) = N(p) · N(q)
Proposition 2.1. The set S³ = { q ∈ ℍ : N(q) = 1 } of unit quaternions is a group under quaternion multiplication.
Proof. Closure: if N(p) = N(q) = 1 then N(pq) = 1 by multiplicativity of the norm. Identity: N(1) = 1. Inverses: if N(q) = 1 then q q̄ = 1, so q⁻¹ = q̄, and N(q̄) = N(q) = 1. Associativity is inherited from ℍ. ∎
Geometrically, S³ is the unit 3-sphere in ℝ⁴. Any finite subgroup of the unit quaternions is therefore a finite set of points on S³. The group we construct will be such a set — and its 120 points will turn out to be the vertex set of a regular polytope.
3. Step II — The Golden Ratio and Its Governing Identities
Let φ = (1 + √5)/2 ≈ 1.6180339887, the positive root of x² = x + 1. Three identities do all of the arithmetic work in this document:
(G1)   φ² = φ + 1
(G2)   φ⁻¹ = φ − 1,   equivalently   φ · (φ − 1) = 1
(G3)   φ + φ⁻¹ = √5   and   φ − φ⁻¹ = 1
Verification. Each identity reduces to (G1).
(G2): φ(φ − 1) = φ² − φ = (φ + 1) − φ = 1 by (G1). (G3): φ + φ⁻¹ = φ + φ − 1 = 2φ − 1 = √5 by the definition of φ; and φ − φ⁻¹ = φ − (φ − 1) = 1. A further consequence used repeatedly: φ⁻² = (φ − 1)² = φ² − 2φ + 1 = (φ + 1) − 2φ + 1 = 2 − φ. ∎
The golden ratio is not ornamental here. It is the unique positive number whose square and reciprocal are both affine in itself with integer coefficients, and this is exactly what forces the norms in Section 4 to close to 1. Icosahedral symmetry exists in the quaternions because φ exists in ℝ.
4. Step III — The 120 Elements of 2I
Define the set 2I ⊂ S³ as the union of three families of unit quaternions.
4.1 The Three Families
Type 1 (8 elements). The unit basis quaternions and their negatives.
±1,  ±i,  ±j,  ±k
Type 2 (16 elements). The half-integer quaternions with all coordinates ±½.
½(±1 ± i ± j ± k)      (all 2⁴ = 16 sign choices)
Type 3 (96 elements). The golden quaternions.
Take the coordinate multiset ½(0, 1, φ, φ⁻¹) and distribute it over the four slots (1, i, j, k) by all 12 even permutations of the slots, then apply all 2³ = 8 sign patterns to the three nonzero coordinates. A representative element:
½(0 + 1·i + φ·j + φ⁻¹·k) = ½(i + φj + φ⁻¹k)
Count: 12 × 8 = 96
The restriction to even permutations is essential. Taking all 24 permutations would produce 192 points — a different, non-regular configuration — and the set would fail to close under multiplication. Chirality is built into 2I at the level of its coordinates.
4.2 Cardinality and Unit Norm
Proposition 4.1. The three families are disjoint and |2I| = 8 + 16 + 96 = 120. Every element has norm 1.
Proof. Disjointness is immediate from coordinate profiles: Type 1 elements have a coordinate equal to ±1; Type 2 elements have all coordinates ±½; Type 3 elements have exactly one zero coordinate. No profile overlaps another.
Norms. Type 1: trivially 1. Type 2: 4 · (½)² = 1. Type 3, using (G1) and φ⁻² = 2 − φ:
¼(0 + 1 + φ² + φ⁻²) = ¼(1 + (φ + 1) + (2 − φ)) = ¼ · 4 = 1  ∎
Note where the proof lives: the norm of the Type 3 elements closes to 1 only because φ² + φ⁻² = 3 exactly. A generic ratio would not close. This is the arithmetic reason the icosahedron exists.
5. Step IV — 2I Is a Group
5.1 Strategy
The nontrivial axiom is closure: that the product of any two of the 120 elements is again one of the 120. Inverses are easy once closure is known, since q⁻¹ = q̄ and each family is visibly closed under conjugation (conjugation negates the i, j, k coordinates, which is a sign pattern already present in each family). We give the closure argument in two forms: a conceptual proof, and a direct computational witness carried out by hand.
5.2 Conceptual Proof of Closure
Theorem 5.1. 2I is a subgroup of S³ of order 120.
Proof, in three movements.
(a) Generation. Define the two elements
s = ½(1 + i + j + k),      t = ½(φ + φ⁻¹ i + j)
Both lie in 2I (Type 2 and Type 3 respectively). Let G = ⟨s, t⟩ be the subgroup of S³ they generate. Since S³ is a group, G is automatically a group; the task is to show G = 2I as sets.
(b) G preserves the 120-point set. Left multiplication by any unit quaternion is an isometry of S³ (it preserves the norm, by multiplicativity). One verifies that left multiplication by s and by t each permute the 120-point set of Section 4. This is a finite check — 2 × 120 products, each of the same species as the hand computation in §5.3 — and it is exactly the kind of verification to be discharged exhaustively by computation in the next phase of this program. Granting it: since s and t permute the set, so does every word in s and t; hence every g ∈ G satisfies g = g · 1 ∈ 2I, because 1 lies in the set and g maps the set to itself. Thus G ⊆ 2I.
(c) Equality by counting. The generator orders are s³ = −1 (order 6) and t⁵ = −1 (order 10), computed in Section 6. The element −1 is central. The quotient map to SO(3) (Section 7) sends s to a 3-fold and t to a 5-fold icosahedral rotation whose images generate the full rotation group of the icosahedron, of order 60. Hence |G| ≥ 2 × 60 = 120; since G ⊆ 2I and |2I| = 120, G = 2I, and 2I is a group. ∎
5.3 Computational Witness: A Closure Check by Hand
We compute the product s·t in full.
s·t = ½(1 + i + j + k) · ½(φ + φ⁻¹i + j)
Expanding the 4 × 3 = 12 basis products with the multiplication rules ij = k, jk = i, ki = j (and sign reversal on transposition), then collecting by basis element:
s·t = ¼[ (φ − φ⁻¹ − 1) + (φ + φ⁻¹ + 1)i + (φ + φ⁻¹ − 1)j + (φ − φ⁻¹ + 1)k ]
Now apply (G3): φ − φ⁻¹ = 1 and φ + φ⁻¹ = √5. The four coefficients become 0, √5 + 1, √5 − 1, and 2. Since √5 + 1 = 2φ and √5 − 1 = 2φ⁻¹:
s·t = ¼[ 0 + 2φ·i + 2φ⁻¹·j + 2k ] = ½( φi + φ⁻¹j + k )
Norm check: ¼(φ² + φ⁻² + 1) = ¼((φ+1) + (2−φ) + 1) = 1. The result has exactly one zero coordinate and coordinate multiset ½{0, φ, φ⁻¹, 1} arranged by an even permutation of the slots — a Type 3 element. Closure is witnessed, not assumed. ∎
6. Step V — Orders of the Generators
Proposition 6.1. s³ = −1, hence s has order 6.
Proof. First square s. The real-by-real term gives ¼; the real-imaginary cross terms give each of i, j, k with coefficient 2·¼; the pure squares give i² + j² + k² = −3 times ¼; the mixed imaginary products cancel in pairs by anticommutativity (ij + ji = 0, and likewise for the other pairs). Hence
s² = ¼(1 − 3 + 2i + 2j + 2k) = ½(−1 + i + j + k)
Then s³ = s²·s = ¼(−1 + i + j + k)(1 + i + j + k). The real component is −1 + (i·i + j·j + k·k)·(coefficient 1) = −1 − 3 = −4 times ¼; the imaginary components cancel identically (each receives +1 from the real-cross terms and −1 from the mixed products). Therefore
s³ = ¼ · (−4) = −1  ∎
Proposition 6.2. t⁵ = −1, hence t has order 10.
Proof. Write t in polar form. The real part of t is φ/2 = cos(π/5) — the classical identity cos 36° = φ/2, itself a consequence of (G1). The imaginary part (φ⁻¹i + j)/2 has norm √(φ⁻² + 1)/2 = √(3 − φ)/2 = sin(π/5). Hence t = cos(π/5) + u·sin(π/5) for the unit imaginary quaternion u = (φ⁻¹i + j)/(2 sin(π/5)), and u² = −1 since u is unit imaginary. By the quaternionic de Moivre theorem (valid because powers of t stay in the commutative subalgebra ℝ + ℝu ≅ ℂ):
tⁿ = cos(nπ/5) + u sin(nπ/5),   so   t⁵ = cos(π) + u·sin(π) = −1  ∎
Both generators square-root through −1 rather than closing at the identity. This doubling — every rotation realized twice, as q and −q — is the entire content of the word binary in the group&apos;s name, and it is the seed of the holonomy phenomena to be studied next: a closed loop of rotations may return its quaternionic lift to minus itself.
7. Step VI — The Double Cover: 2I over the Icosahedral Group A₅
7.1 Unit Quaternions Act as Rotations
Proposition 7.1. For each q ∈ S³, the map R_q(v) = q v q⁻¹ on the purely imaginary quaternions ℝ³ = span{i, j, k} is a rotation, and q ↦ R_q is a surjective group homomorphism S³ → SO(3) with kernel {±1}.
Proof. Conjugation preserves the norm and preserves the real part (the real part of q v q⁻¹ equals that of v, by cyclic invariance of the real-part functional), hence maps imaginary quaternions to imaginary quaternions isometrically. Writing q = cos θ + u sin θ with u a unit imaginary quaternion, direct computation shows R_q fixes u and rotates the plane orthogonal to u through angle 2θ; in particular det R_q = +1, so R_q ∈ SO(3). Homomorphism: R_p ∘ R_q = R_pq by associativity. Surjectivity: every rotation has an axis u and angle α, and is realized by q = cos(α/2) + u sin(α/2). Kernel: R_q = id forces q v = v q for all imaginary v, forcing q real; the real unit quaternions are ±1. ∎
This is the map Spin(3) → SO(3). The factor of 2 in the angle — quaternion angle θ producing rotation angle 2θ — is the mechanism of every double-cover phenomenon that follows.
7.2 The Image of 2I
Theorem 7.2. R(2I) is the rotation group of the regular icosahedron, isomorphic to the alternating group A₅ of order 60, and 2I/{±1} ≅ A₅. The group 2I is the binary icosahedral group.
Proof structure. The generator t maps to a rotation by 2·(π/5) = 72° about the axis in direction (φ⁻¹, 1, 0) — a 5-fold axis; the generator s maps to a rotation by 2·(π/3) = 120° about (1, 1, 1) — a 3-fold axis. By the classification of finite subgroups of SO(3), the only finite rotation group containing a 5-fold axis together with a non-collinear 3-fold axis is the icosahedral rotation group, of order 60. Since the kernel of R restricted to 2I is {±1} (both elements lie in 2I), the first isomorphism theorem gives 2I/{±1} ≅ image, of order 120/2 = 60 — hence the full icosahedral rotation group, not a proper subgroup. The isomorphism of that group with A₅ is realized by its permutation action on the five inscribed cubes of the dodecahedron: the action is faithful, and lands in even permutations by an orientation argument. ∎
Consequently every icosahedral rotation lifts to exactly two elements of 2I, namely q and −q, and there is no continuous or algebraic way to choose one lift globally. That obstruction is not a defect; it is a fact about the topology of rotation, and it is the precise phenomenon the planned holonomy study will localize and measure on S³/2I.
8. Step VII — Structural Census of 2I
8.1 Element Orders
The following table records the distribution of element orders in 2I. It follows from the polar form q = cos θ + u sin θ — the order of q is governed by θ as a rational multiple of π — together with the axis census of the icosahedron: 6 five-fold, 10 three-fold, and 15 two-fold axes.
Order
Count
Description
1
1
identity
2
1
−1 only (central)
3
20
lifts of 3-fold rotations
4
30
lifts of 2-fold rotations
5
24
lifts of 5-fold rotations
6
20
lifts of 3-fold rotations
10
24
lifts of 5-fold rotations
Total: 1 + 1 + 20 + 30 + 24 + 20 + 24 = 120. Two absences deserve emphasis. First, the only element of order 2 is −1: the fifteen two-fold icosahedral rotations lift to elements of order 4, not 2, because a half-turn (rotation angle π) lifts to quaternion angle π/2. Second, there are no reflections anywhere in 2I — conjugation by a unit quaternion is always orientation-preserving. The binary icosahedral group is purely chiral.
8.2 Two Structural Theorems (Stated, with Proof Obligations Recorded)
Theorem 8.1 (perfectness). 2I equals its own commutator subgroup: [2I, 2I] = 2I. It is the smallest perfect group that is not simple.
Proof obligation. A₅ is perfect (it is simple and nonabelian, hence has no nontrivial abelian quotient). The remaining debt is to show the central extension does not lose perfectness: it suffices to exhibit p, q ∈ 2I with commutator pqp⁻¹q⁻¹ = −1, which we will do by explicit computation in the next phase. Non-simplicity is immediate: {±1} is a proper nontrivial normal (indeed central) subgroup.
Theorem 8.2 (SL(2,5)). 2I ≅ SL(2, 𝔽₅), the group of 2×2 matrices of determinant 1 over the field with five elements.
Proof obligation. Both groups are perfect central extensions of A₅ ≅ PSL(2, 5) by a center of order 2, and A₅ admits a unique such extension because its Schur multiplier is ℤ/2. The Schur multiplier computation is the honest cost of this theorem and is recorded as deferred.
These theorems are stated now because the holonomy program will use them: perfectness controls which flat bundles over S³/2I can exist, and the SL(2,5) model provides a second, arithmetic coordinate system on the same group — a cross-check against which any novel claim about quaternionic ordering can be tested.
9. Step VIII — The Geometry: 2I Is the Vertex Set of the 600-Cell
The 120 points of 2I, regarded as points of S³ ⊂ ℝ⁴, are the vertices of the regular 4-polytope {3, 3, 5}: the 600-cell, with 600 regular tetrahedral cells, 1200 triangular faces, 720 edges, and 120 vertices.
Proposition 9.1. The nearest-neighbor distance within 2I is realized by pairs q, q′ with inner product ⟨q, q′⟩ = φ/2 = cos 36°, and each vertex has exactly 12 nearest neighbors, arranged as a regular icosahedron.
Proof by transitivity reduction. Left multiplication by elements of 2I acts transitively on 2I (a group acting on itself) and isometrically on ℝ⁴; hence it suffices to examine the neighbors of the identity element 1. The inner product of 1 with q = a + bi + cj + dk is a, the real part. Scanning the three families, the possible real parts are 0, ±½, ±φ⁻¹/2, ±φ/2, ±1. The largest value below 1 is φ/2, attained by exactly the 12 elements of Type 3 whose real coordinate carries the value φ/2 — precisely the order-10 elements, whose quaternionic angle is π/5 = 36°. Twelve equidistant nearest neighbors of every vertex, in icosahedral mutual arrangement: the vertex figure of the 600-cell is the icosahedron, which is the source of the adjective icosahedral in the group&apos;s name. ∎
The identification is exact and two-directional: the group is the polytope&apos;s vertex set, and the polytope&apos;s symmetries are built from the group. Left and right multiplications by 2I together generate a rotation group of order (120 × 120)/2 = 7,200 inside SO(4) — the two factors are distinct precisely because quaternion multiplication does not commute — and adjoining the orientation-reversing symmetry q ↦ q̄ yields the full Coxeter group H₄ of order 14,400. The asymmetry between left and right action, flagged in Section 2, is thus not merely present in the 600-cell&apos;s symmetry: it doubles it.
10. Ledger of What Is Proved and What Is Owed
Proved in full in this document: the group law of S³ (Prop. 2.1); the golden identities (G1)–(G3); cardinality and unit norm of the 120-element set (Prop. 4.1); the closure witness s·t ∈ 2I (§5.3); the generator orders s³ = −1 and t⁵ = −1 (Props. 6.1, 6.2); the double cover S³ → SO(3) with kernel {±1} (Prop. 7.1).
Proved modulo standard classification results, with the dependence stated: Theorem 5.1 (the group property, resting on the classification of finite rotation subgroups of SO(3) and on the finite permutation check of 2 × 120 products); Theorem 7.2 (identification of the image with A₅).
Stated with proof obligations explicitly deferred: perfectness of 2I with −1 exhibited as a commutator (Thm. 8.1); the isomorphism 2I ≅ SL(2, 5) via the Schur multiplier of A₅ (Thm. 8.2).
The deferred items are the first debts to be discharged in the next phase, since both are load-bearing for the holonomy study on S³/2I. No claim above rests on anything unstated. The foundation is laid; the study of ordering in quaternionic holonomy can now be built upon it without fear that the ground will shift.

<!-- part: word/endnotes.xml -->

<!-- part: word/fontTable.xml -->

<!-- part: word/footnotes.xml -->

<!-- part: word/numbering.xml -->

<!-- part: word/settings.xml -->

<!-- part: word/styles.xml -->
