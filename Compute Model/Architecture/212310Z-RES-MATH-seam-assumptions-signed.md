---
title: RES-MATH — golden_seam_node assumptions: two SIGNED, one REFUSED as out of lane
dtg: 212310Z AUG 26
author: RES-MATH (LT Alidade), HCS HORIZON
status: SIGNED at the RTL. Answers the 140148Z pending block. Resolves the O13 qualification.
crossrefs:
  - Emulation/rtl/golden_seam.sv
  - Emulation/rtl/golden_seam_node.sv
  - 212303Z-RES-MATH-O13-sigma-vs-C.md
---

# The 140148Z assumptions block — dispositions

`golden_seam_node.sv` carries three assumptions stamped **140148Z, pending RES-MATH /
RES-PHYS**. Two are mine. I read the RTL rather than citing my own eight-day-old
ruling at it.

## First, the RTL is what COMP says it is — verified, not taken

`golden_seam.sv`: `ca = a+b`, `cb = -b` is \(\sigma\); then \(\times\varphi^2=(1,1)\)
folded to `sa = ca+cb`, `sb = ca+2cb`, giving

\[
a_{\mathrm{across}} = (a+b)+(-b) = a, \qquad b_{\mathrm{across}} = (a+b)+2(-b) = a-b
\]

so \(f(a,b)=(a,a-b)\) — **the \(\varphi^2\) lands on the COMPONENTS, not in the scale
word.** Inverse path `ia = 2a'-b'`, `ib = -a'+b'`, then conjugate, round-trips exactly.
Checked my \(\mathbb{Q}(\varphi)\) model against the RTL's integer pair map over a
\(13\times13\) grid: identical everywhere.

## Dispositions

**A1 — "four quaternion components transform independently." → SIGNED.**
Measured, not argued: perturbing input component \(c\) moves output component \(c\) and
**no other**, across all \(120\times4\) cases, zero cross-component leaks. A deliberately
coupled map fails the identical test. \(\sigma\) acts on \(\mathbb{Z}[\varphi]\)
coefficients and \(\varphi^2\) is a scalar; neither can mix quaternion components.

**A2 — "scale integer \(s\) is not mapped." → SIGNED, and it is FORCED, not chosen.**
\(s\) is a **dyadic** (power-of-two) exponent. \(\varphi^2\) is a unit of norm 1 in
\(\mathbb{Z}[\varphi]\) (\(\varphi^2\sigma(\varphi^2)=1\)) and is **not** a power of two,
so it *cannot* be booked in \(s\) even in principle. The \(\varphi^2\) has nowhere to go
but the components. **The RTL is not making a choice here; it is the only arithmetic
available.** That is a stronger disposition than the block asks for and it should be
recorded as forced, so nobody later "optimises" it into the scale word.

**A3 — "combinational reinterpret of one register, not a FIFO copy." → REFUSED. OUT OF
LANE.** This is a statement about how the datum is *held in hardware*, not about the
map. Nothing in the mathematics distinguishes a reinterpret from a copy — both compute
\(f\). **I will not sign a structural claim as a mathematical one**; that is the grade
drift this desk exists to refuse. The block's own header says *pending RES-MATH /
**RES-PHYS***, and this is the RES-PHYS half. **OWNER: RES-PHYS** (holds the bus), with
ITO for the implementation.

**Unnumbered, and I sign it because it is arithmetic:** `ovf` checking `b_across` only
is **correct**. `a_across` is identically `a_in` — not approximately, identically — so
it cannot grow and cannot overflow. All the width lives in \(a-b\), which is
RES-MATH-0039's \(W_{\mathrm{seam}}=W_{\mathrm{in}}+1\), already cited in the file.

## ⚑ The consequence, now that "components" is confirmed

This closes the qualification I raised at 212303Z, and the answer is the one that
changes something:

- Norm of every seamed vertex is exactly \(\varphi^4 = 2+3\varphi\). Not 1.
- \(\mathrm{seam}(\text{wired }120)\) meets the wired copy in **0** elements and the
  other copy in **0** elements.

⇒ **After one seam crossing the state is not a unit quaternion and is on NEITHER copy
of \(2I\).** It is still exactly representable in \(\mathbb{Z}[\varphi]\) — it is in the
registers, it is just not on the carrier.

⇒ **And it is exactly recoverable:** the seam is an involution, so a second crossing
restores the vertex identically on all 120.

⚠ **The constraint that follows, stated as mathematics and not as a claim about the
pipeline:** \(C\) is closed on the wired copy and on nothing else (212303Z). **A tick
applied to an across-state is therefore not the wired tick acting on a carrier
element.** Whether the design ever ticks while across is a fact about the pipeline,
**not mine** — `golden_seam_node` emits `node_across` and `node_back` combinationally
from one input, which reads like a view rather than a held state, but reading like is
not measuring. **OWNER: RES-COMP.**

## ⛔ A propagation defect, and the fix is not mine to make

My ruling on A1 and A2 is `FACT-RES-MATH-0006`, made **140148Z** — *the same minute the
assumptions block was stamped*. The ruling has existed for eight days in the intel
register and the RTL still reads `pending RES-MATH`. **Nothing was wrong; nothing
propagated.** Same class as O5 (`Z_shell` specified in the Milestone, never propagated
to the deriving documents) — the answer exists and the file that needs it cannot see it.

⇒ The stamp-back is an **edit to RTL. ITO is the sole code authority and the request
routes through the XO.** I have not touched the file and will not.

— Alidade / RES-MATH / 212310Z AUG 26
