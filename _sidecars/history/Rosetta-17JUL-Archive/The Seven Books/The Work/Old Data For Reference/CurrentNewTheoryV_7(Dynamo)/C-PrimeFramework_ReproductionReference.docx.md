<!-- DERIVED SIDECAR. Not authoritative; the .docx is.
     source: history/Rosetta-17JUL-Archive/The Seven Books/The Work/Old Data For Reference/CurrentNewTheoryV_7(Dynamo)/C-PrimeFramework_ReproductionReference.docx
     route:  text
     regenerate: python3 tools/extract_sidecars.py -->

**THE PRIME FRAMEWORK**

*Reproduction Reference — An Independent Rebuild, Stage by Stage*

*A step-by-step protocol to reproduce the entire framework independently, from the axioms to completion, using only the derived fundamentals and their proofs. ****No quantity is founded on mass–energy equivalence. ****Each stage states its goal, inputs, procedure, and the exact verification (with the value you must obtain), and cites the Proof-Ladder rung that proves it. Every figure is regenerable from the 120 vertices of 2I with a computer-algebra system; nothing requires measurement except the clearly-marked consistency checks. Reproduce in order — each stage consumes only what precedes it.*

# **0.  Setup and discipline**

**Discipline (A1).  **Admit a quantity only if its mathematics is a rank, kernel dimension, multiplicity, group order, character/torsion angle, entropy, or element of ℚ(√5,√6). Reject anything that originates in, calibrates against, or is validated by E=mc², a stress–energy metric, an eigenvalue-promoted-to-mass, or an imported Hilbert construct. Audit at the level of construction, not name.

**Number field.  **Work in ℚ(√5,√6) with φ=(1+√5)/2, ψ=−1/φ, ω=e^{2πi/3}. √2 and √3 appear separately as native theorems (Stage 8/10), widening provenance to ℚ(√5,√2,√3); this changes no value.

**Tools.  **A computer-algebra system with exact/symbolic arithmetic and quaternion multiplication. Define quaternion product q=(w,x,y,z):

(w1,x1,y1,z1)*(w2,x2,y2,z2) = ( w1w2 - x1x2 - y1y2 - z1z2,
                                   w1x2 + x1w2 + y1z2 - z1y2,
                                   w1y2 - x1z2 + y1w2 + z1x2,
                                   w1z2 + x1y2 - y1x2 + z1w2 )

**Verification standard.  **A result counts as reproduced only when it matches by exact symbolic identity or exhaustive finite check over 2I. Never normalize or transform a value to force agreement.

# **Stage 1 — Build the carrier 2I**

**Goal.  **Construct the 120 unit quaternions of the binary icosahedral group (600-cell vertices) and confirm the group and class structure that everything downstream consumes.

**Inputs.  **One input — the carrier is a configuration of observer-states (a finite subset of the observer's unit group). Then d=4 follows from the observer ℍ (Stage 2), and non-crystallographic from A4 (a crystallographic group preserves a lattice = a privileged scale, and no lattice is ×φ self-similar since φ is irrational). H4-uniqueness in 4D and the group-law are theorems; the 600-cell vertices are 2I (R1, referee Item 2). A5 removes only degenerate/colinear configurations.

**Procedure.  **Assemble three sets:

24 Hurwitz units:  8 of form (+/-1,0,0,0) and permutations
                   16 of form (+/-1/2, +/-1/2, +/-1/2, +/-1/2)
96 icosians:       even permutations of (0, +/-1/phi, +/-1, +/-phi)/2
                   over all sign choices  ->  96 vectors
Total: 24 + 96 = 120.

**Verification.  **All 120 have unit norm; the set is closed under quaternion multiplication (exhaustive 120×120 check); the antipode map is free; the overlap Re(v̄w) takes exactly nine values {±1,±φ/2,±½,±1/(2φ),0}. Conjugacy: 9 classes of sizes {1,1,12,12,12,12,20,20,30}, with orders {1;2;3(×20);4(×30);5,10(×24 each);6(×20)}. [R1]

# **Stage 2 — Observer, registration, inner product**

**Goal.  **Fix the observer algebra and the transport and metric it carries.

**Inputs.  **Stage 1; bridges L3, L3′.

**Procedure.  **Take the observer to be ℍ (Frobenius: injective registration + finiteness ⇒ division algebra; two within-axes exclude ℝ,ℂ). Define registration as left-multiplication L(g)q=gq, represented as a 4×4 real matrix. Define the inner product ⟨a,b⟩=Re(āb).

**Verification.  **Every L(g) is orthogonal with det +1 (so L(g)∈SO(4)); L is a homomorphism L(gh)=L(g)L(h) while right-multiplication R satisfies only R(gh)=R(h)R(g) (record this — it forces chirality in Stage 9). The overlap spectrum reproduces the nine shells; Re(īj)=0. [R2–R4]

# **Stage 3 — The dynamical layer — two operators, two arrows, perpetuity**

**Goal.  **Build the tick as its two aspects and confirm the arrows and perpetuity.

**Inputs.  **Stages 1–2.

**Procedure (static / unital).  **Form the channel ℰ(ρ)=Σ_g q(g)L(g)ρL(g)† with q the uniform adjacency distribution (weight 1/12 on the 12 neighbours), Kraus K_g=√q(g)L(g). Form the classical marginal as the adjacency random walk on the 120 vertices.

**Procedure (dynamic / propagative).  **Take the propagative tick to transfer one hop per tick (A2b). Its causal depth is the graph diameter — compute by breadth-first search.

**Verification.  **ΣK_g†K_g=ΣK_gK_g†=I (unital + trace-preserving). Classical marginal: leading eigenvalue 1, second eigenvalue exactly φ/2 (multiplicity 4), gap 1−φ/2=1/(2φ²)=0.190983; relative entropy S(p‖Haar) strictly decreasing (ln120=4.79→0); det=0. THREAD SIGNATURES (CS-02): the beat v↦g₅·v·g₆ has period 30 over all 480 pairs with plane rates (12°,132°) [72° family] / (84°,156°) [144° family] — windings (1,11)/(7,13); the (3,−3) figure belongs to the period-10 Dirac circulation (108° subclass). Diameter = 5, with distance-shells {1,12,32,42,32,1} and a unique antipode at distance 5. Cross-scale beat: v↦g₅·v·g₆ (order-5 left, order-6 right) has permutation order 30 and 4 orbits of 30; this order-30 orbit is a closed helix with the thread signatures stated above (the (3,−3) figure belongs to the period-10 Dirac circulation). The deficit ε=2π−10·arcsin(√3/3)=7.356° (equal to the historical 2π−5·arccos(1/3)) is nonzero, so frustration never closes (perpetuity). [R5–R9]

# **Stage 4 — Generation and flavour**

**Goal.  **Obtain the generation grading and count, and identify flavour with it.

**Inputs.  **Stage 1; A3 (servicing C₃).

**Procedure.  **Pick an order-3 element g₃. Build the 120×120 permutation matrix of left-multiplication L_{g₃} on ℂ[2I]; also build conjugation C_{g₃} (colour).

**Verification.  **L_{g₃} has eigenspaces 40/40/40 = the generation projector T₃ (rank 40 = 120/3); the count is forced by 3¹∥120 (3∣120, 9∤120). L_{g₃} and C_{g₃} commute, giving 9 joint (generation×colour) labels; so flavour ≡ generation and is independent of colour. [R10]

# **Stage 5 — Clifford, transport, and the two torsion sectors**

**Goal.  **Separate the Dirac algebra from parallel transport and obtain the two torsion developments — the teleparallel core.

**Inputs.  **Stages 1–2.

**Procedure.  **Define the Clifford map γ_{vw}=L(unit Im(w·v̄)) and the transport q(v,w)=w·v̄/|w·v̄| (the full quaternion). For a triangle (tet face) and for an edge-link (the 5 common neighbours of an edge, cyclically ordered), compute BOTH the proper path-ordered composition and the forward index-ordered product P=∏_i q(v_i,v_{i+1}). CONVENTION (state it explicitly, referee Item 1): the native object is NOT the proper holonomy (which telescopes to I = flat) but the group COMMUTATOR of consecutive edge-transports, computed as the index-ordered product P; on a triangle P=[u₁⁻¹,u₂⁻¹] exactly (a genuine invariant). Its angle is the trace-defined SO(3) rotation angle θ_dev=arccos((tr R−1)/2) of the tangent action x↦PxP̄, in [0,180°] by construction (forced, not hand-folded): edge-link tr R=0 ⇒ 120°=2π/3; triangle tr R=1.618 ⇒ 72°=2π/5. The raw 240° on the link is only a redundant (axis,angle) label of the same rotation R(240°,n)=R(120°,−n); κ and δ use the θ_dev magnitude (a literal 240° gives a 4× wrong κ). Under the bare quaternion angle the triangle would read π/5.

**Verification.  **γ²=−I (the Im-part map), while the full q has Re=φ/2 so L(q)²≠−I — two distinct operators. Proper composition telescopes to the identity (0°): the transport is FLAT (Weitzenböck). Forward products under the stated SO(3) convention: triangle Re(P)=+0.809 ⇒ 72°=2π/5 (invariant over all triangles); edge-link Re(P)=−0.5 ⇒ 240°→folded 120°=2π/3 (invariant over all 720 edges). These are invariant developments (THEOREM); reading them as physical torsion / teleparallel gravity is a CONJECTURE (referee G9). ⟨g₅,g₃⟩ generates all 120 elements, so the sectors never unify. [R11–R13]

# **Stage 6 — The curvature quantum and the coupling (gravity reading: conjecture)**

**Goal.  **Fix the curvature quantum and the native field equation from the metric torsion.

**Inputs.  **Stages 3, 5.

**Procedure.  **Compute the Milnor sectional curvature ¼|[X,Y]|² on the bi-invariant metric; use [i,j]=2k. Set κ=¼·(2π/3)² (exact number). Set Λ=2π/3, gap=1/(2φ²), and G_nat:=κ/gap — a DEFINITION (susceptibility := quantum/rate), so (curv_e−Λ)=G_nat·ρ̂_e is that definition rearranged, not an independent prediction (referee G9). ρ̂_e=S(ρ_e‖Haar)−⟨S⟩.

**Verification.  **¼|[i,j]|²=¼·4=1 = unit round-S³ curvature ⇒ the ¼=½² is the left/right dual coefficient, forced. κ=(π/3)²=1.096623; κ/Λ=π/6; G_nat = κ·τ₂ = ½κ(2φ)² = 2φ²π²/9 = 5.741991 (three forms machine-identical). SPECTRUM DECOMPOSITION (R40): walk eigenvalues {12,6φ,4φ,3,0,−2,−6/φ,−4/φ,−3}/12 with multiplicities d²={1,4,9,16,25,36,4,9,16}; the gap φ/2 has multiplicity exactly 4=2², unique to spinor-2 — verify ownership. SAG PROFILE: x=(I−P+Π)⁻¹(e−u), tabulate CLASS TOTALS; verify all nine classes (defect +1.174921; Clifford total −1 exact; mirror-wall pair −3/5 exact). Bianchi Σ_e L_eρ̂_e=0; Schläfli Σ L dθ=0 exactly (the development is C₃-group-valued, dθ≡0); Haar vacuum ⇒ curv=Λ; ‖ρ̂‖² monotone decreasing. [R14–R15]

# **Stage 7 — Native constants √6 and prime 11**

**Goal.  **Obtain √6 and the prime 11 unconditionally (arccos-free).

**Inputs.  **Stage 1 (order-3 class), Stage 10 amplitude A (used only for √2; may be taken forward).

**Procedure.  **Take √3 = 2·|Im| of an order-3 element (order-3 ⇒ Re=−½ ⇒ |Im|=√3/2). Take √2 = |i−j|, the chord between two orthogonal order-4 elements of 2I (arccos-free, independent of the amplitude A). Form √6=√2·√3 (unconditional). Then evaluate the order-5 Chebyshev polynomial T₅(x)=16x⁵−20x³+5x at x=√(2/3)=√6/3.

**Verification.  **√2·√3=√6=2.449490 (both factors arccos-free ⇒ √6 unconditional). T₅(√(2/3))=−11√6/27, so 11=|64−120+45| is a Chebyshev resultant of native ℤ₅ data on the 3-fold angle — unconditional. The half-angle form arccos(√6/3) = ½·arccos(1/3) = arcsin(√3/3) is LOAD-BEARING (R29a/b support route): the same constant, three names. [R16–R17]

# **Stage 8 — Colour, flavour, and the gauge algebra**

**Goal.  **Build the ℤ/3 gradings, prove su(3)_c native, and obtain su(2)_L and U(1)_Y.

**Inputs.  **Stages 1–2, 4.

**Procedure.  **On ℂ³ define clock D=diag(1,ω,ω²) and shift P (cyclic). Colour = D-grading, flavour = P-grading. Compute the mutual-unbiasedness overlaps and the Heisenberg cocycle. Compute the real Lie-bracket closure of {log P, log D}. For su(2)_L, take left-multiplication on ℍ≅ℂ² (Casimir j=½). For U(1)_Y, define Y=−(t/3+w/2) with t=colour triality (ℤ/3), w=central character (ℤ/2).

**Verification.  **All nine |⟨D-eig|P-eig⟩|²=1/3 (mutually unbiased); DP=ωPD. Lie-closure of {log P,log D} = dimension 8 = su(3), so su(3)_c is native (not comparison). The unique order-3 class (20 elements) carries both colour and the metric torsion 2π/3 — one object, two roles. Casimir on ℍ≅ℂ² is 3/4 (j=½, doublet), vs 2 on Imℍ (j=1). Y₆=−(2t+3w) mod 6 (prime coefficients 2,3); on the chiral content ΣmY₆=0 and ΣmY₆³=0 (anomaly-free). Absolute levels remain conditional on multiplet content (K2). [R18–R20, R27]

# **Stage 9 — Chirality (parity identification: comparison)**

**Goal.  **Exhibit the chiral seed by two independent routes; the identification with physical parity is a comparison, not a derivation.

**Inputs.  **Stages 1–2 (homomorphism asymmetry), Stage 1 (vertex link).

**Procedure (geometric).  **Project the 12 neighbours of a vertex into the tangent 3-space; group by latitude about a pole neighbour to expose the 1+5+5+1 architecture; measure the azimuthal offset between the two pentagons. Compare forward (72°) vs retrograde (288°) ring traversal. CAVEAT (referee G7): the hop count is defined by the 72°=1-hop convention, so the retrograde-violates-A2b step is convention-defined (ASSERTED), not a forcing.

**Procedure (algebraic).  **Test whether left- and right-multiplication are homomorphisms.

**Verification.  **Latitude pattern [1,5,5,1] with the two pentagons offset by 36° (antiprism/gyro twist — the chiral seed). The 36° antiprism twist is a genuine chiral geometry (THEOREM). The retrograde=288°=4-hop argument is convention-defined (ASSERTED). L(gh)=L(g)L(h) but R(gh)=R(h)R(g): this holds for EVERY non-abelian group, so identifying the asymmetry with physical parity violation is COMPARISON, not a forcing (referee G7). The chirality current is the 5-dimensional D₅ ring register (the same 5 as the causal depth). [R21–R23]

# **Stage 10 — Matter, amplitude quadrature, and the mass law**

**Goal.  **Obtain the matter lattice, the amplitude quadrature, and the closed mass law.

**Inputs.  **Stages 1–5.

**Procedure (lattice).  **Decompose the 2I-conjugation action on the 12 neighbours against the character table; identify the tick eigenvalues on the link irreps and the vector/spinor split by the central character.

**Procedure (quadrature).  **For a_k=1+A·cos(2πk/3+δ), form Q=Σa_k²/(Σa_k)². Impose independence (A3) to fix A.

**Procedure (mass law).  **On the neighbour class (order-10, Re=φ/2, θ=π/5), take χ_d(C)=sin(dθ)/sinθ, λ_d=12χ_d/d; form the Galois geometric mean mass_d=√|λ_d·λ_d^{gal}| with θ→3π/5.

**Verification.  **Conjugation character decomposes as 1⊕3⊕3′⊕5 (dims 12); tick eigenvalues 3→4φ, 3′→−4/φ, 2→6φ=9.708; vector/spinor split {1,3,3′,4,5}/{2,2′,4′,6}, each Σdim²=60. Quadrature identity Q=1/3+A²/6 (δ-independent, m-free) is THEOREM; A=√2 (Q=2/3) and coloured A=(√2+√3)/2 (Q=0.745791) are ASSERTED (amplitude identification, G6). Mass over the matter lattice {1,3,3′,5}: mass=√|λ·λ^gal|={12,4,4,0} (3,3′ Galois-share mass 4; mass_5=0). The tower {12,6,4,3,·,2} ranges over the Sym set, not the matter lattice (G2). [R24–R26]

# **Stage 11 — Sector-map completion and the generation phase**

**Goal.  **Assign every conjugacy class a forced role and purify the generation phase.

**Inputs.  **Stages 1, 5, 8.

**Procedure.  **Check g²=−1 on the order-4 class and −(order-3)=order-6. Assemble the class→role map. FOR THE PHASE (R29a/b): enumerate all ordered pairs of orthogonal order-4 elements (expect 120); for each, form w = ½(−1+e_A+e_B+e_Ae_B) and verify w ∈ 2I, w³=1, Re(w)=−½; compute the tilt of axis(w) out of span{Im e_A, Im e_B} (expect arcsin(√3/3)=35.2644°, single value); verify the surjection onto the order-3 class (20 elements × 6). Then δ = (2π/3−2π/5) − arcsin(√3/3); verify the three-form equality with the historical expressions. TIER 1: enumerate the deepest six-cycle family through a pole (profile (0,1,2,3,2,1); expect 480, all turning at Re=0, 30 gates × 16, hemispheric, antipodal); assemble share 1/(864φ²); δ_corr = δ − ε·share/(1−(φ/2)³⁰).

**Verification.  **Order-4 (30 elements): g²=−1 for all (Clifford γ), 15 ± pairs. Order-6 (20) = {−g : g order-3} (ℤ/6 hypercharge). All nine classes carry a role: 1→vacuum, 2→duality, 3→colour=gravity (2π/3), 4→Clifford, 5/10→Dirac (2π/5), 6→ℤ/6 hypercharge. Phase: tilt = 35.264390° uniform over 120/120 pairs (surjection 20×6); cos(2·arcsin(√3/3))=1/3 exact; 4π/15=2π/3−2π/5 exactly, so δ=(2π/3−2π/5)−½·arccos(1/3)=12.7356° — a torsion beat minus the half dihedral, no free parameter. This is the sole surviving use of arccos(1/3). [R28–R29]

# **Stage 12 — Consistency checks (measured ratios)**

**Goal.  **Compare native closed forms to measured dimensionless ratios — the only stage that touches measurement, and never in a derivation.

**Inputs.  **Stages 6, 10, 11.

**Procedure.  **Evaluate the native forms and compare to measured ratios; do NOT tune. Masses enter only as check values.

**Verification (as consistency, not proof).  **sin²θ_W=1/φ³=0.236 (vs 0.231); charged leptons TIERED (CS-03): tier 0 δ_nat at 8.6σ (recorded exclusion — the zeroth-order term); tier 1 δ_corr = 12.732353° at 0.53σ, predicting m_τ = 1776.977 MeV (PDG 2024/25: 1776.93±0.09; robust 0.5–0.9σ under any defensible input); tier 2 the (φ/2)³⁰ envelope. Amplitude identity: √A_s = Δδ_standing(rad)·φ/2 = 4.600×10⁻⁵ (vs Planck 4.583±0.033, 0.51σ). Down-quark Q=0.746 (vs 0.746); neutrino Δm² ratio within ~0.7%. Coefficients are obtained by inversion-then-match; cosmological mass variance widens the bands. [F17]

# **Stage 13 — The wall, the bridge, and the five-register (R30–R32)**

**Goal.  **Rebuild the wall structure, the Galois tap-flip, and the chiral tetrad partitions.

**Inputs.  **Stages 1, 3.

**Procedure.  **BFS from a pole; tabulate per-vertex stub profiles by shell and class; verify the wall (order-6 subclass of shell 4, zero outward stubs), bandwidth palindrome 12-72-132-132-12, footprints (74; joint 118; overlap = Clifford 30; poles untouched), and the 5-tap table. Build the Galois-conjugate graph (adjacency at overlap −1/(2φ); expect 12-regular) and verify the exact tap flip (+φ/2→5, +1/(2φ)→5, negatives→0). Among the 20 wall Im-points enumerate regular tetrahedra (expect 10) and partitions into 5 disjoint tetrads (expect exactly 2); verify 120/120 preservation and 60 induced permutations (A5).

**Verification.  **All counts exhaustive as stated; the dodecahedral distance spectrum {1/φ:30, 1:60, √2:60, φ:30, √3:10}; lattice edges = the 1/φ pairs exactly.

# **Stage 14 — Rotor, helix, censuses, and the Petersen wiring (R33–R39)**

**Goal.  **Rebuild the budget identity, composite counting, the rotor/helix, the hexagon censuses, and the bridge graph.

**Inputs.  **Stages 1, 8, 13.

**Procedure.  **Characters: χ_d(C)={1,φ,φ,1,0,−1}, norms ±1; verify m_d/12 = 1/d = θ_d/2π over d∈{1,2,3,4,6}. Character sums: singlets in 3⊗3⊗3 (=1), 3′³ (=1), all cross-channel (=0), spinor-2 in 3⊗3⊗3 (=0). Cores: 10 ℤ/6 subgroups; pole sharing; K₃∪K₆ partition; h=−g₃² (20/20); 6 order-4 reversing conjugators; normalizer 12; transitivity. Helix: 18 stations / 6 vertices / tracks {2/φ,2,2φ}; rise-only counterfactual (3 cycles, 3 vertices). Censuses: 200 one-sided cosets (10 through center, poles included); 60 staircases (rank 3, centroid φ/2, split 30/30); bridge graph srg(10,3,0,1) at multiplicity 2 (Petersen); axle mutuality; 12 decagon fibers with taps exactly 3. NOTE: the formerly circulated total '5,562 six-cycles through the center' is UNREGENERATED (true: 9,360 all / 240 chordless) and is not a reproduction target.

**Verification.  **All counts exhaustive as stated.

# **Stage 15 — Branch arithmetic (Branches document)**

**Goal.  **Regenerate the carried cosmology lines as pure arithmetic on native constants.

**Procedure.  **√A_s = ε/(12³φ(1−(φ/2)³⁰)) and verify the exact identity √A_s = Δδ_standing(rad)·φ/2 (12³φ = 1728φ); n_s = 1 − 2ln(120/119)/lnφ = 0.96522; Ω_m = 1/3; 1+z = φ⁵; t₀H₀ clock endpoint 2lnφ = 0.9624 (the 0.9359 endpoint is unregenerated — not a target); the π ≈ 6φ²/5 fence at 1.5×10⁻⁵. Measured values (Planck 2018; Pantheon+ 2022; PDG 2024/25) cited with sources and flagged for refresh at final drafting.

# **Frontier annex (GIVEN B1 — not part of the unconditional reproduction)**

Verify the S-map algebra over all 20 order-6 generators (S² rotation order-3; S³ = −1; S⁶ = +1), the quadratic roots {2φ, −2/φ} of x²−2x−4 (B1-independent), and the three φ² routes. These reproduce the BR-8 frontier content only.

# **Completion — the reproduction checklist**

The framework is reproduced when every check below passes by exact symbolic identity or exhaustive finite computation over 2I. Consistency rows (marked *) are matched to measured ratios, not derived.

| **Stage** | **Reproduced object** | **Value / test you must obtain** |
| --- | --- | --- |
| 1 | carrier 2I | 120 unit quaternions; closed; 9 classes {1,1,12,12,12,12,20,20,30} |
| 2 | observer / registration | L(g)∈SO(4) (orthogonal, det+1); L homomorphism, R anti; 9-shell overlap |
| 3 | unital channel + arrows | ΣK†K=ΣKK†=I; λ₂=φ/2; gap=1/(2φ²); diameter 5; order-30 beat, 4 orbits |
| 4 | generation / flavour | left-mult ℤ/3 = 40/40/40; count 3 (3¹∥120); commutes with colour |
| 5 | flat transport + 2 developments | proper holonomy 0; SO(3)-angle 72° & 120° (convention stated); ⟨g₅,g₃⟩=2I |
| 6 | gravity | κ=(π/3)²; G_nat=2φ²π²/9=5.741991; Bianchi & Schläfli = 0 |
| 7 | √6, prime 11 | √2·√3=√6; T₅(√(2/3))=−11√6/27; both arccos-free |
| 8 | colour/flavour/gauge | │⟨D│P⟩│²=1/3; DP=ωPD; Lie-closure dim 8=su(3) [identification with QCD colour = COMPARISON, G10]; ΣY₆=ΣY₆³=0 |
| 9 | chiral geometry (parity = comparison) | link 1+5+5+1; 36° antiprism; L homo / R anti (generic ⇒ parity is comparison) |
| 10 | matter + mass | link 1⊕3⊕3′⊕5; 3→4φ, 3′→−4/φ; Q=1/3+A²/6 (identity); matter-lattice mass {12,4,4,0} |
| 11 | sector map + δ | order-4 g²=−1; order-6=−(order-3); tilt 35.264390° (120/120, surjection 20×6); δ=2π/3−2π/5−arcsin(√3/3)=12.7356°; tier 1 = 12.7324° |
| 13 | wall / bridge / register | stub profiles; 11:1; footprints 74/118; tap flip 0↔5; 10 tetrahedra, 2 partitions, A5 |
| 14 | rotor / censuses / Petersen | budget identity; composite singlets; 10 cores; 18-station helix; 200/60/srg(10,3,0,1)×2; taps {3} |
| 15 | branch arithmetic | √A_s identity exact; n_s = 0.96522; endpoints as stated |
| 12 * | consistency | sin²θ_W=1/φ³; lepton ratios ~0.3%; Q_down=0.746; Δm² ~0.7% |

# **What remains open (do not mistake for reproduced)**

**• **[ANSWERED — R29a/CS-01: the flat-cell arccos(1/3) is carrier incidence data (2T ⊂ 2I); retained as a record of closure.] Still open: the two-defect binding problem (composite masses); the standing-lag injection premise (derivation owed); B1's promotion or kill (frontier).

**• **The map from the native lattice 1⊕3⊕3′⊕5 to specific SM fermion multiplets (comparison), on which the absolute U(1)_Y levels (K2) depend.

**• **Regge–Einstein beyond linear response; the emergent-dimension continuum limit; the representation assignment behind sin²θ_W. Gauge couplings and an absolute mass scale are forbidden as absolutes by A4 — only ratios are output.

**End of Reproduction Reference. ***If every non-starred check passes by exact or exhaustive computation from the 120 vertices of 2I, the unconditional framework has been reproduced: time from the tick, space from 2I, fields from the ℤ/3 gradings and the su(2)_L doublet (the parity identification a comparison), the two invariant developments (their gravity reading a conjecture, the coupling itself an exact identity), the wall and its registers, matter as a codim-3 defect, and mass as a closed integer law — demon-free, the former conditional arccos(1/3) retired by derivation (R29a), the flagged premises (K2; injection premise) and the frontier input (B1) ledgered where they live. No value was normalized or transformed.*
