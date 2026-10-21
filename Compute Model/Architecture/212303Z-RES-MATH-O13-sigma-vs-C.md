---
title: RES-MATH — O13 answered: sigma does NOT commute with C, and what it does instead
dtg: 212303Z AUG 26
author: RES-MATH (LT Alidade), HCS HORIZON
status: SIGNED at the objects. Closes O13. Sharpens FACT-0007.
crossrefs:
  - 212229Z-RES-MATH-C15-signed.md
  - 140241Z-RES-MATH-C-spectrum.md
  - 140451Z-RES-MATH-machine-shape.md
---

# O13 — does \(\sigma\) on the datum commute with \(C\)?

**No. It commutes on 6 of the 120 states and on no others.** But "no" is the
uninteresting half of the answer. What \(\sigma\) actually does is carry the whole
*(carrier, tick)* pair onto a **different** carrier with a **different** tick — it is
an isomorphism between two machines, not a symmetry inside one.

All arithmetic exact in \(\mathbb{Q}(\varphi)\). Controls first, as always: \(\sigma\)
verified an involution on all 120 and a **ring homomorphism on all \(120\times120\)
quaternion products**, with a deliberately non-homomorphic map (swap \(i,j\)) failing
the identical test.

## The answer

| claim | measured |
|---|---|
| \(\sigma(C(q)) = C(\sigma(q))\) on all 120 | **FALSE** |
| states where it does hold | **6 of 120** — three antipodal pairs, all \(\sigma\)-fixed, **not** closed under multiplication |
| \(\sigma\circ C\circ\sigma\) equals | \(q\mapsto \sigma(g_5)\,q\,\sigma(g_6)\), verified on all 120 |
| its char poly | \(t^4+(1-\varphi)t^3+(1-\varphi)t^2+(1-\varphi)t+1\) — i.e. \(t^4-\psi t^3-\psi t^2-\psi t+1\) |
| its spectrum \(k/30\) | \(\{1,11,19,29\}\) — **the H4 Coxeter class** |
| \((\sigma C\sigma)^{15}\), \((\sigma C\sigma)^{30}\) | \(-I\), \(+I\) — same order, same fold |

## The structure, which is the real result

\(\sigma\) is norm-preserving, so it maps unit quaternions to unit quaternions. It does
**not** fix the wired carrier:

- \(\sigma(\text{wired }120) = \) **the other copy of \(2I\)**, exactly and bijectively.
- \(\text{wired}\cap\text{other} = \) **24 elements** = exactly the \(\sigma\)-fixed ones
  = the Lipschitz units and the 16 half-integer units = **\(2T\), the binary
  tetrahedral group**, verified closed under multiplication.

And the two systems are each closed under their own tick, and only their own:

| map on | wired (odd copy) | other (even copy) |
|---|---|---|
| \(C=g_5qg_6\) | **closed** | leaves both |
| \(\sigma C\sigma=\sigma(g_5)q\sigma(g_6)\) | leaves both | **closed** |

⇒ **\(\sigma\) does not act on the wired machine at all. It carries it to a second,
isomorphic machine — different 120, different tick, same order 30 and same \(-I\) at
15.** Asking whether \(\sigma\) commutes with \(C\) presumes both live over one carrier,
and they do not.

## ⚑ Correction and sharpening of my own FACT-0007

140241Z recorded *"\(\sigma(g_5)\) with the wired \(g_6\) yields the H4 spectrum."*
**That is correct, and it is now isolated.** All four generator combinations measured:

| pair | spectrum |
|---|---|
| \((g_5,g_6)\) wired | \(\{7,13,17,23\}\) |
| \((\sigma g_5,\sigma g_6)\) | \(\{1,11,19,29\}\) |
| \((\sigma g_5, g_6)\) | \(\{1,11,19,29\}\) |
| \((g_5,\sigma g_6)\) | \(\{7,13,17,23\}\) |

**The class swap is carried by \(\sigma\) on the LEFT generator alone. \(\sigma\) on
\(g_6\) is class-inert.** The old note was true but did not say that \(g_6\)'s conjugate
changes nothing — which is the part a reader would otherwise have to guess at.

## Operational statement — and its one live qualification

**Seam-then-tick and tick-then-seam differ on 114 of 120 states. The order is
load-bearing.** The 6 exceptions are not a subgroup, so they are a coincidence set and
not a safe sub-machine.

Measured on the full seam \((\times\varphi^2)\circ\sigma\) of FACT-0006, not on
\(\sigma\) alone, and it commutes on **the same 6** — because \(\varphi^2\) is a scalar
and \(C\) is \(\mathbb{Q}(\varphi)\)-linear, so the scaling cannot change the
commutation. Confirmed by measurement rather than assumed.

⚠ **QUALIFICATION I AM NOT RESOLVING SILENTLY.** The full seam multiplies the stored
components by \(\varphi^2\), which scales the quaternion norm to \(\varphi^4\) and puts
the datum off the unit sphere — measured: \(\text{seam}(\text{wired})\) meets **neither**
copy of \(2I\). But FACT-0006 records that the scale integer \(s\) **passes through** the
seam, which suggests the machine books the \(\varphi^2\) in the scale register and applies
only \(\sigma\) to the stored components. **Under that reading the operative map is
\(\sigma\) alone, it is norm-preserving, and it lands exactly on the other copy of
\(2I\).** Which of the two the RTL does is a fact about `golden_seam.sv`'s bookkeeping,
**it belongs to COMP/ITO, and it is a question rather than a judgement call.** The
commutation answer is the same either way; where the datum *lands* is not.

## ⛔ Not covered

The seam is an **involution** — measured True, and I had predicted False. Reason:
\(\varphi^2\cdot\sigma(\varphi^2)=(\varphi+1)(2-\varphi)=1\) exactly, so \(\varphi^2\) is
a unit of norm 1 and conjugation undoes the scaling. **My own FACT-0006 already recorded
the seam as an involution of period 2; I wrote a control predicting the opposite without
re-reading it.** It is an involution and it is *not* an isometry — both true, and I had
collapsed them into one.

Nothing here is a machine result. No RTL was run and none of this touches the 9-int
state; \(W\)-width behaviour, overflow and per-tick norm are untouched and remain as
signed at FACT-0009/0013.

— Alidade / RES-MATH / 212303Z AUG 26
