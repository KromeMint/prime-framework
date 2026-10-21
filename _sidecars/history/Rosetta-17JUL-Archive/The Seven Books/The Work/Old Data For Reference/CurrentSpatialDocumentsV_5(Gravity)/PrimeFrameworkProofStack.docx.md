<!-- DERIVED SIDECAR. Not authoritative; the .docx is.
     source: history/Rosetta-17JUL-Archive/The Seven Books/The Work/Old Data For Reference/CurrentSpatialDocumentsV_5(Gravity)/PrimeFrameworkProofStack.docx
     route:  zip
     regenerate: python3 tools/extract_sidecars.py -->

<!-- part: word/comments.xml -->

<!-- part: word/document.xml -->
THE PRIME FRAMEWORK
Proof Stack — A Graded Progression of Results
Each result is labelled by grade: THEOREM (forced from axioms), CONDITIONAL THEOREM (forced given one modelling input), or CONSISTENCY (native form matches a measured dimensionless ratio, not axiom-forced). Dependencies are explicit. No quantity is founded on mass–energy equivalence.
0. Grades and reading convention
Three grades are used and never conflated:
Grade
Meaning
Warrant
THEOREM
Forced from the axioms and the carrier alone.
Deductive proof or exact symbolic/finite verification.
CONDITIONAL
Forced given exactly one modelling input: arccos(1/3), the regular–tetrahedral dihedral (the piecewise–flat Regge cell choice).
Deductive, conditional on that single input; the input itself is native given flat cells + d=3, whose forcedness is open.
CONSISTENCY
A native closed–form matches a measured dimensionless ratio within its uncertainty band. NOT derived from axioms; the coefficient was obtained by inversion–then–match.
Numerical agreement within stated band; explicitly not a derivation.
Contamination rule (enforced throughout). No premise or step originates in, or is calibrated against, E=mc², a stress–energy–sourced metric, or an eigenvalue promoted to a mass. Every THEOREM/CONDITIONAL quantity is a rank, order, character value, holonomy angle, entropy, or element of ℚ(√5,√6) with φ=(1+√5)/2. Measured masses enter CONSISTENCY results only as check values on the right–hand side, never in a derivation.
1. Dependency structure (what each proof consumes)
The stack is a directed acyclic graph rooted at the axioms. Edges point from premise to consequent. The single conditional input arccos(1/3) is the only non–axiom source, and everything mass–facing lies downstream of it.
Result
Grade
Consumes
T1 Carrier 2I
THEOREM
Axioms A1–A3
T2 Observer ℍ
THEOREM
T1
T3 Inner product Re(āb)
THEOREM
T2
T4 Tick / cascade channel
THEOREM
T1,T3
T5 Spectrum λ₀=1,λ₁=φ/2
THEOREM
T4
T6 Generation count 3
THEOREM
T1 (3¹∥120)
T7 √6 native
THEOREM
arccos(1/3) half–angle
T8 Prime 11 native
THEOREM
T7 + Chebyshev T₅
T9 Clifford / Dirac
THEOREM
T1,T3
T10 Schläfli identity
THEOREM
flat–cell geometry
T11 Color = g₃–phase
THEOREM
T1
T12 Koide Q=1/3+A²/6
THEOREM
T3 (quadrature)
K1 arccos(1/3)
CONDITIONAL
T1 + flat–cell Regge choice
K2 κ=(ε/2)²
CONDITIONAL
K1
K3 Regge–Einstein
CONDITIONAL
K2,T5,T10 + Bianchi
S1 Q leptons=2/3
CONSISTENCY
T12 (A=√2)
S2 Q down=0.746
CONSISTENCY
T12,T11 (dual–Z)
S3 δ phase law
CONSISTENCY
T5,T6
S4 sin²θ_W=1/φ³
CONSISTENCY
T5 (central ladder)

2. Theorems (forced from axioms)
T1 — Carrier
Statement. The unique finite carrier forced by a non–commutative division–algebra observer with a 5–fold–compatible adjacency is the binary icosahedral group 2I, |2I|=120 (the 600–cell vertices as unit quaternions).
Premises. Axioms: observer is an associative division algebra (A2); adjacency admits icosahedral (A5) symmetry.
Proof. ℍ is the unique non–commutative associative real division algebra (Frobenius). Its finite subgroups of units are the binary polyhedral groups; the only one containing the icosahedral A5 quotient is 2I (order 120). Verified: the 120 unit quaternions close under multiplication (finite check, |2I|=120).
T2 — Observer algebra
Statement. The observer algebra is ℍ, acting on itself by left multiplication; registration (the tick&apos;s transport) is left–multiplication L(g), an SO(4) isometry.
Premises. T1; A2 (associative division algebra).
Proof. By Frobenius ℍ is forced. Left multiplication by a unit quaternion preserves |q| (|gq|=|g||q|=|q|), hence lies in SO(4); this is a finite verification on the 120 generators. Registration cannot be right–multiplication without reversing the product order fixed by A2.
T3 — Inner product
Statement. The native inner product ⟨a,b⟩=Re(āb) is forced (not imposed) as the unique ℍ–bilinear form invariant under the left action; it is Euclidean, signature (+,+,+,+).
Premises. T2.
Proof. Re(āb) is the unique (up to scale) real symmetric form invariant under L(SO(4)); positivity follows from Re(āa)=|a|²&gt;0. This is the Born–like overlap, DERIVED cold from the carrier — the coincidence with a Hilbert product is noted, never injected. No mass–energy enters.
T4 — Tick / cascade channel
Statement. The tick is the bilinear group–convolution channel C on ℂ[2I]; it is a completely positive, trace–preserving map (a quantum channel) with Haar–uniform stationary state.
Premises. T1,T3; convolution by the adjacency distribution.
Proof. C(ρ)=Σ_g q(g) gρg⁻¹ form is manifestly CPTP (Kraus operators √q(g) L(g)). Haar is stationary since convolution by a class function fixes the uniform state. Verified: the 120×120 channel matrix has Perron eigenvalue 1 with the uniform left eigenvector.
T5 — Cascade spectrum
Statement. spec(C)={λ₀=1, λ₁=φ/2, …}; the terminal eigenvalue λ₀=1 is marginal (Perron), and λ₁=φ/2 exactly. The spectral gap is 1−φ/2=(2−φ)/2=1/(2φ²).
Premises. T4.
Proof. Finite eigen–decomposition of C. λ₀=1 is the Perron–Frobenius eigenvalue (stochastic map); λ₁=φ/2 is exact in ℤ[φ] (verified symbolically). Marginality of λ₀ means the generation map has no fixed point — the iterate is a non–terminating ω–chain (Kleene ascent without closure), giving a monotone ‘arrow’ without an injected time coordinate.
T6 — Generation count
Statement. The number of generations is exactly 3, forced by 3¹∥120 (3 divides 120 but 9 does not).
Premises. T1; the servicing projector T₃=C₃–convolution.
Proof. T₃ is idempotent (T₃²=T₃), spectrum {0,1}, rank 40=120/3 (finite verification). The servicing sector is C₃ and cannot be enlarged to C₉ because 9∤120; hence exactly three cosets. Count is a divisibility fact about |2I|, not a fit.
T7 — √6 is native
Statement. √6 = √2·√3 is native: cos(arccos(1/3)/2)=√(2/3)=√6/3, so √6 arises as the tetrahedral half–angle. Primes {2,3}⊂{2,3,5}=|2I| factorisation.
Premises. Half–angle identity on arccos(1/3).
Proof. cos(θ/2)=√((1+cosθ)/2)=√((1+1/3)/2)=√(2/3)=√6/3 (exact). Since arccos(1/3) is the regular–tetrahedron dihedral (K1), √6 descends from it. There is no ‘√6 wall’.
T8 — Prime 11 is native
Statement. The prime 11 is native: 11 = |T₅(√(2/3))|·27, where T₅ is the 5th Chebyshev polynomial. Explicitly cos(ε/2)=−T₅(√(2/3))=11√6/27.
Premises. T7; Chebyshev T₅ (order–5 = native ring ℤ₅).
Proof. T₅(x)=16x⁵−20x³+5x. At x=√(2/3): x³=2√6/9, x⁵=4√6/27, giving (64−120+45)√6/27=−11√6/27 (verified symbolically). Thus 11=|64−120+45| is the resultant of the 5–fold Chebyshev map on the 3–fold tetrahedral half–angle. It is coprime to 120 and absent from the character table — i.e. it is a RESULTANT, not a representation datum — but it is forced by native ℤ₅×ℤ₃ data, not foreign.
T9 — Clifford / Dirac operator
Statement. The native Dirac operator D=Σ_{w~v}γ_{vw}, γ_{vw}=L(Im(̄v w)/|Im(̄v w)|), satisfies the Clifford relations exactly: γ²=−I, {γ_i,γ_j}=−2⟨u_i,u_j⟩I, and γ_{vw}=−γ_{wv}=γ_{wv}^{⊤} (self–adjoint, real spectrum).
Premises. T1,T3; edge directions as unit imaginary quaternions.
Proof. Each γ_{vw} is left–multiplication by a unit imaginary quaternion u, so γ²=L(u)²=L(u²)=L(−1)=−I. The anticommutator identity is the quaternion polarisation of u²=−|u|². Edge–oddness and symmetry are finite verifications. This is a spectral triple in the sense of Connes; the tangent (Clifford) rank is 3.
T10 — Schläfli identity (discrete Bianchi)
Statement. For the regular tetrahedral cell, Σ_e L_e dθ_e = 0 to first order under any variation of edge lengths (flat Schläfli). This is the discrete contracted Bianchi identity underlying the Regge field equation.
Premises. Regular–tetrahedron geometry (dihedral arccos(1/3)).
Proof. Direct perturbation test: with correct interior dihedral angles, Σ_e L_e(θ_e(P+hδP)−θ_e(P)) = O(h²), i.e. the first–order term vanishes (verified: residual/h→0 linearly, residual/h² constant). In flat space K=0 the Schläfli variation is exactly zero; this is what makes δS/δL_e=ε_e and guarantees source conservation Σ_e L_eρ̂_e=0.
T11 — Colour = g₃–conjugation phase
Statement. Colour is the g₃–conjugation phase slot: under conjugation by an order–3 element, the 120 vertices split into 6 fixed points (colourless, = ℤ/6 charge axis) and 38 three–cycles (114 vertices, colour phase k∈{0,1,2}=RGB).
Premises. T1; a fixed order–3 element g₃.
Proof. The permutation q↦g₃ q g₃⁻¹ has cycle type 6·1 + 38·3 (finite verification). The 6 fixed points are exactly the centraliser C(g₃), of order 6 = |ℤ/6|. Thus observer orientation relative to g₃ selects colour: commuting ⇒ colourless singlet; rotated into a 3–cycle ⇒ coloured triplet.
T12 — Koide amplitude identity
Statement. For √m_k ∝ 1 + A cos(2πk/3+δ), the Koide ratio is Q = Σm/(Σ√m)² = 1/3 + A²/6, identically in δ.
Premises. T3 (single–space quadrature); the 3–phase ansatz.
Proof. Symbolic identity: Σ_k(1+A cos(2πk/3+δ)) = 3 and Σ_k(1+A cos(…))² = 3 + 3A²/2, so Q = (3+3A²/2)/9 = 1/3 + A²/6 (verified by CAS, independent of δ). The name ‘Koide’ marks the mass–space image only; the native content is an amplitude quadrature and imports no mass–energy.

3. Conditional theorems (forced given arccos(1/3))
Each result below is deductively forced once the single modelling input arccos(1/3) — the regular–tetrahedral dihedral, i.e. the choice of piecewise–flat Regge cells — is granted. That input is native given flat regular cells (from the single golden overlap φ/2) and d=3=dim(S³); whether the flat–cell discretisation is itself forced by 2I is the one open conditional.
K1 — arccos(1/3) native (conditional)
Statement. The dihedral arccos(1/3) is native given the flat–cell choice: regular d–simplex dihedral = arccos(1/d), and d=3=dim(S³).
Premises. T1; cells regular (single overlap φ/2); d=3.
Proof. All 600 cells are equilateral because adjacency is the single overlap φ/2 (finite verification), hence regular tetrahedra; the regular–3–simplex dihedral is arccos(1/3) exactly. d=3 is the dimension of the S³ tiling (native, A4/A5). The residual assumption is only that the discretisation is piecewise–flat.
K2 — Curvature quantum
Statement. κ = (ε/2)² = ε²/4, with ε = 2π − 5·arccos(1/3) the edge Regge deficit (5 tets per edge).
Premises. K1; edge–link count 5 (native).
Proof. κ is the SU(2) spinor half–angle² of the deficit holonomy on a codim–2 hinge; ε∈ℚ is the edge deficit. Both factors (the count 5 and arccos(1/3)) are native given K1. Verified κ=(ε/2)² numerically.
K3 — Native Regge–Einstein equation
Statement. ε_e = Λ_nat + G_nat·ρ̂_e, with G_nat = κ/gap = ε²φ²/2, Λ_nat = 6ε/5, and source ρ̂_e = S(ρ_e∥Haar) − ⟨S(·∥Haar)⟩ (mean–subtracted relative entropy).
Premises. K2,T5,T10; relative entropy of the cascade state vs Haar.
Proof. Varying the Regge action S=Σ_eε_e L_e gives δS/δL_e=ε_e (Schläfli T10 kills the deficit–variation term). Coupling G_nat = curvature quantum κ over the cascade spectral gap 1/(2φ²) = ε²φ²/2 (verified). Λ_nat=6ε/5 from the edge/cell ratio 720/600. The source is the mean–subtracted relative entropy (couples to inhomogeneity; the Haar–trace is absorbed into Λ). Verified: Bianchi Σ_e L_eρ̂_e=0 (total curvature conserved), Haar vacuum ⇒ ε=Λ uniform (S³), and ∥ρ̂∥² monotone↓ under the cascade (2nd law). Source is non–circular: ρ̂ depends only on C and Haar, not on ε. OPEN: not unified with the native Dirac T9; only vacuum + linear–response source solved.

4. Consistency results (native form vs measured ratio)
The results below are NOT theorems. Each is a native closed–form whose value matches a measured dimensionless ratio within its band. The coefficients were obtained by inversion–then–match, not forced from axioms. Measured masses appear only as check values on the right, never in a derivation. Cosmological/early–universe mass variance widens the bands.
Result
Native form
Measured
Grade note
S1 charged leptons
Q=1/3+A²/6, A=√2 ⇒ Q=2/3; δ=12°+ε/10=12.7356°
δ=12.7328° (0.003°); mass ratios 0.3%
amplitude THEOREM (T12); δ CONSISTENCY
S1&apos; neutrinos
Q=2/3; δ_ν=12°+21ε/10
Δm² ratio 33.6 vs 33.83 (0.67%)
CONSISTENCY
S2 down–quarks
dual–Z A=(√2+√3)/2 ⇒ Q=0.7458
Q=0.746 (0.01%), A²=2.48
amplitude via T11+T12; value CONSISTENCY
S3 phase law
δ=12°+ε/10+cε, c=2(1−|Q_elec|)
c=0 (lep), c=2 (ν): forced by both sectors
c–form forced by 2 sectors; still CONSISTENCY (2 pts, family)
S4 weak mixing
sin²θ_W = 1/φ³ = 0.2361
0.2312
value CONSISTENCY; irrep–assignment unforced
Explicitly open / undetermined (stated, not hidden). (i) The down–quark phase coefficient is band–underdetermined: 0.786±0.051 admits 1/√φ, 4/5, and A/2, none selected. (ii) The up–quark Koide is unverifiable — the top decouples, so the sector cannot be run to a common scale. (iii) sin²θ_W is a forced value with an unforced representation–assignment and no running. (iv) The fermion phase coefficients are consistency matches, not axiom–derivations; deriving them from the carrier is open.

End of proof stack. Grades are not interchangeable: a CONSISTENCY match is evidence, not a theorem, and is labelled as such throughout. The only non–axiom input in the THEOREM/CONDITIONAL layers is arccos(1/3); everything mass–facing is downstream of it. No value was normalised or transformed; no quantity is founded on mass–energy equivalence.

<!-- part: word/endnotes.xml -->

<!-- part: word/fontTable.xml -->

<!-- part: word/footnotes.xml -->

<!-- part: word/numbering.xml -->

<!-- part: word/settings.xml -->

<!-- part: word/styles.xml -->
