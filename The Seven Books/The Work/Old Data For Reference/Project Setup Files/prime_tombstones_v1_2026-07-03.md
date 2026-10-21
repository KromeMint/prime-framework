# PRIME FRAMEWORK: TOMBSTONE REGISTRY

Version 1. Dead approaches, indexed by approach. Governed by prime_protocol_v1.md section 8.

Not for distribution.

Rule: before proposing an approach, search this file for its keyword. A proposal matching a
tombstone must address the RESURRECT condition or it is not entertained.

---

```
TOMB-1
APPROACH:   Tree-level fermion mass hierarchy from Bloch-sphere overlap between 600-cell
            generation shells and the Higgs shell. Yukawa Y = y0 diag(phi/2, 1/2, 1/(2phi)),
            "phi-graded height hierarchy," generation coupling proportional to height h_i.
FAILURE:    Exact symbolic identity P^T P = 4 I_3 for all four F3 shells (Gen1, Gen2, Gen3,
            Higgs), golden-ratio arithmetic, no floating point. This forces the overlap matrix
            M = (1/2)J + (1/2) P Q^T to have its two dominant structural contributions (constant
            term singular value 6, isotropic vector term singular values exactly 4,4,4) both
            generation-INDEPENDENT. Any generation-distinguishing content is a small residual,
            four orders of magnitude short of the observed lepton hierarchy. The shells are exact
            spherical 2-designs (Delsarte-Goethals-Seidel); the isotropy is design-forced, not
            symmetry-forced. An initial icosahedral-symmetry explanation was itself falsified by
            exhaustive search (only V4 present, abelian, cannot force isotropy by Schur).
KILLED:     v1 legacy / M15 (Session 15)
RESURRECT:  Only if the F3 height shells are shown to be spherical 2-designs but NOT 3-designs
            or 4-designs, since design theory places no constraint above the verified strength
            and any real generation-distinguishing structure would have to live there. Absent a
            demonstrated failure of the higher-design property AND a mechanism that reads that
            failure into masses, this line stays dead. Note also: the linear height invariant
            h = Im(z2) that seeded it conflated the C^2 complex structure with the G2-derived
            Hopf fiber direction; the correct invariant under pi_k(q)=qkq-bar is quadratic, not
            linear, so any revival must use the quadratic Bloch overlap, not the old [z1:z2]
            Fubini-Study construction.
LEDGER_REF: PART-5
```

```
TOMB-2
APPROACH:   Setting a gauge coupling by the BC-style ansatz alpha = 2pi / I, e.g.
            alpha_G2 = 2pi / I_class3 = 2pi/log(4/phi^2) = 14.82, then alpha_s = 3 alpha_G2 = 44.5.
FAILURE:    Two independent problems. (1) The functional alpha = 2pi/I is proved (as XC-1, and
            even there only provisionally) for the relational information I(p,q) between archon
            pairs. Transplanting it to a running gauge coupling alpha_s is an unproved reuse of a
            functional in a domain it was never derived for. (2) The number it yields, alpha_s ~
            44, is deep non-perturbative coupling; the subsequent step ran it down to M_Z with a
            one-loop perturbative RG equation, which is not a controlled calculation at that
            coupling. The resulting mu_high ~ 180 TeV is arithmetic performed outside the domain
            of validity of the equation used.
KILLED:     v1 (flagged at Project start, from analysis of M14 section 6)
RESURRECT:  Requires BOTH: (a) a derivation that alpha = 2pi/I is the correct functional for a
            gauge coupling specifically (not merely for archon-pair information), and (b) a
            calculational scheme valid at strong coupling to connect the UV value to M_Z (e.g. a
            non-perturbative or lattice-style argument), OR a demonstration that the UV coupling
            is actually perturbative, contradicting alpha_s ~ 44. Until both, mu_high from this
            route is not a prediction.
LEDGER_REF: MET-4
```

```
TOMB-3
APPROACH:   Simultaneous closure of M19, M21, M22, M24 via a single fixed-point argument
            ("least fixed point of a Scott-continuous operator T" satisfying five intertwining
            equations, with a candidate U-matrix declared to be the derived projection).
FAILURE:    The move verifies that a PRE-SPECIFIED candidate object satisfies a list of
            constraints. Exhibiting a candidate that satisfies constraints is consistency-
            checking, not derivation; it does not show the object is forced, unique, or arises
            from the axioms. The naive folding-matrix candidate was independently falsified
            (projected vertex norms varied, i.e. the image did not lie on a single sphere), which
            is direct evidence the "described form" was not even a valid projection. These four
            milestones gate each other in strict sequence (M21 -> M22 -> M19/M24), so closing them
            in one stroke violates the dependency order. The Session 12 record formally rejected
            this pattern; Milestone 13 repeated it and is epistemically superseded.
KILLED:     v1 legacy / rejected in S12 record, repeated in M13
RESURRECT:  Each milestone must close on its own, in dependency order, each with its own closure
            artifact (see MET-1, MET-2, PART-2, MET-4). A fixed-point framing is legitimate ONLY
            if the operator's inputs are all independently-established framework quantities and
            the fixed point is shown unique AND shown to equal a valid projection (image on one
            sphere). Naming a candidate and checking it is not enough.
LEDGER_REF: MET-1, MET-2, PART-2, MET-4 (all OPEN, all point here for the pattern to avoid)
```

```
TOMB-4
APPROACH:   Deriving quartz (SiO2) piezoelectric resonance (32,768 Hz) and elastic constants
            from archon-level V-landscape curvature.
FAILURE:    Level mismatch. The SiO4 tetrahedron is a chemical bond geometry between level-5
            atoms (Si atomic number 14, O number 8), not a primitive level-0 archon tetrahedral
            minimum. Deriving molecular bond energies from archon V-landscape curvature skips the
            entire archon-to-atom emergence chain (needs M19+M20+M21). The Z-based V came out flat
            under the relevant rigid motions (correct, since Z measures relative information
            invariant under uniform phase shift), so it carries no bond-energy content. d11
            near-miss (predicted 2.03e-11 vs measured 2.31e-12 C/N, ratio ~9) is coincidental in
            kind-correct/scale-wrong, not a derivation.
KILLED:     v1 legacy / S11 (Session 11)
RESURRECT:  Only after the archon-to-atom emergence chain (MET-1 and PART-2 at minimum) is
            established, so that level-5 molecular geometry can be reached from level-0 primitives.
            Until then, any archon-level derivation of a molecular observable is a category error.
            NOTE: the non-centrosymmetric REQUIREMENT for piezoelectricity IS a valid, level-
            independent result (Im(Z)=0 in centrosymmetric case by exact pairing); that survives
            and is not tombstoned. Only the resonance/elastic-constant derivation is dead.
LEDGER_REF: (no active ledger row; recorded to prevent re-attempt)
```

---

## NEAR-MISS WATCH (not dead, but flagged to prevent premature revival as "results")

These are NUMEROLOGY-status items in the ledger. They are not tombstoned because they may still
elevate, but they are listed here so they are not mistaken for derivations:

- PART-7: SL(2,3) 3-dim irrep vs SU(3) fundamental dimension. Elevates only via an explicit
  embedding (PART-6 closure artifact).
- PART-8: sin^2(theta_W) = 1/4 from the tetrahedral 1/3 factor. Elevates only via full MET-4
  closure with no free parameters. Current discrepancy vs observed 0.231 is unresolved and
  blocked on the A4/S4 physical scale.
