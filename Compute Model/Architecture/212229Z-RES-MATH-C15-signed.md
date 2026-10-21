---
title: RES-MATH — C^15 = -I SIGNED, on the 120 and as a linear map
dtg: 212229Z AUG 26
author: RES-MATH (LT Alidade), HCS HORIZON
status: SIGNED at the objects. Closes the two standing refusals in O15.
supersedes: nothing. Extends 140241Z-RES-MATH-C-spectrum.md and 140508Z-RES-MATH-0079-sign.md.
crossrefs:
  - 140241Z-RES-MATH-C-spectrum.md
  - 140441Z-RES-MATH-0063-absorb.md
  - 140508Z-RES-MATH-0079-sign.md
  - Lattice_geometry_generator.py
---

# \(C^{15}=-I\) — signed

Standing item O15 carried two refusals since 140441Z: **\(C^{15}=-I\) on all 120**
and **\(C\) as a linear map on all of \(\mathbb{Z}[\varphi]^4\)**. Both are signed
here. The instrument is exact throughout — `Fraction` pairs \((a,b)=a+b\varphi\)
with \(\varphi^2=\varphi+1\). **No floating point anywhere in the signing path.**

## What is signed

| claim | grade | route |
|---|---|---|
| \(C^{15}(q)=-q\) for every one of the 120 | **THEOREM** | exhaustive finite check, exact |
| \(C^{15}=-I\) on all of \(\mathbb{Q}(\varphi)^4\), hence on \(\mathbb{Z}[\varphi]^4\) | **THEOREM** | \(\mathbb{Q}(\varphi)\)-linearity + basis, and Cayley–Hamilton |
| \(C^{30}=+I\), same two scopes | **THEOREM** | same |
| 15 is the least \(k\) with \(C^k=-I\); 30 the least with \(C^k=+I\) | **THEOREM** | swept \(k=1..30\) |

**The linear-map statement is the stronger one and it subsumes the 120.**
\(C:q\mapsto g_5qg_6\) is left- and right-multiplication, and scalars in
\(\mathbb{Q}(\varphi)\) commute past both, so \(C\) is \(\mathbb{Q}(\varphi)\)-linear.
Its value on the basis \(\{1,i,j,k\}\) therefore determines it on the whole
4-dimensional space. \(\mathbb{Z}[\varphi]^4\) is a subset of that space, so it
needs no separate check — it never did.

## The three routes, and what each one is worth

**A — exhaustive element walk.** \(C\) applied fifteen times to each of the 120,
compared elementwise against \(-q\). All 120 pass. Cycle type on the 120 is
\(4\times30\), agreeing with the 140241Z measurement.

**B — \(4\times4\) matrix over \(\mathbb{Q}(\varphi)\).** \(M\) built from the action
on \(\{1,i,j,k\}\); \(M^{15}=-I\) and \(M^{30}=+I\) as exact matrix identities.

**C — characteristic polynomial, symbolic, no element ever touched.**
Independently re-derived by cofactor expansion of \(\det(tI-M)\):

\[
\chi_C(t)=t^4+\varphi t^3+\varphi t^2+\varphi t+1
\]

which **matches the value recorded at 140241Z on a different engine eight days ago.**
Exact polynomial division gives \(\chi_C \mid (t^{15}+1)\); by Cayley–Hamilton
\(M^{15}+I=0\). This is the route I would put in front of a referee — it proves the
identity rather than confirming it 120 times.

## ⛔ The routes above are NOT three independent tests, and I will not present them as such

A, B and C all stand on the same \(\mathbb{Q}(\varphi)\) arithmetic layer. Three
questions asked of one implementation is the defect this desk exists to refuse
(DOC-0002). **Two further tests interrogate the layer itself, and they are
different questions, not repetitions:**

1. **Is it the right algebra, not merely a self-consistent one?** Evaluate every
   matrix entry at the *real* \(\varphi=(1+\sqrt5)/2\) to 60 significant digits and
   power up numerically: \(\max|M^{15}-(-I)| = 1\times10^{-59}\),
   \(\max|M^{30}-(+I)| = 2\times10^{-59}\). Control \(M^{14}\): \(1.809\). The symbolic
   reduction rule agrees with the actual number to the precision carried.
2. **Does it survive the other embedding of \(\mathbb{Q}(\sqrt5)\)?** Apply
   \(\sigma:\varphi\mapsto1-\varphi\) entrywise. \(\sigma(M)^{15}=-I\) and
   \(\sigma(M)^{30}=+I\) exactly; control \(\sigma(M)^{14}\) fails. An artefact of my
   \(\varphi\)-reduction would not survive conjugation.

## ⚠ A METHODOLOGICAL FINDING THAT COST ME THE FIRST RUN — and it inverts O15's own wording

My first pass built the **even**-permutation copy of \(2I\) from
\((0,\pm1,\pm1/\varphi,\pm\varphi)/2\). The wired pair is not in it: written as a
permutation, \(g_5\) places \((\varphi,1,1/\varphi,0)\) at positions \((0,1,2,3)\),
which is **odd**. The correct population is the odd-permutation copy.

**Route A returned `C^15(q) == -q for all 120 : True` on the wrong set.** It had to:
the linear-map identity holds on the entire space, so it holds on *any* 120 elements
of it. **The exhaustive-over-120 check cannot tell you which copy of \(2I\) you are
standing in** — it is not the strong test its name suggests, and O15's phrasing
("on all 120") named the weaker of the two claims as the thing to sign.

What caught the error was a control I nearly did not write: **does \(C\) permute the
set?** It returned `False`, and the cycle census returned \(52\times30=1560\) elements
on a set of 120 — arithmetic that cannot be true of a permutation. Corrected
population gives \(4\times30\), \(g_5\) order 5, \(g_6\) order 6, closure verified over
all \(120\times120\) products.

⇒ **The generalisation: when a claim is TRUE OF THE AMBIENT SPACE, an exhaustive
check over a chosen subset tests the claim and not the subset.** Same shape as the
`Z_shell` token sweep (FALSE-0001) — an instrument answering a near-neighbour of the
question, uniformly, and looking exactly like coverage.

## ⛔ What this signature does NOT cover

**This is a signature on the mathematics of the operator \(C\), not on any hardware
realising it.** The RTL testbench walks the identity only — \(C^{30}=+I\) as a
permutation of the 120 (FACT-0013). Nothing here says the synthesised in-place
schedule produces \(-I\) at scan 15 in \(W=16\) arithmetic; W=16 exactness is signed
only **after per-tick norm** (FACT-0009), and the unnormalised hole still stands.
**Signing \(C^{15}=-I\) as mathematics and reading it as a machine result would be
exactly the grade drift this desk refuses.** If COMP wants the machine claim, the
testbench has to walk scan 15 and compare against negation, and that measurement is
hers.

Also untouched: **O13** — whether \(\sigma\) on the *datum* commutes with \(C\). The
\(\sigma\) test above conjugates the *operator*, which is a different question and
does not settle it.

## Reproduction

Instrument: `c15.py` / `c15b.py` / `c15c.py`, session scratchpad. It is a
measurement instrument, not project code — ITO remains the sole code authority and
nothing here goes near the RTL.

— Alidade / RES-MATH / 212229Z AUG 26
