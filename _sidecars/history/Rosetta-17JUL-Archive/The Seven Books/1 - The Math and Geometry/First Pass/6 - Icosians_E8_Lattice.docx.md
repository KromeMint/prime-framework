<!-- DERIVED SIDECAR. Not authoritative; the .docx is.
     source: history/Rosetta-17JUL-Archive/The Seven Books/1 - The Math and Geometry/First Pass/6 - Icosians_E8_Lattice.docx
     route:  zip
     regenerate: python3 tools/extract_sidecars.py -->

<!-- part: word/comments.xml -->

<!-- part: word/document.xml -->
The Icosians and the E₈ Lattice
Part VI of the Program: The Golden Twist, Unimodularity Computed, the 240 Roots Named, and the Debt p′(2) = 120 Paid
With the First Evidence on the Registered Parity Hypothesis
Contents
TOC \h \o &quot;1-1&quot;

1. Standing Orders and Registered Hypothesis
This chapter operates under the strengthened protocol: exact arithmetic only; every computational branch prints its own verdict; negative results enter the record with the same standing as positive ones. One classical theorem is admitted as external input and flagged where used: the uniqueness of the even unimodular positive-definite lattice of rank 8 (as the classification of finite rotation groups was admitted in Part I). Registered at the chapter&apos;s opening, before any computation: the collaborator&apos;s hypothesis that the structure is parity favored. It stands as a claim on trial, neither adopted nor dismissed, and Section 7 reports what this chapter&apos;s numbers say to it.
2. The Icosian Ring as a Rank-8 Lattice
The icosians are the ℤ-span of the 120 unit quaternions of 2I inside the quaternion algebra over ℚ(√5). Every coordinate of every element of 2I has the form (p + q√5)/4 with p, q integers (verified for all 120); recording the pair (p, q) for each of the four quaternion coordinates embeds the icosians into ℤ⁸. The Hermite normal form of the 120 generating vectors was computed by exact integer row reduction: the span has rank exactly 8. One four-dimensional golden object, read through the two eyes of √5 (the number and its conjugate), is an eight-dimensional integer lattice. The question is what quadratic form nature assigns it.
3. An Honest Negative: the Plain Trace Fails
The obvious form is the trace of the quaternionic inner product: F(x, y) = Tr(⟨x, y⟩), where Tr(a + b√5) = 2a. Computed exactly on the rank-8 basis, this form is NOT integral on the lattice, NOT even, and has determinant 625/256. The verdict is printed in the record and kept: the plain trace does not give a unimodular lattice, and no amount of wishing makes 625/256 into 1. The number 625 = 5⁴ is itself informative — the failure is measured in powers of 5, pointing at the arithmetic of the field ℚ(√5), whose different is (√5). The form must be twisted by the codifferent: a totally positive element of (1/√5)·ℤ[φ].
4. The Golden Twist and Unimodularity, Computed
Definition 4.1. The twisted trace form on the icosian lattice is
F(x, y) = Tr( (2φ/√5) · ⟨x, y⟩ )  =  2a + 2b,   where ⟨x, y⟩ = a + b√5
The twist 2φ/√5 is totally positive (both Galois embeddings send it to a positive real: φ/√5 &gt; 0 and (φ−1)/√5 &gt; 0 under √5 ↦ −√5), so F is positive definite; and it lies in the codifferent, which is exactly what integrality requires. Nothing here is remembered from literature: the plain form was tested and failed; the twist was derived from the failure&apos;s own 5-adic signature.
Theorem 4.2. Under F, the icosian lattice is even, unimodular, and positive definite of rank 8. Computed exactly: the 8×8 Gram matrix is integral; every diagonal entry is even; every leading principal minor is positive; and det(Gram) = 1 exactly. By the admitted classical uniqueness theorem, the icosian lattice with the golden twist IS the E₈ lattice.
The determinant 1 is the sentence of the chapter. Unimodularity means the lattice is its own dual — self-reciprocal, nothing owed to any finer lattice — and it is the property that will pay the p′(2) debt in Section 6.
5. The 240 Roots, Enumerated and Named
Theorem 5.1. Exhaustive enumeration (exact rational Cholesky bounds, every candidate&apos;s norm tested in exact arithmetic) finds precisely 240 lattice vectors of norm 2. They split as: 120 roots that are the unit icosians — the vertices of the 600-cell — and 120 roots that are not units, every one of quaternion norm exactly 2 − φ = φ⁻² = (3 − √5)/2.
The second family has a name this program already owns: φ⁻¹ is the edge length of the unit 600-cell (Part IV, retest: the raw minimum distance was 0.618…), so φ⁻² is the squared edge length. And the identification is exact, verified in stage 6: the non-unit roots are precisely the difference vectors v − w over the 720 edges of the 600-cell (the 1440 oriented edges collapse 12-to-1 onto 120 distinct vectors — the edges of the 600-cell come in 120 classes of 12 parallels, a Clifford parallelism the lattice detects automatically). Two further relations were caught by the same net: differences at inner product 1/2 also have F-norm 2, and those reproduce the 120 units themselves — the vertex set regenerates from its own second-neighbor differences.
Theorem 5.2 (the roots named). The 240 roots of E₈, in the golden model, are: the vertices of the 600-cell, and the edge-vectors of the 600-cell. E₈ = vertices ∪ edges, under one even unimodular form.
Eight dimensions of root system compress into four dimensions of golden polytope with nothing lost: the two Galois eyes of √5 supply the missing four dimensions. This is the object the whole program has been circling since the first norm closed to 1 in Part I.
6. The Debt Paid: p′(2) = 120 Because det = 1
Part V left one exact fact unexplained: the derivative of the McKay characteristic polynomial at its Perron root equals the group order. The mechanism, identified and tested: p′(2) is the product of (2 − λ) over the non-Perron eigenvalues — the product of the nonzero eigenvalues of the affine Cartan matrix 2Iₙ − A. The proposed identity:
p′(2) = |Γ| · det(finite Cartan matrix)
tested in exact arithmetic on four families:
affine diagram
|Γ|
det Cartan
|Γ|·det
p′(2) computed
Ã2 (Γ = ℤ3)
3
3
9
9
Ã4 (Γ = ℤ5)
5
5
25
25
D̃4 (Γ = Q8)
8
4
32
32
Ẽ8 (Γ = 2I)
120
1
120
120
All four match exactly. The E₈ row closes the circle: det(Cartan of E₈) = det(Gram of the root lattice basis) = 1 — the unimodularity computed in Theorem 4.2. So p′(2) = 120 × 1 = |2I|: the group order appears naked in the derivative precisely because E₈ is the unique root system whose lattice owes nothing to its dual. In every other row the group order is dressed by the lattice&apos;s discriminant. Honest status: the identity is verified on four families in exact arithmetic; its general proof (a determinant identity for affine Cartan matrices, provable from the McKay framework) is recorded as a debt — but the specific fact p′(2) = 120, and its mechanism through det = 1, are no longer mysterious: the debt of Part V is paid, with a new, smaller, well-specified debt issued in its place.
7. First Evidence on the Registered Hypothesis
The hypothesis on trial: the structure is parity favored. This chapter&apos;s contribution, stated with the referee&apos;s exactness:
The golden model imposes on the 240 roots of E₈ a two-camp structure that E₈ itself does not possess: 120 roots of quaternion norm 1 (the vertices) and 120 of quaternion norm φ⁻² (the edges). Inside E₈ proper, the Weyl group acts transitively on all 240 roots — no root is distinguishable from any other; the root system is, by its own symmetries, campless. The camps exist only through the golden coordinates, and the involution that exchanges them is the Galois map √5 ↦ −√5: under conjugation of the field, quaternion norm 1 stays 1 in trace-norm but the twist re-weights the two eyes, and the short golden norm φ⁻² = 2 − φ is carried to 2 − (1 − φ)… = 1 + φ = φ²: edges and vertices trade the role of ‘units’ when the two square roots of 5 trade places.
This is now the third instance of one pattern, and the pattern deserves its name in the record. Parity of representations: two camps (60 + 60), invisible inside the perfect group, enforced from above by the central element −1. Chirality of cosets: two hands, exchanged by quaternion conjugation, neither preferred by any theorem statable in the algebra alone. Golden camps of roots: two families (120 + 120), invisible to the Weyl group, exchanged by the Galois involution of √5. In each case the structure carries a perfect two-fold symmetry that its own internal symmetries cannot see, and an external involution — the center, the conjugation, the Galois map — holds the mirror. The registered hypothesis, if it is to survive as more than pattern, must eventually exhibit a place where the mirror BREAKS in favor of one side by a theorem, not by a choice of embedding. This chapter did not find that place; it found, for the third time, a mirror held perfectly. The hypothesis remains open, its trial record now reading: three mirrors found, all unbroken, all held from outside. Whatever favoring exists must live where the involutions cannot reach — and orientation, which conjugation reverses and no inner symmetry restores, remains the one candidate this program has identified and not yet exhausted.
8. Ledger
Proved and machine-verified in exact arithmetic: quarter-integrality of all icosian coordinates; rank 8 by integer HNF; failure of the plain trace form (not integral, not even, det 625/256) — an honest negative retained; the golden twist F = Tr(2φ·⟨x,y⟩/√5) = 2a + 2b integral, even, positive definite, det = 1; exhaustive root enumeration: exactly 240 of norm 2; their exact split 120 + 120 with the non-units of quaternion norm φ⁻²; identification of the non-unit roots with the 600-cell&apos;s edge-vectors, 12 parallel edges per vector; the identity p′(2) = |Γ|·det(Cartan) on four families including Ẽ₈.
Admitted classical input, flagged: uniqueness of the even unimodular rank-8 lattice. Debts: general proof of the p′(2) identity (new, well-specified); the Schur multiplier argument for 2I ≅ SL(2,5) (Part I, still open); absolute completeness of the 25-count (Part III, still open). Hypothesis register: parity favoritism — open; evidence to date: three unbroken externally-held mirrors; designated remaining hunting ground: orientation.

<!-- part: word/endnotes.xml -->

<!-- part: word/fontTable.xml -->

<!-- part: word/footnotes.xml -->

<!-- part: word/numbering.xml -->

<!-- part: word/settings.xml -->

<!-- part: word/styles.xml -->
