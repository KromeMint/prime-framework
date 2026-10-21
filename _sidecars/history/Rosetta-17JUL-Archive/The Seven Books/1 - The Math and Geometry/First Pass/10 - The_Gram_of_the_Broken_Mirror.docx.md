<!-- DERIVED SIDECAR. Not authoritative; the .docx is.
     source: history/Rosetta-17JUL-Archive/The Seven Books/1 - The Math and Geometry/First Pass/10 - The_Gram_of_the_Broken_Mirror.docx
     route:  zip
     regenerate: python3 tools/extract_sidecars.py -->

<!-- part: word/comments.xml -->

<!-- part: word/document.xml -->
The Gram of the Broken Mirror
Part X of the Program: The Full Defect Pairing of the Representation Ring, Its Kernel Named, Its Selection Rule, and the Harmonic Node
Contents
TOC \h \o &quot;1-1&quot;

1. The Object, Derived Before Computed
Define on the representation ring the defect pairing B(α, β) = (1/120) Σ_{g≠1} χ_α(g)χ_β(g)·cot²(θ_g/2) — the handedness of Σ read against every pair of representations at once. Two facts were derived from the framework before any entry was computed. First, the defect vector D of Part VIII is nothing other than the character expansion of the cotangent class function itself: the fingerprint IS the function, written in the group&apos;s own alphabet. Second, that function vanishes at exactly two classes — the identity (no rotation) and −1 (cot²(π/2) = 0) — so B, being the Gram of a function supported on the remaining seven classes, must have rank at most 7, with kernel containing the two class functions concentrated at the blind spots: expanded in characters, these are precisely the dimension vector (regular representation) and the parity-twisted dimension vector. Prediction: rank 7, kernel exactly two-dimensional, spanned by (dim_α) and (ε_α dim_α).
2. The Gram, Exact

1
2
2′
3
3′
4
4′
5
6
1
361/180
92/45
−16/45
23/20
−9/20
16/45
−29/45
−11/36
−4/5
2
92/45
142/45
−29/45
12/5
−4/5
38/45
−52/45
−4/9
−7/5
2′
−16/45
−29/45
14/9
−4/5
0
−34/45
56/45
−4/9
1/5
3
23/20
12/5
−4/5
57/20
−19/20
8/5
−7/5
−1/4
−8/5
3′
−9/20
−4/5
0
−19/20
5/4
−4/5
1/5
−1/4
4/5
4
16/45
38/45
−34/45
8/5
−4/5
79/45
−56/45
4/9
−6/5
4′
−29/45
−52/45
56/45
−7/5
1/5
−56/45
79/45
−5/9
4/5
5
−11/36
−4/9
−4/9
−1/4
−1/4
4/9
−5/9
29/36
0
6
−4/5
−7/5
1/5
−8/5
4/5
−6/5
4/5
0
6/5
All 81 entries rational (the Galois-equivariance of Part VIII operating entrywise). Symmetric, as the definition demands. And the predictions of Section 1, verified in exact arithmetic: B·(dim) = 0 in all nine coordinates; B·(ε·dim) = 0 in all nine; rank exactly 7 by exact Gaussian elimination. The degeneracy of the broken mirror&apos;s pairing is COMPLETELY accounted for by the two blind spots, and the two blind directions are the regular representation and its parity twist — the identity and the element −1, wearing representation-ring clothing. Nothing else is invisible to the handedness; everything else pairs.
3. The Parity Selection Rule
Theorem 3.1. Split the cotangent function under the central symmetry g ↦ −g (which sends θ to π − θ, folding the class list about the half-turns): cot²(θ/2) = K_even + K_odd with K_odd(g) = 2cosθ/sin²θ (verified exactly on every class pair). Then: same-parity pairs (real×real or quaternionic×quaternionic) pair through K_even ONLY, and cross-parity pairs (real×quaternionic) through K_odd ONLY — the complementary part contributes exactly zero in every tested case, and must, since χ_αχ_β(−g) = ε_αε_β·χ_αχ_β(g).
So the broken mirror&apos;s pairing respects the ℝ/ℍ camp structure with a physicist&apos;s selection rule: within a number system, representations exchange handedness through the even channel; between the two number systems, only through the odd channel 2cosθ/sin²θ. The two deepest structures of the program — the parity camps of Part IX and the orientation defect of Part VII — are not merely coexistent; they factor each other.
4. The Two Zeros, and the Harmonic Node
Exactly two pairs are defect-orthogonal: (2′, 3′) — the relation hunted since Part VIII — and a second the framework volunteered unasked: (5, 6). Both are cross-parity pairs, hence both are exact vanishing statements about the odd channel: Σ sizes·χχ·(2cosθ/sin²θ) = 0. And both acquire geometric form through McKay: the spin rows of B are neighbor-sums over the E₈ diagram — (A·D)_α = B(2, α) and (A′·D)_α = B(2′, α), verified entrywise. Consequently:
Theorem 4.1 (the harmonic node). Regard the defect fingerprint D as a function on the nine nodes of the E₈ diagram built from the PRIMED spin representation 2′. Then the sum of D over the neighbors of node 3′ is exactly zero: D is harmonic at 3′. On the diagram built from the unprimed 2, D is harmonic nowhere — all nine neighbor-sums are nonzero.
The asymmetry between the two E₈ diagrams is real and demands the usual honest classification. D is built from the σ₁-embedding&apos;s angles; the primed diagram is the σ₂-shadow; the harmonic node appears exactly where the two embeddings cross. Under the global Galois swap, D trades places with its primed counterpart and the diagrams trade places with each other, carrying the statement to ‘D′ is harmonic at node 3 of the unprimed diagram.’ Mirror-paired, therefore — not favored: the fourth entry in the register of held mirrors, and a striking one: the handedness of the Poincaré sphere, laid out on E₈, satisfies a discrete Laplace equation at precisely one node, and that node is chosen by the crossing of the two square roots of five.
The (5, 6) zero has no McKay reading of the same kind (neither 5 nor 6 is a spin node) and stands as the sharper open item: the largest real representation and the largest quaternionic representation exchange no handedness at all. Debt recorded, route open.
5. Instruments and Ledger
One crash this chapter, loud and disclosed: the fold g ↦ −g touched the identity class, whose weight was unset; the fix — declaring it zero — is not a convenience but the mathematically forced statement, since the identity is excluded from every defect sum exactly as −1 is annihilated by cot²(π/2) = 0: the fold&apos;s two fixed points both carry weight zero, which is Section 1&apos;s kernel theorem seen from the other side.
Proved and verified exactly: the full 9×9 Gram, rational and symmetric; rank 7 with kernel = span{dim, ε·dim}, the degeneracy completely named; the parity selection rule with K_odd = 2cosθ/sin²θ; the spin rows as McKay neighbor-sums; harmonicity of D at node 3′ of the primed diagram and nowhere on the unprimed; the second orthogonality (5, 6). Debts: why the odd channel annihilates exactly these two pairs; the standing items. The hypothesis register is unchanged by this chapter — no new conviction, one new held mirror — and the program&apos;s map is now: two broken-mirror invariants (D and the square-root defect 23/45), four held mirrors (parity, chirality, Galois, and now the harmonic-node pairing), one selection rule binding the broken to the held, and a pairing whose only blindness is the identity and the commutator coin.

<!-- part: word/endnotes.xml -->

<!-- part: word/fontTable.xml -->

<!-- part: word/footnotes.xml -->

<!-- part: word/numbering.xml -->

<!-- part: word/settings.xml -->

<!-- part: word/styles.xml -->
