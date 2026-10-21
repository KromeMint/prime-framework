# PRIME FRAMEWORK: LEDGER

Version 1. Base snapshot for the new Project. Author: merge (initial build).
Date: 2026-07-03. Governed by prime_protocol_v1.md.

Not for distribution.

---

## CLOSURE BAR (terminal, whole-model)

> True closure is reached only when the entire model is complete from informational potential
> through energy/mass through universal scale, coherent without gaps or assumptions, internally
> congruent, externally provable, and verified against known observations.

No individual claim below reads CLOSED. The highest any single claim holds is RE-VERIFIED.
Everything in this first snapshot enters PROVISIONAL or OPEN, by deliberate decision at Project
start: prior "CLOSED" labels from the session journals were minted on first derivation and are
not carried. Claims earn RE-VERIFIED only by independent re-check inside the new Project.

---

## HOW TO READ THIS

Each row: ID, one-line statement, status, provenance (SINCE), dependencies, and either where the
support lives or, for OPEN rows, the closure artifact (the smallest concrete object that would
close it). Status values are defined in the protocol. Foundations first, then outward toward
physical realization, which is roughly the dependency order.

A note on provenance tags: `S11`, `S12`, `M13`, `M14`, `M15` refer to the legacy session
journals now in the archive. They are cited for reasoning only; they are not state.

---

## FND. FOUNDATIONS

```
ID:        FND-1
STATEMENT: The primitive object is a registration dcpo D with bottom, cascade operator O, and information measure I.
STATUS:    PROVISIONAL
SINCE:     v1 (definitional, carried from master handoff)
DEPENDS:   none
SUPPORT:   Definitional. master_handoff Part II. This is the framework's starting object, not a derived result.
NOTES:     Everything downstream rests on this being the right primitive. Re-examination is legitimate, not settled.
```

```
ID:        FND-2
STATEMENT: Structural axioms R2, R3, R4', R5, R6, R8', R9, R10a, R10b, R13, R14 define a registration dcpo.
STATUS:    PROVISIONAL
SINCE:     v1 (carried from master handoff / v3)
DEPENDS:   FND-1
SUPPORT:   master_handoff Part II 2.3. R4' (incomparability) replaced R4 to enable Soler; the chain-vs-antichain point is load-bearing and should be re-checked.
```

```
ID:        FND-3
STATEMENT: Theorem EAI: all archons carry equal information alpha.
STATUS:    PROVISIONAL
SINCE:     v1 (carried; proof uses R3, R8', R6, and R15a)
DEPENDS:   FND-2, FND-8
SUPPORT:   master_handoff Part III. Depends on transitivity (FND-8); check the EAI proof does not secretly assume what R15a now supplies.
```

```
ID:        FND-4
STATEMENT: Theorem LI: I(d)/alpha is a positive integer equal to |A(d)|, for all d in D\{bottom}.
STATUS:    PROVISIONAL
SINCE:     v1 (carried; R13, R14, R10b, R6)
DEPENDS:   FND-2
SUPPORT:   master_handoff Part III. Central; many downstream normalization steps cite alpha and integrality.
```

```
ID:        FND-5
STATEMENT: Theorem CP (covering property) and Theorem 3.3 (archon union) hold; R11 is redundant.
STATUS:    PROVISIONAL
SINCE:     v1 (carried)
DEPENDS:   FND-2, FND-4
SUPPORT:   master_handoff Part III.
```

```
ID:        FND-6
STATEMENT: Theorem OM: D\{bottom} is orthomodular.
STATUS:    PROVISIONAL
SINCE:     v1 (carried; R10b, R6)
DEPENDS:   FND-2
SUPPORT:   master_handoff Part III.
```

```
ID:        FND-7
STATEMENT: All seven Piron conditions are met; D\{bottom} is isomorphic to L(H) for a generalized Hilbert space over K in {R,C,H}, infinite-dim separable (Soler).
STATUS:    PROVISIONAL
SINCE:     v1 (carried; Piron + Soler)
DEPENDS:   FND-2, FND-5, FND-6, FND-8
SUPPORT:   master_handoff Part III. Piron and Soler are CONFIRMED-EXTERNAL (see XREF); the framework claim is that its axioms satisfy their hypotheses.
```

```
ID:        FND-8
STATEMENT: R15a (theorem): Aut(D\{bottom}) acts transitively on atoms. Proved from FND-7-precursors via Uhlhorn-Wigner. No new axiom.
STATUS:    PROVISIONAL
SINCE:     v1 (carried from S11)
DEPENDS:   FND-7-precursors, EXT-1
SUPPORT:   S11 section 2. Note circularity risk: FND-7 (Piron) is listed depending on FND-8 (transitivity) for atomisticity, and FND-8 is proved from the Hilbert representation. Re-check that the S11 proof breaks the loop (it claims irreducibility comes independently from B(H) being type I-infinity, so R15a is not load-bearing for Piron condition 6). This decoupling is the thing to verify.
```

```
ID:        FND-9
STATEMENT: R15b (new axiom): I is Aut(D\{bottom})-invariant. The single genuinely new axiom after S11.
STATUS:    PROVISIONAL
SINCE:     v1 (carried from S11)
DEPENDS:   FND-8
SUPPORT:   S11 section 2.4. Axiom, not theorem; true of the target (I = alpha*rank) but not forced by lattice structure alone.
```

```
ID:        FND-10
STATEMENT: K = C. The M28 self-observation condition forces the division ring to be C (rules out R and H).
STATUS:    PROVISIONAL
SINCE:     v1 (carried; via XC-6/7/8)
DEPENDS:   FND-7, XC-6, XC-7, XC-8
SUPPORT:   master_handoff / S11 / S12. K=C is only as solid as the three sub-results R12b, R16, R12c (see XC section). R12c is ARGUED not proved (XC-8).
```

```
ID:        FND-11
STATEMENT: Born's rule follows via Gleason once K=C.
STATUS:    PROVISIONAL
SINCE:     v1 (carried)
DEPENDS:   FND-10, EXT-2
SUPPORT:   Gleason is CONFIRMED-EXTERNAL (EXT-2).
```

---

## XC. CROSS-CUTTING (constants, observer, information object)

```
ID:        XC-1
STATEMENT: I(p,q) = -log|<p|q>|^2 is the unique function satisfying R15b-invariance, R12b-additivity, constraints C1-C4, and alpha=log(2) normalization.
STATUS:    PROVISIONAL
SINCE:     v1 (carried from S12, "PROVED*" with 4 citation gaps)
DEPENDS:   FND-9, XC-6, XC-4, XC-9, XC-10
SUPPORT:   S12 section 2. The four-step Cauchy-equation argument. Two citation gaps remain open (XC-9 Gap A, XC-10 Gap C); until those close this is not fully grounded even provisionally.
```

```
ID:        XC-2
STATEMENT: Z(p,q|d), the conditional inner product of archons given context, is a phase object: |Z|=1 by construction, all relational information in the phase.
STATUS:    PROVISIONAL
SINCE:     v1 (carried)
DEPENDS:   FND-7
SUPPORT:   master_handoff Part IV 4.1. The magnitude/phase channel split (electric-gravitational vs magnetic) is interpretation layered on the definition; separate the definition from the physical reading when re-checking.
```

```
ID:        XC-3
STATEMENT: c = alpha/tau, the max propagation rate, is constant across states and archons (theorem, not postulate).
STATUS:    PROVISIONAL
SINCE:     v1 (carried)
DEPENDS:   FND-3, FND-5
SUPPORT:   master_handoff Part III.
```

```
ID:        XC-4
STATEMENT: R12b (theorem): I(a tensor b) = I(a)+I(b) for independent subsystems. From Theorem LI + R9 + R10b.
STATUS:    PROVISIONAL
SINCE:     v1 (carried from S11)
DEPENDS:   FND-4, FND-2
SUPPORT:   S11 section 6.2.
```

```
ID:        XC-5
STATEMENT: BC = 2pi/ln(2) = 9.0647 bits is a theorem; pre-measurement state = rho = I/2 via Haar/Schur on PU(2). Confirmed empirically across 6 mass scales.
STATUS:    PROVISIONAL
SINCE:     v1 (carried from S11, M23 closure)
DEPENDS:   FND-8, FND-9, FND-11, XC-1
SUPPORT:   S11 section 3. The empirical 6-scale confirmation (incl. Kharzeev-Rajagopal 2026 proton entropy) is real support; the derivation-as-theorem status rests on the Haar argument, which rests on R15a/R15b.
```

```
ID:        XC-6
STATEMENT: R16 (theorem): tomographic locality, from O* completeness. K=R makes |+> and |+i> indistinguishable (Im(Z)=0); K=C forced.
STATUS:    PROVISIONAL
SINCE:     v1 (carried from S11)
DEPENDS:   XC-11, XC-2
SUPPORT:   S11 section 6.3.
```

```
ID:        XC-7
STATEMENT: M27: triadic observer O* = (O_F, O_S, O_R) is the unique minimum self-stabilizing structure.
STATUS:    PROVISIONAL
SINCE:     v1 (carried; grounded via M32 = FND-8/FND-9)
DEPENDS:   FND-7, FND-8, FND-9
SUPPORT:   master_handoff / v8_1 eight-step proof. |O*|=1 and |O*|=2 ruled out; triad is minimum.
```

```
ID:        XC-8
STATEMENT: R12c: minimal-system state space is S^2 (Bloch sphere), from R4' + maximum finite symmetry for a non-orthogonal pair.
STATUS:    OPEN
SINCE:     v1 (carried from S11 as "ARGUED", demoted here)
DEPENDS:   FND-2, XC-7
SUPPORT:   CLOSURE ARTIFACT: a proof that A4 is the unique finite subgroup of SO(3) acting transitively on all pairs of exactly 4 non-orthogonal non-antipodal points. Standard finite group theory, bounded. Until supplied, R12c is argued, not proved, and FND-10 (K=C) inherits this gap.
```

```
ID:        XC-9
STATEMENT: M20 Q1 Gap A: PU(H) acts transitively on pairs (p,q) with equal |<p|q>|^2.
STATUS:    OPEN
SINCE:     v1 (carried)
DEPENDS:   FND-7
SUPPORT:   CLOSURE ARTIFACT: a one-paragraph citation to Uhlmann's theorem / purification (any two unit-vector pairs with equal inner product are related by a unitary). No new mathematics. Lowest-effort item in the project.
```

```
ID:        XC-10
STATEMENT: M20 Q1 Gap C: continuity of f(t)=I(p,q) as |<p|q>|^2 varies.
STATUS:    OPEN
SINCE:     v1 (carried; original Scott-continuity bridge was broken)
DEPENDS:   FND-7
SUPPORT:   CLOSURE ARTIFACT: a norm-continuity argument, NOT the broken Scott-continuity bridge. Show Tr(P_p P_q) is norm-continuous (standard operator theory), compose with continuity of I, conclude f continuous. One-page write-up.
```

```
ID:        XC-11
STATEMENT: M28 condition: "O* is a complete and consistent self-observer of D" replaces the three tuning axioms as their common root.
STATUS:    PROVISIONAL
SINCE:     v1 (carried from S11; substantially proved)
DEPENDS:   XC-7, XC-4, XC-6
SUPPORT:   S11 section 6. R12b and R16 follow as theorems (XC-4, XC-6); R12c is only ARGUED (XC-8), so M28 is "essentially" not fully closed. The axiom-base contraction claim is real but inherits XC-8's gap.
```

---

## GEO. GEOMETRY AND SECTORS

```
ID:        GEO-1
STATEMENT: A4/S4 sector: SIC tetrahedron in C^2, all six pairs |<p|q>|^2 = 1/3, I(p,q)=log(3). No phi.
STATUS:    PROVISIONAL
SINCE:     v1 (carried; numerical, 8 dp)
DEPENDS:   XC-1
SUPPORT:   S11/S12. Numerical output verified. log(3) is the value connecting to the QNM asymptotic frequency (GEO-3).
```

```
ID:        GEO-2
STATEMENT: A5 sector: 600-cell in R^4, 120 vertices, pure phi-spectrum I(p,q) in {log(4phi^2), log(4), log(4/phi^2)}, geometric progression in log(phi). No log(3).
STATUS:    PROVISIONAL
SINCE:     v1 (carried from S12 with full numerical output)
DEPENDS:   XC-1
SUPPORT:   S12 section 3. 7140 pairs computed; overlap values {0, 1/(4phi^2), 1/4, phi^2/4, 1}. Clean sector separation from GEO-1 by algebraic character. This is one of the more solid recent results.
```

```
ID:        GEO-3
STATEMENT: ln(3)/QNM convergence: SIC tetrahedral I(p,q)=log(3) equals the asymptotic Schwarzschild QNM frequency coefficient (Nollert/Motl).
STATUS:    PROVISIONAL
SINCE:     v1 (carried; structural observation)
DEPENDS:   GEO-1, EXT-3
SUPPORT:   Both values confirmed independently to full precision. Structural observation, not yet a derivation of one from the other. Elevation needs the same V-landscape to reproduce both.
```

```
ID:        GEO-4
STATEMENT: 600-cell vertices form the binary icosahedral group 2*A5 under quaternion multiplication.
STATUS:    PROVISIONAL
SINCE:     v1 (carried; 0 failures in 100 tests)
DEPENDS:   GEO-2
SUPPORT:   S12 handoff Part 3. Numerically verified.
```

```
ID:        GEO-5
STATEMENT: H4 = (2*A5) x_{Z2} (2*A5), order 14,400, by left/right quaternion multiplication.
STATUS:    PROVISIONAL
SINCE:     v1 (carried)
DEPENDS:   GEO-4
SUPPORT:   S12 handoff Part 3.
```

```
ID:        GEO-6
STATEMENT: G2 chain P1-P5: 600-cell=icosians; E8=two 600-cells (Elser-Sloane); G2 in E8 (Dynkin); SU(3)=Stab_{G2}(Im H) (Harvey); class-2 pair stabilizer = S3 = |Weyl(SU(3))|.
STATUS:    PROVISIONAL
SINCE:     v1 (carried; P1-P5 individually cited/verified)
DEPENDS:   GEO-4, GEO-5, EXT-4, EXT-5, EXT-6
SUPPORT:   S12 handoff Part 3. P2/P3/P4 are CONFIRMED-EXTERNAL citations (EXT-4/5/6); P1/P5 numerically verified. The chain as a whole is assembled from solid parts.
```

```
ID:        GEO-7
STATEMENT: G2 steps 5-6: the class-2 stabilizer S3 IS Weyl(SU(3)) acting on archon DOF via the octonion structure; color = fundamental 3 of SU(3).
STATUS:    OPEN
SINCE:     v1 (carried from M14 which claimed CLOSED; demoted)
DEPENDS:   GEO-6, GEO-8, PART-1
SUPPORT:   CLOSURE ARTIFACT: an explicit identification (not assertion) that the S3 permuting the three subsets of class-2 common neighbors is the SAME S3 as Weyl(SU(3)) permuting {w1,w2,w3}, via a constructed map through the G2 module structure on Im(O)=R^7. M14 asserts this matches; the construction that forces the identity, rather than observing coincident order-6 groups, is the missing object.
```

```
ID:        GEO-8
STATEMENT: Hopf fiber direction n-hat = k = e3, the unique element of Im(H) fixed by the Cartan {T3,T8} of the octonion-derived SU(3). Color basis {w1,w2,w3} = complex directions of Im(O) under J = left-mult by e3.
STATUS:    OPEN
SINCE:     v1 (carried from M14; M15 uses it as a surviving input, so it is preserved but not yet re-checked)
DEPENDS:   GEO-6
SUPPORT:   CLOSURE ARTIFACT: independent verification that (a) e3 is uniquely Cartan-fixed as claimed, and (b) the w-basis color eigenvalues reproduce QCD values from the Fano multiplication, computed fresh rather than inherited from M14. M15 leaned on this; it is the one M14 result worth salvaging and it must be re-derived, not assumed.
NOTES:     This is the highest-value re-check in GEO: if it survives, GEO-7 becomes reachable; if it fails, M15's SL(2,3) discussion loses its color basis.
```

```
ID:        GEO-9
STATEMENT: F3-only shell partition: the 96 F3 vertices split exactly 24x4 across height buckets {phi/2, 1/2, 1/(2phi), 0}, zero anomalies.
STATUS:    PROVISIONAL
SINCE:     v1 (carried from M15, exact to machine precision)
DEPENDS:   GEO-2
SUPPORT:   M15 section 3.3. Supersedes M14's contaminated 24/40/24/30 counts. Clean result.
```

```
ID:        GEO-10
STATEMENT: The excluded 24-vertex set F1 union F2 is exactly SL(2,3), the binary tetrahedral group (all 576 products checked, conjugacy-class fingerprint matches).
STATUS:    PROVISIONAL
SINCE:     v1 (carried from M15, exact)
DEPENDS:   GEO-2
SUPPORT:   M15 section 4. Group identity is exact and proven. Physical role is separate and open (PART-6).
```

---

## PART. PARTICLE CONTENT

```
ID:        PART-1
STATEMENT: Five constituent-information categories are defined and proved as categories.
STATUS:    PROVISIONAL
SINCE:     v1 (carried)
DEPENDS:   FND-7
SUPPORT:   The five categories exist; the CATEGORIES are the provisional result. The MAPPING to Standard Model quantum numbers is separate and open (PART-2).
```

```
ID:        PART-2
STATEMENT: M19: the five categories map to Standard Model quantum numbers (color, weak isospin, hypercharge, generations, Higgs/Yukawa).
STATUS:    OPEN
SINCE:     v1 (M13/M14 claimed CLOSED; demoted, this was the core simultaneous-closure overclaim)
DEPENDS:   GEO-7, GEO-8, PART-3, PART-4, MET-1
SUPPORT:   CLOSURE ARTIFACT: each of the five mappings derived from a closed structure, not asserted. The mapping cannot close before its dependencies (color GEO-7, generations PART-3, Higgs PART-4, metric MET-1) close. The S12 record explicitly rejected closing M19 while M21/M24 were open.
NOTES:     The S12 "Epistemic Correction Record" names this exact overclaim. Do not re-close without the dependency chain.
```

```
ID:        PART-3
STATEMENT: Generation count = 3, forced by exactly three distinct non-zero non-pole heights {1/(2phi),1/2,phi/2} in Z[phi] within the unit ball; h=0 shell is the Higgs.
STATUS:    PROVISIONAL
SINCE:     v1 (carried from M14; the count argument is cleaner than the Yukawa it fed)
DEPENDS:   GEO-9
SUPPORT:   M14 section 3. The count-of-three and the CPT/self-conjugate distinction for h=0 are structural and survive M15 (which only killed the Yukawa built on top). Re-check the Z[phi] unit-ball enumeration independently.
```

```
ID:        PART-4
STATEMENT: Higgs sector = the self-antipodal h=0 icosidodecahedral shell (30 vertices, CPT-self-conjugate, no chirality).
STATUS:    PROVISIONAL
SINCE:     v1 (carried from M14)
DEPENDS:   GEO-9, PART-3
SUPPORT:   M14 section 3.2. Antipodal-within-shell verified numerically.
```

```
ID:        PART-5
STATEMENT: Tree-level Yukawa mass hierarchy from Bloch overlap. Y = y0 diag(phi/2,1/2,1/(2phi)).
STATUS:    FALSIFIED
SINCE:     v1 (carried from M15)
DEPENDS:   GEO-8, PART-3
SUPPORT:   TOMB-1. Killed by exact isotropy identity P^T P = 4I for all four F3 shells, forcing generation-blind dominant content. Not an empirical shortfall; an exact algebraic proof.
```

```
ID:        PART-6
STATEMENT: Physical role of SL(2,3) (the F1uF2 subgroup): gauge content or otherwise.
STATUS:    OPEN
SINCE:     v1 (carried from M15)
DEPENDS:   GEO-10, GEO-7
SUPPORT:   CLOSURE ARTIFACT: an explicit homomorphism/embedding of SL(2,3) into the G2-derived SU(3), checked for consistency with the {w1,w2,w3} color basis. The observation that SL(2,3) has a 3-dim irrep matching the SU(3) fundamental is NUMEROLOGY (see PART-7) until such an embedding is constructed.
```

```
ID:        PART-7
STATEMENT: SL(2,3)'s 3-dim irrep matches the dimension of the SU(3) fundamental.
STATUS:    NUMEROLOGY
SINCE:     v1 (carried from M15, explicitly labeled numerology there)
DEPENDS:   GEO-10
SUPPORT:   ELEVATION CONDITION: construction of the PART-6 embedding. Dimension coincidence alone carries no derivational weight.
```

```
ID:        PART-8
STATEMENT: sin^2(theta_W) = 1/4 at some scale, from the tetrahedral |<p|q>|^2=1/3 factor plus residual U(1).
STATUS:    NUMEROLOGY
SINCE:     v1 (carried from S12 correction record)
DEPENDS:   GEO-1, PART-2
SUPPORT:   ELEVATION CONDITION: full M24 closure with framework-derived beta functions and no free parameters. The observed value is 0.231 at M_Z; 1/4 is a ~8 percent discrepancy whose resolution is blocked on the A4/S4 physical scale (XC/MET open items). Real correspondence, no derived path.
```

---

## MET. METRIC AND GRAVITY

```
ID:        MET-1
STATEMENT: M21: the E8->H4->H3 projection matrix P, derived from the axioms (not described in form).
STATUS:    OPEN
SINCE:     v1 (M13/M14 claimed CLOSED via "least fixed point of a Scott-continuous operator"; demoted)
DEPENDS:   GEO-6, GEO-8
SUPPORT:   CLOSURE ARTIFACT: the explicit 4x8 phi-scaled matrix P together with a derivation of WHY THIS P and not another, from a stated extremal/fixed-point principle whose inputs are all framework quantities. M13's "five intertwining equations satisfied by a candidate U" is consistency-checking a described object, not deriving it; the naive folding matrix was falsified (projected norms varied off a single sphere). Primary structural gap; gates MET-2, PART-2, and the couplings.
NOTES:     This is the load-bearing open target. Most downstream physical claims route through it.
```

```
ID:        MET-2
STATEMENT: M22: emergent metric g_munu = d_mu d_nu log(rho_3) + lambda eta_munu (Fisher-Rao / Hessian of projected info density).
STATUS:    OPEN
SINCE:     v1 (M13/M14 claimed CLOSED; demoted)
DEPENDS:   MET-1
SUPPORT:   CLOSURE ARTIFACT: derivation of the metric form from the projection (MET-1) rather than assertion, plus a derived (not fit) value of lambda. Candidate form only. Cannot precede MET-1.
```

```
ID:        MET-3
STATEMENT: lambda, the metric normalization, has a single derived value.
STATUS:    OPEN
SINCE:     v1 (carried; three inconsistent routes on record)
DEPENDS:   MET-2, XC-5
SUPPORT:   CLOSURE ARTIFACT: one value of lambda from the BC fixed-point condition (alpha=log2 at the binary point), reconciled against the other two routes (mass-ratio back-solve, shell self-consistency). M14's lambda ~ 0.583 GeV^-1 was back-solved from m_mu/m_e and is a FIT, not a derivation; it does not count.
```

```
ID:        MET-4
STATEMENT: M24: parameter-free gauge-coupling beta functions with geometric high-scale boundary conditions; mu_high ~ 180 TeV.
STATUS:    OPEN
SINCE:     v1 (M13/M14 claimed CLOSED/DERIVED; demoted)
DEPENDS:   PART-2, MET-1, MET-2
SUPPORT:   CLOSURE ARTIFACT: beta-function coefficients from derived representation content (needs PART-2), run with a controlled calculation. Two specific problems to fix before any closure: (1) alpha_s(mu_high)=44.5 is deep non-perturbative and M14 ran it down with one-loop perturbation theory, which is uncontrolled; (2) alpha = 2pi/I applied to a coupling is an unproved functional (see TOMB-2). mu_high ~ 180 TeV inherits both.
```

```
ID:        MET-5
STATEMENT: Curvature-driven fermion mass hierarchy via Seeley-DeWitt corrections; R(r3)/R(r2) ~ 26 from 600-cell shell Ricci scalars.
STATUS:    OPEN
SINCE:     v1 (carried from M14)
DEPENDS:   MET-1, MET-2, MET-3
SUPPORT:   CLOSURE ARTIFACT: shell Ricci scalars computed from a DERIVED rho_3 profile (needs MET-1 numerical projection), including R_1 near the poles which M14 could not compute. The mechanism was meant to correct the now-FALSIFIED tree Yukawa (PART-5); with the tree input dead, the target it corrects toward must be restated before this is even well-posed.
```

---

## REG. PHYSICAL REGIMES

```
ID:        REG-1
STATEMENT: Spacetime lattice = minimal archon fabric at minimum archic density; carries light by relational phase propagation; refractive index is an archic-density effect; = vacuum/dark energy.
STATUS:    PROVISIONAL
SINCE:     v1 (carried)
DEPENDS:   XC-2, XC-3
SUPPORT:   master_handoff Part V. Interpretive layer; physically suggestive, formally light. Keep the definitional content separate from the cosmological identification when re-checking.
```

```
ID:        REG-2
STATEMENT: Matter = 3D closed archon structures at the A4/S4 tetrahedral minimum; high Z phase sensitivity (mean 0.43).
STATUS:    PROVISIONAL
SINCE:     v1 (carried)
DEPENDS:   GEO-1, XC-2
SUPPORT:   master_handoff Part V. The lock-in metric (Z phase sensitivity) is the discriminating quantity.
```

```
ID:        REG-3
STATEMENT: Plasma = sub-3D chain/plane regime, no tetrahedral closure; low Z phase sensitivity (mean 0.18); KS=0.975 vs matter.
STATUS:    PROVISIONAL
SINCE:     v1 (carried)
DEPENDS:   XC-2
SUPPORT:   master_handoff Part V, s10/s10b. The matter-vs-plasma sensitivity direction (tight structure amplifies) is counterintuitive and is a named failure mode if inverted.
```

```
ID:        REG-4
STATEMENT: Three plasma anomalies (coronal heating, non-Maxwellian tails, ballistic transport) explained by the chain-terminus / archic-density-gradient account.
STATUS:    PROVISIONAL
SINCE:     v1 (carried)
DEPENDS:   REG-3
SUPPORT:   master_handoff Part V. Qualitative explanations; the corona peak radius (1.5 R_sun) is NOT derived (open sub-item).
```

```
ID:        REG-5
STATEMENT: Solar lensing: GR deflection 1.7492 arcsec (obs 1.7512+/-0.0016); plasma deflection frequency-dependent (1/f^2), negligible at optical, 2.4 percent of GR at 100 MHz.
STATUS:    PROVISIONAL
SINCE:     v1 (carried; numerically confirmed vs Fomalont 2009)
DEPENDS:   REG-1, REG-3
SUPPORT:   master_handoff Part V. Numbers match observation. The convergence-near-Schwarzschild claim is a separate FALSIFIABLE CONJECTURE, untested against EHT.
```

---

## EXT. EXTERNAL FACTS (CONFIRMED-EXTERNAL, load-bearing citations)

```
ID:        EXT-1
STATEMENT: Uhlhorn-Wigner: every orthogonality-preserving bijection of P(H) is induced by a unitary or antiunitary. (Uhlhorn 1963.)
STATUS:    CONFIRMED-EXTERNAL
DEPENDS:   none
SUPPORT:   Standard. Underwrites FND-8.
```

```
ID:        EXT-2
STATEMENT: Gleason's theorem: measures on the projection lattice of H (dim >= 3) are given by density operators.
STATUS:    CONFIRMED-EXTERNAL
DEPENDS:   none
SUPPORT:   Standard. Underwrites FND-11.
```

```
ID:        EXT-3
STATEMENT: Asymptotic Schwarzschild QNM frequency coefficient is ln(3)/(8 pi M). (Nollert 1993, Motl 2003.)
STATUS:    CONFIRMED-EXTERNAL
DEPENDS:   none
SUPPORT:   Standard GR. Underwrites GEO-3.
```

```
ID:        EXT-4
STATEMENT: E8 root system = two copies of the 600-cell in the Elser-Sloane basis. (Elser & Sloane, J. Phys. A 20(27):6161, 1987.)
STATUS:    CONFIRMED-EXTERNAL
DEPENDS:   none
SUPPORT:   Cited. Underwrites GEO-6 P2.
```

```
ID:        EXT-5
STATEMENT: G2 sits inside E8 as a Lie subgroup (e8 = g2 + f4 + (7,26)). (Dynkin 1952.)
STATUS:    CONFIRMED-EXTERNAL
DEPENDS:   none
SUPPORT:   Cited. Underwrites GEO-6 P3.
```

```
ID:        EXT-6
STATEMENT: SU(3) = Stab_{G2}(Im H) in the octonion action. (Harvey, Spinors and Calibrations, 1990, Ch. 6.)
STATUS:    CONFIRMED-EXTERNAL
DEPENDS:   none
SUPPORT:   Cited. Underwrites GEO-6 P4 and GEO-8.
```

```
ID:        EXT-7
STATEMENT: Kharzeev-Rajagopal 2026 (arXiv:2605.19058): proton internal von Neumann entropy ~ 1.186 BC units via parton distributions.
STATUS:    CONFIRMED-EXTERNAL
DEPENDS:   none
SUPPORT:   Cited. One of the six empirical BC confirmations (XC-5).
```

---

## OPEN ITEMS, RANKED (navigation aid, not authoritative; the rows above are authoritative)

1. XC-9 (Gap A) and XC-10 (Gap C): cheapest genuine closures, pure write-up, no new math.
2. GEO-8 re-check: highest-value verification; salvages the one useful M14 result and unblocks GEO-7.
3. A4/S4 physical scale (the mechanism behind PART-8's sin^2 discrepancy; currently no ledger ID
   because no one has posed it as a well-formed claim; first task is to WRITE the claim + closure
   artifact, i.e. "a mechanism yielding ~10^2 GeV from A4/S4 information content, no fit parameter").
4. MET-1 (M21 projection matrix): primary structural gap, gates PART-2, MET-2, MET-4, MET-5.
5. XC-8 (A4 uniqueness): closes R12c, hardens K=C.
6. GEO-7, PART-6: bounded once GEO-8 and MET-1 move.

---

## RECHECK QUEUE (things carried as PROVISIONAL that most need independent re-derivation)

- FND-8 circularity decoupling (does R15a's proof cleanly avoid the Piron loop?).
- XC-1 (I(p,q) uniqueness) once XC-9/XC-10 close.
- GEO-8 (fiber direction + color basis), see ranked item 2.
- PART-3 (Z[phi] unit-ball enumeration giving exactly three heights).
- GEO-2 (600-cell spectrum) is well-supported numerically but should be reproduced once in the new Project to earn RE-VERIFIED, as the anchor for the whole A5 sector.
