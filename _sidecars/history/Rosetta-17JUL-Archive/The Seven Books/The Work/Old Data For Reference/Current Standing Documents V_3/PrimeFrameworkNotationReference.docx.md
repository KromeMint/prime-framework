<!-- DERIVED SIDECAR. Not authoritative; the .docx is.
     source: history/Rosetta-17JUL-Archive/The Seven Books/The Work/Old Data For Reference/Current Standing Documents V_3/PrimeFrameworkNotationReference.docx
     route:  zip
     regenerate: python3 tools/extract_sidecars.py -->

<!-- part: word/comments.xml -->

<!-- part: word/document.xml -->
THE PRIME FRAMEWORK
Notation &amp; Construction Reference
The definitional spine. Every object: construction, type, choice-dependence. Read first. Demon-free: every recognizable parallel (inner product, Born, eigenvalue) is DERIVED, never injected. No value normalized or transformed.

Contents
TOC \h \o &quot;1-2&quot;

0. Primitives &amp; Conventions
Quaternions. ℍ with basis {1,i,j,k}; product standard (ij=k). Conjugate ā = a₀−a₁i−a₂j−a₃k. Unit q: q⁻¹=ā.
Inner product (DERIVED, Def 3). ⟨a,b⟩ := Re(āb) on the ℍ-fiber. This is the primitive; the nine-shell overlap spectrum is a consequence. “Hilbert-parallel” = this finite inner-product structure; never an imported Hilbert space.
φ, ε. φ=(1+√5)/2; frustration deficit ε = 2π − 5·arccos(1/3) = 0.128388 rad = 7.3561°.
Demon-free parallels. ρ=c² mirrors Born (overlap density, derived); reduced trace 2·Re mirrors an eigenvalue (character in ℤ[φ], no scalar mass). Names mark coincidence, not injection.
1. Carrier Γ = 2I
Construction. 120 unit quaternions: 8 Lipschitz units (±e_μ); 16 (±1±i±j±k)/2; 96 even permutations of (0,±1,±φ,±1/φ)/2. Closed under multiplication (= 2I ⊂ SU(2)), unit norm, free antipode q↦−q.
Canonical order. Sort by rounded coordinate tuple. Deterministic; index 0 = fixed reference. choice-indep.
Overlap (R7). c=⟨v_i,v_j⟩ ∈ {±1,±φ/2,±½,±1/2φ,0}; the c=0 shell has 30 vertices. Type: 120×120 Gram, real symmetric. choice-indep.
2. Canonical Selections
Object
Rule
Type
Dep.
g₅ (ring)
least-index order-5 element
unit quaternion
choice-indep.
g₆ (servicing)
least-index order-6 element
unit quaternion
choice-indep.
arbiter/chirality axis
fiber k = (0,0,0,1)
imaginary unit
choice-indep.
Justification: all six 5-fold axes are I-equivalent; order-5/6 elements are D₅-related within a stabilizer. Every admissible alternative is I-conjugate ⇒ load-bearing results invariant (verified V0). Selection STRENGTH quantities (e.g. the F8 ratio) are NOT invariant — see §7.

3. Fibers &amp; Group Actions
Object
Construction
Type / dim
H (full fiber space)
ℍ-fiber per vertex
real, 480 = 120×4
H_im (imaginary sector)
span{i,j,k} per vertex
real, 360 = 120×3
leftperm(g)
permutation v ↦ g·v (physical hop)
120×120, non-conjugation
conjperm(g)
permutation v ↦ g·v·g⁻¹ (I-action)
120×120, factors through I
Ad3(g)
conjugation on Im ℍ (SO(3))
3×3
Ad4(g)
1 on Re, Ad3 on Im
4×4
Critical distinction. The tick TRANSPORT is leftperm(g)⊗Ad(g) — left-multiplication, NOT conjugation. It therefore does not commute with the I-isotypic decomposition (built from conjperm), which is exactly what permits γ to grade the blocks. Conflating leftperm with conjperm collapses the grading.
4. Tick, Current, Leak
Object
Construction
Type / key fact
ring_pos(g₅)
position in leftperm(g₅) orbit (24 orbits of 5)
ℤ/5 grading; per-orbit phase origin (see §7 G6)
co-rotated dir d_i
V_i·k·V_i⁻¹
30 distinct values = c=0 shell
P_χ (chirality proj.)
QR-span of the 5 ℤ/5 ring-harmonics Σ_i ω^{n·pos(i)} d_i, n=0..4
rank 5; character [0,⅓,⅓,⅓]
U_adj (hop)
overlap-weighted transport (φ/2)Σ_{j~i} Ad(g); edge-overlap c=φ/2 (R7)
480×480
latch (self)
self-overlap c=1 (R7 diagonal) = atomic tick unit (A2b)
coefficient 1, forced
T (tick)
(I−P_χ)(1+(φ/2)U_adj)
rank 475; coker = J_χ (dim 5); non-unital; latch:hop = 2/φ
J_χ (current)
coker T = P_χ (unregisterable output mode)
dim 5; ker≠coker = circulation; charge returns period 5
γ (leak)
(I−P_χ)UP_χ
one-sided selector; grades 3 over 3′
Why the latch is required. The transport is overlap-weighted by R7: self-overlap c=1 (latch, the atomic tick unit by A2b) + edge-overlap c=φ/2 per neighbour (hop), ratio 2/φ. A pure permutation is a partial isometry (no arrow); a pure edge-sum is rank-deficient (kernel&gt;5); the self term makes 1+(φ/2)U_adj simultaneously FULL-RANK and NON-UNITAL, so the single tick carries BOTH the chirality current (coker=P_χ) and the native Born-free entropy arrow. Chirality = COKERNEL (unregisterable output); ker=U⁻¹(P_χ)≠coker is the circulation. No free parameter.

5. Isotypic Decomposition (generation blocks)
Group. I ≅ A₅, |I|=60, taken as the conjugation-distinct images Ad3(g). The vector-3 rep acts on H_im as conjperm(g)⊗Ad3(g).
Characters. Standard 3-rep: χ₃(g)=tr Ad3(g). The two order-5 classes take 1+2cos72° and 1+2cos144°; 3′ is the Galois conjugate (swap on the order-5 classes).
Projectors. P_ρ = (3/60) Σ_{g∈I} χ_ρ(g)·[conjperm(g)⊗Ad3(g)]. Result: P₃ rank 75 (25 copies), P₃′ rank 45 (15 copies); idempotent, orthogonal. choice-indep.
6. Global Orbit Structure
C. C(v)=g₅·v·g₆ (order-5 left ⊗ order-6 right). Left/right actions commute ⇒ order lcm(5,6)=30. C acts freely on the 120 vertices ⇒ 4 disjoint orbits of 30 = the four global H30 circuits. The circuit is 2-fold (antiperiodic at 30, exact return at 60 = deck). choice-indep.
7. Choice-Dependence Ledger
Explicit record of what the canonical selections do and do not fix. Invariant across admissible choices unless marked otherwise.
Quantity
Dependence
Note
carrier, ℍ, ε, overlap spectrum
choice-indep.
structural
dim J_χ = 5
choice-indep.
verified across 5-fold axes (V0)
character [0,⅓,⅓,⅓], rank(T)=475
choice-indep.
robust
γ selection DIRECTION (3 &gt; 3′)
choice-indep.
3 more active for every transport
γ selection RATIO
choice-DEP.
per-dim ~3000 (canonical); Frobenius ratio choice-dep. Direction &amp; near-annihilation robust
chirality = coker(T) = P_χ
choice-indep.
unregisterable output mode; ker≠coker = circulation
J_χ site-density uniformity
choice-DEP.
G6; needs arbiter-referenced phase (O7)

End. This reference fixes every object referenced by the Milestone, Epistemology, Field Equations, and Reproducibility Record. Recognizable parallels are derived; nothing is injected, normalized, or transformed.

<!-- part: word/endnotes.xml -->

<!-- part: word/fontTable.xml -->

<!-- part: word/footnotes.xml -->

<!-- part: word/numbering.xml -->

<!-- part: word/settings.xml -->

<!-- part: word/styles.xml -->
