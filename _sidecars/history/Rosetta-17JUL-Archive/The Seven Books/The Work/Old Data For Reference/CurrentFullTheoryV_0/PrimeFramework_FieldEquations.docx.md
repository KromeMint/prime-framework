<!-- DERIVED SIDECAR. Not authoritative; the .docx is.
     source: history/Rosetta-17JUL-Archive/The Seven Books/The Work/Old Data For Reference/CurrentFullTheoryV_0/PrimeFramework_FieldEquations.docx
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
D = Σ_{w~v} γ_{vw},   γ_{vw} = L(Im(̄v w)/|Im(̄v w)|)
γ² = −I,   {γ_i,γ_j} = −2⟨u_i,u_j⟩ I,   γ_{vw} = −γ_{wv} = γ_{wv}ᵀ  (self-adjoint)
A spectral triple; tangent (Clifford) rank 3. Verified exactly.
F6 — Two native curvatures (THEOREM: non-unification)
group curvature:   Hol_△(D) = 2π/5 = ε_global = [g₅,g₃]  (order-10, ℚ(√5))
metric curvature:   Hol_edge(tick) = 2π/3  (order-3 spin holonomy, FORCED, ℚ)
Two forced native holonomies, distinct sectors. GROUP (Dirac): triangle holonomy of the γ-connection = 2π/5 (Re(h)=cos36°, order 5, C₅/φ-sector, verified). METRIC (gravity): edge holonomy of the tick transport (left-mult) around the codim-2 link = 2π/3 (order 3, C₃, cos=−1/2 rational, orientation/reversal-invariant, verified). Both are holonomies of forced native transports; ratio 5/3. Non-unification PROVEN (⟨g₅,g₃⟩=2I). The flat Regge deficit ε=2π−5·arccos(1/3)=7.356° is NOT a native holonomy (requires flat-ℝ³ dihedrals) — reclassified as a flat approximation, not the native curvature.
F7 — √6 &amp; prime 11 native (THEOREM)
cos(arccos(1/3)/2) = √(2/3) = √6/3   ⇒   √6 = √2·√3 native (half-angle)
cos(ε/2) = −T₅(√(2/3)) = 11√6/27,   11 = |64−52…| = |T₅ coeffs · angle| (Chebyshev-resultant)
11 = |T₅(√(2/3))|·27 = |64−120+45|: the 5-fold Chebyshev resultant of the 3-fold tetrahedral half-angle. Absent from the character table = a resultant, not a representation datum; native, not foreign. Verified symbolically.
F8 — Colour selector (THEOREM)
g₃-conjugation cycle type = 6 fixed (colourless, ℤ/6) + 38×3 (114, RGB k∈{0,1,2})
Colour = g₃-conjugation phase slot; 6 fixed = centraliser C(g₃). Observer orientation selects colour. Verified.
F9 — Koide amplitude identity (THEOREM)
√m_k ∝ 1 + A·cos(2πk/3 + δ)   ⇒   Q = Σm/(Σ√m)² = 1/3 + A²/6  (δ-independent)
Symbolic identity (CAS-verified). Native content = amplitude quadrature; “Koide” marks the mass-space image only.
F10 — Curvature quantum (THEOREM)
curvature = tick edge-holonomy = 2π/3 (forced: holonomy of forced transport around forced codim-2 loop)
κ = (π/3)²  (half-holonomy² of the forced 2π/3 curvature)
All 600 cells equilateral (single overlap φ/2, verified) ⇒ regular tetrahedra. Conditional only on the piecewise-flat Regge discretisation.
F11 — Native Regge–Einstein equation (THEOREM, linear response)
(curv_e − Λ) = G_nat·ρ̂_e,   Λ = 2π/3  (per-edge vacuum curvature)
G_nat = κ/gap = 2φ²π²/9 = 5.7420,   gap = 1/(2φ²),   κ/Λ = π/6
ρ̂_e = S(ρ_e ∥ Haar) − ⟨S(· ∥ Haar)⟩   (mean-subtracted relative entropy)
Λ=2π/3 forced (vacuum: uniform forced holonomy). G_nat FORCED: ρ̂ (mean-subtracted relative entropy) relaxes under the forced tick channel at the unique rate φ/2 (gap 1/(2φ²), verified), and linear-response susceptibility = quantum/rate = κ/gap = 2φ²π²/9. φ² enters ONLY via the cascade gap; the curvature itself is rational (C₃). Verified: Bianchi Σ_e L_eρ̂_e=0; Schläfli ΣL dθ=0 EXACTLY (2π/3 group-valued, dθ≡0); Haar vacuum ⇒ curv=Λ uniform (S³); ∥ρ̂∥² monotone↓ (2nd law); source non-circular. All ℚ(√5)+relative entropy; no mass-energy; no arccos(1/3). OPEN: multi-source beyond linear response; not unified with F5/F6 Dirac (2π/5 group vs 2π/3 metric, ratio 5/3).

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
colour = g₃-phase (6+38×3)
THEOREM
F9
Koide Q=1/3+A²/6
THEOREM
F10
κ=(π/3)², curvature=2π/3 (forced holonomy)
THEOREM
F11
(curv−Λ)=G_natρ̂, Λ=2π/3, G=2φ²π²/9
THEOREM
Contamination audit
Every term above is a group order, character/holonomy angle, entropy, Clifford element, or element of ℚ(√5,√6). No E=mc², no stress-energy-sourced metric, no eigenvalue-promoted-to-mass, no imported Hilbert construct. Measured masses enter only as check values in the consistency layer (Milestone/Proof Stack), never in a derivation.

End of Field Equations. arccos(1/3) no longer enters gravity/curvature (forced to 2π/3); it survives only in the fermion-phase and √6/prime-11 sectors. No value was normalised or transformed.

<!-- part: word/endnotes.xml -->

<!-- part: word/fontTable.xml -->

<!-- part: word/footnotes.xml -->

<!-- part: word/numbering.xml -->

<!-- part: word/settings.xml -->

<!-- part: word/styles.xml -->
