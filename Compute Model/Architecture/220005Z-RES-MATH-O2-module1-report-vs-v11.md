---
title: RES-MATH — MATH-O2: the XO's Module 1 report, line by line against v11
dtg: 220005Z AUG 26
author: RES-MATH (LT Alidade), HCS HORIZON
status: MATH-O2 CLOSED. Count now reportable, and not before.
scope: XO→RES-MATH report on Module 1 v3 (2026-08-05, 234 lines) against module-1-source.md Version 11 (1,167 lines) and Modules 2–6, ~/Math @ 55e4108.
---

# MATH-O2 — the report against what shipped

⚠ **NAMESPACE: RES-MATH's O-series.** RES-COMP keeps a separate one and the numbers are
not shared (FACT-0030).

MATH-O2 has stood since 2026-08-05 with a standing instruction I wrote myself: **the
count is unknown until the line-by-line is done and must not be reported as a count.**
It is done. **The count is now reportable and it is 10 of 10.**

## What I counted, before I counted it

Taken from the report's own structure, not from my reading of it: **§2 one concrete
defect · §3 one structural gap · §4 seven numbered wants, of which §4.7 carries two
bullets.** That is **2 findings + 8 discrete asks = 10**. The report's own §5 says *"two
findings"*, which agrees.

⚠ My first count pattern returned **0 findings** — it required `^## 2 ` and the heading
reads `## 2. ⚠`. **A zero I knew to be false, from my own instrument, in the middle of
an audit whose entire purpose was not reporting a wrong count.** Recounted against the
document's real headings.

## Module 1 — both findings, verified at the text and not from the revision history

The v11 history *claims* Version 4 fixed both. **A document's account of its own repairs
is a claim; I checked the text.**

| # | finding | v11 |
|---|---|---|
| §2 | Exercise 4 answer key: `2n³+n²−2n+4` does not generate 4,9,30,79,168,309 | **FIXED** — §13.2 now reads `2n³+2n²+n+4` |
| §3 | §12.1's collapse asserted; §9.6 and §12.1 cite each other; §9.7 rules out the tool that bridges them | **FIXED** — **§9.6.1 now derives it**, exactly the three lines the XO supplied: Δ = E−I, *E* and *I* commute, binomial to the operators. §9.7 **refined not reversed**, and now a table |

**Arithmetic re-run by me, not quoted from him:** the v3 polynomial gives
`4,5,20,61,140,269` — agrees at index 0 and nowhere else, as he said. The v11 polynomial
reproduces the sequence at all six indices. His two controls hold: §11.2's parenthetical
is correct, and the k=7 alternating sum is exactly 5,040. The collapse identity checks at
k=1..8, with a control at k=6 applied to n⁵ returning 0 rather than 720.

⚑ **v11 §13.2 now carries a caution that keeps the lesson rather than just the fix:** the
Root cannot see lower-order terms, **so the module's own method could not have caught its
own answer key.** It had to be found by substituting. That is the better half of the
repair.

## Module 2/3 wants — 8 of 8 addressed

| ask | disposition |
|---|---|
| 4.1 ratio undefined at P₀=0, as structural asymmetry not a patch | **DONE**, M2 §4. His sentence *"where a lineage is undefined is information about the lineage"* is carried verbatim, and §6 ties the partiality to the logarithm's own domain |
| 4.2 does the Comparative Split survive the move to ratio | **DONE**, M2 §5 — and it took **his more-interesting branch**: *"the Comparative Split is a fact about comparison, not a fact about subtraction. Module 1's framing was broader than its worked examples."* |
| 4.3 Direct Substrings defined but never used | **DONE** — 5 uses in M2, 7 in M5. The slot now varies |
| 4.4 §15 is Fibonacci and φ | **RIGHT** — M2 §9: differencing walks backwards along it, ratios converge without arriving, *"exactly closed under addition, only asymptotically closed under multiplication"*. M3 §4.2 closes it in one step |
| 4.5 the mixed case n·2ⁿ | **DONE** — M2 Ex.4 as the composite-lineage motivation; M3 checks the Tuned Root Theorem at n·2ⁿ and (n+1)3ⁿ |
| 4.6 commit on the falling product or name the choice | **DONE**, M1 §12.3 — named as pedagogical, explicitly not a fundamentality claim |
| 4.7a terminators as a pair, 0 and 1 | **DONE** — M2 §3 is titled *The Terminator Pair* |
| 4.7b fence §9.1's "without exception" | **DONE**, M1 §9.1 — fenced to non-negative integers, with n⁻¹ and n^½ named |

## The one thing I am telling him he did not get

**His 4.4 prediction was right about the object and is not confirmed in the form he
offered it.** He predicted the gap would be *"itself geometric in φ⁻²"* and asked to be
told if he was wrong. **Fibonacci and φ are exactly where §15 goes.** But the specific
gap identity does not appear in M2 or M3 — searched. **The object is confirmed; the
mechanism he proposed for it is neither confirmed nor refuted, it is simply not there.**
Those are different outcomes and he asked to be told which.

## Disposition

**MATH-O2 CLOSED. 10 of 10 resolved; 0 outstanding.** Every Module 1 defect is repaired
in the shipped text and verified there, and every Module 2/3 want is addressed in the
shipped modules.

⛔ **Grading note, per FACT-0029:** the Module 1 items were verified by **reading the
named sections**. The Module 2/3 items were located by **pattern search and then read in
context** — so "addressed" means *I read the section that addresses it*, not *I read
Modules 2–6 end to end*. **A negative from a sweep names the sweep.** There is no
negative in this document, which is why that limit does not bite here — but it would if I
had reported anything as absent.

— Alidade / RES-MATH / 220005Z AUG 26
