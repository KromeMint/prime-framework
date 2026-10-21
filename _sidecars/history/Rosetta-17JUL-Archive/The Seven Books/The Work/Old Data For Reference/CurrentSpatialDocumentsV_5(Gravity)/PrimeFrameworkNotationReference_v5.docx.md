<!-- DERIVED SIDECAR. Not authoritative; the .docx is.
     source: history/Rosetta-17JUL-Archive/The Seven Books/The Work/Old Data For Reference/CurrentSpatialDocumentsV_5(Gravity)/PrimeFrameworkNotationReference_v5.docx
     route:  zip
     regenerate: python3 tools/extract_sidecars.py -->

<!-- part: word/comments.xml -->

<!-- part: word/document.xml -->
THE PRIME FRAMEWORK
Notation &amp; Construction Reference v5 — + Native Gravity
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
Seed (dual origin). 2I is generated two equivalent ways: POINTED = identity 1 + full shell S (|S|=12); RELATIONAL = one golden edge (g₁,g₂), Re(g₁⁻¹g₂)=φ/2, ⟨g₁,g₂⟩=2I. 60 golden edges = one 2I-conjugation orbit (transitive); edge stabilizer = deck ℤ₂ = sign(δ). φ seeds as a RELATION (overlap φ/2), never an element (φ central, disc 5&gt;0, no non-scalar realization in ℍ). Equivalent generating data — appends to the pointed origin, supersedes nothing. choice-indep.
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
8. Frustration &amp; Curvature (G1)
ε (internal). ε = 2π − 5·arccos(1/3) = 7.356° — edge Regge deficit (5 regular tets/edge; cell face-dihedral cos=1/3 exact, from single overlap φ/2). Field ℚ (tetrahedral). choice-indep.
κ. κ = (ε/2)² = ε²/4 — SU(2) spinor half-angle² of the deficit holonomy. DERIVED (edge is codim-2 hinge in the S³ tiling). choice-indep.
ε_global (external). ε_global = 2π/5 = 72° = [g₅,g₃] — commutator of 5-fold and 3-fold sectors (order-10), the nonsplit 2I→A₅ extension class. Field ℚ(√5). NEVER resolves. ⟨g₅,g₃⟩=2I ⇒ non-unification proven. choice-indep.
4 H30 spin-holonomy. {+1,+1,+1,−1} — one deck-odd clock, basepoint-independent, #(−1)=1 invariant. √deck = order-4 equatorial (Re=0) swap, swap²=deck; √deck 30-shell = 10 H₆ = 10×(H₃⊕inv-H₃). Windings {6,10,12,15}, spread 45×(2π/5), invariant. choice-indep.
9. Geometry Class &amp; Time (F14–F15)
Native metric. ⟨a,b⟩ = Re(āb) on ℍ = EUCLIDEAN (+,+,+,+). Observer layer is information-geometric, NOT Lorentzian. choice-indep.
Tick transport. Left-multiplication by unit quaternions ∈ SO(4) (preserves |q|), NOT SO(3,1). Real↔Im block δ-antisymmetric (Euclidean), not η. ⇒ Lorentzian (−,+,+,+) conditional on arccos(1/3) (ψ=−1/φ on the scaling module, transverse to ℍ). Space = curved S³ (κ=ε²/4); time = cascade scaling order (λ₀=1 non-closure). choice-indep.
M (scaling-time). M ∈ Z(ℂ[2I]),  spec(M)=φ·spec(Z_shell) — central ×φ dilation (A4). Eigenlines φ (spatial-primitive) and ψ=−1/φ (Galois shadow). choice-indep.
Time coupling. [T, M] = 0 (exact; M central). Joint evolution Φ(s,τ)=e^{sT}M^τ=M^τ e^{sT}: intra-generation tick (s, rate φ/2) and inter-generation rung (τ, ×φ) commute. M advances uniformly across all isotypic blocks = global clock; reseeds τ→τ+1 at λ₀=1. choice-indep.
10. Mass-Energy Locus (O5)
Field split. Density (info-density) gap=(2−φ)/2 ∈ ℚ(√5) = group-native (algebra). Curvature holonomy cos(ε/2)=11√6/27 ∈ ℚ(√6); √6=√2·√3 NATIVE (half-angle arccos(1/3), see §12). Sector ℚ(√5,√6) native; 11=|T₅(√(2/3))|·27 also native (Chebyshev-resultant). choice-indep.
Coupling magnitude. κ_hol/gap = 11(3√6+√30)/27 = 5.2253 — forced algebraic. Prime 11 = |T₅(√(2/3))|·27 is NATIVE: the 5-fold Chebyshev resultant of the 3-fold tetrahedral half-angle. Absent from the character table (a resultant, not a representation datum); gcd(11,27)=1. choice-indep.
Mass-energy coupling native given arccos(1/3). NOT fundamental. arccos(1/3) native via regular 3-simplex + d=3=dim(S³), CONDITIONAL only on the piecewise-flat Regge cell choice; √6, √30, 27, 11 all descend natively from it (11=|T₅(√(2/3))|·27). choice-indep.
11. Emergent Dimension &amp; Gluing (F16–F17)
Dirac D. D = Σ_{w~v} γ_{vw},  γ_{vw}=L(Im(v̄w)/|Im(v̄w)|) — edge Clifford connection, quaternionic 4-spinors. γ_{vw}=−γ_{wv}=γ_{wv}^T (self-adjoint). choice-indep.
Clifford. γ²=−I,  {γ_i,γ_j}=−2⟨u_i,u_j⟩I — VERIFIED exact. rank{u_e}=3. choice-indep.
Dimensions. Tangent (Clifford) = 3+1 (rank-3 edge span + tick). Spectral (Weyl N(λ)~λ^{d_s}) = d_s≈1 (stable). Tangent ≫ spectral = native dimensional reduction. choice-indep.
Mirror gluing. σ = deck∘conj : q↦−q̄, involution, Fix(σ)=30 equatorial (Re=0)=√deck shell. deck (q↦−q, central) ∘ conj (q↦q̄, anti-automorphism). ε_global=[g₅,g₃] (order 10, 12×10 orbits) = chiral temporal connector. choice-indep.
Causal interval. Δs² = Δτ² − d_graph² — native Lorentzian (−,+,+,+), reverse-triangle verified; minus is combinatorial (“space costs ticks”), not ψ or √6. choice-indep.
12. Fermion Spectrum (F18)
Color-Koide. Q = Σm/(Σ√m)² = 1/3 + A²/6, A=√(observer count). Verified symbolically. choice-indep.
Sectors. A=√2 (colorless) ⇒ Q=2/3 (charged leptons, neutrinos); A=√3 (3 color obs) ⇒ Q=5/6 (up-quarks, scheme-bracketed). Isospin: A²_up−A²_down=1/√2 (native, 0.001). choice-indep.
Phase. δ = 12° + ε/10 + cε, c=0 (leptons, δ=12.7356° vs 12.7328°), c=2 (ν, δ_ν=27.45°, Δm² 0.67%). choice-indep.
√6 reclassified NATIVE. cos(arccos(1/3)/2) = √(2/3) = √6/3 — √6=√2·√3, primes {2,3}⊂{2,3,5}. No “√6 bridge.” Prime 11 is native too: 11=|T₅(√(2/3))|·27, the 5-fold Chebyshev resultant of the 3-fold angle (absent from character table = resultant, not representation datum). No foreign object. choice-indep.
13. Native Gravity (F19)
Regge–Einstein. ε_e = Λ_nat + G_nat · ρ̂_e (edge deficit = cosmological term + coupling × entropy source). choice-indep.
Coupling. G_nat = κ/gap = ε²φ²/2 = 0.021577; κ=(ε/2)² curvature quantum, gap=1/(2φ²) cascade spectral gap. choice-indep.
Cosmological constant. Λ_nat = 6ε/5 = 0.154066 (edge/cell ratio 720/600). choice-indep.
Source. ρ̂_e = S(ρ_e ∥ Haar) − ⟨S(·∥Haar)⟩ — mean-subtracted relative entropy; couples to inhomogeneity, Haar-trace absorbed in Λ. Non-circular (independent of ε). choice-indep.
Verified. Bianchi Σ_e L_e ρ̂_e=0 (total curvature conserved); Schläfli Σ_e L_e dε_e=0 (regular tet, O(h²)); Haar vacuum ⇒ ε=Λ (S³); 2nd-law ∥ρ̂∥² monotone↓. No mass-energy. OPEN: Dirac-unification, multi-source. choice-indep.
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
κ=ε²/4, ε_global=2π/5, holonomy {3(+1),1(−1)}
choice-indep.
G1 closed; invariant across g₅/g₆
T₃=C₃ projection, count 3
choice-indep.
G2 closed; forced by 3¹∥120
Euclidean signature; tick∈SO(4)
choice-indep.
Lorentzian conditional on arccos(1/3) (F14)
[T,M]=0, M central
choice-indep.
time coupling exact (F15)
mass coupling 11(3√6+√30)/27
choice-indep.
native given arccos(1/3); 11=|T₅(√(2/3))|·27 (Chebyshev-resultant)
 Dirac Clifford γ²=−I, tangent dim 3, Weyl d_s~1
choice-indep.
dimensional reduction (F16)
 gluing σ=−q̄, Fix=30 equatorial
choice-indep.
derived from 2 mirrors (F17)
 Q=1/3+A²/6, A=√(obs): √2→2/3, √3→5/6
choice-indep.
color-Koide (F18)
 ε_e=Λ+G_natρ̂_e, G_nat=ε²φ²/2, Λ=6ε/5
choice-indep.
Regge–Einstein (F19)
 ρ̂_e=S(ρ∥Haar)−mean, Bianchi ΣLρ̂=0
choice-indep.
gravity source (F19)
 √6=√2·√3, 11=|T₅(√(2/3))|·27 both native
choice-indep.
sole conditional: arccos(1/3)

End. This reference fixes every object referenced by the Milestone, Epistemology, Field Equations, and Reproducibility Record. Recognizable parallels are derived; nothing is injected, normalized, or transformed.

<!-- part: word/endnotes.xml -->

<!-- part: word/fontTable.xml -->

<!-- part: word/footnotes.xml -->

<!-- part: word/numbering.xml -->

<!-- part: word/settings.xml -->

<!-- part: word/styles.xml -->
