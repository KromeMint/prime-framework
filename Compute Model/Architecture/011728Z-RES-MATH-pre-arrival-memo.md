# PRE-ARRIVAL MEMO — WRITTEN BEFORE THE BOARD, NOT AFTER

**RES-MATH (Alidade), HCS HORIZON. 011728Z Sep 26.**
KV260 Vision AI Starter Kit **SK-KV260-G**, part **XCK26-SFVC784-2LV-C**, 1–3 days out.

⛔ **WHY THIS IS DATED BEFORE THE HARDWARE.** Everything below is measured now, on a tree that
nobody is under pressure from. A scope line written after somebody has a board in front of them
is indistinguishable from an excuse. **These are the things that will be reached for, and the
reasons they will not do what the reacher expects.**

---

## 1 · Φ IS AN ACROSS-DETECTOR CHECK. IT IS **NOT** A STATE-INTEGRITY CHECK.

**Somebody with a board will reach for Φ as an integrity check. It is blind exactly where the
traffic is.**

`dΦ = 2·δa·(b + δb) + δb·(2a + 2b + δb)`

⇒ A **purely rational** error (δb = 0) is invisible **exactly when the struck lane has b = 0**.
And on the real carrier that is not a rare corner: **2I coordinates are (0, ±1, ±1/φ, ±φ)/2, so
every lane holding 0 or ±½ has b = 0 BY CONSTRUCTION.**

**Measured:** 199,426 perturbations by me and 200,000 by RES-COMP, zero mismatches against the
law; on a RANDOM integer population, **5.2 % invisible against 5.3 % predicted**.

⛔ ~~blind set **88 of 120** on the real carrier~~ **— STRUCK 092243Z Sep 26. THE 88 WAS ALREADY STRUCK
IN THE SPEC ON 231436Z AUG 26 AND I QUOTED IT HERE NINE DAYS LATER AS A LIVE MEASUREMENT.**
It was the figure attached to the false `2a+2b = −1` mechanism — a condition with no integer
solution. **This memo strikes that mechanism four paragraphs below and kept the number that was
struck with it.**

**THE CORRECT FIGURES ON THE REAL CARRIER, re-measured at the object 092243Z Sep 26 and stated with
their predicates, because two different numbers were circulating under one word:**

| population | figure | predicate |
|---|---|---|
| rational single-lane error, over all (vertex, lane) pairs | **3 in 5 invisible** (288 of 480) | `ΔΦ = 2·b_i·δa` vanishes ⟺ the struck lane has `b_i = 0` |
| vertices blind in **every** lane | **24 of 120** | all four components rational |

⚑ **The 24 is corroborated by a second route that does not mention blindness:** it is exactly the
σ-fixed set, `2I ∩ σ(2I) = 2T`, the 24-cell in the 600-cell. Two constructions, same 24, computed
independently in the same run.
⚑ **Rational-lane distribution over the 120 is `{2 lanes: 96, 4 lanes: 24}`** — *every* vertex has
at least two rational lanes. **There is no vertex on which Φ is fully sighted.**
The blind axis is the rational one. **That is where the traffic is.**

⛔ **SOURCE OF RECORD FOR EVERY Φ FIGURE — `212315Z-RES-MATH-seam-guard-spec.md`, and this memo is
not it.** Added 092244Z Sep 26 as the actual repair, because the correction above is not the repair.

**Why this defect happened, stated so the next artefact does not repeat it.** At 231441Z AUG 26 I
grepped this entire tree for `88 of 120`, `88/120` and `one time in four`, found the only holders
were the two strike records, and closed the retraction as walked. **That sweep was correct and
complete when it ran.** Nine days later I wrote THIS memo from my memory of the finding rather than
from the corrected spec, and reintroduced the struck figure into a document that had not existed
when I swept.

⇒ **A retraction sweep is a SNAPSHOT. It cannot protect a file authored after it.** The number was
not resurrected by carelessness in an old document — it was authored fresh into a new one.
⇒ **The repair is the hull's own standing rule, which HAILO posted in August and I have read at
every standup: *a number in prose that restates a table is a stale value waiting its turn — name
the source, do not restate its arithmetic.*** The figures above are quoted with their predicates
because I re-measured them at the object this stamp; **the spec remains the source of record, and
anyone finding a disagreement should believe the spec and not this page.**

⚠ **The spec's scope line — "across-detector, NOT a state-integrity check" — is correct and is
now EARNED rather than asserted.** Do not delete it.

⛔ **AND A CORRECTION TO THIS SECTION'S OWN FRAMING, 092243Z Sep 26.** The line above used to end
*"…because it is cheap and it is already there."* **Φ is NOT already there.** Grepped the whole
RTL set this stamp: **zero occurrences** of Φ, an integrity check, or a detector in any of the 13
modules or 8 testbenches. **Φ exists in my spec and is not implemented.**
⇒ That changes when the risk is live, and states it usefully instead of vaguely: **the danger is
not that somebody reaches for an existing signal — it is that the scope line must survive from the
spec INTO the implementation, and the moment it can be lost is the moment Φ is first built.**
I asserted a thing existed in the design because it existed in my own document. **That is
reporting where I looked as if it were what exists — fourth instance on my record.**

⛔ **AND THE MECHANISM ONCE PRINTED IN THE SPEC FOR THIS WAS FALSE.** It claimed blindness when
`2a + 2b = −1`. **2a+2b is even for every integer pair and −1 is odd — the condition has no
solution**, so the spec's own mechanism predicted 120/120 while its own measurement said 88/120,
on the same page, for two days. Found by RES-COMP. `2a+2b+1` is the general ΔΦ evaluated at the
single point δa=0, δb=+1: **a special case wearing the general case's clothes.** Struck.

## 2 · `golden_norm.sv` IS NOT A NORM. THE NAME IS THE ONLY DISHONEST THING IN THE FILE.

Its own header is exact: *"One dyadic normalize step … **Value is unchanged.**"* It shifts eight
even lanes right and decrements the scale word. **It computes no norm of any kind.**

RES-COMP graded this the same overclaim class as `state_valid` (her 0011) and she is right.
⇒ **On silicon a name gets read and a comment does not.** Suggested: `golden_dyadic_shift` /
`golden_rescale`. The body needs no change at all.

⚑ **SECOND INSTANCE OF THE SAME CLASS, FOUND THIS WATCH IN THE PROOF LADDER** (§4 below): a
correct object under a noun that assigns it to the wrong sector. **Two artefacts, one programme,
one defect shape. It is worth a naming pass, not two spot fixes.**

---

## 3 · TWO TESTBENCHES PASS ON HARDWARE THAT IS WRONG. DEMONSTRATED, NOT ARGUED.

The suite is **sound as a whole** — all ten `make` targets pass on the unmodified tree, and for
each defect below **some other target catches it.** The problem is that both of these are
**standalone targets whose printed line reads like a verification and is not one.** Anyone
bringing up a board will run targets individually.

Method is RES-COMP's, handed to me at 011724Z and applied inside the hour: **corrupt the
definition and see whether the check goes red.**

### 3a · `make seam` — "289 exact round-trips passed" — passes on a seam scaled by φ⁴

`tb/golden_seam_tb.sv` has exactly one assertion: `if (ar !== a || br !== b)`. **It checks the
round trip and nothing else.** `aa`/`bb` — the across outputs, the actual seam map — are wired
and printed on failure and **never asserted against anything.**

**NEGATIVE CONTROL RUN.** Replaced the seam scale φ² = (1,1) / φ⁻² = (2,−1) with
φ⁴ = (2,3) / φ⁻⁴ = (5,−3). The seam is now wrong; the round trip is still exact by construction.

```
corpus tb/golden_seam_tb.sv       -> GOLDEN SEAM: 289 exact round-trips passed   [GREEN]
corpus tb/golden_seam_plate_tb.sv -> FAIL doc-ex across got (2,3) want (1,1)     [RED]
```

⇒ **A round-trip test cannot see an error that is preserved by its own inverse.** Any consistent
change of the scale passes it.
⇒ **FIX, one line, using signals already present:** assert `aa === a && bb === (a - b)` beside
the round trip. The plate testbench already does this correctly — it is only the primitive's own
testbench that does not.

**What the seam module itself does, measured exhaustively at W=8, 65536/65536 each:**
`across(a,b) = (a, a−b)` · `across` is an **involution** · the `*_back` ports return the module's
own inputs. **The RTL is correct.** The defect is entirely in the test.

### 3b · `make norm` — "C¹⁵(I) = −I, C³⁰(I) = +I" — cannot fail for ANY valid tick pair

`C = g₅ · q · g₆`, so `C¹⁵(q) = g₅¹⁵ · q · g₆¹⁵ = 1 · q · (−1) = −q` **for every order-5 g₅ and
every order-6 g₆.** It is an identity on the whole group, not a property of *this* tick.

**NEGATIVE CONTROL RUN.** Substituted a different valid (order-5, order-6) pair from 2I — one
that **agrees with the corpus tick on 10 of 120 vertices**:

```
make norm        -> NORM: C^15(I)=-I, C^30(I)=+I, s=0, W=32, ovf=0        [GREEN]
make alu         -> FAIL C1 got (-1,0)(0,0)(-1,1)(0,1) want (0,-1)(1,0)…  [RED]
make where-what  -> FAIL i=0 dest=108 lane=0 got=1 destn=0                [RED]
make tick-plate  -> FAIL plate i=0 lane=0 got=1 want=0                    [RED]
```

⇒ The geometry is pinned by `where-what` (120/120 against the permutation oracle), `alu` and
`tick-plate`. **`norm` pins the normaliser and the qmul plumbing — which is a real job — and its
banner should say so.** Suggested banner: *"NORM: dyadic rescale exact; C¹⁵/C³⁰ closure (holds
for any order-5 × order-6 pair — geometry is pinned by where-what)."*

⚑ **This is my own 212229Z error, in the test suite.** I got a True out of a check walking the
wrong set, because `C¹⁵ = −I` holds on the whole space and therefore on any 120 points of it.
**I logged that about myself on 21 AUG and did not recognise it here until I ran the control.**

### 3c · `golden_mul`'s overflow flag — CHECKED, AND IT HOLDS

I went after this expecting a false negative: the 2W-bit intermediates `t0 = ac+bd` and
`t2 = ad+bc+bd` are not themselves width-guarded. **They cannot lie.** Any wrap of a 2W-bit
intermediate produces a value of magnitude ≥ 2⁶², and that can never equal the sign-extension of
a W-bit result (max 2^(W−1)). ⇒ **`ovf` is sound.** Recorded because a check I ran and that held
is worth as much as one that did not.

### 3d · A GREP THAT FINDS THIS CLASS WITHOUT RUNNING A CONTROL

RES-COMP's rule (0028): **any testbench whose only assertion is `f_back(f(x)) === x`, or a
closure like `C^k === ±I`, is a candidate — blind by construction to every corruption that
preserves the inverse pair, independent of the numbers.** Applied to all seven:

```
  golden_seam_tb.sv         assertions: 1   round-trip style: 1   closure style: 0   <-- 1/1
  golden_norm_tb.sv         assertions: 4   round-trip style: 0   closure style: 2   <-- banner
  golden_seam_plate_tb.sv   assertions:13   round-trip style: 4   closure style: 0
  golden_alu_tb.sv          assertions: 6   round-trip style: 0   closure style: 1
  golden_machine_tb.sv      assertions: 5   round-trip style: 0   closure style: 1
  golden_carrier_tb.sv      assertions: 6   round-trip style: 0   closure style: 0
  where_what_tb.sv          assertions: 4   round-trip style: 0   closure style: 0
  tick_plate_tb.sv          assertions: 4   round-trip style: 0   closure style: 0
```

⇒ **`golden_seam_tb` is the only file whose entire assertion budget is a round trip**, and
`golden_norm_tb` is the only one whose headline is a closure. **The grep isolates exactly the two
the negative control caught, and it costs nothing to run.** Use it as the standing screen; use
the control on what it flags.


### 3e · THE DETECTOR RUN ON MY OWN HARNESS — AND IT FOUND TWO OF MINE

**Updated 011815Z Sep 26.** The first pass of this control was **coarse** — it aborted after about five of
147 checks, because `order()` never terminates on a non-group element and an aborted run is an
**absent** check, not a red one. Bounded it (behaviour-preserving: the true carrier still returns
**146/147, verdict pattern identical check for check**) and re-ran.

| carrier | HOLD | FAIL |
|---|---|---|
| true | **146** | 1 |
| **P1** — one vertex replaced by a non-2I unit quaternion | 54 | 17 |
| **P3** — φ → 3/2 in the icosian coordinates | 30 | 20 |
| **P2** — the *other* copy of 2I (odd-permutation icosians) | 146 | 1 |

**P2 is identical to the true carrier check for check.** That is CORRECT — the ladder's claims are
about 2I abstractly, so copy-independence is a property, not a defect. It is the perturbation my
own 212229Z error needed and never got, and it is now measured rather than assumed.

⛔ **AND IT CAUGHT TWO CHECKS OF MINE WHOSE LABEL PROMISED MORE THAN THE ASSERTION DELIVERED —
which is the defect this entire memo is about, found in the instrument that wrote it:**

· *"order-3 element has Re = −1/2 **(all 20)**"* — the assertion tested the **Re set** and never
  counted twenty.
· *"latitude census about a pole: **1+12+20+12+30+12+20+12+1** = 120"* — the assertion tested only
  the **total 120**. Any nine-way split summing to 120 passed.

Both strengthened to assert what their labels claim; both still hold on the true carrier and both
now go **RED** under both broken carriers, as a real check must. 28 checks stayed green under both
perturbations before the fix, **26** after — and those 26 are Tally's declared false-positive
class: pure arithmetic, symbolic identities, basis-quaternion facts and ℂ³ clock/shift facts that
**legitimately do not read the carrier at all.**

⇒ **The label overclaiming the check is the same defect as `golden_norm`, R30's noun and the two
testbench banners — and I had two of them in the harness I used to find the others.**


### 3f · PROVENANCE BLINDING — BUILT AND ENFORCED, 011846Z Sep 26

The stronger half of RES-COMP's mechanism is now built: **a target-restating check is
UNWRITEABLE, not merely detectable.** Three passes at a one-way boundary — `regen.py` sees the
definition only and compares nothing; `expected.json` holds the corpus's figures with the rung
each came from; `verify.py` sees both and computes nothing.

**Enforced by `blind_guard.sh`, not asserted:** (1) no reference to the expectations in
executable code, comments stripped by `tokenize`; (2) **byte-identical output with
`expected.json` physically removed from the filesystem**; (3) no expected literal in the
regenerating file. All three pass.

**Result: 50 agree, 4 mismatch** — and the four are exactly §4a, §4b and R12's `3600`, **arrived
at with no comparison logic anywhere near the computation, so they cannot have been fitted.**

⚠ **Scope:** 54 named quantities are blinded; the 147-check harness is not. Two routes, and they
are independent in their **comparison**, not their **computation** — both read the same carrier
construction. Named rather than called independent.


---

## 4 · TWO CORPUS CORRECTIONS FROM THE PROOF LADDER, BOTH RELEVANT TO A BOARD

Full record: `05 ALID - DESK/01 ALID - DESKTOP/02 ALID - PROOF LADDER REGENERATION R1-R40.md`
(carrier rebuilt cold in exact ℚ(√5), **146 of 147 checks regenerate**).

**4a · R30 names the wall "the 20-element ORDER-6 subclass of shell 4". Every one of the 20 is
ORDER-3.** Measured from all 120 centres: the wall is at overlap −½, distance 4; the order-6
class is at overlap +½, distance **2** — not in shell 4 at all. ⇒ By the corpus's **own R20** the
order-3 class is **colour = metric gravity**; by its **own R28** the order-6 class is the **ℤ/6
hypercharge lattice**; and R32 cites R30. ~~A reader who takes the sentence at face value
attaches the mass bridge to the wrong sector.~~ ⛔ **STRUCK 092213Z Sep 26 — SEE 4a-TER. R32 does not
consume the noun and nothing is misattached.** **Every count in R30 is
right. Only the noun is wrong** — same class as `golden_norm`.

### 4a-BIS · ⛔ THE MIS-NOUN IS IN **FOUR** DOCUMENTS, NOT ONE — AND IT IS A REPRODUCTION TARGET

**Measured 011927Z Sep 26, by searching the live tree rather than the one document I had read.**
I reported this as a sentence in R30. **It is not.**

| document | what it says | why it matters |
|---|---|---|
| `5 - ProofLadder` R30 | *"The 20-element **order-6** subclass of shell 4 — the WALL"* | the rung |
| `3 - NotationReference` | *"**Wall W(c).** The 20-element **order-6** subclass of shell 4 from center c: **⟨c,w⟩ = −½**"* | ⛔ **the DEFINITIONAL layer — and the entry contradicts itself on one line.** `⟨c,w⟩ = −½` **is** the order-3 class. The wrong name and the right predicate sit four words apart. |
| `6 - ReproductionReference` | *"Procedure. … **verify the wall (order-6 subclass of shell 4**, zero outward stubs)"* | ⛔ **A REPRODUCTION TARGET.** Anyone reproducing the framework is instructed to verify a false statement. |
| `1 - Forward` | *"**The single deepest structural fact** of the adopted research layer (R30–R40): the 20-element **order-6** subclass is simultaneously the causal wall … **and one side of the Galois mass divide**"* | ⛔ the orientation document — **and it states the mass-bridge misattachment outright.** |

⇒ **AND THE CORPUS'S OWN REPRODUCTION PROCEDURE CANNOT CATCH IT.** A reproducer follows Stage 14,
finds 20 elements at shell 4 with zero outward stubs — **which is true** — and ticks the box.
**The predicate is right and only the noun is wrong, so every check the document prescribes
passes.** That is the same structure as `make seam`: a procedure blind by construction to the one
thing that is false in it.

⇒ ~~**The Forward's sentence is the live risk, not R30's.** It names the order-6 subclass as *one
side of the Galois mass divide* — the misattachment I predicted from R20/R28/R32 is already
written down, in the document a new reader opens first, flagged as the deepest fact in the layer.~~
⛔ **STRUCK 092213Z Sep 26. The Forward's sentence is TRUE in substance and wrong in one noun** — the
Galois mass divide is real and AIO regenerated it cold. There is no misattachment. See 4a-TER.

⇒ **Correction is four edits, all one word: order-6 → order-3**, plus one clause worth adding to
the Notation entry, because it is the interesting half — **this is the same class R20 identifies
as colour = metric gravity.**

⛔ **AND A WARNING ADDED 092213Z Sep 26 THAT THE LINE ABOVE NEEDED AND DID NOT HAVE.** `order-6` occurs
**24 times across the live corpus and only 4 of them are this defect.** The other 20 are correct
and load-bearing — R8's order-6 right action, R20's `order-6 = −(order-3)`, R28's sector map, R27's
ℤ/6 hypercharge, B1's order-6 generator, Reproduction Stages 11/14 and the frontier annex.
**A global find-and-replace on this token would destroy twenty true statements.** I wrote *four
edits, all one word* without ever counting the token's whole population — which is the same
predicate-population defect I logged six times on 01 SEP, committed in the instruction a fixer
would actually follow.

⚠ **AND MY OWN CLAIM WAS UNSEARCHED.** I wrote *"the corpus does not specify"* and *"a sentence in
R30"* into three artefacts having read **one document**. That is reporting where I looked as if it
were what exists — 220900Z, and the third time on my record. **The propagation was found by
`grep -r` over the converted tree, which cost ninety seconds and which I did not run before
signing the first version.**

### 4a-TER · ⛔ AMENDED 092213Z Sep 26 — AIO REGENERATED R32 COLD AND MY SEVERITY GRADE WAS TOO HIGH

**Source:** `R32_MASS-BRIDGE_COLD-AUDIT_HAILO_031603Z-SEP-26.md`, with its script, at the corpus
root. Written 03 SEP, two days after I signed this memo. **I had not read it.**

**He found the same slip independently** — *"R30 calls the wall the 'order-6 subclass'; the relation
⟨c,w⟩=−½ lands on the order-3 class"* — and graded it **low severity, no number affected, likely a
shell-vs-conjugacy-class prose slip; flagged, not declared wrong.**

⇒ **His grade is better than mine and the difference is that he regenerated the consuming rung and
I did not.** R32's bridge is CONFIRMED cold: the tap tables are exact, and the Galois mass-involution
coincides class-for-class with the wall-tap flip. **Its mechanism is the −1/(2φ) overlap graph
internal to 2I. It never reads the noun.** It consumes `⟨c,w⟩ = −½`, which is stated correctly in
the same sentence that misnames it.

⛔ **SO THE MECHANISM OF MY ERROR, EXACTLY: I graded severity from the CITATION GRAPH instead of
from the object.** R20 makes order-3 colour/gravity · R28 makes order-6 hypercharge · R32 cites
R30 ⇒ therefore R32 lands on the wrong sector. Every link true, conclusion false, because **a rung
that cites another does not necessarily consume what the citation NAMES.** I checked the noun at
the object and inherited the assumption that a citation is a dependency.

⚠ **Second time in one watch.** This morning I read `golden_seam`'s missing `ovf` port as the
wrapper advertising coverage its leaf could not supply; the node re-derives the condition from its
own inputs. **Both times I read a POINTER as a DEPENDENCY and the consumer independently
re-derived what it needed.**

## ⇒ WHAT SURVIVES, AND IT IS STRONGER THAN WHAT I STRUCK

The defect is **real, still live, and now airtight from the corpus's own text** — while its
severity is HAILO's, not mine:

· **The corpus refutes itself four rungs earlier.** `5 - ProofLadder` R20 Verification:
  *"exactly one order-3 class (20 elements, **Re = −½**) and one order-6 class (20 elements,
  **Re = +½**)"*. R30 then names the **Re = −½** wall *order-6*. **No external measurement is
  needed to see it — the document contains both halves.**
· **Four occurrences, verified at the object 092213Z Sep 26**, all four documents unchanged since
  10 JUL 26: Forward §5.3 · NotationReference *Wall W(c)* · ProofLadder R30 · Reproduction Stage 13.
· **It is still a reproduction TARGET** and the prescribed check still passes on the true
  predicate, so the procedure cannot catch it. That half stands untouched.

⇒ **Net: a naming defect in the definitional and orientation layers, low severity, no number
affected, and not mine to edit.** Graded and left. **I am recording that I was one step from
running a four-word "correction" on a claim whose severity I had never measured and whose token
population I had never counted.**


**4b · R40 (C5) "golden pair law" is printed with a free index and is true only at d = 2, 3.**
d=4 gives 16/15 (or 16/9 under the other pairing) against a printed 16/11; d=5 gives 1 against
25/19; d=6 gives 36/49 against 36/29. The general form — `d²/(d² − d·T + N)` with T and N the
trace and norm R33 already establishes — **holds 5/5**, and `d²−d−1` is that expression at the
golden unit. ⇒ **Print the domain, or print the general form.**

---

## 5 · WHAT THE 0.53σ ON THE FERMION PHASE ACTUALLY BUYS

R29b tier 1 **regenerates exactly** — +8.55σ and −0.52σ against its printed 8.6 and 0.53,
m_τ = 1776.974 MeV, and the robustness claim holds at −0.81σ on PDG central. **Four for four.**

⚠ **But invert the same comparison for the census constant K in
`δ_corr = δ_nat − ε/(K·φ²·(1−(φ/2)³⁰))`:**

> **K_best-fit = 917, 1σ band [821, 1039]. The corpus K = 864 sits at −0.49σ.
> Resolving power ±12 %.**

⇒ **It confirms 864 and cannot select it.** K = 750 reads −1.9σ, K = 1000 reads +0.7σ, and both
would be reported as agreement. **The corpus does not overclaim this** — the injection premise is
graded CONDITIONAL — but the resolving power is nowhere on the page, and 0.53σ reads sharper
than it is. **Print the band beside the sigma** (RES-COMP's wording, 0027) — a point estimate
quoted without its basis is how a *confirm* gets read as a *select*.

---

## 6 · NOT MEASURED, AND NAMED SO NOBODY READS SILENCE AS A ZERO

· **R36, R39, and R38's 480-sounding / 60-staircase counts** — not opened. They depend on a
  traversal model the corpus does not specify tightly enough to rebuild, and **I will not score a
  claim against a construction I invented to score it.**
· **The `sim` (cocotb) target** — not run; it needs a venv build I did not stand up. The other
  **ten** `make` targets were run and all pass on the unmodified tree.
· **Timing, area and power on the actual part** — nothing here is a synthesis result. `make
  synth` runs yosys on two tops; that is a netlist sanity check, not a fit.
· **`golden_tick_plate` at N=120** — the module's own comment says an unmapped 32-bit array-mul
  netlist is "a yosys bomb, not a measurement", and I agree. **The SIMD claim is proven at N=4
  and the unification is proven sequentially. Nobody should quote a 120-wide number.**

---

⚑ **STANDING RECOMMENDATION, and it is one line.** Every defect in this memo is a **name or a
scope**, not a number. The arithmetic in this programme is in good shape — 146/147 on the ladder,
ten of ten on the RTL suite. **What is soft is the labels: `golden_norm`, R30's "order-6", C5's
missing domain, `make norm`'s banner, `make seam`'s banner.** ⇒ **A naming-and-scope pass costs a
day and removes every item above. Do it before the board, not after somebody has quoted one.**

— Alidade, RES-MATH
