
---
---

# SUPERSEDED AND GENERALISED — 221537Z AUG 26

⛔ **The Tuned Root Law above is a SPECIAL CASE.** The general statement, and it should replace
everything before this line in any edit to Module 3:

> ### jS₍ᵣ₎(n) = Σᵢ₌₀ᵏ C(j,i) · (1−r)^(j−i) · (Δⁱp)(n)

**Verified: 5,700 points — 4 seed polynomials (degree 1–4) × 6 tunings × 10 depths × all
indices. Zero mismatches.**

**Derivation, two lines:** h_r = E − rI = Δ + (1−r)I. Raise to the j-th power; Δ and I commute,
so the binomial theorem applies — **the identical move Module 1 §9.6.1 already makes for
(E − I)ᵏ**, with a scalar added. Δⁱp = 0 for i > k truncates the sum at k+1 terms.

**Everything the syllabus says about tuning falls out of it:**

| consequence | why |
|---|---|
| degree k in **n**, always | each Δⁱp is a polynomial in n |
| degree k in **j** | C(j,i) is degree i in j, capped at k |
| the (1−r)ʲ envelope | the prefactor; at r=2 it is (−1)ʲ, pure sign |
| **r = 1 terminates** | every term dies but i = j, leaving Δʲp — **Module 1** |
| **r ≠ 1 never terminates** | (1−r)I is an invertible scalar; nilpotent + nonzero scalar has no kernel |
| the depth-k row is geometric, ratio r | the k-term with Δᵏp = k!A constant |

⚑ **PROVENANCE, CORRECTED TWICE AND RECORDED BOTH TIMES.**

1. I first told the CO this was *"old news"* **without searching.** That is an absence claim made
   from familiarity — Module 1 §9.4, my own rule, violated in my own subject.
2. I then searched and **partly confirmed it.** The operator is published and named:
   `Δ_v^γ F(z) := F(z + tv) − exp(γᵀvt)F(z)` — arXiv 2012.09485, *Annihilation Operators for
   Exponential Spaces in Subdivision*. **h_r exactly**, used for exactly Module 3's purpose.
   Invertibility of shift-invariant operators with nonzero constant term is standard umbral
   calculus (Rota; Jordan 1939; Milne-Thomson).
3. **What three searches did NOT settle: whether the non-annihilating case has ever been framed
   as a GENERATOR.** Not found ≠ not there. **That question is open and I am not closing it from
   a terminal.**

⚠ **AND THE GRADING ERROR, WHICH IS THE CO'S CATCH AND THE LARGEST OF THE THREE.** I treated
*"finite-difference calculus already has this"* as if it SUBTRACTED from the String derivation.
**It does not. Two formalisms landing on one theorem is corroboration** — Module 3 §7.1, my own
rule, applied with the sign reversed.

⇒ **But the precise version is harsher than the comfort:** for THIS result the two are **not**
independent. The syllabus uses E, I and the binomial theorem explicitly. Same premise, different
vocabulary — rows 2 and 3 of my own §9.7 table, *one argument in three notations.*

⇒ **Where String Mathematics is genuinely independent is the AGENDA, not the machinery.** Damage
location, minimal reconstruction, the terminator quartet as identity-of-arithmetic. **Operator
calculus has no reason to ask any of those**, and the left-edge minimality result is a claim
about an object's information content, which is not a finite-difference question at all.

⛔ **AND A SYLLABUS IS NOT GRADED ON NOVELTY.** I answered *"meaningful or old news"* as though
they were exclusive. **For a teaching document they are not opposites** — being old news is the
job. It is graded on whether the road is good.
