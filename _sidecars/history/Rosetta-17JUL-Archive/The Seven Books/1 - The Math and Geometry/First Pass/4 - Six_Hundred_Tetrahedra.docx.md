<!-- DERIVED SIDECAR. Not authoritative; the .docx is.
     source: history/Rosetta-17JUL-Archive/The Seven Books/1 - The Math and Geometry/First Pass/4 - Six_Hundred_Tetrahedra.docx
     route:  zip
     regenerate: python3 tools/extract_sidecars.py -->

<!-- part: word/comments.xml -->

<!-- part: word/document.xml -->
The Six Hundred Tetrahedra
Part IV of the Program: The Cells of the 600-Cell, Their Transversality to the 24-Cell Compounds, and Their Two Five-Colorings
In Which a Question Is Answered in the Negative and a Surprise Is Dissolved
Contents
TOC \h \o &quot;1-1&quot;

1. The Question, and the Answer Stated First
The question posed to this chapter: are the tetrahedral cells of the 600-cell an artifact of the 24-cell decomposition? The answer, proved below, is an emphatic no — and the truth is the exact opposite of an artifact. Not one edge of the 600-cell, and therefore not one face and not one tetrahedron, lies inside any 24-cell of either compound. The tetrahedra are perfectly transversal: every tetrahedron takes its four vertices from four different 24-cells of the five, on the left and on the right simultaneously. The tetrahedra do not belong to the 24-cells; they are what stitches the five 24-cells together. Remove the golden Type 3 elements and the five 24-cells fall apart into disconnected pieces with no tetrahedra at all — the edge length φ/2 does not exist inside a 24-cell.
2. Enumeration of the Cells, with the Full Face Census
Theorem 2.1. The graph on the 120 vertices whose edges are the pairs at inner product φ/2 has exactly 720 edges, 1200 triangles, and 600 tetrahedra (4-cliques); every vertex lies in 12 edges, and every vertex lies in exactly 20 tetrahedra; every triangle lies in exactly 2 tetrahedra. All six pairwise inner products within each 4-clique equal φ/2, so each is a regular tetrahedron of the 600-cell&apos;s edge length.
Method and status. The enumeration is exhaustive machine computation over all vertex pairs, triples, and 4-cliques — a complete, finite search with nothing sampled. The counts 120, 720, 1200, 600 satisfy the Euler relation for a 3-sphere: 120 − 720 + 1200 − 600 = 0, an independent cross-check the data had no obligation to pass unless correct. The vertex count of 20 tetrahedra per vertex matches the 20 faces of the icosahedral vertex figure (Part I, Prop. 9.1): the tetrahedra around a vertex correspond to the triangular faces of the icosahedron formed by its 12 neighbors. The face-to-cell incidence of exactly 2 confirms that the 4-cliques tile the 3-sphere as a closed cell complex — these are genuinely the 600 cells of the polytope, not merely 600 combinatorial cliques. ∎
3. The Transversality Theorem
Theorem 3.1. No edge of the 600-cell joins two vertices of the same 24-cell, in either the left compound or the right compound. Consequently every tetrahedral cell has its four vertices in four distinct 24-cells of the left compound, and simultaneously in four distinct 24-cells of the right compound.
Proof. The possible inner products between distinct vertices within a single 24-cell are exactly {−1, −½, 0, ½} (Part III, Theorem 2.2, machine-verified spectrum). The edges of the 600-cell are the vertex pairs at inner product φ/2 ≈ 0.809 (Part I, Prop. 9.1). Since φ/2 is irrational and the internal spectrum is rational, φ/2 does not occur within any 24-cell — the two sets of numbers are disjoint, and this single arithmetic fact is the entire proof. An edge must therefore join different 24-cells; a tetrahedron has 6 edges among 4 vertices, so no two of its vertices share a cell, forcing 4 distinct cells out of 5. The argument never referenced left or right and so holds for both compounds at once. Machine verification: internal edge count 0 for both compounds; all 600 tetrahedra touch exactly 4 distinct cells, both sides. ∎
The philosophical content is worth one plain sentence: the rational world of the 24-cells ({±1, ±½, 0}) and the golden world of the 600-cell&apos;s edges (φ/2) are arithmetically disjoint, and the tetrahedra live entirely in the golden world. The 600-cell is not five 24-cells plus decoration; it is five 24-cells plus the irrational glue that is everything the tetrahedra are made of.
4. The Two Five-Colorings
Theorem 4.1. Each tetrahedron, touching 4 of the 5 left 24-cells, determines the one left cell it misses; this assigns to the 600 tetrahedra a left color in {1, …, 5}, and each color class contains exactly 120 tetrahedra. The same construction on the right compound gives a right coloring, likewise uniform at 120 per class.
Proof of uniformity. Left multiplication by any g ∈ 2I is a symmetry of the 600-cell permuting the tetrahedra, and it permutes the left 24-cells transitively (it sends the coset h·2T to (gh)·2T, and 2I acts transitively on its own cosets). A group action that permutes the color classes transitively forces them to have equal size: 600/5 = 120. Machine verification: both distributions are exactly [120, 120, 120, 120, 120]. ∎
5. A Surprise Interrogated and Dissolved
The joint label (left color, right color) could a priori take 25 values. The machine reported 17 occupied classes with sizes 120 (once) and 30 (sixteen times). Before recording this as structure, the program interrogated it — and it dissolved into one triviality plus one uniformity, as follows.
The class of 120 is the pair (2T, 2T): a tetrahedron misses the left cell 2T if and only if it misses the right cell 2T, because 2T is the same set of 24 vertices in both compounds (it is the one shared cell, Part III Theorem 5.1) — missing it on one side is literally the same event as missing it on the other. This also forces the eight impossible pairs (2T paired with anything else): zero tetrahedra, necessarily. So exactly 120 tetrahedra are disjoint from 2T — a count with independent meaning: 480 = 600 − 120 tetrahedra touch 2T, and 480 = 24 × 20 is precisely (vertices of 2T) × (tetrahedra per vertex), confirming that no tetrahedron touches 2T in two vertices, which is Theorem 3.1 again from the other side.
Among those remaining 480, the joint label spreads perfectly uniformly: 30 tetrahedra over each of the 4 × 4 = 16 remaining pairs, diagonal included. There is no correlation between left color and right color beyond the forced agreement at 2T. The number 17 = 1 + 16 is therefore not a signal; it is the trivial constraint plus maximal indifference, and the referee records it as dissolved so that no one — including the authors — is tempted to build on it later. A surprise honestly interrogated and found empty is worth as much to this program as one found full: it calibrates the instrument of suspicion.
6. How the Group Moves the Tetrahedra
Theorem 6.1. Left multiplication by 2I acts freely on the 600 tetrahedra, partitioning them into exactly 5 orbits of 120. The two-sided action (g, h) : q ↦ g q h of 2I × 2I is transitive on all 600, with stabilizer of order 24 in the acting group of order 14,400 — projectively, a stabilizer of order 12 in SO(4), which is the rotation group A₄ of the tetrahedron being stabilized.
Proof and verification. Freeness: if g·T = T for a tetrahedron T, then g permutes T&apos;s four vertices; but left multiplication is free on vertices (g·v = v forces g = 1 since vertices are group elements), so a nontrivial g acts on T without fixed vertices — possible only if g has order 2, 3, or 4 matching a vertex-free tetrahedral permutation, and the orbit computation shows no such coincidence occurs: the orbit of every tetrahedron has full size 120 (machine-verified; 5 orbits found, exhaustively). Transitivity of the two-sided action was verified directly: the orbit of a single tetrahedron under all 14,400 pairs reaches all 600 cells. The stabilizer order 14,400/600 = 24, containing the kernel pair ±(1,1), gives 12 effective rotations — exactly |A₄|, the full rotation group of a regular tetrahedron, meaning the 600-cell&apos;s symmetries realize every rotation of each individual cell. Nothing is left over and nothing is missing. ∎
Note the asymmetry ledger for this chapter: one-sided multiplication cannot even reach all the tetrahedra (5 orbits); it takes both hands — left and right together — to move any cell to any other. The tetrahedra are the first objects in this program that neither chirality can traverse alone.
7. A Second Note on Instruments
This chapter&apos;s verification suite initially reported an impossibility: that all 600 tetrahedra miss the same 24-cell — refuted by the already-verified fact that every vertex lies in 20 tetrahedra. The audit found the instrument at fault a second time: a bookkeeping type mismatch (tuple keys compared against integer indices) silenced a filter, and coset labels were garbage. The corrected run produced the results above. Two chapters, two instrument failures, zero mathematical failures — the record so far says the proofs are ahead of the programmer, which is the correct ordering, and every claim in this program continues to require both witnesses independently.
8. Census and Ledger
Quantity
Value
Status
Vertices / edges / faces / cells
120 / 720 / 1200 / 600
exhaustive
Euler check 120−720+1200−600
0
passed
Edges internal to any 24-cell (L or R)
0
theorem + machine
Distinct 24-cells touched per tetrahedron
4 of 5 (both sides)
theorem + machine
Tetrahedra per color class (each coloring)
120
theorem + machine
Tetrahedra disjoint from 2T
120; remainder 480 = 24×20
dissolved surprise
Left-multiplication orbits
5 orbits × 120, free
exhaustive
Two-sided action / cell stabilizer
transitive / A₄
exhaustive

Debts unchanged from Part III, none incurred here: (1) explicit coordinates of the antipodal decagon representative w; (2) the Schur multiplier argument for 2I ≅ SL(2,5); (3) absolute completeness of the 25-count of inscribed 24-cells. The geometry of the 600-cell is now surveyed at every level — group, rings, compounds, cells — with the chirality ledger totaled at each level: decagons share 2 of 12; compounds share 1 of 5; individual tetrahedra are reachable by neither hand alone. The holonomy chapter opens on this ground.

<!-- part: word/endnotes.xml -->

<!-- part: word/fontTable.xml -->

<!-- part: word/footnotes.xml -->

<!-- part: word/numbering.xml -->

<!-- part: word/settings.xml -->

<!-- part: word/styles.xml -->
