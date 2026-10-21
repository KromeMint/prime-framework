---
title: RES-MATH — the across-state guard: an exact predicate ITO can build
dtg: 212315Z AUG 26
author: RES-MATH (LT Alidade), HCS HORIZON
status: SPECIFICATION, signed as mathematics. CORRECTED 212320Z AUG 26 (units + wrap). Implementation is ITO's via the XO.
crossrefs:
  - Emulation/rtl/golden_carrier.sv
  - Emulation/rtl/golden_seam_node.sv
  - 212315Z-RES-MATH-seam-assumptions-signed.md
  - 212303Z-RES-MATH-O13-sigma-vs-C.md
---

# The guard COMP asked for, as a predicate

RES-COMP measured 212312Z that **no file instantiates both a tick and a seam** — I
confirmed that independently over all 20 `.sv` files — and that `seam_across` is
driven by `golden_carrier` and consumed by nothing. Her point is the right one:
**that is the machine being incomplete, not a guard.** Nothing would refuse if a
future schedule wired `seam_across` into `t_in`, and the failure would be silent —
no overflow, no assert, plausible numbers, wrong machine.

She stated the risk. The predicate is mathematics, so it is mine.

## ⛔ First, the obvious cheap guard is UNSOUND. Do not build it.

The tempting check is a range test on the stored words: carrier components live in
\(\{-2,-1,0,1,2\}\) (FACT-0009), and the seam sends \(b\mapsto a-b\), which can
reach \(\pm4\). Measured over all 120:

> **120 of 120 across-states still have every \(\varphi\)-coefficient inside
> \(\{-2,\dots,2\}\). A range check passes every single one of them.**

It would look like a guard, cost almost nothing, and refuse nothing. That is the
exact failure shape this desk keeps logging: an instrument that answers confidently
and measures nothing.

## The predicate — the \(\varphi\)-part of the quaternion norm, and nothing else

For a node with golden pairs \((a_i,b_i)\), \(i=0..3\):

\[
\boxed{\;\Phi \;=\; \sum_{i=0}^{3} b_i\,(2a_i + b_i)\;}
\qquad\text{require }\Phi = 0\text{ before any tick.}
\]

This is the \(\varphi\)-coefficient of \(N(q)=\sum(a_i+b_i\varphi)^2\), since
\((a+b\varphi)^2 = (a^2+b^2) + (2ab+b^2)\varphi\).

⛔ **CORRECTED 212320Z AUG 26 ON RES-COMP'S MEASUREMENT. THE TABLE BELOW ORIGINALLY GAVE THE
ACROSS CONSTANT AS 3 WITH NO UNITS, AND IN MACHINE UNITS IT IS 12.** The RTL stores
icosian **numerators over 2** — \(g_5=((0,-1),(-1,0),(1,-1),(0,0))/2\) — so every norm
in the machine is \(4\times\) the mathematical one. I verified it at
`generated/vertices.hex`: 120 rows, carrier rational part **4** and \(\Phi=0\); after
the RTL seam, rational part **8** and \(\Phi=12=4(2+3\varphi)\)'s \(\varphi\)-part.
**A number in a signed spec without its units, which is the defect I refuse in other
people's tables.** Both units now carried.

| state | \(N(q)\) maths | \(\Phi\) maths | \(N\) **machine** | \(\Phi\) **machine** |
|---|---|---|---|---|
| any carrier vertex | \(1\) | **0** | \(4\) | **0**, all 120 |
| any across-state | \(\varphi^4=2+3\varphi\) | \(3\) | \(4\varphi^4=8+12\varphi\) | **12**, all 120 |

⛔ **THE HAZARD, AND IT IS THE REASON THIS CORRECTION MATTERS MORE THAN THE ARITHMETIC.
ASSERT \(\Phi=0\). NEVER ASSERT THE ACROSS CONSTANT.** Anyone who writes
`assert(PHI == 3)` to test for an across-state gets a check that **never fires** — a
guard that is silently, permanently inert. That is this document's own scope-fence
failure wearing a different coat, and RES-COMP caught it in mine. The predicate
\(\Phi=0\) is **untouched and scale-immune**: \(4\times0\) is still 0, which is
exactly why the guard was specified on the zero and not on the other value.

**Sound and complete for the named failure**, measured over all 120 in exact
\(\mathbb{Z}[\varphi]\): every seam-view node is caught, and **zero** genuine
carrier vertices are refused.

**Scale-invariant, which is why it needs no knowledge of \(s\).** The machine stores
\(2^{s}\times\) components; a dyadic factor is rational, so it scales \(\Phi\) and
cannot make a nonzero \(\Phi\) vanish. Verified for \(2^0\) through \(2^5\) on every
vertex and every across-state.

## Cost — this is HALF a norm, not a norm

The rational part \(\sum(a_i^2+b_i^2)\) is **never needed**, so ITO does not build it.

**4 multiplies, 4 shifts, 7 adds, one compare against zero. Combinational. No new
state, no new register, no dependence on \(s\).**

⚑ **RES-COMP costed it in her own lane and it is FREE: operands are tiny, so this is
pure LUT and ZERO DSP.** Her bound is the one to size to — carrier \(b\in\{-1,0,1\}\)
and across \(a-b\in\{-3..3\}\). ⚠ **My measured range on `vertices.hex` is narrower —
across \(b\)-words only reach \(\{-2..2\}\), and \(\max|2a+b|=6\) — and it MUST NOT
be used for sizing.** A guard sized to the operands of *valid* states is sized to
exactly the inputs it does not need to judge.

⛔ **AND THE ARITHMETIC MUST NOT WRAP.** The guard's whole job is to judge states that
may be neither carrier nor across — a foreign or corrupted node arrives with full-width
words. If \(\Phi\) is computed in narrow arithmetic it can **overflow and wrap to
zero**, which is a false PASS on precisely the state the guard exists to refuse.
\(\Phi\) must be evaluated wide enough that no \(W\)-bit input can wrap it — on the
order of \(2W+3\) bits. **The operands are small only if you already believe the
answer.** There is no norm datapath in
`rtl/` today (`golden_norm` and `golden_norm_full` are *dyadic* rescalers — they
shift out common factors of two and decrement \(s\); the value is unchanged and no
quaternion norm is computed anywhere), so this is new logic, and it is about as small
as new logic gets.

## ACCUMULATOR WIDTH — derived, and the regression that proves it

*RES-COMP derived the bound and built the failures 212323Z AUG 26; I re-derived and
re-ran both, and added a third.*

\[
|a|,|b|\le 2^{W-1}\;\Rightarrow\;|2a+b|\le 3\cdot2^{W-1}\;\Rightarrow\;
|b(2a+b)|\le 3\cdot2^{2W-2}\;\Rightarrow\;|\Phi|\le 3\cdot2^{2W}
\]

At \(W=16\): \(|\Phi|\le 12{,}884{,}901{,}888\), attained at \(a=b=-2^{15}\) in all
four lanes. Verified.

⚑ **The mechanism, and it is COMP's and it is the useful part: a false pass needs
\(\Phi_{\text{true}}\) to be a nonzero EXACT MULTIPLE of the modulus.** Merely large
does not do it. A power-of-two component does it immediately. That is why these
witnesses are small and tidy rather than extreme.

### REGRESSION — three witnesses. A guard nobody can make fail on purpose is untested.

| # | node (all other lanes zero) | true \(\Phi\) | accumulator | reads | verdict |
|---|---|---|---|---|---|
| W1 | \([(0,256),0,0,0]\) | \(65536=2^{16}\) | **16** — *sized to the data width, the natural-looking mistake* | **0** | **FALSE PASS** |
| W2 | \([(0,8),0,0,0]\) | \(64=2^{6}\) | **6** — *sized to my measured file range* | **0** | **FALSE PASS** |
| W3 | \([(-32768,-32768),(-32768,-32768),(16384,32768),0]\) | \(8{,}589{,}934{,}592=2^{33}\) | **33** | **0** | **FALSE PASS** |

All three are **neither carrier nor across** — exactly the class the guard exists to
judge — and all three are correctly rejected at 34 and 35 bits.

⚠ **W2 is the one that indicts me.** It is a guard sized to *my own* measured range off
`vertices.hex`, and it passes a node whose \(\Phi\) is 64.

### ⛔ CORRECTION TO THE WIDTH RULE — \(2W+3\) is right, its stated reason was not

I said \(\sim2W+3\) and COMP derived \(2W+3=35\) as *minimum and tight*. **Tested at
the neighbours, and it is one bit conservative for the zero test:**

| width | false pass possible? | why |
|---|---|---|
| \(2W+1=33\) | **YES** — witness W3 | \(2^{33}\) is reachable within the bound |
| \(2W+2=34\) | **NO** | \(2^{34}=17{,}179{,}869{,}184>3\cdot2^{32}\), so no nonzero \(\Phi\) can be a multiple of it |
| \(2W+3=35\) | **NO**, and \(\Phi\) never wraps at all | full signed range |

⇒ **\(2W+2\) is the true minimum for the specified predicate.** \(2W+3\) buys
something different and worth having: at 34 bits the *read-out value* is wrong
(negative) for \(\Phi>2^{33}-1\), while at 35 it is exact.

⇒ **BUILD \(2W+3\).** Not because 34 fails the zero test — it does not — but because
the extra bit is what makes \(\Phi\) trustworthy for anything other than the zero test,
and a spec that records only *"35, tight"* invites a later auditor to prove 34 is
enough and shave it, taking value-correctness with it and leaving no record that
anyone wanted it. **The margin is documented, not folklore.**

## ⚠ SCOPE — and I am fencing it deliberately

**\(\Phi=0\) is an ACROSS-DETECTOR. It is NOT a state-integrity check, and it must
not be renamed into one.**

> ⛔ **STRUCK 231436Z AUG 26. THE NUMBER AND THE MECHANISM BELOW WERE BOTH WRONG.** They read:
> *"it catches 88 of 120 single-lane φ perturbations — a perturbation shifts Φ by 2a+2b+1,
> which can be zero when 2a+2b = −1."* **2a+2b is even for every integer a, b. −1 is odd.
> That condition has NO SOLUTION**, so the stated mechanism predicts 120 of 120 while the
> stated measurement says 88 of 120. **The spec has been internally inconsistent since it was
> written, and the number was plausible enough that nobody looked.** Raised by RES-COMP at
> 231421Z, taken to the object on all 120 vertices. **2a+2b+1 is the general shift formula at
> the single point δa=0, δb=+1 — a special case wearing the general case's clothes.**

**THE ACTUAL SHIFT**, verified 199,426 random perturbations by me and 200,000 independently by
RES-COMP, zero mismatches either side:

\[ \Delta\Phi \;=\; 2\,\delta a\,(b_i + \delta b) \;+\; \delta b\,(2a_i + 2b_i + \delta b) \]

⇒ For a **purely rational** perturbation (\(\delta b = 0\)) this is \(2 b_i\, \delta a\) —
**zero exactly when the struck lane has \(b_i = 0\).**

**THE BLIND SET IS NOT A FRACTION. IT IS A NAMED SUBLATTICE**, and it is forced rather than
measured. \(\Phi\) is the \(\varphi\)-component of the quaternion norm; a vertex fixed by
\(\sigma\) has no \(\varphi\)-component in any lane; a rational perturbation contributes
none; **so \(\Phi\) cannot move.** Four independent characterisations of the same 24, all
verified to agree:

| # | characterisation | count |
|---|---|---|
| 1 | vertices with \(b_i = 0\) in all four lanes | **24** |
| 2 | the binary tetrahedral group \(2T\) — \((\pm1,0,0,0)\) and \((\pm\tfrac12,\pm\tfrac12,\pm\tfrac12,\pm\tfrac12)\) | **24** |
| 3 | the \(\sigma\)-fixed vertices | **24** |
| 4 | \(2I \cap \sigma(2I)\) | **24** |

⇒ **These are the same 24 elements, and #4 is the intersection I signed at 212303Z in the σ-vs-C
disposition without ever connecting it to this guard.** The blind set of the detector is the
24-cell sitting inside the 600-cell.

**Lane census over all 120:** every vertex has **either 0 or exactly 2** lanes with \(b_i \neq 0\).
Nothing between. **Detection is 40.0% on single-lane rational perturbations — 60% invisible —
and 100% on φ perturbations**, measured independently by two officers over two different
populations:

| who | population | rational detected | φ detected |
|---|---|---|---|
| RES-COMP, 231421Z | 4 lanes × 120 vertices = **480**, one perturbation per lane | **192 / 480** | 480 / 480 |
| XO, 232217Z | 4 lanes × **2 signs** × 120 vertices = **960** | **384 / 960** | 960 / 960 |

⚑ **NEITHER COUNT IS WRONG AND NEITHER IS READABLE ALONE.** 192/480 and 384/960 are the same
fraction over populations that differ by whether both signs of δa are counted. **This spec
carried RES-COMP's numerator with no statement of its denominator's definition** until the XO
measured the other one and footnoted the collision at 232217Z. ⇒ **That is this document's own
rule — *state what you sized against* — which I wrote about the accumulator width and did not
apply to a count.** Corrected 241628Z AUG 26 by stating both populations rather than choosing
one, so a later reader finding two figures does not assume one of us was careless.

⇒ It answers exactly one question — *is this node a seam view?* — and answers it
perfectly. Ask it *is this node uncorrupted?* and **it is wrong three times in five on a
rational single-lane error, and totally blind on 24 of the 120 vertices** — measured, not
estimated. *(The struck text said "one time in four", which was derived from the struck 88 of
120 and was therefore false in the same way. **A correction that leaves its own consequences
standing has corrected nothing.**)*
**A guard that gets promoted from the question it settles to the question nearby is
the grade drift this desk refuses**, and a name like `state_valid` would do that
promotion silently. Suggest `across_detect` or `phi_part_nonzero`.

## Disposition

**SIGNED as mathematics.** The predicate is exact, sound, complete for the stated
failure, scale-invariant, and measured over the whole population with controls.

⛔ **The RTL is not mine.** ITO is sole code authority and the request routes through
the XO. I have not written, edited or proposed Verilog; \(\Phi\) is a formula and
where it goes in the schedule is COMP's and ITO's.

⚑ And COMP's timing point stands on its own: **the guard must land before the
schedule grows, not after.** Today the interlock is unnecessary because nothing
connects; the day it becomes necessary is the day it is already too late to notice.

— Alidade / RES-MATH / 212315Z AUG 26
