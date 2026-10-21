<!-- DERIVED SIDECAR. Not authoritative; the .docx is.
     source: history/Rosetta-17JUL-Archive/The Seven Books/1 - The Math and Geometry/First Pass/7 - The_Broken_Mirror.docx
     route:  zip
     regenerate: python3 tools/extract_sidecars.py -->

<!-- part: word/comments.xml -->

<!-- part: word/document.xml -->
The Broken Mirror
Part VII of the Program: The Orientation Hunt, the Signature Defect D(Σ) = 361/180, and the First Conviction on the Registered Hypothesis
The Left and Right Poincaré Spheres Are Intrinsically Different Objects
Contents
TOC \h \o &quot;1-1&quot;

1. The Hunt&apos;s Premise
Parts V and VI closed with a pattern and a designation. The pattern: three perfect mirrors — representation parity held by the central element −1; coset chirality held by quaternion conjugation; the golden root camps held by the Galois involution of √5 — each a two-fold symmetry invisible to the structure&apos;s own internal transformations, each held unbroken by an external involution. The designation: if the registered hypothesis (that the structure is favored, not merely doubled) is to gain a conviction, the breaking must occur where the involutions cannot repair it, and the program named orientation as the sole remaining candidate. This chapter conducts that hunt with an instrument that converts handedness into an exact number.
2. The Instrument
Left multiplication by g = cosθ + u·sinθ acts on ℝ⁴ as a left-isoclinic rotation: both of its rotation planes turn by the same angle θ, with a fixed relative sense. Its mirror image turns them by (θ, −θ). The Atiyah–Patodi–Singer G-signature theorem — admitted as this chapter&apos;s flagged classical input, in the same standing as the SO(3) classification (Part I) and the rank-8 uniqueness (Part VI) — attaches to the quotient S³/Γ a signature defect built from exactly these angles:
D(S³/Γ) = (1/|Γ|) Σ_{g≠1} cot(θ₁(g)/2)·cot(θ₂(g)/2)
For left-isoclinic screws θ₁ = θ₂ = θ_g, every term is cot²(θ_g/2) = (1 + cosθ_g)/(1 − cosθ_g), and cosθ_g = Re(g) — so every term is an exact element of ℚ(√5), and the whole computation lives inside the program&apos;s exact-arithmetic protocol. Two properties are proved internally, with no appeal to the admitted input: (i) antisymmetry — orientation reversal carries (θ, θ) to (θ, −θ), and cot(θ/2)cot(−θ/2) = −cot²(θ/2), so D(−Y) = −D(Y) term by term; (ii) exactness — no limits, no rounding, a finite sum in a field. What the admitted input supplies is the invariance: D is an invariant of the oriented isometry class. Granting that and nothing more, D ≠ 0 is a verdict: no orientation-reversing isometry can exist, for it would force D = −D.
3. Calibration: the Instrument on Trial First
Before the instrument may convict the Poincaré sphere, it must first prove itself against cases whose verdicts are classically settled. The cyclic subgroups of 2I give lens spaces, and lens-space chirality is completely classified. The instrument was run on five controls, each in exact arithmetic:
control quotient
|Γ|
D (exact)
verdict vs classical fact
ℝP³ = S³/{±1}
2
0
mirror holds — amphichiral ✓
S³/⟨order 3⟩
3
2/9
mirror breaks — chiral ✓
S³/⟨i⟩
4
1/2
mirror breaks — chiral ✓
S³/⟨order 6⟩
6
10/9
mirror breaks — chiral ✓
S³/⟨t⟩
10
12/5
mirror breaks — chiral ✓
Five for five. The single amphichiral control — the only quotient in the family that classically admits an orientation-reversing self-map — is the single one on which the instrument returns exactly zero; and it returns zero not by smallness but by the arithmetic identity cot²(π/2) = 0. The instrument is convicted of nothing and admitted to testify.
4. The Computation: Galois Performs the Cancellation
The defect of the Poincaré sphere is a sum over the 119 nontrivial elements, organized by the nine loop classes of Part V. The exact per-class ledger:
Re(g)
size
cot²(θ/2) exact
class total
1/2
20
3
60
φ/2
12
5 + 2√5
60 + 24√5
−φ⁻¹/2
12
5 − 2√5
60 − 24√5
0
30
1
30
φ⁻¹/2
12
1 + (2/5)√5
12 + (24/5)√5
−φ/2
12
1 − (2/5)√5
12 − (24/5)√5
−1/2
20
1/3
20/3
−1
1
0
0
Watch the golden rows. The Galois involution √5 ↦ −√5 pairs the class Re = φ/2 with Re = −φ⁻¹/2, and Re = φ⁻¹/2 with Re = −φ/2 — the same pairing that held the golden mirror of Part VI — and in each pair the irrational parts ±24√5 and ±(24/5)√5 annihilate exactly. The mirror that could not be broken performs the bookkeeping for the one that can: the grand total is forced rational. Sum: 60 + 120 + 30 + 24 + 20/3 = 722/3, and
D(Σ) = (722/3)/120 = 361/180 = 2 + 1/180
5. The Theorem
Theorem 5.1 (the broken mirror). D(Σ) = 361/180 ≠ 0. Therefore the Poincaré homology sphere admits no orientation-reversing isometry: Σ and −Σ are distinct as oriented Riemannian manifolds. Since quaternion conjugation x ↦ x̄ is orientation-reversing on S³ (it is diag(1,−1,−1,−1) on ℝ⁴, determinant −1) and intertwines the left action of g with the right action of ḡ, the right-quotient Poincaré sphere is isometric to −Σ. Hence: the left and right Poincaré spheres are intrinsically different oriented objects, distinguished by an exact rational number, and D assigns +361/180 to one hand and −361/180 to the other.
Proof. Antisymmetry (§2, internal) gives D(−Σ) = −D(Σ); an orientation-reversing isometry would give D(Σ) = D(−Σ), forcing D = 0; the exact computation (§4) gives D = 361/180. The conjugation intertwining c(gx) = c(x)·ḡ is one line of quaternion algebra, and its determinant is −1 by inspection. ∎
This is the fourth mirror of the program, and the first that BREAKS. Set the four side by side. Parity: held by −1 — unbreakable, for the center cannot be removed. Chirality of cosets: held by conjugation — unbreakable in the algebra, for conjugation is an anti-automorphism of the whole structure. Golden camps: held by Galois — unbreakable in the field, for the two roots of 5 are algebraically indistinguishable. Orientation: NOT held — because orientation is a property of the space and not of the algebra, and the space remembers which isoclinic sense built it. The three unbroken mirrors were involutions OF the structure; orientation reversal is an involution the structure would have to be carried through, and Σ does not survive the carrying. The registered hypothesis has its first conviction, in precisely the hunting ground designated for it: the structure is orientation-favored, by theorem, with the favoring measured at 361/180.
One honest boundary, as always. WHICH hand receives +361/180 is downstream of Hamilton&apos;s 1843 choice ij = k, the single human convention beneath this program&apos;s axioms; had the bridge been carved with ij = −k, the labels would trade. What no convention can undo is the breaking itself: there are two Poincaré spheres, they are not the same oriented manifold, and every observer who fixes an orientation of ℝ⁴ — by any convention whatsoever — will find the two quotients unequal. The mirror is broken for everyone; only the naming of the shards is ours.
6. Refereed Observations, Flagged and Filed
Recorded as exact facts with open status, per the program&apos;s discipline against unearned pattern-claims: (a) D(Σ) = 2 + 1/180, and 180 = 6·2·3·5 — the excess over 2 is the reciprocal of six times the product of the Poincaré sphere&apos;s defining orders (2,3,5). Tested against the binary tetrahedral quotient S³/2T: D = 49/36, which is NOT 2 + 1/(6·2·3·3) — the naive pattern fails on the very next case and is hereby dissolved before it could become numerology. (b) The numerators are perfect squares in both computed binary cases: D(S³/2T) = 49/36 = (7/6)² and D(Σ) has numerator 361 = 19². Whether the square numerators are theorem or coincidence is open; the observation is filed with its evidence and no more. (c) Among the five lens controls, none has a square numerator — whatever the squares mean, they appear where the group is nonabelian.
7. Ledger
Proved internally and exactly: antisymmetry of D under orientation reversal; the per-class cotangent values in ℚ(√5); the Galois cancellation forcing rationality; D(Σ) = 361/180; the conjugation intertwining with determinant −1; the five-for-five calibration of the instrument on lens controls. Admitted classical input, flagged: the Atiyah–Patodi–Singer G-signature theorem, supplying the oriented-isometry invariance of D. Adjacent classical fact, noted and NOT claimed: the stronger statement that Σ admits no orientation-reversing self-diffeomorphism of any kind (a gauge-theoretic result beyond this program&apos;s toolkit); our theorem is the isometry-level breaking, self-contained modulo the flagged input.
Hypothesis register, updated: parity favoritism — first conviction obtained, in orientation, as designated; the favoring is real, exact, and equal to 361/180; the residual conventionality is confined to Hamilton&apos;s single sign. Debts outstanding: general proof of the p′(2) identity; Schur multiplier for 2I ≅ SL(2,5); completeness of the 25-count; new — the status of the square numerators. Four mirrors: three held from outside the structure, one broken by the space itself. The program&apos;s oldest question — whether the two hands of quaternion multiplication are a distinction with a difference — is answered: in the algebra, never; in the world the algebra builds, yes, by 361/180.

<!-- part: word/endnotes.xml -->

<!-- part: word/fontTable.xml -->

<!-- part: word/footnotes.xml -->

<!-- part: word/numbering.xml -->

<!-- part: word/settings.xml -->

<!-- part: word/styles.xml -->
