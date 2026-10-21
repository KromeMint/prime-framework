<!-- DERIVED SIDECAR. Not authoritative; the .docx is.
     source: history/Rosetta-17JUL-Archive/The Seven Books/The Work/Old Data For Reference/CurrentSpatialDocumentsV_5(Gravity)/PrimeFrameworkFieldEquations_v5.docx
     route:  zip
     regenerate: python3 tools/extract_sidecars.py -->

<!-- part: word/comments.xml -->

<!-- part: word/document.xml -->
THE PRIME FRAMEWORK
Observer-Layer Field Equations v5 — F1–F19 (+ Gravity)
Reflecting the from-scratch re-derivation. Demon-free: no term derives from or presupposes mass–energy equivalence. All quantities are ranks, kernels, characters, holonomy angles, or ℤ[φ] invariants. Recognizable structures (inner product, Born form, eigenvalue) are DERIVED parallels, never injections.

Contents
TOC \h \o &quot;1-2&quot;

1. Term Definitions
Symbol
Object
Type
𝒜
Observer algebra = ℍ (quaternions)
real division algebra (L3)
Γ
Carrier = 2I, 120 unit quaternions (600-cell)
finite group ⊂ SU(2)
⟨a,b⟩
Re(āb), the DERIVED inner product (Hilbert-parallel)
primitive; not imported
H
ℍ-fiber per vertex; dim 480 = 120×4
finite inner-product space
H_im
imaginary-fiber sector; dim 360 = 120×3
carries the vector-3 rep
e_A,e_B
within contributions (applier, agreer)
unit imaginary ∈ 𝒜
z
arbiter = Z(ℍ)∩2I = {±1}
real axis of 𝒜
c
overlap ⟨v_i,v_j⟩ = cosθ
scalar ∈[−1,1]
ρ
overlap density = |c|² (Born-parallel, derived)
scalar ∈[0,1]
ε
frustration deficit = 2π−5·arccos(1/3)
0.128388 rad = 7.3561°
D,Δ,κ
Dirac / shell Laplacian / holonomy scalar
480×480; κ=ε²/4 DERIVED (G1 closed)
T
tick = R_loc∘U; per-cell dispersal form
480×480, non-normal, rank 475
U
coherent transport (edge-supported)
permutation ⊗ fiber-rotation
R_loc
per-cell dispersal = I − P_χ (NOT global rank-3 projector)
rank 475
P_χ
projector onto chirality current = 5 ring-harmonics of co-rotated mode
rank 5
γ
generation leak = (I−P_χ)UP_χ
one-sided selector
P₃,P₃′
isotypic projectors on H_im (dim 75/45)
character-projected over |I|=60
C
order-30 element g₅·v·g₆ (ring⊗servicing)
4 free orbits of 30
δ
charged-lepton phase (mass-facing, bracketed)
12.7356°

2. Structural Identities
Id
Identity
Status
R1
ρ = c² — overlap density; mirrors Born, a derived parallel, NOT an injection
VERIFIED
R2
I = −logρ = −2log|c| — native information (additive, A4-invariant)
FORCED
R3
A² = 2 + 2c — interior amplitude from contribution overlap
VERIFIED
R4
Q = 1/3 + A²/6 = 2/3 + ρ_c/3 — single-space quadrature (NOT Koide)
VERIFIED
R5
ε = 2π − 5·arccos(1/3); 5 tets/edge, 2/face exact
VERIFIED
R6
κ = ε²/4 — CONDITIONAL; from-scratch only P4.1 (flat relational) proven
CONDITIONAL (G1)
R7
c ∈ {±1,±φ/2,±½,±1/2φ,0}; orthogonal shell (c=0) = 30 vertices
VERIFIED
3. Field Equation Set
F1 — Carrier / algebra (DISCHARGED)
𝒜 = ℍ,   L_a(b) = ab injective ∀ a≠0
Registration is left-multiplication (Gram-preserving, continuity-free); injectivity + A4-finiteness ⇒ division algebra ⇒ ℍ (Frobenius + observer selection). Two convergent routes (injectivity; FS-indicator −1 / Schur index 2 over ℚ(φ)). States live in ℍ-fibers over the 600-cell, with inner product Re(āb) — the derived Hilbert-parallel.
F2 — Independence / quadrature (DISCHARGED)
A = √2  ⇔  ⟨e_A,e_B⟩ = 0  ⇔  Q = 2/3
A² = |e_A+e_B|² = 2 + 2⟨e_A,e_B⟩ in the single registration space. Independence = single-space orthogonality (not tensor factorization; the tensor reading inverts the correlation sign). Realized: c=0 shell = 30, Re(īj)=0. Off-orthogonality: Q = 2/3 + ρ_c/3. This is the single-space quadrature identity; the mass-space Koide relation is its image under an amplitude→mass transposition that is NOT taken.
F3 — Dirac square / curvature (DERIVED, G1 closed)
D² = Δ + κ,   κ = (ε/2)² = ε²/4,   ε = 2π − 5·arccos(1/3)
P4.1 (proven): the exact relational connection telescopes to identity — flat, κ=0 — so curvature is carried only by the frustrated connection. P4.2–4: coherent orientation about the arbiter axis yields a uniform holonomy scalar; the value ε²/4 was NOT re-derived from scratch (it needs the plaquette holonomy of an assigned spin-connection = the unconstructed G1 object). κ is an angle-of-rotation-squared, NOT Riemannian R/4 and NOT an eigenvalue.
F4 — Tick evolution (VERIFIED, latched dispersal form)
T = (I − P_χ)(1 + (φ/2)·U_adj),   rank(T) = 475/480
Corrected form (audit-driven). The transport is OVERLAP-WEIGHTED (R7): self-overlap c=1 (the latch — node-latching) plus edge-overlap c=φ/2 per neighbour (the hop). Both coefficients are the native overlaps, not free choices; the latch:hop ratio is 1 : φ/2 = 2/φ, a golden ratio. The self term makes the transport simultaneously FULL-RANK and NON-UNITAL (a pure permutation is a partial isometry — no arrow; a pure edge-sum is rank-deficient). Composed with the per-cell dispersal (I − P_χ): rank 475, non-unital (sv ∈ [1/φ, 10.71]), cokernel exactly P_χ (F6). One operator carries BOTH the chirality current and the native entropy arrow (F5). The latch coefficient = self-overlap c=1 is the atomic tick unit (A2b); no free parameter remains.
F5 — Entropy gradient / discrete H-theorem (VERIFIED)
S(Tⁿ⁺¹ρ) − S(Tⁿρ) = −Γ_n,   Γ_n ≥ 0 (monotone)
Repeated tick action drives von Neumann entropy strictly monotone (ρ₀ = I/480; 6.17→5.80→5.67→5.55→5.45→5.37 over 5 ticks). Non-conserved gradient generated by the non-unital directed part of T — the native arrow of time. Independent of L3 (routed through injectivity, not entropy conservation).
F6 — Chirality continuity (VERIFIED, cokernel)
J_χ = coker(T) = P_χ,   dim J_χ = 5
Correction (audit-driven). The chirality current is the cokernel of T — the unregisterable OUTPUT mode (the mode T cannot produce) — NOT the kernel. Verified: coker(T) = P_χ exactly (principal cosines [1,1,1,1,1]). The deleted direction V_i k V_i⁻¹ takes exactly 30 distinct values = the c=0 equatorial shell (four global H30 circuits carry these; 120 = 4×30). The single co-rotated mode resolves into 5 ℤ/5 ring-harmonics (30 = 5×6) — a harmonic count, not an orbit count; dim = 5 = |ring|. Character [0,⅓,⅓,⅓]. Circulation, precisely: ker(T) = U⁻¹(P_χ) ≠ coker(T) = P_χ because [P_χ,U] = 1.64 ≠ 0. The in-mode and out-mode differ by the transport — that difference IS the circulation. Charge returns at ring period 5. The 2-fold deck sign ([P₅,deck]=0, flips per 6 ring-cycles) labels the 5 with sign(δ) (F7) parity, not changing the count.
F7 — Sign torsor (FORCED, mod G4)
sign(δ) ∈ ℤ₂-torsor, trivialized by T
sign(δ) is C₂-odd; the centrally-symmetric carrier (−1∈2I) is C₂-even, so no static functional sets it. Only A2/A3 carry an arrow (A4,A5 C₂-even; A1 forbids symmetrizing) — the tick is the sole native orientation-carrier (G4). The stabilizer of the 5-fold arbiter axis is D₅ (order 10): five ring-reversing order-2 flips give a FREE ℤ₂-torsor; the directed tick supplies the basepoint. Within-order / ring-traversal / pole-swap are the same five flips — one bit.
F8 — Generation grading + temporal resolution (VERIFIED + G2 closed)
γ = (I − P_χ) U P_χ,   γ SELECTS 3 over 3′
Revised from source. Against the true isotypic blocks (P₃ dim 75, P₃′ dim 45, character-projected over |I|=60) with left-mult (non-conjugation, non-I-equivariant) transport: ‖G|₃‖=0.358, ‖G|₃′‖=0.059, ratio 6.05, per-dim 3.6, cross ‖P₃′GP₃‖=0.061. γ SELECTS the 3 block for every transport tested — direction forced and robust. But 3′ is NOT annihilated (active ~1/6) and the cross term is nonzero: γ is a one-sided selector, not the clean projector-difference P₃−P₃′. The prior exact-annihilation claim (3′→10⁻¹²) is WITHDRAWN. Non-circularity: the transport is left-multiplication, hence non-I-equivariant, which is exactly what lets it grade the conjugation-isotypic blocks; a static I-equivariant operator provably cannot.
Resolution is temporal. γ (spatial) selects the block; the 3-fold RESOLUTION into generations is the temporal C₃ (generation factor of H6 = C₂×C₃, C₆⊄I), which commutes with the spatial I-action (Schur) and acts on the block&apos;s multiplicity space — orthogonal to γ. ring(5)×H6(6)=30 coprime. The count 3 rests on A3 (three observer-roles); the explicit temporal-C₃ operator is Open (O2/G2).
F9 — Charged-lepton phase (CARRIED, mass-facing, bracketed)
|δ| = 12° + ε/10 = 12.7356°
Base 12° = gcd(72°,60°) = 2π/30 (ring-5 × servicing-6 beat; lcm→360° = 30 steps). Correction ε/10 = 0.7356° (deficit over ten ring nodes). Pure angle-arithmetic, demon-free. The 0.3% agreement with the charged-lepton spectrum is BRACKETED per A1 — never used natively (O5).
F10 — Global orbit decomposition (FORCED, new)
C = g₅·v·g₆,   |C| = 30,   120 = 4 × 30 (free)
Left(order-5)⊗right(order-6) actions commute ⇒ C has order lcm(5,6)=30; C acts freely on the 120 vertices ⇒ four disjoint H30 circuits (verified: C³⁰=id, no fixed points). These are the ring×servicing structure at carrier scale, and they carry the 30 co-rotated directions of F6. The circuit is 2-fold (antiperiodic at 30, exact return at 60 = deck): the sign per 30 ticks is the F7 torsor, not a modifier of dim J_χ.
F11 — Frustration structure (DERIVED, G1)
ε_internal = 2π − 5·arccos(1/3) = 7.356° ∈ ℚ   (edge deficit, resolvable)
ε_global = 2π/5 = 72° ∈ ℚ(√5) = [g₅,g₃]   (order-10, never resolves)
Two frustrations, field-orthogonal. Internal: the 5-tets-per-edge deficit ε, a 1-cochain (cos=1/3, tetrahedral, ℚ), dispersed by the arbiter to edges as κ=ε²/4. External: the commutator [g₅,g₃] of the 5-fold and 3-fold sectors, a nonzero 2-cochain (72°, order-10, ℚ(√5)) = the nonsplit 2I→A₅ extension class; ⟨g₅,g₃⟩=2I ⇒ the two sectors NEVER unify (PROVEN). 4-clock spin-holonomy = {+1,+1,+1,−1} (invariant, one deck-odd clock); √deck = order-4 equatorial swap (swap²=deck), √deck 30-shell = 10 H₆ = 10×(H₃⊕inv-H₃). Winding set {6,10,12,15}, spread 45×(2π/5), both invariant.
F12 — Temporal servicing projector (DERIVED, G2)
T₃ = C₃-convolution,   T₃² = T₃,   spec(T₃)={0,1},   rank = 40 = 120/3
Generation is a PROJECTION (quantization), not a flow: one application resolves the servicing coset, no residue. Idempotent onto the 40 C₃-invariant states (40 cosets of size 3). Count 3 FORCED by 3¹∥120 (9∤120): the servicing sector cannot exceed C₃. Field ℚ (cos120°=−1/2), shared with internal ε. Contrast F4 (tick): a CONTRACTION (λ₁=φ/2), continuous intra-generation flow. F12 is inter-generation quantization.
F13 — Mass-energy locus (NATIVE characterization, O5)
gap = (2−φ)/2 ∈ ℚ(√5)  [algebra]   ∥   cos(ε/2) = 11√6/27 ∈ ℚ(√6)  [embedding]
coupling magnitude = κ_hol/gap = 11(3√6+√30)/27 = 5.2253   (forced algebraic)
Density (info-density, group-native, ℚ(√5)) and curvature holonomy (embedding-native, ℚ(√6)) are sector-orthogonal in ℚ(√5,√6). Mass–energy coupling native given arccos(1/3): 11 = |T₅(√(2/3))|·27 (5-fold Chebyshev resultant of the 3-fold angle) and √6=√2·√3 (half-angle) are both native. NOT fundamental; the one conditional is the flat-cell Regge choice. The prime 11 is absent from the character table (class sizes {1,1,12×4,20×2,30}, degrees {1,2,2,3,3,4,4,5,6}, orders {1,2,3,4,5,6,10}) — not a representation datum, but it IS native: 11 = |T₅(√(2/3))|·27, the Chebyshev-resultant of the native 5-fold ring on the 3-fold tetrahedral half-angle (gcd(11,27)=1). arccos(1/3) = regular 3-simplex dihedral = arccos(1/d)|_{d=3}, cells regular (single overlap φ/2, verified), d=3=dim(S³) native ⇒ arccos(1/3) DERIVED, CONDITIONAL on the piecewise-flat Regge cell discretization. Contamination audit: all terms are angles, holonomy real-parts, group orders, ℤ[φ]/ℚ(√6) elements — no mass-energy term, no T_μν, no G.
F14 — Signature / geometry class (NATIVE result)
native metric Re(āb) on ℍ = EUCLIDEAN (+,+,+,+); tick transport (left-mult) ∈ SO(4)
Lorentzian (−,+,+,+): minus = ψ=−1/φ (M eigenvalue) on the scaling/rung module ONLY
The observer layer is Euclidean-information-geometric, NOT Lorentzian. Space = curved S³ (600-cell, κ=ε²/4); “time” = the cascade scaling direction (M-rung, ×φ), a monotone order parameter (λ₀=1 non-closure), not a signed coordinate. The single native minus (ψ=−1/φ, Galois eigenline of M) lives on the exponent/scaling module, transverse to ℍ. VERIFIED: left-multiplication by unit quaternions preserves |q| ⇒ tick ∈ SO(4) (Euclidean), NOT SO(3,1); its real↔imaginary block is antisymmetric w.r.t. δ (Euclidean), not η (Lorentz). Hence ∇g≠0 for diag(−1,+,+,+): metric-compatibility with a Lorentzian metric FAILS for the native transport. Lorentzian signature (the causal light-cone structure) is therefore conditional on the arccos(1/3) flat-cell input, from which √6 and 11 (both native) also descend. Corollary: spacetime-with-causal-structure is emergent; it is what the Euclidean information layer becomes when the mass-energy (embedding) coupling is switched on. All native objects here are ℚ(√5); no contamination.
F15 — Time coupling (NATIVE, [T,M]=0)
T = (I−P_χ)(I + (φ/2)U_adj) ∈ ℂ[2I]  (non-central: spatial dynamics)
M ∈ Z(ℂ[2I]),  spec(M) = φ·spec(Z_shell)  (central: scaling-time, ×φ)
[T, M] = 0  (EXACT; M central ⇒ commutes with all of ℂ[2I])
Φ(s,τ) = e^{sT} M^τ = M^τ e^{sT}  (two-parameter joint evolution, abelian in τ)
The dilation M (×φ on the central class-sum spectrum) is realizable as a CENTRAL element of ℂ[2I] (a ℤ[φ]-combination of class sums whose spectrum is φ×the shell spectrum). The center commutes with all of ℂ[2I] by definition, so [T,M]=0 EXACTLY for the non-central tick T (verified: [class-sum, L(g₅)]=0). Consequences: (i) M advances UNIFORMLY across every isotypic block (central ⇒ M|block = φ·1), a global clock; (ii) e^{sT} and M^τ never obstruct — intra-generation tick (s, rate φ/2) and inter-generation rung (τ, ×φ) are commuting one-parameter groups; (iii) at λ₀=1 (Haar, non-closure) M reseeds τ→τ+1. On the center T and M are simultaneously diagonal (commutative algebra, dim 9); on the full algebra M central ⇒ exact commutation. Time is coupled as a central, uniformly-advancing generation-parameter commuting with all local spatial dynamics. All ℚ(√5); no mass-energy term.
F16 — Dirac spectral triple / emergent dimension (NATIVE)
D = Σ_{w~v} γ_{vw},   γ_{vw}=L(Im(v̄w)/|Im(v̄w)|),   γ_{vw}=−γ_{wv}=γ_{wv}^T
γ_{vw}² = −I,   {γ_i,γ_j} = −2⟨u_i,u_j⟩ I   (Clifford, verified)
rank{u_e} = 3  ⇒  tangent dim = 3+1;   N(λ)~λ^{d_s}, d_s ≈ 1  (Weyl, stable)
Result. The native Dirac operator on the golden graph (edge Clifford connection γ_{vw}, quaternionic 4-spinors) satisfies the Clifford relations exactly (γ²=−I, anticommutator = −2⟨u_i,u_j⟩I). The edge directions span rank 3 (the imaginary/S³ tangent) → TANGENT (Clifford) dimension 3, i.e. 3+1 with the tick. The Weyl eigenvalue-counting exponent is d_s≈1 (single-cell 1.55, multi-cell →1.0, stable, asymptotic regime reached). Tangent dimension (3+1) ≫ spectral dimension (~1–2): NATIVE DIMENSIONAL REDUCTION — the signature independently found in CDT and asymptotic safety, here derived from group + mirror-gluing, no metric, no √6. Contamination audit: inputs are adjacency, conjugation, unit-imaginary edge directions (ℍ/ℚ(√5)); no mass-energy term.
F17 — Mirror gluing connector (NATIVE)
deck: q↦−q (order 2, central);   conj: q↦q̄ (order 2, anti-automorphism)
σ = deck∘conj : q ↦ −q̄,   σ²=1,   Fix(σ) = {Re q = 0} = 30 equatorial (√deck shell)
The inter-cell gluing is the composite of the two native order-2 mirrors: the spinor mirror (deck, q↦−q) and the orientation mirror (conjugation, q↦q̄, an anti-automorphism reversing products). Their product σ=−q̄ is an involution whose fixed locus is EXACTLY the 30 equatorial (Re=0) vertices — the √deck shell (all order-4, swap²=deck). The connector is thus DERIVED from the two mirrors, not posited, and its fixed boundary is the framework&apos;s own equatorial shell. ε_global=[g₅,g₃] (order 10) is a distinct chiral connector (uniform 12×10 orbits), type-correct for the temporal (irreversible) seam; σ is type-correct for the spatial (involutive) seam. Causal interval Δs²=Δτ²−d_graph² native Lorentzian (signature (−,+,+,+), reverse-triangle verified). All ℚ(√5); no mass-energy.
F18 — Fermion spectrum: color-corrected Koide (NATIVE)
√m_k ∝ 1 + A cos(2πk/3 + δ),   Q = Σm/(Σ√m)² = 1/3 + A²/6
A² = observer count:  A=√2 (colorless) ⇒ Q=2/3;   A=√3 (3 color obs) ⇒ Q=5/6
δ = 12° + ε/10 + cε,   c=0 (charged leptons),  c=2 (neutrinos)
Result. The Koide amplitude A is the observer-count square-root: single colorless observer → A=√2 (F2 quadrature, real+imag), giving Q=2/3 EXACT for charged leptons (δ=12.7356° matches measured 12.7328° to 0.003°) and neutrinos (δ_ν=12+21ε/10, Q_ν=2/3, Δm² ratio to 0.67%). Three color observers (native su(3), ℤ/3 slot) → A=√3, giving Q=5/6 for up-quarks (measured 0.849, scheme range 0.845–0.887 brackets 5/6). Isospin splitting A²_up − A²_down = 1/√2 (native F2, 0.001 match; sub-scheme-noise). Q(A)=1/3+A²/6 verified symbolically; constants {1/3, 6=2·3, A²}, primes {2,3}, NO mass-energy in derivation (masses used only to check, not derive). Open: c-offset origin (0 vs 2), absolute down-quark A² (scheme-gated), forcing of 1/√2 splitting by T₃=±1/2.
F19 — Native gravity: Regge–Einstein equation
S_Regge = Σ_e ε_e L_e = 720ε   (gravitational action, N_edges=720)
ε_e = Λ_nat + G_nat · ρ̂_e   (native Einstein equation, Regge 3-manifold)
G_nat = κ/gap = ε²φ²/2 = 0.021577;   Λ_nat = 6ε/5 = 0.154066;   κ=(ε/2)²
ρ̂_e = S(ρ_e ∥ Haar) − ⟨S(·∥Haar)⟩   (mean-subtracted relative entropy)
Result. Curvature = frustration deficit ε_e on edge-hinges (codim-2, Regge). Coupling G_nat = curvature-quantum κ=(ε/2)² over cascade spectral gap 1/(2φ²) = ε²φ²/2. Source ρ̂_e = local relative entropy of the cascade state vs Haar, mean-subtracted (couples to inhomogeneity; the Haar-trace ⟨S⟩ is absorbed into Λ). Cosmological constant Λ_nat = 6ε/5 from edge/cell ratio 720/600. Verified: (1) discrete Bianchi Σ_e L_e ρ̂_e = 0 (Gauss–Bonnet, total curvature conserved, source-independent); (2) Schläfli identity Σ_e L_e dε_e = 0 confirmed on the regular tetrahedral cell (dihedral arccos(1/3), O(h²) residual); (3) Haar vacuum ρ̂=0 ⇒ ε_e=Λ uniform (S³, de Sitter, degree-12); (4) 2nd law: ∥ρ̂∥² monotone decreasing under cascade ⇒ matter curves space, cascade relaxes curvature to Λ. Source non-circular (ρ̂ depends only on cascade + Haar, independent of ε). No mass-energy: all ℚ(√5) + relative entropy. NOT unified with native Dirac D (F16); Regge-curvature and spectral-triple curvature remain separate — OPEN.

4. Dependency Structure
A4 (finite) + L3′ (reg=mult) → F1 (𝒜=ℍ) → F2 (A=√2, Q=2/3).
A2 (adjacency) → F4 (tick T) → { F3 (D²=Δ+κ), F5 (entropy), F6 (chirality current), F7 (sign torsor), F8 (generation leak γ) }.
Carrier structure → F10 (4×H30); F10 carries the 30 co-rotated directions feeding F6. ε → F9 (|δ|, bracketed).
F4 (the tick) is the single dynamical generator; F3, F5, F6, F7, F8 are its consequences. F8 is the leak of F6, selecting the 3 block spatially; temporal C₃ resolves it. F6.4 (coaxial additivity) is a prerequisite lemma for F2. F9 sits at the mass-facing boundary.
5. Status Summary
Eq
Content
Status
F1
𝒜 = ℍ, injective registration
DISCHARGED (L3′, A4)
F2
A=√2 ⇔ orthogonality ⇔ Q=2/3
DISCHARGED (single-space, no mass)
F3
D² = Δ + κ, κ=(ε/2)² = ε²/4
DERIVED: Regge edge-deficit ε=2π−5arccos(1/3) → SU(2) spinor half-angle², exact
F4
T=(I−P_χ)(1+(φ/2)U_adj) overlap-weighted, rank 475
VERIFIED
F5
monotone entropy gradient
VERIFIED
F6
chirality current = coker(T) = P_χ (dim 5), circulating
VERIFIED
F7
sign(δ) = ℤ₂-torsor trivialized by T
FORCED (mod G4)
F8
γ SELECTS 3; T₃=C₃-projection RESOLVES (rank 40=120/3)
VERIFIED + G2 CLOSED; count 3 forced by 3¹∥120
F9
|δ| = 12.7356°
CARRIED (mass-facing, bracketed)
F10
4×H30 orbit decomposition
FORCED / VERIFIED (new)
F11
two frustrations: ε∈ℚ (internal, κ=ε²/4); ε_global=2π/5∈ℚ(√5) (external, [g₅,g₃], never resolves)
DERIVED / PROVEN non-unification
F12
T₃=C₃ projection, rank 40=120/3, count 3 forced by 3¹∥120
DERIVED (G2)
F13
mass locus native given arccos(1/3); coupling 11(3√6+√30)/27; 11=|T₅(√(2/3))|·27 (Chebyshev-resultant, native)
NATIVE (O5)
F14
observer layer EUCLIDEAN (tick∈SO(4)); Lorentzian (−,+,+,+) conditional on arccos(1/3) (ψ=−1/φ on scaling module, tick not SO(3,1))
NATIVE result
F15
[T,M]=0 exact: M central (scaling-time ×φ), T non-central (spatial); joint Φ(s,τ)=e^{sT}M^τ
NATIVE (time coupled)
F16
Dirac D=Σγ_{vw} (Clifford verified); tangent dim 3+1, Weyl spectral dim ~1 → dimensional reduction
NATIVE
F17
gluing σ=deck∘conj=−q̄, Fix=30 equatorial (√deck); ε_global chiral temporal
NATIVE
F18
color-Koide Q=1/3+A²/6, A=√(obs): leptons √2→Q=2/3, quarks √3→Q=5/6; δ=12+ε/10+cε
NATIVE (fermion spectrum)
F19
Regge–Einstein ε_e=Λ+G_natρ̂_e, G_nat=ε²φ²/2, Λ=6ε/5, ρ̂=S(·∥Haar)−mean; Bianchi+Schläfli verified
NATIVE (gravity)
6. Contamination Audit
Every equation is demon-free: no term derives from or presupposes mass–energy equivalence. Named parallels are derived, not injected — the inner product is Re(āb) (Hilbert-parallel), ρ=c² mirrors the Born form (overlap density), and the reduced trace 2·Re mirrors an eigenvalue (character value in ℤ[φ], no scalar mass to promote). κ (F3) and all tick/leak spectra are holonomy/rank/kernel quantities, never masses. F9 is the sole mass-facing quantity and is explicitly bracketed.

End. No value was normalized or transformed.

<!-- part: word/endnotes.xml -->

<!-- part: word/fontTable.xml -->

<!-- part: word/footnotes.xml -->

<!-- part: word/numbering.xml -->

<!-- part: word/settings.xml -->

<!-- part: word/styles.xml -->
