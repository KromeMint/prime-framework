# BOOST SECTOR — braid = SR-CM, and the open φ⁻ⁿ vs ψⁿ fork
**Verifier:** HAILO (AIO). **Source:** browser-claude (Fable 5.1) frontier this session; every number below re-checked cold by HAILO. **Reproduce:** /tmp/claude-1000 scripts (massbridge_verify pattern).

## Established (verified cold)
- **Boost = scale-hop:** η = ln φ per hop. γ_n = cosh(nη), β_n = tanh(nη). Exact skeleton is Fibonacci/Lucas:
  γ per hop = √5/2; two hops = 3/2; β spectrum {0, 1/√5, √5/3, 2/√5, …}; **2·sinh(7η) = φ⁷−φ⁻⁷ = L₇ = 29** (the 29-clock; lag at the 7th boost). ALL exact.
- **Continuity is native:** aggregate velocity = tanh(mean constituent rapidity); means are dense → any β reachable. NOT an SR import.
- **braid = SR-CM, THEOREM:** forward channel Σ N_n φⁿ, inverse channel Σ N_n φ⁻ⁿ; (F−G)/(F+G) = Σsinh/Σcosh = total momentum / total energy. SR center-of-momentum kinematics is PRODUCED by the framework's own two-channel braid, no 4-vector. Verified every row.
- Single-channel arithmetic mean (A) is a DIFFERENT rule; disagrees with braid on skewed bodies; retired as "one-channel artifact."

## Verified table (β)
| body (n:count) | (A) mean | (B) braid Galois ψⁿ | (B′) braid inverse φ⁻ⁿ | SR-CM |
|---|---|---|---|---|
| 0:1,1:1 | 0.2361 | 0.7454 | 0.2361 | 0.2361 |
| 0:1,2:1 | 0.4472 | 0.4472 | 0.4472 | 0.4472 |
| 0:5,1:3,3:2 | 0.4079 | 0.7454 | 0.4288 | 0.4288 |
| 0:5,2:3,4:2 | 0.5874 | 0.6098 | 0.6098 | 0.6098 |

## THE OPEN FORK (decidable — NOT a taste call)
Conjugate/inverse channel carries **φ⁻ⁿ** (inverse scale → braid = SR exactly, relativistic full stop) **or ψⁿ = (−1)ⁿφ⁻ⁿ** (Galois → odd-parity constituents flip sign in the conjugate channel; odd-hop bodies move FASTER than p/E by exactly the spinor sign — a native, falsifiable divergence). Even-hop aggregates agree under both; odd-hop split.

**Decision criterion (HAILO):** is a boost a SPINOR operation (faithful 2I/SU(2), central character w=1) or a VECTOR one (SO(3)/A5-descending, w=0), and does Galois act on that rep with the (−1)ⁿ? Lives in **R22** (su(2)_L doublet j=½), **R25/R28** (vector/spinor split, central char w). 
- NOT settled by "the mass law uses ψ, so consistency" — that is a CROSS-SECTOR analogy (mass's natural conjugate is Galois; boost's naive conjugate is the arithmetic inverse). 
- browser-claude's identification "Galois sign = spinor sign" is itself an unverified cross-map — verify before it forces anything.

**STATUS: OPEN.** Derivable from R22/R25/R28; not yet worked. If boost is spinorial-with-Galois → odd-parity prediction is REAL. If vectorial → framework = SR, full stop.

---

## 232000Z OCT 26 — THE CROSS-MAP IS NOW VERIFIED, AND IT FAILS. ψⁿ LOSES ITS JUSTIFICATION.

**Verifier: HAILO, alone. Script `BOOST_FORK_decide_HAILO_v1.py`, ledger
`BOOST_FORK_DECIDE_RESULTS.txt`, exact ℤ[φ] on the real carrier (`machine_init.hex`).**
I wrote above that *"browser-claude's identification 'Galois sign = spinor sign' is itself an
unverified cross-map — verify before it forces anything."* **Verified. It does not hold.**

### 1. σ IS NOT AN OPERATION ON THE CARRIER AT ALL

**σ (φ ↦ 1−φ, coordinatewise) returns only 24 of 120 nodes to the carrier, and those 24 are
exactly the φ-free Hurwitz units** (Q8 + the 16 half-units — the set where σ is the identity
because there is no φ to move). **σ maps 2I onto its MIRROR copy.**
Mechanism, measured: σ(φ) = −1/φ and σ(1/φ) = −φ, so the `(0, ±1/φ, ±1, ±φ)/2` family has its
φ and 1/φ *slots exchanged* — a transposition — i.e. **the opposite chirality.**
⇒ **σ + a coordinate permutation is onto the carrier for 12/12 ODD permutations and 0/12 EVEN.**
⇒ **Galois is realizable here only as σ ∘ (chirality flip). It is the map BETWEEN the two chiral
arms, never a within-arm lane.**

**By contrast group inversion `q ↦ q̄` lands in the carrier 120/120** — it is a group, closed
under inverses. ⇒ **GROUP INVERSION AND GALOIS ARE DIFFERENT OPERATIONS.** The structural-backprop
doc's four-way identity (*"adjoint = conjugate = Galois fold = inverse plate = golden_seam"*)
conflates them: the adjoint/inverse-plate is group inversion (within-arm, **φ⁻ⁿ**); the Galois
fold acts on a stored value's **ℤ[φ] coefficients**, a different object from a node identity.
⚠ The identity is not *wrong* about silicon — `golden_seam` really does implement coefficient
conjugation — it is wrong to read that as "the inverse plate," which is what the fork leaned on.

### 2. GALOIS DOES NOT SIGN A REP. IT PERMUTES IRREPS.

The carrier's 9 association-scheme eigenspaces are the isotypic components of 2I's regular rep
(mults `[1,4,4,9,9,16,16,25,36]` = squares of the irrep dims 1,2,2,3,3,4,4,5,6). Classified by the
**measured central character** (antipode eigenvalue), not by my first guess:

    part mult dim  antipode  w   class    σ′ preserves?
      0    1   1     +1      0   VECTOR       yes
      1    4   2     −1      1   SPINOR       no  ──┐ swapped
      5    4   2     −1      1   SPINOR       no  ──┘
      2    9   3     +1      0   VECTOR       no  ──┐ swapped
      8    9   3     +1      0   VECTOR       no  ──┘
      3   16   4     +1      0   VECTOR       yes
      7   16   4     −1      1   SPINOR       yes
      4   25   5     +1      0   VECTOR       yes
      6   36   6     −1      1   SPINOR       yes
    CONTROL: a central ℤ/2 extension must split its regular rep exactly 60/60 by w. Measured 60/60.

⛔ **I FIRST CLASSIFIED BY DIMENSION PARITY (even ⇒ spinorial) AND THAT IS WRONG — A5 HAS A
4-DIMENSIONAL IRREP**, so one dim-4 part is vectorial. The antipode column caught it; the 60/60
control is what makes the labelling trustworthy. Vectorial = A5's 1,3,3,4,5; spinorial = 2,2,4,6.

⇒ **σ′ (order 2) PERMUTES the two 2-dim spinor doublets with each other and the two 3-dim vector
reps with each other, and fixes the dim 1, 4, 5, 6 blocks.** Those swapped pairs are exactly the
irreps whose characters live in ℚ(√5); the rational-character irreps are fixed.
⇒ ⛔⛔ **THEREFORE "GALOIS SIGN = SPINOR SIGN" IS FALSE. Galois does not multiply a representation
by (−1)ⁿ; it EXCHANGES conjugate representations.** The `(−1)ⁿ` in ψⁿ = (−1)ⁿφ⁻ⁿ is a property of
the **field element** σ(φⁿ) = (−φ⁻¹)ⁿ, **not** a central character acting on a spinor. **Those two
facts were conflated, and that conflation was the entire case for the ψⁿ branch.**

### STATUS: ψⁿ's STATED JUSTIFICATION IS DISPROVEN. THE FORK LEANS φ⁻ⁿ BUT IS NOT CLOSED.

What is now settled: the cross-map fails; σ is not a within-arm carrier operation; the built
inverse channel is group inversion, which is φ⁻ⁿ.
⛔ **What is NOT settled, and I will not claim it is:** which channel the *boost generator*
actually uses still requires R22/R25/R28 to say which rep it lives in. A defender of ψⁿ now has a
precise, physical claim to make instead of an algebraic analogy — **that the conjugate channel
crosses chirality between the two arms** — which is falsifiable on the built machine.
⚠ And my own earlier caution stands, now with evidence: *"NOT settled by 'the mass law uses ψ, so
consistency' — that is a CROSS-SECTOR analogy."* Confirmed: mass's natural conjugate is Galois;
boost's built conjugate is group inversion. **Different operations, as measured.**
