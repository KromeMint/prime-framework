<!-- DERIVED SIDECAR. Not authoritative; the .docx is.
     source: history/Rosetta-17JUL-Archive/The Seven Books/The Work/Old Data For Reference/Current Standing Documents V_2/PrimeFrameworkFieldEquationsCurrent.docx
     route:  zip
     regenerate: python3 tools/extract_sidecars.py -->

<!-- part: word/comments.xml -->

<!-- part: word/document.xml -->
THE PRIME FRAMEWORK
Observer-Layer Field Equations — Current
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
480×480; κ gated G1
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
F3 — Dirac square / curvature (CONDITIONAL, gated G1)
D² = Δ + κ,   κ = (ε²/4)·1   (coherent orientation)
P4.1 (proven): the exact relational connection telescopes to identity — flat, κ=0 — so curvature is carried only by the frustrated connection. P4.2–4: coherent orientation about the arbiter axis yields a uniform holonomy scalar; the value ε²/4 was NOT re-derived from scratch (it needs the plaquette holonomy of an assigned spin-connection = the unconstructed G1 object). κ is an angle-of-rotation-squared, NOT Riemannian R/4 and NOT an eigenvalue.
F4 — Tick evolution (VERIFIED, latched dispersal form)
T = (I − P_χ)(w·1 + U_sum),   w ∈ (0,1],   rank(T) = 475/480
Corrected form (audit-driven). The transport is latch + hop: a self-loop w·1 (node-latching — the node retains part of its state; “information is node-latched, passive inheritance forced by conservation”) plus the edge-summed hop U_sum. The self-loop is what makes the transport simultaneously FULL-RANK and NON-UNITAL — a pure permutation is a partial isometry (no arrow) and a pure edge-sum is rank-deficient (kernel &gt; 5). Composed with the per-cell dispersal (I − P_χ), the result has rank 475, is genuinely non-unital (sv ∈ [1,13]), and its cokernel is exactly P_χ (F6). This single operator carries BOTH the chirality current and the entropy arrow (F5) — recovering the single-generator claim. Verified w=1: rank 475, coker=P_χ, native arrow present.
F5 — Entropy gradient / discrete H-theorem (VERIFIED)
S(Tⁿ⁺¹ρ) − S(Tⁿρ) = −Γ_n,   Γ_n ≥ 0 (monotone)
Repeated tick action drives von Neumann entropy strictly monotone (ρ₀ = I/480; 6.17→5.80→5.67→5.55→5.45→5.37 over 5 ticks). Non-conserved gradient generated by the non-unital directed part of T — the native arrow of time. Independent of L3 (routed through injectivity, not entropy conservation).
F6 — Chirality continuity (VERIFIED, cokernel)
J_χ = coker(T) = P_χ,   dim J_χ = 5
Correction (audit-driven). The chirality current is the cokernel of T — the unregisterable OUTPUT mode (the mode T cannot produce) — NOT the kernel. Verified: coker(T) = P_χ exactly (principal cosines [1,1,1,1,1]). The deleted direction V_i k V_i⁻¹ takes exactly 30 distinct values = the c=0 equatorial shell (four global H30 circuits carry these; 120 = 4×30). The single co-rotated mode resolves into 5 ℤ/5 ring-harmonics (30 = 5×6) — a harmonic count, not an orbit count; dim = 5 = |ring|. Character [0,⅓,⅓,⅓]. Circulation, precisely: ker(T) = U⁻¹(P_χ) ≠ coker(T) = P_χ because [P_χ,U] = 1.64 ≠ 0. The in-mode and out-mode differ by the transport — that difference IS the circulation. Charge returns at ring period 5. The 2-fold deck sign ([P₅,deck]=0, flips per 6 ring-cycles) labels the 5 with sign(δ) (F7) parity, not changing the count.
F7 — Sign torsor (FORCED, mod G4)
sign(δ) ∈ ℤ₂-torsor, trivialized by T
sign(δ) is C₂-odd; the centrally-symmetric carrier (−1∈2I) is C₂-even, so no static functional sets it. Only A2/A3 carry an arrow (A4,A5 C₂-even; A1 forbids symmetrizing) — the tick is the sole native orientation-carrier (G4). The stabilizer of the 5-fold arbiter axis is D₅ (order 10): five ring-reversing order-2 flips give a FREE ℤ₂-torsor; the directed tick supplies the basepoint. Within-order / ring-traversal / pole-swap are the same five flips — one bit.
F8 — Generation grading / leak (VERIFIED selection)
γ = (I − P_χ) U P_χ,   γ SELECTS 3 over 3′
Revised from source. Against the true isotypic blocks (P₃ dim 75, P₃′ dim 45, character-projected over |I|=60) with left-mult (non-conjugation, non-I-equivariant) transport: ‖G|₃‖=0.358, ‖G|₃′‖=0.059, ratio 6.05, per-dim 3.6, cross ‖P₃′GP₃‖=0.061. γ SELECTS the 3 block for every transport tested — direction forced and robust. But 3′ is NOT annihilated (active ~1/6) and the cross term is nonzero: γ is a one-sided selector, not the clean projector-difference P₃−P₃′. The prior exact-annihilation claim (3′→10⁻¹²) is WITHDRAWN. Non-circularity: the transport is left-multiplication, hence non-I-equivariant, which is exactly what lets it grade the conjugation-isotypic blocks; a static I-equivariant operator provably cannot.
Resolution is temporal. γ (spatial) selects the block; the 3-fold RESOLUTION into generations is the temporal C₃ (generation factor of H6 = C₂×C₃, C₆⊄I), which commutes with the spatial I-action (Schur) and acts on the block&apos;s multiplicity space — orthogonal to γ. ring(5)×H6(6)=30 coprime. The count 3 rests on A3 (three observer-roles); the explicit temporal-C₃ operator is Open (O2/G2).
F9 — Charged-lepton phase (CARRIED, mass-facing, bracketed)
|δ| = 12° + ε/10 = 12.7356°
Base 12° = gcd(72°,60°) = 2π/30 (ring-5 × servicing-6 beat; lcm→360° = 30 steps). Correction ε/10 = 0.7356° (deficit over ten ring nodes). Pure angle-arithmetic, demon-free. The 0.3% agreement with the charged-lepton spectrum is BRACKETED per A1 — never used natively (O5).
F10 — Global orbit decomposition (FORCED, new)
C = g₅·v·g₆,   |C| = 30,   120 = 4 × 30 (free)
Left(order-5)⊗right(order-6) actions commute ⇒ C has order lcm(5,6)=30; C acts freely on the 120 vertices ⇒ four disjoint H30 circuits (verified: C³⁰=id, no fixed points). These are the ring×servicing structure at carrier scale, and they carry the 30 co-rotated directions of F6. The circuit is 2-fold (antiperiodic at 30, exact return at 60 = deck): the sign per 30 ticks is the F7 torsor, not a modifier of dim J_χ.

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
D² = Δ + ε²/4
CONDITIONAL; only P4.1 (flat) proven; κ gated G1
F4
T = (I−P_χ)(w·1+U_sum) latched dispersal, rank 475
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
γ SELECTS 3 (not annihilation); temporal C₃ resolves
VERIFIED selection; resolution OPEN (G2)
F9
|δ| = 12.7356°
CARRIED (mass-facing, bracketed)
F10
4×H30 orbit decomposition
FORCED / VERIFIED (new)
6. Contamination Audit
Every equation is demon-free: no term derives from or presupposes mass–energy equivalence. Named parallels are derived, not injected — the inner product is Re(āb) (Hilbert-parallel), ρ=c² mirrors the Born form (overlap density), and the reduced trace 2·Re mirrors an eigenvalue (character value in ℤ[φ], no scalar mass to promote). κ (F3) and all tick/leak spectra are holonomy/rank/kernel quantities, never masses. F9 is the sole mass-facing quantity and is explicitly bracketed.

End. No value was normalized or transformed.

<!-- part: word/endnotes.xml -->

<!-- part: word/fontTable.xml -->

<!-- part: word/footnotes.xml -->

<!-- part: word/numbering.xml -->

<!-- part: word/settings.xml -->

<!-- part: word/styles.xml -->
