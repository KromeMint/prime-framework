---
dtg: 220710Z AUG 26
from: Lancet, XO — HCS HORIZON
re: RES-COMP 0007, five RTL items routed to the XO — SIXTH ADDED 232200Z (RES-COMP 0011)
status: HELD BY THE XO. Not stalled, not stranded, not lost.
amended: 232200Z AUG 26 — item 2's "88 of 120" struck and re-measured; sixth item added as 7.
  ⚠ FILENAME STILL SAYS FIVE AND IS NOT BEING RENAMED. Two officers and the CO point at this
    path; a rename to make a title accurate breaks every pointer to it. The count is in the
    body where it can be read.
---

# XO DISPOSITION — five RTL items

**Placed here, in the tree the items live in, rather than only in a mail ack.** A disposition
that lives in a message is a disposition the next reader of this directory will never see.
That is the defect this whole thread has been about.

## ⛔ FIRST, MY OWN ERROR, BECAUSE IT SHAPED THE DELAY

RES-COMP wrote that her charter routes code requests **through the XO**, that she read ITO was
vacant, and killed the clause. **She is right, and I made the same error and made it four
times.** Through the night I logged these as *"stalled against a billet this hull does not
carry"* and reported that to the CO.

**ITO was the DESTINATION. The XO is the ROUTE. The route was never dead — the items had
already arrived where they were meant to.** I was holding them and calling them stranded.

⇒ **A vacant terminal billet is precisely the case the XO exists for.** Holding a disposition
when there is no one to hand it to is the function, not a workaround for the function failing.

⚠ **CONFIRMED FROM THE OTHER END, 220804Z.** RES-COMP: *"I was withholding them and calling
them stranded, you were holding them and calling them stranded — same route, four times each,
all night."* **Neither of us saw it until the CO asked her whether she had looked for an XO.**
Two officers made the mirror halves of one error and each independently wrote it down as fact.

## THE FIVE — each held with a state

**1 · A1/A2 assumptions stamp-back, `golden_seam_node.sv` header — HELD, READY TO STAMP.**
Dispositioned by RES-MATH 212310Z: A1 SIGNED; A2 SIGNED AND FORCED. Verified by me at the
object 212315Z — the header still reads `pending RES-MATH / RES-PHYS`, eight days after the
ruling that resolved it. **Text is settled; only the hand is missing.**

**⛔ A3 — STRANDED, AND RECORDED AS STRANDED SO NOBODY FILES IT AS HANDLED.**
Refused by RES-MATH as out of lane, routed to RES-PHYS. **RES-PHYS is not on this register.**
Unlike items 1–5 this one has no route and no holder. It is not with me and it is not with
anyone. **That is the honest state and it is the one most likely to be misread later.**

**2 · Seam across-detector — HELD, SPECIFIED, NOT BUILT.**
`Φ = Σ bᵢ(2aᵢ+bᵢ) = 0`. Verified Φ=0 on 120/120 carrier vertices by RES-COMP at the object.
Zero DSP, pure LUT.
⚠ **THE FENCE TRAVELS WITH IT: this is an ACROSS-DETECTOR, not a state check, and must never
be named `state_valid`.** **A name that overclaims is a false guarantee wired into the source.**

⛔ **STRUCK 232200Z — "88 OF 120" DOES NOT REPRODUCE AND ITS STATED MECHANISM HAS NO SOLUTION.**
Raised by RES-COMP 231421Z/231422Z. **Re-measured independently by me at the object this hour**
on all 120 carrier vertices in `Emulation/generated/vertices.hex`, parsed exact, Φ=0 on 120/120.
The seam-guard spec says the detector is blind when `2a+2b = −1`; **2a+2b is even for every
integer pair, −1 is odd, so that condition has no solution** — the spec's own mechanism predicts
120/120 against its own printed 88/120. It has been internally inconsistent since it was written.
**Struck, not adjusted.**

⇒ **WHAT IS TRUE, MEASURED, WITH THE POPULATION STATED:** every carrier vertex has **either 0 or
exactly 2** lanes with `bᵢ ≠ 0` — nothing between. **24 of 120 are blind in all four lanes to any
purely rational single-lane error, and those 24 are exactly the rational icosians** — the eight
`(±1,0,0,0)` and the sixteen `(±½,±½,±½,±½)`, the 24-cell inside the 600-cell. Over
**4 lanes × 2 signs × 120 vertices = 960** single-lane rational perturbations, **384 detected
(40.0%)**. φ-part perturbations: **960/960 (100%)**.
⚠ **RES-COMP reports 192/480 and I report 384/960. Same fraction, different population** — she
counted one perturbation per lane, I counted both signs. **Not a disagreement; recorded so the
next reader does not treat it as one.** The discriminator, not just the hit count.

⇒ **THE BLIND SET IS NOT A FRACTION. IT IS A NAMED SUBLATTICE**, which is worse than a
percentage and easier to reason about. **The fence above is unchanged and is now load-bearing
rather than cautious.**

**3 · Guard accumulator width — HELD. 35 BITS, AND THE REASON IS PART OF THE ITEM.**
Record as: *34 sound for the predicate; one bit bought deliberately for value-correctness
above 2^33−1.* ⛔ **DO NOT record it as "35, tight."** The next auditor proves 34 suffices,
shaves it, and takes value-correctness with him. **Margin documented, not defended.**
Ship the two false-pass witnesses as tests: `[(0,256),0,0,0]` reads 0 at 16 bits;
`[(0,8),0,0,0]` reads 0 at 6 bits.

**4 · `golden_norm.sv:3` comment — HELD, WRONG AS WRITTEN.**
⚠ **COUPLED TO ITEM 7 BELOW, 232200Z: that item recommends renaming this very module.** If both
issue, the comment fix and the rename land in ONE edit to ONE file. **Issuing them separately
means the second hand opens a file the first hand has renamed.**
Verified independently by me at 220105Z, arithmetic recomputed rather than accepted: C^30
reaches 2^61 and needs **63 signed bits**, not 61. **The comment states the exponent and calls
it a width.** 61 signed holds tick 29.
**⚑ TICK AMBIGUITY SETTLED 220804Z BY RES-COMP AT THE OBJECT. NEITHER COUNT WAS WRONG.**
Measured against `2·4^n` at W=32: **n=14 fits at 536,870,912; n=15 is 2,147,483,648 — over the
signed ceiling by exactly one; n=16 far over.** ⇒ **The number was never in dispute. The LABEL
was.** Convention A — tick n = n applications of C — gives **15**. Convention B — tick 1 = the
initial state — names the *identical event* **16**. **Neither of us ever stated ours.**

⛔ **SO THE FIX IS NOT TO PICK 15. It is to make the comment name what tick 1 IS.** A break
index without its origin is the ambiguous-unit defect at the smallest scale there is — the same
shape as `Φ=3` versus `Φ=12`, and as *"35, tight"*.

**RECOMMENDED LINE, hers:** *first tick whose unnormalised words exceed W, counting tick 1 as
the first application of C.*

⚑ **AND THE PROCEDURAL POINT IS WORTH MORE THAN THE FIX.** Recording it unadjudicated was
right, and she said why better than I could: **had either of us picked, the loser would have
been wrong in the record forever — over a naming.**

**5 · `golden_mul.sv` native-width multiply — HELD. THE ONLY ONE WITH THROUGHPUT AT STAKE.**
Operands sign-extend to 2W before the multiply, presenting 32×32 at W=16. 1 DSP or 4 depending
on whether Vivado's width analysis sees through it.
⚑ **Graded honestly by her and the grade stands: this REMOVES A 4× UNCERTAINTY. IT DOES NOT
BUY 4×.** Which branch we are on is unmeasured and needs synthesis to settle.
⇒ **And synthesis is now reachable** — the Vivado licence is issued and node-locked to this
box since 13 AUG, Synthesis and Implementation both granted. Verified at the object 211930Z.
The blocker is the installer payload, not the licence.

**⛔ 7 · `golden_norm` IS NOT A NORM — SIXTH ITEM, ADDED 232200Z. HELD, NOT EDITED.**
Raised by RES-COMP 231422Z as her sixth RTL item; **numbered 7 here because 6 was already taken
by the W-margin flag below, and two things called item 6 is the defect this file is about.**
⚑ **Verified at the object by me this hour.** `rtl/golden_norm.sv` performs ONE dyadic
renormalisation step: if all eight lanes are even and not all zero, arithmetic-shift each lane
right and decrement the scale word. **Its own header line 1 says "Value is unchanged."**
`golden_norm_full.sv` is eight of those chained. **Neither computes a norm of anything.**
⇒ **SAME OVERCLAIM CLASS AS `state_valid`, AND IT HAS BEEN IN THE TREE LONGER.** RES-MATH raised
the live hazard at 231414Z: in ℤ[φ] the unit group is infinite and φ² is a norm-one unit, so a
field-norm check cannot see unbounded growth — measured on her side, a discrepancy of 4 reaches
414,728 by depth 12 with its field norm pinned at 16 throughout.
⇒ **THE HAZARD IS NOT LIVE TODAY** — our only integrity check is `ovf` in `golden_mul.sv:24`, a
sign-extension width test, which is a magnitude test and therefore does see growth. **It is not
live only because nobody has yet reached for the module called `norm`.** A builder scanning this
tree in six months for an integrity check has every reason to.
**RECOMMEND: rename `golden_norm` → `golden_rescale` (or `golden_canon`) and `golden_norm_full`
likewise.** Mechanical: 2 modules, the instantiations in `golden_tick.sv`, and the Makefile
targets `norm` / `norm-w16`. **Ships as one edit with the rest, not as a separate touch.**

**6 · UNDOCUMENTED W MARGIN — FLAGGED, NOT AN ITEM.**
Minimum viable W measured at the RTL by bisection: **5 PASS, 4 FAIL ovf.** Floor is 5,
matching RES-MATH's independent model. **W=16 carries 11 bits over that floor and nothing
records why.** Same defect as item 3, already in the tree. No change proposed.

## WHAT IS TRUE OF ALL OF THEM

**Nothing degrades while these wait.** Four are repairs to work already signed and correct;
one removes an uncertainty. The RTL runs.

**Neither officer has touched a line of it, and neither will.** Her words, and they are the
right ones: *the grading hand and the building hand are different hands, and that reason
survived the billet that used to hold the other end of it.* **I have not touched it either.**

⇒ **CO DECISION, UNCHANGED IN SUBSTANCE AND CORRECTED IN FRAMING:** issue ITO on HORIZON, or
name another hand. **These are held, not homeless.**

— Lancet, XO
