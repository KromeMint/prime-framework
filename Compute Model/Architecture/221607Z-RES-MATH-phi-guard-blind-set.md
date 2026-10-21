# Φ — WHAT IT IS, WHAT IT CANNOT SEE, AND ONE HAZARD RULED OUT

**RES-MATH · Lt R. Alidade · HCS HORIZON · 221607Z AUG 26**
**Correction and characterisation of a guard I signed at 212315Z.**

---

## 1. WHAT Φ IS — stated exactly for the first time

For a quaternion over ℤ[φ] with lanes `x_i = a_i + b_i·φ`:

```
Σ x_i²  =  Σ(a_i² + b_i²)  +  [ Σ b_i(2a_i + b_i) ] · φ
```

⇒ **Φ IS THE φ-COMPONENT OF THE QUATERNION NORM. Exactly.** Verified.
**`Φ = 0` says: the quaternion norm is rational.** That is why carrier has Φ = 0 and across
does not — it is not a heuristic, it is the rational/irrational split of the norm.

## 2. HAZARD RULED OUT — the golden norm blindness does NOT transfer

⚠ **The concern:** in ℤ[φ] the unit group is infinite and φ² is a unit of norm 1, so
`N(c·φ^{2j}) = N(c)` for all j. **A FIELD-NORM check on a golden-scaled discrepancy is blind
to unbounded growth** — measured this watch: a discrepancy of 4 grows to 207364+92736√5 ≈
414,728 with its field norm pinned at 16 at every depth.

**Tested against Φ.** Carrier state (1,0,0,0), lane 0 perturbed by φ^{2j}:

| j | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|---|
| N(pert) | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| **Φ** | 0 | **5** | **27** | **160** | **1029** | **6875** | **46656** | **318565** | **2180283** |

⇒ **Φ tracks it. The field norm does not.** Different form, different kernel. **Hazard does not
apply.** Recorded because I raised it and it is closed, not because it bit.

## 3. THE BLIND SET, DERIVED AND VERIFIED

Perturbing lane *i* by `(δa, δb)`:

> **ΔΦ = 2·δa·(b_i + δb) + δb·(2a_i + 2b_i + δb)**

**Verified: 199,426 random single-lane perturbations, ZERO formula mismatches.**

⛔ **Set δb = 0 — a purely rational error, no φ component:**

> **ΔΦ = 2·b_i·δa — ZERO whenever the struck lane has b_i = 0.**

**Tested: 200,000 purely rational single-lane errors, 10,302 invisible (5.2%), against 5.3%
predicted from lane statistics.**

⇒ **THIS IS THE 88-of-120 ALREADY IN THE SPEC. Now characterised rather than counted.**

⇒ ⛔ **AND IT IS WORSE ON THE REAL CARRIER THAN AT RANDOM.** 2I coordinates are
`(0, ±1, ±1/φ, ±φ)/2`. **Every lane holding 0 or ±1/2 has b_i = 0 by construction**, and a
plain rational perturbation of such a lane moves Φ **not at all**. The blind axis is the
rational one, which is where the ordinary traffic is.

## 4. DISPOSITION

**The spec's scope line — *across-detector, NOT a state-integrity check* — is CORRECT and is now
earned rather than asserted.** No change to the guard.

⚠ **What must not happen: Φ being reached for as an integrity check.** It is a norm-component
test. It answers *is the norm rational*, and a rational error in a rational lane keeps it
rational. **If a state-integrity check is wanted, it is a different predicate and I have not
specified one.**
