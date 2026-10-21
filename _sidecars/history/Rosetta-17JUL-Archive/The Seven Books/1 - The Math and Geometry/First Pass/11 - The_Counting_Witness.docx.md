<!-- DERIVED SIDECAR. Not authoritative; the .docx is.
     source: history/Rosetta-17JUL-Archive/The Seven Books/1 - The Math and Geometry/First Pass/11 - The_Counting_Witness.docx
     route:  zip
     regenerate: python3 tools/extract_sidecars.py -->

<!-- part: word/comments.xml -->

<!-- part: word/document.xml -->
The Counting Witness
Part XI of the Program: The Fingerprint Re-Derived Without Geometry, the Aperiodic Voice of −1, and the Antiperiodicity of the Spin Tower
Two Derivations, One Truth — and Three Errors Confessed on the Way
Contents
TOC \h \o &quot;1-1&quot;

1. The Idea: Handedness from Counting Alone
The classical generating identity Σ_{n≥1} χ_n(g) q^{n−1} = 1/(1 − 2q·cosθ + q²) implies that the cotangent kernel of the defect is an Abel limit of the full spin tower: cot²(θ/2) = 4·[Σ_n χ_n(g)]_{q→1} − 1 for every g ≠ 1. Consequently the entire handedness fingerprint of the Poincaré sphere should be computable with NO geometry whatsoever — no angles, no cotangents — from one question only: how many times does each representation α occur inside the n-dimensional spin representation, for every n? If the counting route and the cotangent route agree, the fingerprint acquires a second, independent witness at the level of DERIVATIONS, not merely of arithmetic. This chapter establishes that agreement, exactly, for all nine entries — after the framework corrected the referee three times.
2. First Correction: the Aperiodic Voice of −1
The plan assumed the spin characters χ_n are periodic in n modulo 60 (twice the Coxeter number) on every nontrivial class, since every rotation angle θ in 2I satisfies 60θ ∈ 2πℤ. The machine reported the assumption FALSE, and the diagnosis names a familiar element: on the class of −1, where θ = π and sinθ = 0, the character degenerates to χ_n(−1) = n·(−1)^{n+1} — linear growth, no period at all. Every other class sings in 60-cycles; −1 alone beats a growing drum. This is the FOURTH distinguished role of the commutator coin in this program: holder of the parity mirror, blind spot of the defect, fixed center of the squaring palindrome, and now the unique aperiodic voice of the spin tower. The repair is exact: the multiplicity deviation c_α(n) = mult(α, χ_n) − n·dim(α)/120 splits as −1&apos;s linear part u(n) = n(−1)^{n+1}ε_α dim(α)/120, whose Abel sum is finite and equals ε_α dim(α)/480, plus a remainder p_α(n) that is genuinely periodic mod 60 with mean zero — both statements machine-verified after the split.
3. The Antiperiodicity Theorem
Theorem 3.1. On every class other than ±1, the spin tower is ANTIperiodic at half its period: χ_{60−n}(g) = −χ_n(g). Consequently the periodic deviations satisfy p_α(60 − n) = −p_α(n) for all nine representations — a perfect antipalindrome, machine-verified across the full period for all α.
Proof. sin((60−n)θ) = sin(60θ)cos(nθ) − cos(60θ)sin(nθ) = −sin(nθ), since 60θ is an exact multiple of 2π on every class off the center, making sin(60θ) = 0 and cos(60θ) = 1. Divide by sinθ. ∎
One consequence was verified as an exact identity: the Abel weight Σ(n−1)p_α(n) equals Σ(n−30)p_α(n) — the weighting self-centers at n = 30, the Coxeter number of E₈. The handedness, read through counting, is measured from the Coxeter number outward.
4. Second Correction, and the Agreement
With the split in place, the counting route produced all four quaternionic-camp entries as EXACT NEGATIVES of the truth — the unmistakable signature of a single sign error, which the referee then located in his own calculus: the L&apos;Hôpital limit of T(q)/(1 − q⁶⁰) carries the denominator&apos;s derivative −60, not +60. One sign, corrected on the record. The third pass:
counting route  =  cotangent route,   exactly, for all nine entries
D₁ = 361/180, D₂ = 92/45, D₂′ = −16/45, D₃ = 23/20, D₃′ = −9/20, D₄ = 16/45, D₄′ = −29/45, D₅ = −11/36, D₆ = −4/5 — each obtained twice, once from the geometry of isoclinic angles and once from pure occurrence-counting in the spin tower, in exact arithmetic, agreeing without residue. The handedness of the Poincaré sphere is now a two-witness fact at the level of its derivation: it can be SEEN (cotangents of screw angles) and it can be COUNTED (multiplicities), and the two testimonies are identical.
5. Third Correction: a Mislabeled Verdict Struck
The run&apos;s final block printed, under the heading ‘the zeros as pure counting identities,’ the sums D_α + D_β for the Gram-orthogonal pairs (2′, 3′) and (5, 6). Those sums are not the Gram pairing B(α, β) and are correctly nonzero; the heading claimed a result the computation did not perform. The label is struck from the record; the numbers beneath it were accurate and prove nothing about the zeros. The honest counting form of the Gram zeros requires the multiplicity analysis of the PRODUCT characters χ_αχ_β — recorded as the designated next step, not claimed. A program that has learned to catch silent branches must equally catch loud labels.
6. Ledger
Proved and doubly verified: the complete counting derivation of the fingerprint, agreeing exactly with the cotangent derivation on all nine entries; the aperiodicity of −1 and the exact split of its linear drumbeat; the antiperiodicity theorem χ_{60−n} = −χ_n off the center, with its nine antipalindromes; the self-centering of the Abel weight at the Coxeter number 30. Corrections on record: the false periodicity lemma (repaired by the split), the L&apos;Hôpital sign (repaired), the mislabeled final block (struck). Debts: the counting form of the Gram zeros via product characters; the standing items. The register is unchanged in convictions but strengthened in foundations: every number in the handedness of Σ now rests on two independent derivations, and the one element that resisted the counting — the only voice that grows instead of cycling — is the same −1 that has marked every deep structure this program has found. The commutator coin is not merely special; it is special in the same way everywhere.

<!-- part: word/endnotes.xml -->

<!-- part: word/fontTable.xml -->

<!-- part: word/footnotes.xml -->

<!-- part: word/numbering.xml -->

<!-- part: word/settings.xml -->

<!-- part: word/styles.xml -->
