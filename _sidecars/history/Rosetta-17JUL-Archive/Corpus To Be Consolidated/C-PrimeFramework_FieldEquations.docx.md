<!-- DERIVED SIDECAR. Not authoritative; the .docx is.
     source: history/Rosetta-17JUL-Archive/Corpus To Be Consolidated/C-PrimeFramework_FieldEquations.docx
     route:  zip
     regenerate: python3 tools/extract_sidecars.py -->

<!-- part: word/comments.xml -->

<!-- part: word/document.xml -->
THE PRIME FRAMEWORK
Field Equations — Constants, Expressions, and Derived Equations
The native equations of the framework, with a comprehensive constant/expression reference followed by a formal treatment of each equation: its derivation pathway (cross-referenced to the Proof Ladder rungs R1–R40) and its meaning or application. No quantity is founded on mass–energy equivalence. A contamination audit closes the document; every term is a group order, character/torsion angle, entropy, or element of ℚ(√5,√6). Measured masses appear only as external check values in the consistency layer, never in a derivation. All values below were regenerated from the 120 vertices of 2I.

0.  Greek-symbol legend (reading key)
Every Greek (and script) letter below carries a fixed association in this corpus. Where a letter has two roles, or coincides with a borrowed Standard-Model name, the distinction is stated here once and holds everywhere. Associations are the corpus&apos;s own definitions; pointers give the defining location.
Symbol
Read as
Association in this framework
Where defined
φ
phi
the golden ratio (1+√5)/2 = 1.618034: the A4 scale factor, the primitive eigenline of the scaling operator M, and the adjacency overlap φ/2
§1.1; R1, A4
ψ
psi
−1/φ = −0.618034, the Galois partner of φ (√5 ↦ −√5): φψ = −1, φ + ψ = 1; the covariant eigenline of M
§1.1; R8
ε
epsilon
the frustration deficit, 2π − 10·arcsin(√3/3) = 7.356103°: the angle by which one loop never closes; the perpetuity driver, re-injected across scales
§1.3; R8, R29a
δ
delta
the generation phase: tier 0 native (2π/3 − 2π/5) − arcsin(√3/3) = 12.735610°; tier 1 standing-lag fixed point 12.732353°
§1.5; F16; R29a/b
κ
kappa
the curvature quantum (π/3)² = ¼·(2π/3)²; the ¼ is the Milnor dual coefficient ½²
§1.3; F10; R14
Λ
Lambda
the vacuum torsion 2π/3, the per-edge vacuum value of the deficit field. NOT the cosmological constant — the name coincidence is recorded under the borrowed-name discipline (Notation §9)
§1.3; F11; R15
γ
gamma
the Clifford (Dirac) map γ_vw = L(unit Im(w·v̄)) with γ² = −I: the tangent Dirac algebra, distinct from the transport q
F5; R11
θ
theta
angles, three uses kept apart: θ_dev, the trace-defined SO(3) development angle (in [0°,180°] by construction); θ_d = 2π/d, the register quantum of the budget identity; and θ_W only inside the borrowed name sin²θ_W in the consistency layer
F6; R12, R33; F17
λ
lambda
the tick eigenvalues λ_d = 12·χ_d(C)/d of the walk spectrum; the gap eigenvalue is φ/2 (multiplicity 2², owned by the spinor-2 register)
F15; R25–R26, R40
τ
tau
the register persistence τ_d = 1/(1 − λ_d/12): τ₁ = ∞ (conserved singlet), τ₂ = 2φ² (the spinor reservoir entering G_nat), τ₅ = 1 (transparent). DISTINCT from the τ lepton, whose mass m_τ appears only as an external check value in the consistency layer
F11; R40; F16
χ
chi
two roles, kept apart by argument: χ_d, the irreducible characters of 2I (the budget column χ_d(C) = {1, φ, φ, 1, 0, −1}); and χ(S³) = 0, the Euler characteristic in the codimension ladder
F13–F15; R25, R33
ω
omega
the native hue root e^{2πi/3} on ℂ³; the Heisenberg cocycle DP = ωPD
§1.1; F8; R18
ρ, ρ̂
rho
the information density; ρ̂_e = S(ρ_e‖Haar) − ⟨S⟩ is the mean-subtracted relative-entropy density sourcing the Regge–Einstein equation
F11; R15
π
pi
the circle constant. Systematic fence: π differs from the golden form 6φ²/5 by 1.5×10⁻⁵; comparisons at or below that precision carry no weight (Branches §3.7)
Branches §3.7
σ
sigma
standard deviations, appearing only in consistency comparisons against measured values, never in a derivation
F17; Branches §3
Σ, Π, ∏
Sigma, Pi
Σ summation; Π the uniform (Haar) projector in the defect profile (I − P + Π)⁻¹; ∏ the ordered product of edge transports
F6; R40
Ωᵐ, Ωⁿ, Ωᶠ
Omega (superscript)
the three curvature fields — MAJOR, MINOR, FLAT (Golden Helix §1, per the convention document). The minor field&apos;s flat-realization angle is arcsin(√3/3) = ½·arccos(1/3), the arbiter tilt (Dynamo §6.1: θΩⁿ♭ — identification OBSERVATION-fenced). NOTATION RULE: superscript Ω = native field; subscript Ω = borrowed ΛCDM symbol, appearing only in measured-side comparisons
Golden Helix §1; Branches §3.3
Ξ
Xi
the curvature of a field: ΞΩ denotes the curvature of the field Ω; the flat field has zero curvature, ΞΩᶠ = 0 (per the convention document; source citation owed to the record)
Golden Helix §1
Ω_m, Ω_b
Omega (subscript)
BORROWED ΛCDM symbols, measured side only: the framework&apos;s native Ω_m = 1/3 is the major-field share — one diluting field of three — compared against the published matter-fraction constraint under the borrowed-name discipline; Ω_b has no native referent (sealed scan, measured side)
Branches §3.3, §3.6
ℰ
script E
the unital/static channel aspect of the tick — the information channel whose strict-Lyapunov relaxation defines the structural arrow (not Greek; included as a reading key)
F3; R5–R6

1.  Comprehensive constants and expressions
Every constant is listed with its native expression, numerical value, role, and grade. THEOREM = unconditional; COND = conditional on a stated, flagged, not-yet-derived premise (now only K2 and the standing-lag injection premise; the former arccos(1/3) conditional is RETIRED — R29a); CONS = consistency (matched to a measured ratio).
1.1  Base and scaling constants
Symbol
Native expression
Value
Role
Grade
φ
(1+√5)/2
1.618034
golden ratio; M primitive eigenline; overlap φ/2
THEOREM
ψ
−1/φ
−0.618034
Galois partner; M covariant eigenline (φψ=−1)
THEOREM
φ/2
half the golden overlap
0.809017
adjacency overlap ⟨v,w⟩; tick contraction rate
THEOREM
gap
1 − φ/2 = 1/(2φ²)
0.190983
temporal-field relaxation gap
THEOREM
ω
e^{2πi/3}
(1+ω+ω²=0)
native hue root on ℂ³
THEOREM

1.2  Carrier and incidence
Symbol
Expression
Value
Role
Grade
│2I│
binary icosahedral order
120
carrier size (600-cell vertices)
THEOREM
deg, E, F, C
incidence of {3,3,5}
12, 720, 1200, 600
adjacency 12; χ(S³)=120−720+1200−600=0
THEOREM
diameter
graph diameter
5
causal depth of the temporal field
THEOREM
classes
conjugacy classes
9
sector map (R28)
THEOREM
R:T
shell-4 inward:outward stubs
132:12 = 11:1
wall reflectivity ratio (R30)
THEOREM
footprints
wall / joint mirror-wall coverage
74 / 118 of 120
latitude band; overlap = Clifford 30; poles untouched (R30)
THEOREM
bridge graph
staircase wiring of the 10 cores
srg(10,3,0,1) × 2
the Petersen graph, doubled (R39)
THEOREM
R:T
shell-4 inward:outward stubs
132:12 = 11:1
wall reflectivity ratio (R30)
THEOREM
footprints
wall / joint mirror-wall coverage
74 / 118 of 120
latitude band; overlap = Clifford 30; poles untouched (R30)
THEOREM
bridge graph
staircase wiring of the 10 cores
srg(10,3,0,1) × 2
the Petersen graph, doubled (R39)
THEOREM

1.3  Torsion, curvature, and gravity
Symbol
Native expression
Value
Role
Grade
Λ
2π/3 (metric dev., per-edge)
2.094395
edge-link development (SO(3) conv., F6)
THEOREM (dev.) · CONJ (gravity)
—
2π/5 (group/Dirac dev., SO(3) convention)
1.256637
triangle development (see F6 convention)
THEOREM (dev.) · CONJ (torsion)
κ
(π/3)² = ¼·(2π/3)²
1.096623
number/Milnor identity (gravity reading conjectural)
THEOREM (number) · CONJ (curvature)
κ/Λ
π/6
0.523599
quantum-to-vacuum ratio
THEOREM
G_nat
κ·τ₂ = ½κ(2φ)² = 2φ²π²/9
5.741991
exact identity: wall quantum × persistence of the uniquely-owned spinor-2 gap mode (R40); channel separation exact; gravity reading CONJ
THEOREM (identity) · CONJ (gravity)
ε
2π − 10·arcsin(√3/3) (= 2π − 5·arccos(1/3))
7.356103°
frustration deficit (never closes); native via R29a
THEOREM
2·arcsin(√3/3)
= arccos(1/3), the tetrahedral dihedral
70.528779°
DERIVED (R29a): twice the arbiter tilt; the flat dihedral reading retained as a reading
THEOREM

1.4  Native constants √6 and prime 11
Symbol
Native expression
Value
Role
Grade
√6
√2·√3 (√2=A; √3=2·│Im│ order-3)
2.449490
native constant (arccos-free)
THEOREM
√(2/3)
√6/3
0.816497
= cos(arcsin(√3/3)) — LOAD-BEARING: the support route making the δ offset unconditional (R29a/b)
THEOREM
11
│T₅(√(2/3))│·27 = │64−120+45│
11
Chebyshev resultant of ℤ₅ on 3-fold
THEOREM

1.5  Fermion amplitudes, phases, and consistency ratios
Symbol
Native expression
Value
Role
Grade
Q_lep
1/3 + A²/6, A=√2
2/3 = 0.666667
colourless amplitude quadrature
THEOREM (identity)
Q_down
1/3 + A²/6, A=(√2+√3)/2 = (13+2√6)/24
0.745791
coloured (dual-Z) quadrature
THEOREM (identity)
δ
(2π/3 − 2π/5) − arcsin(√3/3)
12.735610°
generation phase, tier 0 (no free parameter); tier 1 (standing-lag) 12.732353°, COND on injection premise
THEOREM (identity) · IDENT (tilt role) · COND (tier 1)
δ_ν
12° + 21ε/10
27.447817°
neutrino phase (consistency)
CONS
sin²θ_W
1/φ³
0.236068
weak mixing (value forced, rep unforced)
CONS
mass (matter lattice)
over {1,3,3′,5}: √│λ_d·λ_d^gal│
{12, 4, 4, 0}
the physical mass spectrum (R26)
THEOREM
mass (Sym tower)
12/d over the Sym set {1,2,3,4′,5,6}
12,6,4,3,·,2
full-tower invariant; NOT the matter lattice (G2)
THEOREM

1.6  Tick eigenvalues and gauge gradings
Symbol
Native expression
Value
Role
Grade
λ(2)
6φ
9.708204
spinor transport register (vertex tick)
THEOREM
λ(3)
4φ
6.472136
colour triplet 3
THEOREM
λ(3′)
−4/φ
−2.472136
colour triplet 3′
THEOREM
Y
−(t/3 + w/2) mod 1
(fractional)
hypercharge grading
THEOREM
Y₆
−(2t + 3w) mod 6
(prime coeff 2,3)
hypercharge in ×6 units
THEOREM

2.  The derived equations
Each equation is stated, its derivation pathway given (with Proof-Ladder rungs), and its meaning or application discussed. Grades follow the Notation ledger.
F1 — Carrier, observer, inner product
carrier = 2I ⊂ ℍ×,  |2I| = 120;   ⟨a,b⟩ = Re(āb),  Euclidean (+,+,+,+)
Derivation pathway.  A4+A5 force H4 and the 600-cell whose vertices are 2I (R1); injective registration + finiteness force ℍ by Frobenius (R2); registration is left-multiplication L(g)∈SO(4) (R3); the unique left-invariant form is Re(āb) (R4).
Meaning / application.  Fixes the substrate: a finite non-commutative division-algebra observer on a curved 3-sphere. The overlap |⟨a,b⟩|² is the native (&apos;Born&apos;) probability amplitude, derived cold — the ground for every later quadrature.
F2 — Unital channel (static aspect)
ℰ(ρ) = Σ_g q(g) L(g) ρ L(g)†,   Σ K_g†K_g = Σ K_g K_g† = I
Derivation pathway.  Kraus form K_g = √q(g) L(g) gives CP; unitarity of L(g) and Σq=1 give TP and unitality, i.e. bistochastic (R5). Fixed set = commutant of L(2I); Haar fixed.
Meaning / application.  The static/equilibrium descriptor — geometry and within-scale relaxation. Its classical marginal carries the second-law arrow (F3).
F3 — Arrows and the propagative tick (dynamic aspect)
S(p_t ‖ Haar) ↓ strictly;   det = 0;   gap = 1 − φ/2 = 1/(2φ²);   diameter = 5
Derivation pathway.  Data-processing on the bistochastic marginal gives strict monotone relative entropy (the structural/2nd-law arrow); det=0 gives irreversibility; |λ₂|=φ/2 sets the rate (R6). The propagative tick transfers one hop per tick (A2b) with causal depth = diameter 5 (R7); the cross-scale order-30 beat re-injects the deficit, giving perpetuity — the temporal arrow (R8).
Meaning / application.  Two arrows: the structural arrow (outward relaxation toward Haar) and the temporal arrow (frustration transport, a spiral on S³). Perpetuity follows because frustration ε never closes; the coupling constant G_nat inherits the gap 1/(2φ²) (F11).
F4 — Generation grading
T₃ = C₃-convolution projection,  T₃² = T₃,  spec {0,1},  rank 40 = 120/3
Derivation pathway.  Left-multiplication by an order-3 element acts as 40 disjoint 3-cycles (no fixed points), giving eigenspaces 40/40/40; count 3 forced by 3¹∥120 (R10). Flavour ≡ this outer ℤ/3; it commutes with colour (inner ℤ/3).
Meaning / application.  Three generations as a divisibility quantum, not a fit. Flavour multiplicity is the generation count; colour and generation give 9 joint labels.
F5 — Clifford and transport (two operators)
γ_{vw} = L(unit Im(w·v̄)),  γ² = −I;    q(v,w) = w·v̄ / |w·v̄|  (transport)
Derivation pathway.  Re(w·v̄)=φ/2≠0 so the full quaternion is not pure-imaginary; the Clifford relation holds only for the Im-part map γ (R11). The full q is the transport used for the torsion developments (F6).
Meaning / application.  Separates the Dirac algebra (γ, spectral triple, tangent rank 3) from parallel transport (q). Earlier conflation is corrected.
F6 — Two torsion sectors (teleparallel)
Hol_proper(q) = I  (flat);    dev_△ = 2π/5  (triangle);    dev_link = 2π/3  (edge-link)   [SO(3) rotation-angle convention]
Derivation pathway.  q(v,w)=w·v̄ (unit, left-acting) is a coboundary g_w g_v⁻¹, so the PROPER holonomy telescopes to I (flat). The native object is NOT this holonomy but the group COMMUTATOR of consecutive edge-transports, computed as the index-ordered product P=∏_i q(v_i,v_{i+1}); on a triangle P=[u₁⁻¹,u₂⁻¹] exactly (u₁=q(v₁,v₂), u₂=q(v₂,v₀)); for the n-cycle the uniform form is P = (fwd block)(inverse block), verified 720/720 on the edge-links (CS-02 erratum record in R12) — a genuine 2I-invariant, not an ordering artifact. Angle = canonical SO(3) rotation angle of the tangent action x↦PxP̄: θ_dev = arccos((tr R − 1)/2), in [0,180°] by construction (FORCED, not folded by hand). Edge-link: tr R = 0 ⇒ 120°=2π/3; triangle: tr R = 1.618 ⇒ 72°=2π/5. The raw 240° on the link is only a redundant (axis,angle) label of the same rotation (R(240°,n)=R(120°,−n)); κ and δ use θ_dev, so a literal 240° gives a 4× wrong κ. Full worked coordinates in Proof Ladder R12. Non-unifying: ⟨g₅,g₃⟩=2I (R13).
Meaning / application.  The two developments (ratio 3:5) are provably distinct invariants (THEOREM). Their identification as physical TORSION and the framework as a teleparallel (Weitzenböck) theory of GRAVITY is a CONJECTURE (referee G9): no continuum, Newtonian, or TEGR limit is exhibited. The flat deficit ε is a flat approximation, not a development of q.
F7 — √6 and prime 11
√6 = √2·√3;    11 = |T₅(√(2/3))|·27 = |64 − 120 + 45|,   cos(ε/2) = 11√6/27
Derivation pathway.  √2 = A (R24), √3 = 2·|Im| of an order-3 element (R20) ⇒ √6 unconditional (R16). √(2/3)=√6/3, and T₅(√(2/3)) = −11√6/27 gives the integer 11 unconditionally (R17).
Meaning / application.  Both constants are native and arccos-free. The prime 11 is a Chebyshev resultant of native ℤ₅ data on the 3-fold angle, not a foreign object; it appears (with ε) in the fermion phase.
F8 — Colour and flavour as MUB gradings
D = diag(1,ω,ω²),  P = shift;   DP = ωPD;   |⟨D-eig|P-eig⟩|² = 1/3
Derivation pathway.  The Weyl–Heisenberg pair on ℂ³: clock D (colour) and shift P (flavour), mutually unbiased (all overlaps 1/3), Heisenberg cocycle DP=ωPD (R18). Lie-closure of ⟨log P,log D⟩ = su(3), so su(3)_c is native (R19).
Meaning / application.  Replaces the retired &apos;hue circle&apos; (only D) with a choice-free complementary pair. su(3)_c is native; the unique order-3 class carries both colour and metric gravity (R20).
F9 — Amplitude quadrature (Koide form)
Q = Σ a_k² / (Σ a_k)² = 1/3 + A²/6,   a_k = 1 + A·cos(2πk/3 + δ)
Derivation pathway.  Σcos=0, Σcos²=3/2 over C₃ give Q=1/3+A²/6, δ-independent and m-free — THEOREM (R24). A=√2 is ASSERTED via one explicit grant (referee Item 3): with the two within-observers e_A=i, e_B=j (orthonormal in Im ℍ), the registered cosine amplitude is identified with the coaxial sum norm A=|e_A+e_B|, so A²=2+2⟨e_A,e_B⟩=2, A=√2, Q=2/3. The map (two within-vectors → one amplitude via |e_A+e_B|) is a modelling identification, not a derivation.
Meaning / application.  The identity is native (THEOREM); the amplitude values A=√2 (colourless, Q=2/3) and A=(√2+√3)/2 (coloured, Q=0.746) are ASSERTED (amplitude identification). The mass-space image √m_k∝a_k reproduces the Koide ratio as an external COMPARISON, never a derivation.
F10 — Curvature quantum
κ = ¼·(2π/3)² = (π/3)²,   κ/Λ = π/6
Derivation pathway.  Milnor K = ¼|[X,Y]|² on the bi-invariant metric; [i,j]=2k ⇒ ¼·4 = 1 = unit S³ curvature. The ¼ = ½² is the left/right (Levi-Civita) dual coefficient (R14). The 2π/3 in κ=¼·(2π/3)² is the trace-defined development magnitude θ_dev (R12/F6), not the double-cover 240°; a literal 240° would give a 4× wrong κ.
Meaning / application.  κ=(π/3)² and the Milnor ¼=½² are exact as a number/identity (THEOREM). Calling κ a gravitational curvature quantum inherits the CONJECTURAL gravity identification of F6/F11; the ½ is the dual-average coefficient, not a free posit.
F11 — Native Regge–Einstein equation (three-field coupling)
(curv_e − Λ) = G_nat · ρ̂_e,   Λ = 2π/3,   G_nat = κ·τ₂ = 2φ²π²/9,   ρ̂_e = S(ρ_e‖Haar) − ⟨S⟩
Derivation pathway.  G_nat = κ·τ₂ = ½κ(2φ)² = 2φ²π²/9 is an exact IDENTITY with named parts (R40/CS-04): the wall quantum κ times the integrated persistence τ₂ = 1/(1−φ/2) = 2φ² of the spinor-2 transport register, the sole owner of the gap mode φ/2 (multiplicity 2², exhaustive). The channel separation is exact — the amplitude channel enters nowhere. What remains ASSERTED is the imprint step (one κ per retained unit); the equation is the steady state of stress flow given the imprint (G9 narrowed, not discharged — referee G9). φ² enters only via the gap; the development is rational.
Meaning / application.  A defining relation among the three native fields, not an independent law. The Schläfli identity ΣL dθ=0 is TRIVIAL (dθ≡0 for a constant group-valued development: 0=0), NOT a nontrivial Bianchi check (referee G9). ‖ρ̂‖² monotone is a genuine 2nd-law statement. Open (honestly flagged): multi-source beyond linear response.
F12 — Matter as a codim-3 defect
vertex link = icosahedron;   conj rep = 1 ⊕ 3 ⊕ 3′ ⊕ 5  (dims 12)
Derivation pathway.  V−E+F−C = 0 = χ(S³) makes the vertex the codim-3 locus (one past the codim-2 torsion edge). The conjugation action on the 12 neighbours decomposes as 1⊕3⊕3′⊕5; colour triplet = (3,3′), tick eigenvalues 4φ, −4/φ; transport register = spinor 2 (6φ=9.708) (R25). Vector/spinor split {1,3,3′,4,5}/{2,2′,4′,6}.
Meaning / application.  Matter and gravity are one construction at successive codimensions. The charge lattice is a THEOREM; the map to specific SM multiplets is COMPARISON.
F13 — Gauge algebra and forced parity
[P/D ⊗ I, I ⊗ Imℍ] = 0;   L(gh)=L(g)L(h),  R(gh)=R(h)R(g)  (anti)
Derivation pathway.  Colour ℤ/3 and su(2)_L commute as tensor factors on ℂ³⊗ℍ; su(2)_L = left-fundamental doublet (j=½) on ℍ≅ℂ² — THEOREM (R18, R22). CAVEAT (referee G7): L a homomorphism / R an anti-homomorphism holds for every non-abelian group and does not by itself select physical LEFT-handedness, and the geometric antiprism route is convention-defined; so the identification with observed weak parity violation is COMPARISON, not a forcing. The 36° antiprism twist is a genuine chiral geometry (THEOREM).
Meaning / application.  (SU(3)×SU(2)) at group level (THEOREM); matching its handedness to the observed V−A weak interaction is COMPARISON. su(2)_R is the right/EM candidate (K2).
F14 — U(1)_Y hypercharge grading
Y ≡ −(t/3 + w/2) mod 1;   Y₆ = −(2t + 3w) mod 6;   t/3 + w/2 + Y ∈ ℤ
Derivation pathway.  Schur forces Y block-scalar on the reducible multiplet space; the central character splits vector {1,3,3′,4,5}/spinor {2,2′,4′,6}. The ℤ/6=ℤ/3×ℤ/2 grading forces the fractional part; Y₆=−(2t+3w) carries prime coefficients 2,3; chiral content is anomaly-free (ΣY₆=ΣY₆³=0) (R27). Absolute levels via Tr Y=Tr Y³=0, CONDITIONAL on content (K2).
Meaning / application.  Realises (SU(3)×SU(2)×U(1))/ℤ₆ at group level from two native gradings; Gell-Mann–Nishijima Q=T₃+Y is mass-founded and NOT used.
F15 — Native mass law
over matter lattice {1,3,3′,5}:   mass = {12, 4, 4, 0}   (mass_3 = mass_3′ = 4, Galois pair;  mass_5 = 0)
Derivation pathway.  Neighbour class C: 12 elements, θ=π/5, χ_d=sin(dθ)/sinθ, λ_d=12χ_d/d. Over the matter lattice {1,3,3′,5} (referee Item 4) λ_d splits into two channels: MASS m_d=√|λ_d·λ_d^{gal}| (Galois-invariant) and AMPLIFICATION r_d=λ_d/λ_d^{gal} (Galois-covariant). Worked: d=1→λ=12,m=12; d=3→λ=4φ,m=4,r=−φ²; d=3′→λ=−4/φ,m=4,r=−ψ²; d=5→χ_5=sin(π)/sin(π/5)=0⇒m_5=0 (derived within the set). Spectrum {12,4,4,0}; the 3/3′ mass-degeneracy is a consequence (mass channel is Galois-symmetric). The Sym tower {12,6,4,3,·,2} is NOT the matter lattice (R26).
Meaning / application.  A closed, φ-free, integer spectrum {12,4,4,0} over the matter lattice {1,3,3′,5}; the 5-plet is uniquely massless (forced, not imposed). Amplification is the φ-covariant partner. The mass structure is two algebraic pieces: (i) this across-irrep invariant (matter-lattice spectrum {12,4,4,0}), and (ii) the WITHIN-family structure — the two δ-INDEPENDENT amplitude branches colourless A=√2 ⇒ Q=2/3 and coloured A=(√2+√3)/2 ⇒ Q=(13+2√6)/24 (F9). Both are algebraic and phase-free; the generation phase δ (F16) is a SEPARATE, finer layer that fixes specific values, not the forced Q structure. Mapping to specific SM masses is COMPARISON (12-state vector lattice vs 15-state chiral generation).
F16 — Generation phase (purified)
δ = (2π/3 − 2π/5) − arcsin(√3/3) = 12.7356°   (tier 0);   δ_corr = δ − ε/(864φ²(1−(φ/2)³⁰)) = 12.7324°   (tier 1)
Derivation pathway.  δ = π/15 + ε/10 = 4π/15 − arcsin(√3/3), and 4π/15 = 2π/3 − 2π/5 exactly (R29b). The beat of the two torsion developments minus the arbiter tilt — the tilt of the canonical order-3 element off the within-plane, a carrier incidence invariant (R29a; coupled convergent warrant: primary the tilt construction, support the unconditional arccos(√6/3) route).
Meaning / application.  The within-family mass phase is a torsion-interference phase with no free parameter and no conditional premise at tier 0. The phase carries three declared tiers: tier 0 the native value; tier 1 the standing-lag fixed point (CONDITIONAL on the injection premise, zero free parameters — census factors 960 soundings × 9 lag-ticks × φ² span per 10-node ring allotment, gap survival (φ/2)³⁰ — standing at 0.53σ and predicting m_τ = 1776.977 MeV); tier 2 the native precision envelope in powers of (φ/2)³⁰ (F17). Inverted comparisons: charged-lepton ratios 1:207.4:3487 vs 1:206.8:3477 (~0.3%, early-universe mass variance).
F17 — Consistency ratios
sin²θ_W = 1/φ³ = 0.2361;   Q_down = (13+2√6)/24 = 0.7458;   δ_ν = 12° + 21ε/10
Derivation pathway.  Native closed forms matched to measured dimensionless ratios by inversion-then-match (not derivation): weak mixing 1/φ³ (value forced, representation unforced); down-quark dual-Z quadrature; neutrino phase (R29 family).
Meaning / application.  The consistency layer, correctly bounded by the mass law (F15). ENVELOPE (CS-03): the cosmological mass-variance band is the framework&apos;s declared native precision bound — in a perpetual self-similar cascade the standing state drifts per closure by O((φ/2)³⁰) ≈ 1.7×10⁻³ — invoked only beyond the standing-lag tier, never in place of it. All cosmological comparisons live in the Branches document (BR-6). The FORCED within-family mass structure is the two δ-independent, algebraic Q branches (colourless Q=2/3, coloured Q=(13+2√6)/24); the phase δ is a SEPARATE finer layer — purified to a torsion beat for charged leptons (F16, native/conditional) and matched by inversion for the rest (neutrino δ_ν, coloured phases, sin²θ_W). Because the mass law locates the forced content in the δ-independent Q and not in the phase, the phase coefficient c is not a forced quantity: the earlier c=2(1−|Q|) parametrization is SUPERSEDED (it is outside the forced structure), not a framework inconsistency. Coefficients here are obtained by matching; masses enter only as checks; cosmological mass variance widens all bands.
3.  Contamination audit
Each equation is audited at the level of its mathematics (A1), not its name. The question for every term: is it a group order, rank, character/torsion angle, entropy, or element of ℚ(√5,√6) — or does it originate in, calibrate against, or route through E=mc², a stress–energy metric, an eigenvalue-promoted-to-mass, or an imported Hilbert construct? Every native term passes; masses appear only as external check values in the consistency layer (F17).
Equation
Native basis of every term
Verdict
F1 carrier/observer/⟨·,·⟩
group order 120; division-algebra classification; Re(āb) from the quaternion product
clean
F2 unital channel
Kraus form of unitary L(g); probability distribution q
clean
F3 arrows / tick
relative entropy (data-processing); spectral gap φ/2; graph diameter 5
clean
F4 generation
order-3 eigenspaces; divisibility 3¹∥120
clean
F5 Clifford/transport
imaginary part of quaternion products; unit quaternion transport
clean
F6 developments
forward products (SO(3) convention); flat proper holonomy
clean (dev.); torsion/gravity conjectural
F7 √6, 11
√2=│i−j│ (order-4 chord), √3=│Im│ order-3; Chebyshev resultant
clean (unconditional)
F8 colour/flavour
clock/shift on ℂ³; ω∈ℚ(√−3); Lie closure dim 8
clean
F9 quadrature
C₃ trig identity (THEOREM); amplitude A=√2 ASSERTED (identification)
identity clean; A asserted
F10 κ
Milnor ¼│[X,Y]│²; [i,j]=2k; unit S³ curvature
clean
F11 Regge–Einstein
G_nat = κ·τ₂ = ½κ(2φ)², identity with named parts; imprint asserted
clean (THEOREM identity; imprint ASSERTED; gravity reading CONJ)
F12 matter lattice
χ(S³)=0; conjugation character; tick eigenvalues (φ)
clean
F13 gauge/parity
commutant &amp; Casimir clean; parity identification COMPARISON
clean (algebra); parity = comparison
F14 U(1)_Y
triality (ℤ/3), duality (ℤ/2 central char); anomaly traces
clean
F15 mass law
Weyl characters; Galois mean; matter-lattice {12,4,4,0}
clean (no mass input)
F16 δ
torsion beat 2π/3−2π/5; arbiter tilt arcsin(√3/3) (R29a)
clean (THEOREM · identification, R29a/b; tier 1 COND on injection premise)
F17 consistency ratios
1/φ³, (13+2√6)/24, ε — native forms matched to ratios
clean (masses = checks only)

Result. No equation is founded on mass–energy equivalence (the contamination audit above is independent of the epistemic downgrades). The former conditional input arccos(1/3) is retired (R29a); the remaining flagged premises are K2 and the standing-lag injection premise, entering only F13 and F16&apos;s tier 1 (δ). Following the review, several physical readings are graded honestly: the two developments are THEOREM under the stated SO(3) convention but their torsion/gravity meaning is CONJECTURE; κ is an exact number with a conjectural gravitational reading; G_nat and the Regge–Einstein equation are a DEFINITION, not an independent prediction; A=√2 (Q=2/3) is ASSERTED; the parity identification is COMPARISON. Measured masses appear nowhere in a derivation — only as checks.
End of Field Equations. Constants and equations regenerated from the 120 vertices of 2I; every value verified symbolically or by exact finite check. The finite-group facts are THEOREM; the gravitational, colour-identification, and parity READINGS are conjecture/comparison per the review. The matter-lattice mass spectrum is {12,4,4,0}. The former conditional arccos(1/3) is retired (R29a: its half-angle is the arbiter tilt); √6 and prime 11 are unconditional (√2=|i−j|, √3=2|Im|). No value was normalized or transformed.

<!-- part: word/endnotes.xml -->

<!-- part: word/fontTable.xml -->

<!-- part: word/footer1.xml -->
THE PRIME FRAMEWORK — Field Equations  ·  page PAGE of NUMPAGES

<!-- part: word/footnotes.xml -->

<!-- part: word/numbering.xml -->

<!-- part: word/settings.xml -->

<!-- part: word/styles.xml -->
