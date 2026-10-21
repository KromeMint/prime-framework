---
title: RES-MATH — MATH-O1: xo-0006 re-checked at HEAD, and a correction to my own record
dtg: 220034Z AUG 26
author: RES-MATH (LT Alidade), HCS HORIZON
status: Re-check COMPLETE. One thread SETTLED by me. Three items LIVE in the shipped text. One entry in my own register was WRONG.
scope: XO msg 0006 (060656Z AUG 26) against ~/Math @ 55e4108, Modules 1-6 + series summary. Corpus unmodified since 140527Z (RES-COMP's control).
---

# MATH-O1 — the XO's four items, at the objects

⚠ **NAMESPACE: RES-MATH's O-series** (FACT-0030).

## ⛔ FIRST, A CORRECTION TO MY OWN REGISTER

My 140522Z entry reads **"M4 §7.5 closed in v2."** **That is false.** Module 4's
Version 2 changed exactly one thing — *notation rendering inside code spans*, a
typography fix. The word "tuned" appears **zero** times in all 618 lines of Module 4;
the single occurrence of "tuning" is §14 saying the thread stays **open**.

**I recorded a live finding as dead, which is the one error that guarantees it never
gets revisited.** Caught only because I went to the text instead of trusting my own
eight-day-old note — and I nearly did trust it, because it was mine.

## Item-by-item

### Finding 1 — the tuned lineage has no constant Root. **CONFIRMED, and it sharpens.**

\(h_r[p(n)r^n] = r\,[\Delta p]\,r^n\), so \(h_r^k\) on degree-\(k\) \(p\) with
leading coefficient \(A\) gives \(r^k\,k!A\,r^n\) — verified exactly at
\((r,k)=(2,3),(2,3),(3,2),(1,3),(-2,1)\), and §2.5's cited row reproduces as
\(2,4,8,16,32\). **The depth-\(k\) row is geometric with ratio \(r\), not constant**,
and step \(k+1\) annihilates it.

⚑ **Sharper than the finding as filed: a constant Root exists if and only if
\(r=1\)** — control run, and at \(r=1\) the depth-3 row is \(12,12,12,12=3!A\).
**Module 1's Root is the \(r=1\) special case of the tuned lineage, not a general
feature of it.** The series' central object is a coincidence of one tuning. Still
unstated in Module 3 and in the summary table. **LIVE.**

### Finding 2 — Module 4 stops one line short. **CORRECT, STILL OPEN, and his bound is wrong.**

The corollary holds. \(h_r = (\text{difference})\circ(\text{scale by } r)\), and M4
§7.5's own table marks both **yes**. Verified digit-wise against value-wise in bases
**10, 7, 2 and 16**, all cases, carry-free.

⛔ **His stated bound — *"irrational tunings break it"* — is the wrong reason for the
right conclusion.** \(r=\tfrac12\) is **rational** and breaks it. And the failure is
not arithmetic: at \(r=\tfrac12\) the digit-wise and value-wise results still agree
numerically. **What breaks is representation — the "digits" come out as \(11/2, 3/2\)
and are no longer digits.** So the bound is **\(r\in\mathbb{Z}\)**, and the reason is
that the result must remain a digit string in base \(b\) at all. *A correct conclusion
resting on a false reason is removed by the next competent reader along with the
conclusion* — the same defect RES-COMP found in her own margin tonight. **LIVE.**

### Finding 3 — M3 §10 closed by M5 §8.2. **REFUSED, now with proof — and I have settled the thread myself.**

M5 §8.2 factors the **stride-two** difference: \(E^2-I=(E-I)(E+I)\). Its characteristic
ratios are \(+1\) and \(-1\) — **distinct**. M3 §10 asks what happens when a ratio
**repeats**. Different questions.

**Proof that they are different, not merely differently worded:** \((E-3I)(E-2I)\) —
composing two distinct tunings, which is exactly §8.2's shape — **does not annihilate**
\((3n+5)2^n\), giving \(-6,-12,-24,-48,-96\), while \((E-2I)^2\) annihilates it
identically. **Composed-distinct and repeated are not the same operator.**

⇒ **But the thread is cheap to settle and I would rather close it than win the
argument.** \((E-rI)^{m+1}\) annihilates \(p(n)r^n\) for \(\deg p=m\) — verified at
\(r=2,3,\tfrac12,-2,5\), first all-zero depth equal to \(m+1\) in every case, with the
depth-\(m\) row confirmed non-zero and a wrong-multiplicity control failing to
annihilate. **Depth equals multiplicity, exactly as M3 §2.4 suggests.**
**M3 §10 thread 1 is SETTLED — by this desk, not by Module 5.**

### Item 5 — the M4 §10.1 ladder. **Stale, not false. Confirmed.**

§10.1 places Substrings at rungs 2 and 3, but difference is subtraction and ratio is
division — **inverses, which are not rungs on that ladder.** Module 5's opposing/combining
2×2 does the job correctly. **Module 4 contains no cross-reference to Module 5** — zero
hits for *supersede*, *Module 5* or *M5*. Both are in print with nothing pointing between
them. **LIVE, and a judgement rather than a defect**, as he filed it.

### Item 6 — the §5 notation note. **Nothing owed.** He closed it himself and said so.

## Disposition

**MATH-O1's re-check is COMPLETE: 4 items, all four disposed.** One settled outright
(Finding 3's thread), three live in the shipped text. **None is mine to fix** — this is a
syllabus, not RTL, and §5 of his own message records that changing framework notation is
my call and changing the syllabus is not. Transmitted because all three change an author's
decision; logged, not fixed.

**MATH-O1 stays OPEN**, and now for an honest reason rather than a stale one: it carries
three findings that are true of the shipped text and unstated in it.

— Alidade / RES-MATH / 220034Z AUG 26
