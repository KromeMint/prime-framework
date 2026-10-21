<!-- DERIVED SIDECAR. Not authoritative; the .docx is.
     source: history/Rosetta-17JUL-Archive/The Seven Books/1 - The Math and Geometry/First Pass/3 - Five_24Cells_Binary_Tetrahedral.docx
     route:  zip
     regenerate: python3 tools/extract_sidecars.py -->

<!-- part: word/comments.xml -->

<!-- part: word/document.xml -->
The Five 24-Cells and the Binary Tetrahedral Group
Part III of the Program: The Subgroup 2T, the 25 Inscribed 24-Cells, and the Second Chirality Theorem
With the Discharge of Part I&apos;s Perfectness Debt
Contents
TOC \h \o &quot;1-2&quot;

1. A Note on Instruments
During verification, the machine test for “is this 24-point set a 24-cell?” initially reported failures on sets that a theorem guarantees are 24-cells (isometric images of one). The referee&apos;s rule applied to itself: when computation contradicts a proof, audit both. The proof was sound; the instrument was not — coordinates were rounded before inner products were taken, and rounded again after, splitting single values into near-duplicates. The corrected test compares against exact targets within tolerance 10⁻⁷. Every result below was obtained with the corrected instrument, and the episode is recorded because a program that hides its instrument failures cannot be trusted on its discoveries. Proof and computation are two witnesses; this chapter, like the last, requires both to agree before any claim is admitted.
2. Step I — The Binary Tetrahedral Group 2T
Definition 2.1. Let 2T ⊂ 2I be the 24 elements of Types 1 and 2 from Part I:
2T = { ±1, ±i, ±j, ±k }  ∪  { ½(±1 ± i ± j ± k) }
Theorem 2.2. 2T is a subgroup of 2I of order 24. It is the binary tetrahedral group: the preimage under the double cover S³ → SO(3) of the rotation group A₄ of the regular tetrahedron. Its elements are the vertices of a regular 24-cell inscribed in the 600-cell.
Proof. Closure: the Type 1 elements form the quaternion group Q₈ (products of ±1, ±i, ±j, ±k stay in the list). A Type 1 times a Type 2 element permutes and signs the four half-coordinates, giving Type 2. A Type 2 times a Type 2: the product ½(1+i+j+k)·½(1+i+j+k) = ½(−1+i+j+k) (Part I, Prop. 6.1) is representative; in general the product of two elements with coordinates ±½ has coordinates in ½ℤ, norm 1, and integer coordinate sum parity forcing membership in Type 1 or Type 2. Machine verification: all 24 × 24 = 576 products land in the set; inverses present; −1 present.
Identification: 2T/{±1} is a group of order 12 inside A₅; the order census of 2T (verified: one element each of orders 1 and 2; eight of order 3; six of order 4; eight of order 6) projects to A₅-elements of orders 1, 2, 3 only — the profile of A₄, the tetrahedral rotation group, and A₄ is the unique subgroup of order 12 in A₅. Geometry: the mutual inner products of the 24 elements take exactly the values {−1, −½, 0, ½, 1}, and each element has exactly 8 neighbors at inner product ½ — the defining vertex data of the regular 24-cell (machine-verified for all 24 vertices). ∎
Remark. The 24-cell is the self-dual anomaly of dimension four — the only regular polytope in any dimension above two with no analogue elsewhere. It appears here not as an addition to the program but as something the 600-cell already contained: the golden Type 3 elements are, in a precise sense, what the 600-cell adds to five copies of this anomaly.
3. Step II — Discharging the Perfectness Debt
Part I owed the exhibition of −1 as a commutator. The debt is discharged inside 2T, by hand, in one line.
Theorem 3.1. [i, j] = i j i⁻¹ j⁻¹ = −1. Consequently 2I is perfect: [2I, 2I] = 2I.
Proof of the identity. i⁻¹ = −i and j⁻¹ = −j (each squares to −1). So [i, j] = i j (−i)(−j) = (ij)(ij) = k·k = −1. ∎
Proof of perfectness. The commutator subgroup [2I, 2I] is normal, and its image under the quotient map π : 2I → A₅ is [A₅, A₅] = A₅ (A₅ is simple and nonabelian, so its commutator subgroup, being a nontrivial normal subgroup, is everything). Thus [2I, 2I] surjects onto A₅, so its order is at least 60, i.e. it is either a complement of order 60 or all of 2I. But −1 ∈ [2I, 2I] by the identity above, and −1 generates the kernel of π; a subgroup containing the kernel and surjecting onto the quotient is the whole group. Hence [2I, 2I] = 2I. Combined with non-simplicity ({±1} is normal), 2I is a perfect group that is not simple, and no smaller such group exists (any perfect group has order at least 60 with A₅ the unique one of order 60, which is simple; the next possible order for a perfect group is 120). Machine verification: exhaustive search confirms [i, j] = −1 is realized, with both entries lying in 2T. Part I&apos;s first debt is paid in full. ∎
It deserves notice where the payment came from: not from the golden elements but from the plain quaternion units. The obstruction −1 — the entire difference between rotation and its double cover — is already a commutator of i and j. The failure of i and j to commute is not approximately −1; it is exactly −1. The holonomy chapter will spend this coin.
4. Step III — The Five 24-Cells
Theorem 4.1. The left cosets of 2T partition the 120 vertices of the 600-cell into five disjoint regular 24-cells. The same holds for the right cosets.
Proof. Lagrange: index [2I : 2T] = 120/24 = 5, so the left cosets g·2T form five disjoint 24-element classes covering 2I. Left multiplication by the unit quaternion g is an isometry of ℝ⁴; an isometric image of the vertex set of a regular 24-cell is the vertex set of a congruent regular 24-cell. The right-coset case is identical, using that right multiplication by a unit quaternion is also an isometry (norm multiplicativity is two-sided). Machine verification: five left cosets, five right cosets, all ten sets pass the exact 24-cell test (inner-product spectrum {±1, ±½, 0}, eight neighbors at ½ per vertex). ∎
Numerically: 5 × 24 = 120, and the compound of five 24-cells is a classical regular compound inside the 600-cell. What is not classical bookkeeping is the question of whether the left and right compounds are the same compound. They are not.
5. Step IV — The Second Chirality Theorem
Before computation, the program registered a prediction based on Part II&apos;s pattern: since A₄ is not normal in A₅, 2T should not be normal in 2I, and the left and right five-fold partitions should differ. The prediction was made, then tested. It held.
Theorem 5.1. 2T is not normal in 2I; it has exactly 5 conjugates and is its own normalizer. The left-coset partition and the right-coset partition into five 24-cells are different partitions, sharing exactly one 24-cell: 2T itself.
Proof. Non-normality: π(2T) = A₄ is not normal in A₅ (A₅ is simple; a proper nontrivial normal subgroup cannot exist), and normality is preserved by the quotient, so 2T is not normal. Normalizer: N(2T) contains 2T and π(N(2T)) normalizes A₄ in A₅; the normalizer of A₄ in A₅ is A₄ itself (index 5 is the smallest faithful action, and A₄ is maximal), so N(2T) = 2T. The number of conjugates is [2I : N(2T)] = 5. Shared cells: a left coset g·2T equals some right coset as a set iff g·2T = 2T·g iff g ∈ N(2T) = 2T, i.e. only the identity coset. Machine verification: exactly 5 distinct conjugates; the two partitions share exactly one cell, confirmed to be 2T. ∎
Compare the two chirality theorems now on record. For the decagon fibration (Part II), the normalizer was twice the subgroup, and 2 of 12 fibers were shared. For the 24-cell compound, the normalizer is the subgroup itself, and 1 of 5 cells is shared — the minimum possible, since the identity coset is always shared. The left–right divergence is not an artifact of one construction; it is governed in every case by a single quantity, |N(H)|/|H|, and for 2T that quantity is as small as it can be. The 24-cell compound is maximally chiral.
6. Step V — The Twenty-Five 24-Cells and the Ten Compounds
Theorem 6.1. The 600-cell contains exactly 25 inscribed 24-cells (those of the form g·C where C ranges over the 5 conjugates of 2T and g over 2I). They admit exactly 10 partitions into five disjoint 24-cells, and every 24-cell lies in exactly 2 of the 10 partitions.
Status of the count. The 25 sets g·(x·2T·x⁻¹) were enumerated by machine and verified pairwise distinct and individually genuine; the ten partitions were found by exhaustive search over all 5-element disjoint subfamilies of the 25, with no partition missed (the search is complete over the enumerated family). What is proved outright: at least 25 inscribed 24-cells exist and admit exactly 10 partitions among themselves, each cell lying in exactly 2. What is recorded as a debt: that no inscribed 24-cell exists outside this family — the classical fact that 25 is the total. The honest status is: complete relative to the constructed family; the absolute completeness proof (every 24-point subset of the 120 with 24-cell geometry arises this way) is deferred to a future exhaustive search over vertex subsets, which is finite and decidable.
The incidence structure of the 10 partitions is that of a 5 × 5 grid: 25 cells arranged so that 5 partitions read the rows and 5 read the columns, every cell lying in exactly one row-partition and one column-partition. The left-coset compound of Theorem 4.1 is one row; the right-coset compound is one column; they meet in the single cell 2T — which is precisely Theorem 5.1 seen inside the grid. The two chiral families of five compounds each are the rows and columns of this grid, and no isometry of the 600-cell exchanges an individual row with an individual column while fixing the grid structure pointwise; exchanging the families requires the orientation-reversing conjugation map q ↦ q̄.
7. Census Table
Structure
Count
Governing algebra
Vertices
120
elements of 2I
Decagon fibers (one chirality)
12
cosets of ⟨t⟩, |N|/|H| = 2
Inscribed 24-cells
25
g·(conjugates of 2T)
Compounds of five 24-cells
10 = 5 + 5
rows and columns of the 5×5 grid
Shared cell, left vs right compound
1 (= 2T)
N(2T) = 2T, maximally chiral
Shared fibers, left vs right decagons
2
N(⟨t⟩) binary dihedral, order 20
8. Ledger of What Is Proved and What Is Owed
Proved in full and machine-verified: 2T is a group of order 24 with the stated order census (576 products checked); 2T is the vertex set of a regular 24-cell (exact spectrum and degree test); [i, j] = −1 by hand and by machine, completing the perfectness of 2I and discharging Part I&apos;s first debt; the five-fold left and right coset partitions into genuine 24-cells; non-normality of 2T with exactly 5 conjugates; the two partitions share exactly the single cell 2T.
Verified by complete search over the constructed family, with the absolute-completeness step recorded as a debt: 25 inscribed 24-cells, 10 compounds, each cell in exactly 2 compounds, grid incidence.
Remaining debts, in order of holonomy relevance: (1) explicit coordinates for the antipodal shared decagon representative w (Part II); (2) the Schur multiplier argument for 2I ≅ SL(2,5) (Part I); (3) absolute completeness of the 25-count (this chapter). Debt (1) is the doorway to the next chapter, where loops in S³/2I acquire group elements and the coin minted here — −1 as the exact failure of i and j to commute — gets spent.

<!-- part: word/endnotes.xml -->

<!-- part: word/fontTable.xml -->

<!-- part: word/footnotes.xml -->

<!-- part: word/numbering.xml -->

<!-- part: word/settings.xml -->

<!-- part: word/styles.xml -->
