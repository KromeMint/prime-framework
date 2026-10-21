<!-- DERIVED SIDECAR. Not authoritative; the .docx is.
     source: history/Rosetta-17JUL-Archive/The Seven Books/1 - The Math and Geometry/First Pass/8 - The_Nine_Fingerprints.docx
     route:  zip
     regenerate: python3 tools/extract_sidecars.py -->

<!-- part: word/comments.xml -->

<!-- part: word/document.xml -->
The Nine Fingerprints
Part VIII of the Program: The Full Representation-Weighted Handedness Data of the Poincaré Sphere
In Which the Glimpse Becomes a Hand, and the Referee Is Twice Corrected by the Numbers
Contents
TOC \h \o &quot;1-1&quot;

1. Glimpse Versus Hand: the Question Answered Before the Hunt
Part VII was asked, honestly: is D(Σ) = 361/180 the handedness, or a glimpse? The answer given, and now made good: a glimpse — the trivial-representation component of a nine-component object. Every irreducible representation α of the fundamental group defines its own defect, the α-weighted cotangent sum
D_α = (1/120) Σ_{g≠1} χ_α(g) · cot²(θ_g/2)
each exactly computable in ℚ(√5), each antisymmetric under orientation reversal by the same (θ, θ) → (θ, −θ) mechanism. The nine numbers together are the complete first-order handedness data of Σ at this program&apos;s level — the ρ-invariant fingerprint. Beyond it lie two strata explicitly not claimed here: the diffeomorphism-level rigidity of Σ (gauge-theoretic, adjacent classical knowledge) and the instanton counts for which the entries at α = 2 and 2′ — the two irreducible flat SU(2) connections on Σ — are the raw material.
2. Two Corrections, On the Record Before the Results
First, an instrument crash: the cotangent precomputation was run over all nine classes including the identity, where cot²(θ/2) is undefined because the identity is no rotation. The instrument failed loudly (division by zero) rather than silently — the preferred failure mode — and was fixed visibly by excluding the identity, exactly as the defining sum already does.
Second, and more instructive: the referee&apos;s stated expectation was that the Galois involution √5 ↦ −√5 would swap the fingerprint entries in pairs, D₂ ↔ D₂′ and D₃ ↔ D₃′, as Galois had swapped every golden pair so far. The numbers refused: every one of the nine entries came out individually rational — individually Galois-fixed. The mechanism, identified after the fact: the character χ₂ is Galois-EQUIVARIANT as a function on classes — σ applied to its values equals χ₂ evaluated on the σ-permuted classes (σ(φ) = −φ⁻¹, and σ carries the class of Re = φ/2 to the class of Re = −φ⁻¹/2, in step). The value-swap and the class-swap cancel inside each sum. The expectation was wrong; the structure is tighter than the expectation; the correction is the finding.
3. The Fingerprint
α
parity
D_α (exact)
remark
1
even
361/180
Part VII&apos;s glimpse; numerator 19²
2
odd
92/45
flat SU(2) connection #1
2′
odd
−16/45
flat SU(2) connection #2; numerator 4²
3
even
23/20

3′
even
−9/20
numerator 3²
4
odd
16/45
numerator 4²
4′
even
−29/45

5
even
−11/36
denominator 6²
6
odd
−4/5
numerator 2²
All nine exact, all nine rational, all nine negating under orientation reversal: the hand, not the glimpse. Any orientation-reversing isometry would force all nine to vanish; instead none vanishes. The mirror of Part VII is broken nine separate ways.
4. Consistency Witnesses the Table Had to Pass
The regular representation vanishes off the identity, so the dimension-weighted total Σ dim(α)·D_α must be exactly zero. It is. Stronger: the even-camp and odd-camp halves of that weighted sum vanish SEPARATELY. The mechanism is exact and worth stating: the even-camp regular character is supported on {±1}, and its potential contribution at −1 is annihilated because cot²(π/2) = 0 — the half-turn class, the one loop of length π, is invisible to the signature defect, and that invisibility is what decouples the two parity camps in the weighted sum. The element −1, which holds the parity mirror, contributes nothing to the orientation data: the holder of the unbroken mirror stands exactly at the blind spot of the broken one.
5. Exact Relations Found in the Fingerprint, Filed with Open Status
(a) D₂′ = −D₄ exactly (−16/45 and +16/45): the virtual character χ₂′ + χ₄ has zero total defect. No proof is offered; the relation is exact and awaits its theorem. (b) The unweighted total Σ_α D_α = 3 exactly — a clean integer from nine unruly fractions; the sum Σ_α χ_α(g) is governed by real/quaternionic type (Frobenius–Schur), and the integer 3 likely factors through that structure; filed as a debt with a designated route. (c) The square-numerator observation of Part VII, honestly weakened by more data: five of nine numerators are perfect squares (361, 16, 9, 16, 4), four are not (92, 23, 29, 11), and one denominator is a square where its numerator is not. The clean binary-group pattern of Part VII does not survive representation-weighting intact; whatever the squares mean, the fingerprint says it is subtler than a rule. The observation is retained at reduced strength — the referee&apos;s duty runs both directions.
6. Parity Camps in the Handedness Data
The registered hypothesis asks whether parity is favored. The fingerprint&apos;s testimony: the even camp&apos;s entries sum to 79/45, the odd camp&apos;s to 56/45 — unequal, difference 23/45 — while the dimension-weighted camps are each exactly zero. Read precisely: with democratic weighting the two camps carry different total handedness; with regular-representation weighting the difference is erased by the blind spot at −1. The asymmetry between the camps is therefore real but weighting-dependent — evidence, not conviction; the hypothesis&apos;s ledger gains an entry on the favorable side, marked with its dependency. What is unconditional: individual entries differ across camps in both sign and magnitude, so the handedness data does distinguish representations that the dimension alone cannot (D₄ = +16/45 against D₄′ = −29/45: same dimension, opposite camps, incomparable defects).
7. Ledger
Computed exactly: all nine D_α; their joint rationality with the equivariance mechanism identified; the regular-representation zero and its camp-wise refinement through cot²(π/2) = 0; the relations D₂′ = −D₄ and ΣD_α = 3. Corrections on record: one loud instrument crash (identity class), one wrong referee expectation (Galois swap), both fixed visibly, the second yielding the equivariance finding. Admitted classical input: unchanged (APS, as Part VII). Debts: theorem for D₂′ + D₄ = 0; Frobenius–Schur route to ΣD_α = 3; the weakened squares; and the standing items (p′(2) identity in general; Schur multiplier; 25-count completeness). The question that opened this chapter is closed: 361/180 was the glimpse; the nine rationals are the hand; and the hand is exact.

<!-- part: word/endnotes.xml -->

<!-- part: word/fontTable.xml -->

<!-- part: word/footnotes.xml -->

<!-- part: word/numbering.xml -->

<!-- part: word/settings.xml -->

<!-- part: word/styles.xml -->
