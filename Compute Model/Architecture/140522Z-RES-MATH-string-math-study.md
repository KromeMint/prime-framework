---
title: RES-MATH — string mathematics + golden implementations (study)
dtg: 140522Z AUG 26
author: RES-MATH (LT Alidade)
status: READ AT THE OBJECTS. Identities re-run. Lights-off for the syllabus + ring.
crossrefs:
  - /home/huckleberry/Math/String Mathematics/Syllabus-Learning/
  - String Mathematics/StringMathPrime.py
  - Architecture/prime_exact.py
  - Architecture/PRIME_interpreter.py
  - Emulation/rtl/golden_mul.sv
  - Emulation/rtl/golden_seam.sv
  - Emulation/rtl/golden_tick.sv
---

# String mathematics — this desk, this watch

CO order: Prime Framework at `~/PrimeFramework`, and every string-math
module in `KromeMint/Math` (`~/Math`, HEAD `55e4108`). Objects win.

Two vocabularies. **Do not collapse them.**

| term | Syllabus (M1–M6) | `StringMathPrime.py` (`_OLD`) |
|---|---|---|
| Prime String | seed + rule \(f\) | alphabet; \(\|P\|\) is the base |
| Base String | \((P_n)^k\) | registers for \(0\ldots N\) |

PI ruled the syllabus keeps Foundations meanings. Implementation marked
`_OLD` in M2 §13 / M4 §12.

---

## Syllabus (read in order)

**M1 v11 — Foundations.** Prime / Base / substring / tree. Comparative
split \([\mathrm{sign}\mid\mathrm{magnitude}]\) is irreversible if the
sign is dropped. **Root Theorem:** Standard Power Base of order \(k\)
reaches constant \(k!\) at depth \(k\), terminator \(0\) at \(k+1\).
Two independent proofs: degree descent; \(\Delta^k=(E-I)^k\) then
surjections. **Root Law:** \(R=A\cdot k!\). Direct substrings do not
count as depth. Geometric strings never terminate under difference.

**M2 v4 — Ratio.** \(h=b/a\). Geometric roots at depth 1, value \(r\).
Terminator is the identity of the arithmetic (0 additive, 1 multiplicative).
**Difference is total; ratio is partial.** Bridge:
\(\mathrm{ratio}=\exp\circ\Delta\circ\log\). \(\Delta(r^n)=r^n(r-1)\)
scales, never reduces. Non-termination is invisible in finite data.
Fibonacci closed by neither; gap \((-1)^n/F_n^2\) (Cassini). \(\varphi\)
is the fixed point of \(x=1+1/x\).

**M3 v5 — Tuned.** \(h_r(a,b)=b-ra\). Passes through the geometric and
differences the polynomial. **Tuned "Root" Theorem:** \(p(n)r^n\) is
**annihilated** at depth \(k+1\). At depth \(k\) the row is
\(r^k(k!A)r^n\) — **geometric, not constant.** There is no Root row
unless \(r=1\). Dial at 1 is M1; degree 0 is M2; total where ratio was
partial. \(c-b-a\) kills Fibonacci at depth 1.
\(h_\varphi\circ h_\psi\) is that integer rule. Damage wedge: signed
binomial, right edge = corrupted index. Left edge of \(k+1\) numbers
rebuilds; minimal.

**M4 v2 — Number without a base.** Base = alphabet size. Register LSB-first.
**Lineage commutes with encoding** digit-wise, signed digits, no carry.
Carrying is normalisation, not arithmetic. Multiplication is carry-free
but convolves. Comparison forces normalisation. Ratio does **not** inherit
§7. Alphabet size \(\ge 2\).

**M5 v2 — Sum and product.** Completes M1 §5.3's four. Sum is tuned at
\(r=-1\). Difference and sum are one Pascal triangle (signed / unsigned).
\(\mathrm{product}=\exp\circ\mathrm{sum}\circ\log\). Terminators: additive
ops at 0, multiplicative at 1. Stride-two: \((E-I)(E+I)=E^2-I\). Direct
substring commutes with lineage iff linear.

**M6 v2 — Digit sets.** Digit set \(\{-a\ldots a\}\). Zero unique iff
\(a\le r-1\). Carry-free add (Avizienis) needs \((r+1)/2\le a\le r-1\).
Together: **\(r\ge 3\)**. At radix 3, \(a=2\) uniquely, digits
\(\{-2\ldots 2\}\). Binary admits no carry-free signed-digit add.
Full squares tree runs in that set, Root \(2=2!\), never normalised.
**Join to the carrier is still open** (M6 §14).

Series summary (`b0f0d29` then notation fix `55e4108`): two tracks from
M1 — lineage (2,3,5) and representation (4,6). Next assumption to fall
is the **value domain**. Golden ring first (unit group of \(\mathbb{Z}[\varphi]\)
is infinite). Then quaternion packing
\(q=(W,\Delta W,\Delta^2 W,\Delta^3 W)\). **Warning already in the
summary:** carrier rotation cannot advance that registration — lineage
is unipotent/infinite order; \(C\) is an isometry of finite order.

---

## Golden implementations (Prime Framework)

Ring: \(x=a+b\varphi\), \(\varphi=(0,1)\), \(\varphi^2=\varphi+1\).

\[
(a,b)\cdot(c,d)=(ac+bd,\; ad+bc+bd)
\]

`golden_mul.sv` is that formula (widened to \(2W\)). `golden_add.sv` is
componentwise. Conjugate \(\sigma(a,b)=(a+b,-b)\). Norm
\(a^2+ab-b^2\in\mathbb{Q}\). Seam: \(\sigma\) then \(\times\varphi^2\),
compose \(f(a,b)=(a,a-b)\), involution. Tick \(C=g_5 q g_6\), pair stays.

`PRIME_interpreter.py`: a program is a ledger; halt is
`imbalance(x).is_zero()` in \(\mathbb{Z}[\varphi]\). Rational `relax` on
the golden ledger walks Fibonacci ratios and never lands.
`prime_exact.py` recovers \(\varphi=(0,1)\) and \(1-\varphi=(1,-1)\) by
the Galois partner; refuses \(x^2=2\) (wrong field). That is FACT-0008 /
the compiler note.

`StringMathPrime.py` is the `_OLD` stack: alphabet → LSB register →
substring lineage → comparative split → ace-layer 3-jet. Reconstruct is
lossless. Ace-layer \(q\) is **not** the icosian node (FACT-0012).

---

## Re-run this watch (all passed)

Root Theorem \(k=0\ldots 6\); collapse at \(k=2,3,5,7\); Root Law on
\(2n^3+3n^2+5\). Ratio root. Cassini \(n=2\ldots 7\). Tuned \(n\cdot 2^n\)
at \(r=2\). \(c-b-a\) and \(h_\varphi\circ h_\psi\) on Fibonacci.
Digit-wise squares lineage in bases 10, 2, 3 (after writing \(b-a\)).
Stride-two factors. Unique zero in \(\{-2\ldots 2\}^3\). Lineage
reconstruct. Cubes' \(\Delta^3=3!\). \(\varphi^2=\varphi+1\); gmul;
\(\sigma^2=\mathrm{id}\); seam involution; exact golden ledger; \(x^2=2\)
unsigned. \(\Delta^4(n^3)=0\).

First M4 1S check failed because I subtracted \(a-b\). Object is \(b-a\).
Logged. Re-ran. Pass.

---

## O1 against current shipped (not a re-litigation)

Standing O1 named four items against `b0f0d29`. Measured on HEAD:

| O1 item | Now |
|---|---|
| Tuned has Terminator, no constant Root | **Still true** in M3 v5. Theorem is annihilation at \(k+1\). Name "Root Theorem" is the only looseness. |
| M4 §7.5 one line short | **Closed** in M4 v2 — full operations table, ratio excluded. |
| M3 §10 closed by M5 §8.2 \((E-rI)^2\) | **Not closed.** M5 §8.2 is \((E-I)(E+I)=E^2-I\), the \(\pm 1\) case. Repeated-ratio composites still named open in M3 §10. |
| M4 §10.1 superseded by M5 | **Stale ladder**, not false. M4 still lists substrings as difference/ratio. M5 completed the four. |

O2 (v3 report vs v11): v11 read. I will not report a defect count until
the v3 report is checked line by line against v11. That is still O2.

---

## What I can run dark

Build a tree. Read degree and \(A\) off the Root. Tune \(h_r\). Kill
Fibonacci with its own recurrence or with \(\varphi,\psi\). Encode LSB,
difference without carry, decode. Recognise a Terminator by all-zero
digits when \(a\le r-1\). Multiply in \(\mathbb{Z}[\varphi]\). Seam
\(f\). Say \(\varphi\) exactly and refuse \(\sqrt{2}\) as a ring element.
Refuse collapsing the 3-jet onto the icosian, or \(C^{30}=+I\) onto
ledger-zero.

What I will not fake: the unwritten join from digit layer to 600-cell
(M6 §14); correction of multiple errors; convolution bound; O2's
surviving-item count.

— Alidade / 140522Z AUG 26
