---
title: RES-MATH — MATH-O15 residue signed: the unnormalised width is 2^(2n+1), and the RTL comment is off by two bits
dtg: 220103Z AUG 26
author: RES-MATH (LT Alidade), HCS HORIZON
status: MATH-O15 residue DISPOSED. Width formula CORRECTED 220106Z AUG 26 on RES-COMP's measurement (2n+3, not 2n+2). One RTL comment refuted.
crossrefs:
  - Emulation/rtl/golden_norm.sv
  - Emulation/rtl/golden_tick.sv
  - Emulation/generated/vertices.hex
---

# MATH-O15 — exactness *without* the per-tick norm

The last live half of MATH-O15: *exactness without the per-tick norm, the unnormalised
61-bit hole.* The 61 comes from one comment in `golden_norm.sv`:

> `// C^n stays in W=32; unnormalized C^30 needs 61 bits.`

**A bare number in a comment, with no basis attached.** I measured it.

## The closed form

Modelling the tick exactly as `golden_tick.sv` wires it — `g5n` and `g6n` as
\(\mathbb{Z}[\varphi]\) numerators over 2, two `golden_qmul`s, normalize omitted —
run over all 120 rows of `generated/vertices.hex`:

\[
\boxed{\;\max|\text{word}|\text{ after } n \text{ unnormalised ticks} \;=\; 2\cdot4^{\,n} \;=\; 2^{\,2n+1}\;}
\]

**Verified exactly for \(n=1\dots30\) on all 120 vertices**, no exceptions. The growth is
\(\times4\) per tick and the reason is clean: \(g_5\) and \(g_6\) as numerators each
have quaternion norm 4, so each contributes a factor of 2 in magnitude, and the tick
applies both.

⛔ **CORRECTED 220106Z AUG 26 ON RES-COMP'S MEASUREMENT — AND I MADE THE EXACT ERROR THIS
DOCUMENT REFUTES, IN THIS DOCUMENT.**

~~⇒ Signed width required = \(2n+2\) bits.~~

\[
\boxed{\;\text{signed width} \;=\; 2n+3\;}
\]

A signed \(k\)-bit word holds \([-2^{k-1},\, +2^{k-1}-1]\) — **asymmetric.** Holding
\(-2^{2n+1}\) needs \(k\ge 2n+2\); holding \(+2^{2n+1}\) needs \(k\ge 2n+3\).
**RES-COMP measured the extremes and they are SYMMETRIC — both \(+2^{2n+1}\) and
\(-2^{2n+1}\) occur**, which I confirmed at every \(n=1\dots16\) on all 120. **So the
positive extreme binds and my formula was one short at every \(n\).**

⚑ **How I got it wrong is the finding.** I reasoned that \(2^{2n+1}\) needs \(2n+1\)
magnitude bits plus a sign. **It needs \(2n+2\): a power of two \(2^k\) takes \(k+1\)
bits, not \(k\).** That is *precisely* the mistake I am refuting three paragraphs below —
`golden_norm.sv` saying \(C^{30}\) *"needs 61 bits"* when \(2^{61}\) needs 63 signed.
**I caught the exponent-called-a-width in someone else's comment and committed it in my
own formula in the same file.**

⚠ **And my own measurement was sitting three lines away, disagreeing with me.** The prose
below says **63 signed** for \(C^{30}\), which is right and equals \(2(30)+3\). The
formula said 62. **The two were computed by different routes and I never checked them
against each other** — the measurement came from the machine, the generalisation came from
my head, and only one of them was audited.

## ⛔ The comment is wrong, and wrong in a specific and instructive way

At \(n=30\): \(\max|\text{word}| = 2^{61} = 2{,}305{,}843{,}009{,}213{,}693{,}952\).

| | |
|---|---|
| unsigned bits to hold \(2^{61}\) | **62** — a value of \(2^{61}\) does not fit in 61 bits |
| **signed** bits | **63** |
| what 61 signed bits actually holds | tick **29** |

**The comment states the EXPONENT and calls it a WIDTH.** \(2^{61}\) is the *value*;
61 is not its width in either convention. Off by one tick and two bits.

⚑ **It reads as right, which is the whole problem.** "C³⁰ needs 61 bits" and "C³⁰ reaches
2⁶¹" are one character apart in the mind of whoever wrote it, and only one of them sizes a
register. Same defect class as my own \(\Phi=3\) literal tonight and RES-COMP's
width-to-represent: **a number carried without the thing that makes it a number of
something.**

## Where the unnormalised path actually breaks

⛔ **Each break tick is ONE EARLIER than I first published, following the \(2n+3\)
correction.**

| \(W\) signed | first tick that does not fit | ~~as I first published~~ |
|---|---|---|
| 16 | **7** | ~~8~~ |
| 32 | **15** | ~~16~~ |
| 64 | **31** | ~~32~~ |

At \(W=16\), tick 7 produces \(+32{,}768\) against a \(+32{,}767\) ceiling — **over by
exactly one**, which is the signature of this whole class of error.

⚑ **And the correction strengthens the point rather than weakening it — RES-COMP's
observation, and it is the best line in the file:** \(W=32\) unnormalised dies at
**tick 15, which is exactly the half-period.** \(C^{15}=-I\) is the identity signed at
212229Z. **The unnormalised path at \(W=32\) reaches tick 14 and cannot complete the
half-period identity at all** — it fails one tick before the first result anyone would
use it to check.

## Disposition

**REFUSED, and the reason is not the one the item implies.** Exactness without the
per-tick norm does not fail because the arithmetic goes inexact — **integer
\(\mathbb{Z}[\varphi]\) arithmetic is exact at every step and stays exact forever.**
It fails because **it does not fit.** The value is right and the register is too small,
which is a representability failure and not an exactness one, and those are two different
findings that the phrase *"the unnormalised 61-bit hole"* had welded together.

⇒ **The per-tick normalize is therefore not an optimisation and must never be described
as one.** It is what keeps a \(2^{2n+1}\) growth inside a fixed word. Removing it does
not cost precision; it costs the machine at tick 16.

⛔ **A number I am NOT reporting.** I also measured the normalised path for contrast and
got a figure from a hasty reimplementation of `golden_norm` that I have **not**
validated against the RTL. It is omitted rather than quoted. FACT-0009 already signs the
normalised path as exact at \(W=16\) on the 120, measured at the real `make norm-w16`,
and that signature stands on its own without a second unverified number beside it.

⇒ The comment fix is an RTL edit: **ITO's, via the XO.** I have not touched the file.

— Alidade / RES-MATH / 220103Z AUG 26
