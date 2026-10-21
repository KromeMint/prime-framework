<!-- DERIVED SIDECAR. Not authoritative; the .docx is.
     source: history/Rosetta-17JUL-Archive/The Seven Books/The Work/Old Data For Reference/CurrentFullTheoryV_3(Final)/Corpus/PrimeFramework_FieldEquations.docx
     route:  zip
     regenerate: python3 tools/extract_sidecars.py -->

<!-- part: word/comments.xml -->

<!-- part: word/document.xml -->
THE PRIME FRAMEWORK
Field Equations
The native equations and their dependency structure, with contamination audit. No quantity is founded on mass–energy equivalence.
Grades
THEOREM unconditional · COND given arccos(1/3) · CONS native form vs measured ratio (not axiom–forced).
F1 — Carrier &amp; observer (THEOREM)
carrier = 2I ⊂ ℍˣ,  |2I| = 120  (600-cell);  observer = ℍ (Frobenius-forced)
⟨a,b⟩ = Re(āb),  Euclidean (+,+,+,+)  (unique left-invariant form)
F2 — Tick channel (THEOREM: bistochastic random-unitary)
ℰ(ρ) = Σ_g q(g) L(g) ρ L(g)†,   q = adjacency distribution (12 neighbours, 1/12)
Σ K_g†K_g = I  (TP)   and   Σ K_g K_g† = I  (unital),   K_g = √q(g) L(g)
CP by Kraus form; unital+TP = bistochastic. Fixed-point set = commutant of L(2I) (adjacency generates 2I); Haar (maximally mixed) is fixed. Verified exactly.
F3 — Arrow of time (THEOREM: strict Lyapunov)
S(p_t ∥ Haar) strictly decreasing while p_t ≠ Haar  (discrete H-theorem)
det(ℰ_classical) = 0  (non-invertible);   gap 1−|λ₂| = 1−φ/2 = 1/(2φ²)
Arrow = dissipativity (strict Lyapunov via data-processing + non-invertibility), NOT fixed-point-freeness: the channel has a unique attractor (Haar). Contraction at golden rate φ/2. Verified: S 4.79→0 strictly; det=0.
F4 — Generation grading (THEOREM)
T₃ = C₃-convolution projection,  T₃²=T₃,  spec={0,1},  rank 40 = 120/3
Generation count 3 forced by 3¹∥120 (9∤120). Quantization, not flow.
F5 — Clifford / Dirac (THEOREM)
Clifford:   γ_{vw} = L(unit Im(w·̄v)),   γ² = −I   (imaginary-part map)
Transport:  q(v,w) = w·̄v / |w·̄v|   (full quaternion; used for holonomy F6, F10)
γ² = −I,   {γ_i,γ_j} = −2⟨u_i,u_j⟩ I,   γ_{vw} = −γ_{wv} = γ_{wv}ᵀ  (self-adjoint)
Two distinct native operators: the Clifford γ-map = L(unit Im(w·̄v)) (gives γ²=−I; the full quaternion is NOT pure-imaginary since Re(w·̄v)=φ/2≠0), and the transport q = w·̄v (full, gives the holonomies F6/F10). γ defines the Dirac algebra; q defines parallel transport. A spectral triple; tangent rank 3. Verified exactly.
F6 — Two native curvatures (THEOREM: non-unification)
q(v,w) = w·̄v / |w·̄v|  (the ONE canonical transport for both curvatures)
group:  Hol_△ = q(v₂,v₀)q(v₁,v₂)q(v₀,v₁) = 2π/5  (triangle = tet face; all triangles, order 5)
metric: Hol_link = ∏_{i=0}^{4} q(L_i,L_{i+1}) = 2π/3  (5 cyclically-ordered edge-link vertices; all 720 edges, order 3)
ONE canonical transport q(v,w)=w·̄v/|·| (right-relative) produces BOTH curvatures. GROUP (Dirac): triangle holonomy = 2π/5 (Re(h)=cos36°, order 5, verified all triangles, orientation-invariant). METRIC (gravity): holonomy of the SAME q around the 5 cyclically-ordered edge-link vertices = 2π/3 (Re(h)=−1/2, order 3, verified uniform over all 720 edges). Both forced: q is the forced observer transport (same operator), the loops are forced (triangle = tet face; edge-link = codim-2 hinge). Ratio 5/3; non-unification PROVEN (⟨g₅,g₃⟩=2I). NOTE: an earlier left-relative form (conj(v)w) and an Im-part form were recorded in error — they give 0° and 123.9° respectively and are RETRACTED. The flat Regge deficit ε=7.356° is a flat-ℝ³ angle-sum, NOT a holonomy of q; not a competing native curvature.
F7 — √6 &amp; prime 11 native (THEOREM)
cos(arccos(1/3)/2) = √(2/3) = √6/3   ⇒   √6 = √2·√3 native (half-angle)
cos(ε/2) = −T₅(√(2/3)) = 11√6/27,   11 = |64−52…| = |T₅ coeffs · angle| (Chebyshev-resultant)
11 = |T₅(√(2/3))|·27 = |64−120+45|: the 5-fold Chebyshev resultant of the 3-fold tetrahedral half-angle. Absent from the character table = a resultant, not a representation datum; native, not foreign. Verified symbolically.
F8 — Colour selector (THEOREM: hue circle)
g₃-conjugation cycle type = 6 fixed (colourless) + 38×3 (114 vertices)
3-irrep under g₃: eigenvalues (1,ω,ω²), ω=e^{2πi/3};  1+ω+ω²=0 (colourless sum)
Colour = g₃-conjugation phase, a hue-circle value: the three colours are the C₃ orbit at phases {0,2π/3,4π/3}, summing to zero (achromatic axis). The 3-irrep is a pure colour triplet; colourless states are C₃-trivial (democratic (1,1,1) axis). Not three independent RGB axes — one circle. Verified.
F9 — Koide amplitude identity (THEOREM)
a_k = 1 + A·cos(2πk/3 + δ)   ⇒   Q = Σa_k²/(Σa_k)² = 1/3 + A²/6  (δ-independent, m-free)
comparison only:  √m_k ∝ a_k  ⇒  Q = Σm/(Σ√m)²  (mass-space image; not part of the identity)
Symbolic identity (CAS-verified), containing only the native amplitudes a_k — NO mass. The mass form Q=Σm/(Σ√m)² is the external comparison under √m_k∝a_k, used only in the consistency layer; it is not contained in the derivation.
F10 — Curvature quantum (THEOREM)
curvature = Hol_link(q) = ∏_{i=0}^{4} q(L_i,L_{i+1}) = 2π/3,  q(v,w)=w·̄v/|·|  (forced operator, forced loop)
κ = (π/3)²  (half-holonomy² of the forced 2π/3 curvature)
All 600 cells equilateral (single overlap φ/2, verified) ⇒ regular tetrahedra. Conditional only on the piecewise-flat Regge discretisation.
F11 — Native Regge–Einstein equation (THEOREM, linear response)
(curv_e − Λ) = G_nat·ρ̂_e,   Λ = 2π/3  (per-edge vacuum curvature)
G_nat = κ/gap = 2φ²π²/9 = 5.7420,   gap = 1/(2φ²),   κ/Λ = π/6
ρ̂_e = S(ρ_e ∥ Haar) − ⟨S(· ∥ Haar)⟩   (mean-subtracted relative entropy)
Λ=2π/3 forced (vacuum: uniform forced holonomy). G_nat FORCED: ρ̂ (mean-subtracted relative entropy) relaxes under the forced tick channel at the unique rate φ/2 (gap 1/(2φ²), verified), and linear-response susceptibility = quantum/rate = κ/gap = 2φ²π²/9. φ² enters ONLY via the cascade gap; the curvature itself is rational (C₃). Verified: Bianchi Σ_e L_eρ̂_e=0; Schläfli ΣL dθ=0 EXACTLY (2π/3 group-valued, dθ≡0); Haar vacuum ⇒ curv=Λ uniform (S³); ∥ρ̂∥² monotone↓ (2nd law); source non-circular. All ℚ(√5)+relative entropy; no mass-energy; no arccos(1/3). OPEN: multi-source beyond linear response; not unified with F5/F6 Dirac (2π/5 group vs 2π/3 metric, ratio 5/3).

F12 — Matter as codim-3 defect (THEOREM)
codim ladder:  edge (codim-2) → curvature 2π/3;   vertex (codim-3) → matter
vertex link = icosahedron (12,20);  conjugation rep = 1 ⊕ 3 ⊕ 3′ ⊕ 5  (dims 12)
colour triplet = (3,3′),  tick eigenvalues 4φ (3) and −4/φ (3′);  1,5 colourless
V−E+F−C = 120−720+1200−600 = 0 = χ(S³). Matter is a codim-3 point defect of the same forced left-mult transport whose codim-2 holonomy is curvature. The vertex link (icosahedron) carries the 2I-conjugation rep, decomposing as 1⊕3⊕3′⊕5 (all vector/A₅-descending; verified orthonormal). Transport register = spinor sector (fundamental 2, tick eigenvalue 9.708 = local vertex-tick eigenvalue). Vacuum vertex = trivial defect (link holonomy 0). Map (3,3′,1,5)→SM multiplets is COMPARISON, not derivation.
F13 — ℤ/3 colour grading × su(2)_L (THEOREM); su(3)_c comparison
colour = ℤ/3 clock-shift {P, D=diag(1,ω,ω²)} on ℂ³  (Weyl–Heisenberg / hue circle)
su(2)_L on Imℍ;   [P/D ⊗ I_ℍ, I_{ℂ³}⊗ Imℍ] = 0  exactly  (native gens; commuting tensor factors)
⟨P,D⟩ = finite Heisenberg H₃ (order 27);  Lie-closure dim 6 ≠ 8  ⇒  su(3) NOT Lie-generated
Native colour is the ℤ/3 clock-shift grading on ℂ³ (hue circle), commuting with su(2)_L on ℂ³⊗ℍ (verified for the native generators, basis-invariant). The monomials PᵃDᵇ span traceless M₃ as a vector space but {P,D} do NOT generate su(3) as a Lie algebra (bracket closure 6-dim, verified). su(3)_c is a COMPARISON to the SM colour group, not a native derivation.
F14 — U(1)_Y grading (THEOREM: fractional; CONDITIONAL: absolute)
Y_R ≡ −(t/3 + w/2)  (mod 1),   t = colour triality (ℤ/3),  w = duality (ℤ/2, 2I central char)
t/3 + w/2 + Y ∈ ℤ  (uniform)   ⇒   (SU(3)×SU(2)×U(1))/ℤ₆  at group level
absolute levels: Tr Y = Tr Y³ = 0  (rep-theoretic) + su(2) weight  ⇒  unique (CONDITIONAL on content)
On the irreducible ℂ³⊗ℍ, Schur forces the joint commutant to be scalar (dim 1, verified) — Y is not a generator there but a block-scalar on the reducible multiplet space. Fractional part FORCED by the two native gradings; vector/spinor split {1,3,3′,4′,5}/{2,2′,4,6} each sum-of-squares 60=|A₅|. Absolute integer levels fixed by the anomaly traces Tr Y=Tr Y³=0 (pure representation theory, no mass-energy) + su(2) weight, reducing to a unique solution — but CONDITIONAL on the fermion multiplet content, not yet derived from 2I. The Gell–Mann–Nishijima relation Q=T₃+Y is mass-founded and is NOT used.

Dependency &amp; grade summary
Eq
Content
Grade
F1
carrier 2I, observer ℍ, inner product Re(āb)
THEOREM
F2
tick = bistochastic random-unitary channel
THEOREM
F3
arrow = strict Lyapunov + non-invertible, gap φ/2
THEOREM
F4
T₃=C₃ projection, generation count 3
THEOREM
F5
Dirac D, Clifford γ²=−I, tangent rank 3
THEOREM
F6
two forced holonomies: Hol(D)=2π/5 (group) ≠ Hol_edge(tick)=2π/3 (metric); non-unification
THEOREM
F7
√6 and 11 native (half-angle, Chebyshev-resultant)
THEOREM
F8
colour = ℤ/3 hue circle (1+ω+ω²=0)
THEOREM
F9
amplitude identity Q=Σa²/(Σa)²=1/3+A²/6 (m-free)
THEOREM
F10
κ=(π/3)², curvature=2π/3 (forced holonomy)
THEOREM
F11
(curv−Λ)=G_natρ̂, Λ=2π/3, G=2φ²π²/9
THEOREM
F12
matter = codim-3 vertex defect, lattice 1⊕3⊕3′⊕5
THEOREM
F13
ℤ/3 colour grading × su(2)_L commuting (su(3)_c comparison)
THEOREM
F14
U(1)_Y fractional grading −(t/3+w/2)
THEOREM(frac)/COND(abs)
Contamination audit
Every term above is a group order, character/holonomy angle, entropy, Clifford element, or element of ℚ(√5,√6). No E=mc², no stress-energy-sourced metric, no eigenvalue-promoted-to-mass, no imported Hilbert construct. Measured masses enter only as check values in the consistency layer (Milestone/Proof Stack), never in a derivation.

End of Field Equations. arccos(1/3) no longer enters gravity/curvature (forced to 2π/3); it survives only in the fermion-phase and √6/prime-11 sectors. Matter (F12) and gauge (F13–F14) are native; U(1)_Y absolute levels and the SM multiplet map remain conditional on undecided content. No value was normalised or transformed.

<!-- part: word/endnotes.xml -->

<!-- part: word/fontTable.xml -->

<!-- part: word/footnotes.xml -->

<!-- part: word/numbering.xml -->

<!-- part: word/settings.xml -->

<!-- part: word/styles.xml -->
