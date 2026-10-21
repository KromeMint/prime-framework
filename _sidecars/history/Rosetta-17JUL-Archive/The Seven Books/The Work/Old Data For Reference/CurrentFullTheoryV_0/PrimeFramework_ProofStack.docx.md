<!-- DERIVED SIDECAR. Not authoritative; the .docx is.
     source: history/Rosetta-17JUL-Archive/The Seven Books/The Work/Old Data For Reference/CurrentFullTheoryV_0/PrimeFramework_ProofStack.docx
     route:  zip
     regenerate: python3 tools/extract_sidecars.py -->

<!-- part: word/comments.xml -->

<!-- part: word/document.xml -->
THE PRIME FRAMEWORK
Proof Stack — A Graded Progression
Each result labelled THEOREM (forced from axioms; gravity now included), CONDITIONAL (arccos(1/3), now fermion-sector only), or CONSISTENCY (native form vs measured ratio, not axiom–forced). No quantity is founded on mass–energy equivalence.
0. Grades
Grade
Warrant
THEOREM
Deductive proof or exact symbolic/finite verification; unconditional.
CONDITIONAL
Deductive given arccos(1/3); now only the fermion phase and √6/prime-11 (gravity is forced).
CONSISTENCY
Numerical agreement within band; explicitly not a derivation.
1. Dependency DAG
Result
Grade
Consumes
T1 Carrier 2I
THEOREM
axioms
T2 Observer ℍ
THEOREM
T1
T3 Inner product Re(āb)
THEOREM
T2
T4 Tick channel (bistochastic)
THEOREM
T1,T3
T5 Arrow (strict Lyapunov)
THEOREM
T4
T6 Generation count 3
THEOREM
T1
T7 √6 native
THEOREM
half–angle
T8 Prime 11 native
THEOREM
T7,Chebyshev
T9 Clifford / Dirac
THEOREM
T1,T3
T10 Dirac holonomy=2π/5
THEOREM
T9
T11 Schläfli identity
THEOREM
flat cells
T12 Colour=g₃–phase
THEOREM
T1
T13 Koide identity
THEOREM
T3
T14 curvature=2π/3
THEOREM
T4 (tick transport)
T15 κ=(π/3)²
THEOREM
T14
T16 Regge–Einstein
THEOREM
T15,T5,T11
K1 arccos residual (fermion)
CONDITIONAL
fermion δ, √6/11
S1 Q leptons=2/3
CONSISTENCY
T13
S2 Q down=0.746
CONSISTENCY
T13,T12
S3 phase law
CONSISTENCY
T5,T6
S4 sin²θ_W=1/φ³
CONSISTENCY
T5

2. Theorems
T1 — Carrier
Statement. The finite carrier forced by a non–commutative division–algebra observer with icosahedral adjacency is 2I, |2I|=120.
Premises. observer = associative division algebra; icosahedral (A5) adjacency.
Proof. ℍ unique by Frobenius; its finite unit subgroup containing A5 is 2I. The 120 unit quaternions close under multiplication (finite check).
T2 — Observer / registration
Statement. Observer is ℍ; registration is left–multiplication L(g)∈SO(4).
Premises. T1.
Proof. Frobenius forces ℍ. |gq|=|q| so L(g)∈SO(4) (finite check on generators). Right–multiplication reverses the A2 product order.
T3 — Inner product
Statement. ⟨a,b⟩=Re(āb) is the unique left–invariant real bilinear form; Euclidean (+,+,+,+).
Premises. T2.
Proof. Unique invariant symmetric form under L(SO(4)); Re(āa)=|a|²&gt;0. Born–like overlap DERIVED cold; no mass–energy.
T4 — Tick channel (bistochastic random–unitary)
Statement. The tick is ℰ(ρ)=Σ_g q(g) L(g)ρL(g)† with q the adjacency distribution. ℰ is completely positive, trace–preserving, AND unital — a bistochastic random–unitary channel.
Premises. T1,T3; Kraus K_g=√q(g)L(g).
Proof. CP by Kraus form (Stinespring). Σ K_g†K_g=I and Σ K_g K_g†=I both verified exactly (each L(g) unitary, q a probability distribution). Hence unital+TP = bistochastic. Fixed point set = commutant of L(2I) (adjacency generates 2I); maximally–mixed Haar is fixed.
T5 — Arrow of time (strict Lyapunov, non–invertible)
Statement. On the classical marginal, relative entropy S(p_t∥Haar) is a strict Lyapunov function (strictly decreasing while p≠Haar), the channel is non–invertible (det=0), and the contraction rate is φ/2 (spectral gap 1−φ/2=1/(2φ²)).
Premises. T4.
Proof. Double–stochasticity ⇒ data–processing: S(p∥Haar) monotone non–increasing, strict off the fixed space (verified 4.79→0 strictly). det(C)=0 (verified) ⇒ no inverse dynamics = structural irreversibility. |λ₂|=φ/2 exactly (verified). NOTE: the arrow is dissipativity (Lyapunov + non–invertibility), NOT fixed–point–freeness; the channel has a unique attractor (Haar).
T6 — Generation count
Statement. Exactly 3 generations, forced by 3¹∥120.
Premises. T1; servicing projector T₃=C₃–convolution.
Proof. T₃ idempotent, spectrum {0,1}, rank 40=120/3 (finite check). Servicing sector is C₃ and cannot enlarge to C₉ (9∤120). Divisibility fact, not a fit.
T7 — √6 native
Statement. √6=√2·√3 native: cos(arccos(1/3)/2)=√(2/3)=√6/3.
Premises. half–angle identity.
Proof. cos(θ/2)=√((1+1/3)/2)=√(2/3)=√6/3 (exact). Since arccos(1/3) is the tetrahedral dihedral (K1), √6 descends from it.
T8 — Prime 11 native
Statement. 11=|T₅(√(2/3))|·27; cos(ε/2)=−T₅(√(2/3))=11√6/27.
Premises. T7; Chebyshev T₅ (order–5 native ring).
Proof. T₅(x)=16x⁵−20x³+5x at x=√(2/3) gives (64−120+45)√6/27=−11√6/27 (verified symbolically). 11=|64−120+45|, the resultant of the 5–fold map on the 3–fold angle. Absent from the character table = a resultant, not a representation datum; native, not foreign.
T9 — Clifford / Dirac
Statement. D=Σ_{w~v}γ_{vw}, γ_{vw}=L(unit Im(̄v w)) satisfies γ²=−I, {γ_i,γ_j}=−2⟨u_i,u_j⟩I, γ_{vw}=−γ_{wv}=γ_{wv}ᵀ.
Premises. T1,T3.
Proof. γ=L(u), u unit imaginary ⇒ γ²=L(u²)=L(−1)=−I. Anticommutator = polarisation of u²=−|u|². Edge–oddness/symmetry are finite checks. A spectral triple; tangent (Clifford) rank 3.
T10 — Dirac holonomy = 2π/5 (group curvature)
Statement. The triangle holonomy of the γ–connection is exactly 2π/5 = ε_global, an order–10 element ([g₅,g₃], the nonsplit 2I→A₅ class).
Premises. T9; a minimal triangle (tet face).
Proof. Holonomy h = q(v₂,v₀)q(v₁,v₂)q(v₀,v₁) with q(v,w)=conj(v)w/|·|. Verified: Re(h)=cos36°, angle=72°=2π/5 exactly, order 5 in 2I. This is the GROUP (cohomological) curvature, distinct from the METRIC curvature = tick edge-holonomy 2π/3 (T14). Ratio 5/3. Non–unification inherited from ⟨g₅,g₃⟩=2I.
T11 — Schläfli identity
Statement. For the regular tetrahedral cell, Σ_e L_e dθ_e=0 to first order under edge–length variation (discrete contracted Bianchi).
Premises. regular–tet geometry.
Proof. With correct interior dihedral angles, Σ_e L_eΔθ_e=O(h²) (verified: residual/h→0 linearly). Flat–space Schläfli is exactly zero; this makes δS/δL_e=ε_e and forces source conservation.
T12 — Colour = g₃–phase
Statement. Colour is the g₃–conjugation phase slot: 6 fixed points (colourless = ℤ/6 charge axis) + 38 three–cycles (114 vertices, RGB phase k∈{0,1,2}).
Premises. T1; order–3 element g₃.
Proof. Conjugation permutation has cycle type 6·1+38·3 (verified). The 6 fixed points = centraliser C(g₃), order 6. Observer orientation relative to g₃ selects colour.
T13 — Koide identity
Statement. For √m_k∝1+A cos(2πk/3+δ): Q=Σm/(Σ√m)²=1/3+A²/6, identically in δ.
Premises. T3 quadrature; 3–phase ansatz.
Proof. Σ(1+A cos)=3, Σ(1+A cos)²=3+3A²/2 ⇒ Q=1/3+A²/6 (CAS–verified, δ–independent). Native content is amplitude quadrature; imports no mass–energy.

3. Gravity theorems (forced) + fermion conditional residual
T14 — Metric curvature = 2π/3 (FORCED)
Statement. The native gravitational curvature is the holonomy of the tick transport (left-mult) around the codim-2 edge-link: exactly 2π/3 (order 3, cos=−1/2, C₃, rational).
Premises. T4 (tick = left-mult, forced); codim-2 loop.
Proof. Discrete curvature = holonomy of the connection around the minimal loop bounding a codim-2 hinge. Both transport (left-mult) and loop (5-cell link) are forced. Holonomy = 2π/3, well-defined: orientation- and reversal-invariant (all 120°, verified over 720 edges). The flat deficit ε=2π−5·arccos(1/3) is NOT a native holonomy (requires flat-ℝ³ dihedrals) — reclassified as a flat approximation, not a competing curvature.
T15 — Curvature quantum (FORCED)
Statement. κ=(π/3)², the half-holonomy² of the forced 2π/3 curvature. κ/Λ=π/6.
Premises. T14.
Proof. Half-angle of the forced holonomy 2π/3 is π/3; κ=(π/3)². No arccos(1/3). Verified.
T16 — Regge–Einstein equation (FORCED, linear response)
Statement. (curv_e − Λ) = G_nat·ρ̂_e; Λ=2π/3, G_nat=κ/gap=2φ²π²/9, ρ̂_e=S(ρ_e∥Haar)−⟨S⟩.
Premises. T15,T5,T11; relative entropy vs Haar.
Proof. Λ=2π/3 forced (vacuum: uniform forced holonomy). G_nat FORCED: ρ̂ relaxes under the forced tick channel at the unique rate φ/2 (gap 1/(2φ²), verified: step-decay →φ/2), so linear-response susceptibility = quantum/rate = κ/gap = 2φ²π²/9. φ² enters ONLY via the cascade gap; curvature itself rational (C₃). Verified: Bianchi ΣLρ̂=0; Schläfli ΣL dθ=0 EXACTLY (2π/3 group-valued, dθ≡0); Haar vacuum ⇒ curv=Λ (S³); ∥ρ̂∥² monotone↓. Source non-circular. No arccos(1/3). OPEN: multi-source beyond linear response.
K1 — arccos(1/3) residual (CONDITIONAL, fermion sector only)
Statement. arccos(1/3) is native given flat regular cells (dihedral=arccos(1/d), d=3), and now enters ONLY the fermion phase (δ=12°+ε/10) and √6/prime-11, NOT gravity.
Premises. T1; cells regular (overlap φ/2); d=3.
Proof. All 600 cells equilateral ⇒ regular tetrahedra ⇒ dihedral arccos(1/3). Since gravity is now forced to 2π/3, the only conditional residual is the fermion ε=2π−5·arccos(1/3) in the phase law and the √6/11 constants. Open: whether flat-cell discretisation is forced by 2I (fermion sector).

4. Consistency results (native form vs measured ratio)
NOT theorems. Coefficients obtained by inversion–then–match; masses appear only as check values. Cosmological mass variance widens bands.
Result
Native form
Measured
Note
S1 leptons
Q=1/3+A²/6, A=√2⇒Q=2/3; δ=12°+ε/10
δ 12.7328° (0.003°); ratios 0.3%
amplitude THEOREM (T13); δ CONSISTENCY
S1&apos; neutrinos
Q=2/3; δ_ν=12°+21ε/10
Δm² 33.6 vs 33.83 (0.67%)
CONSISTENCY
S2 down–quarks
dual–Z A=(√2+√3)/2⇒Q=0.7458
Q=0.746 (0.01%)
amplitude via T12+T13; value CONSISTENCY
S3 phase law
δ=12°+ε/10+cε, c=2(1−|Q_elec|)
c=0 lep, c=2 ν (forced by 2 sectors)
c–form family–forced; CONSISTENCY
S4 weak mixing
sin²θ_W=1/φ³=0.2361
0.2312
value CONSISTENCY; irrep unforced
Explicitly open. Down–quark phase coefficient band–underdetermined (0.786±0.051: 1/√φ, 4/5, A/2 all admissible). Up–quark Koide unverifiable (top decoupling). Fermion phase coefficients are consistency, not derivation.

End of proof stack. Grades are not interchangeable. Gravity is forced (curvature 2π/3, G=2φ²π²/9); arccos(1/3) survives only in the fermion phase and √6/prime-11. No value was normalised or transformed.

<!-- part: word/endnotes.xml -->

<!-- part: word/fontTable.xml -->

<!-- part: word/footnotes.xml -->

<!-- part: word/numbering.xml -->

<!-- part: word/settings.xml -->

<!-- part: word/styles.xml -->
