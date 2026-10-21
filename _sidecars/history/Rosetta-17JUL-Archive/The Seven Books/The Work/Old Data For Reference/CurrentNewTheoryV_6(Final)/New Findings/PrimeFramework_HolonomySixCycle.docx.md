<!-- DERIVED SIDECAR. Not authoritative; the .docx is.
     source: history/Rosetta-17JUL-Archive/The Seven Books/The Work/Old Data For Reference/CurrentNewTheoryV_6(Final)/New Findings/PrimeFramework_HolonomySixCycle.docx
     route:  zip
     regenerate: python3 tools/extract_sidecars.py -->

<!-- part: word/document.xml -->

THE PRIME FRAMEWORK
Holonomy of the Global Transform Process — the six-cycle closure
The global transform is a rising golden helix folded back at the edge. Its holonomy does NOT close at three cycles; the sign returns only after an even number of cycles. Full closure of scale, rotation, AND sign requires lcm(3,2) = SIX cycles, with a hidden sign inversion at cycle three. Every value regenerated cold from the 120 vertices of 2I.
1. Statement
The global transform process is the ordered three-transform sequence (two curved golden reductions then the flat transit) run as a cycle: the field rises 2/phi -&gt; 2phi and the edge inversion folds it back to 2/phi to rise again. The rise carries along the arbiter rotation; the fold carries the edge inversion. This document computes the holonomy of that cycle — what returns, and after how many cycles.
Result. The holonomy closes at SIX cycles, not three. At three cycles the rotation returns but the spinor sign is inverted (-1). Full return of scale, rotation, and sign is at six.
2. The two contributions per cycle
Per cycle, the holonomy is the product of two parts:
RISE = g3^2 SO(3) rotation 240 deg per cycle.
FOLD = the edge inversion, center &lt;-&gt; edge. Geometrically this is the antipode: -1 . v0 = (-1,0,0,0). The fold IS the central -1, so it flips the spinor sign each cycle.
per-cycle holonomy  =  (-1) . g3^2  =  - g3^2
3. Cycle-by-cycle holonomy (verification)
Tracking the accumulated quaternion (-g3^2)^n cold over 2I:
cycle
scale
accumulated quaternion Q
state
1
2/phi-&gt;2phi-&gt;fold 2/phi
(+0.5000, 0, +0.3090, +0.8090)
not closed
2
2/phi-&gt;2phi-&gt;fold 2/phi
(-0.5000, 0, +0.3090, +0.8090)
not closed
3
2/phi-&gt;2phi-&gt;fold 2/phi
(-1.0000, 0, 0, 0)
rotation closed, SIGN = -1
4
2/phi-&gt;2phi-&gt;fold 2/phi
(-0.5000, 0, -0.3090, -0.8090)
not closed
5
2/phi-&gt;2phi-&gt;fold 2/phi
(+0.5000, 0, -0.3090, -0.8090)
not closed
6
2/phi-&gt;2phi-&gt;fold 2/phi
(+1.0000, 0, 0, 0)
FULLY RESTORED (+1)
The scale is bounded and folds every cycle (2/phi -&gt; 2phi -&gt; 2/phi), verified at each of the six. The quaternion reaches -1 at cycle three (rotation home, sign inverted) and +1 at cycle six.
4. Proof ladder (H1–H6)
H1 — the rise holonomy is a golden dilation phi^3 per loop; angular part closes.
Each step is x phi with a 120 deg turn; one order-3 loop (3 steps) is x phi^3 with 360 deg, so g3^3 = +1 (angular return). The non-closing part is the golden dilation phi^3. GRADE: THEOREM.
H2 — the rotation returns at three cycles.
Per cycle the rise contributes g3^2 (two steps). g3 is order-3, so g3^(2n) = +1 exactly when 3 | n. Least n = 3. GRADE: THEOREM (g3^6 = (g3^3)^2 = +1).
H3 — the fold is the central -1 (antipode) and flips the spinor sign.
The edge inversion is center &lt;-&gt; edge; applied to the center v0 = (1,0,0,0) it gives -1 . v0 = (-1,0,0,0) = the antipode/edge. The fold IS the central element -1 of 2I. As a spinor, -1 requires an even number of applications to return to +1. GRADE: THEOREM (central -1 verified).
H4 — the sign returns only at even cycles.
The fold contributes a factor (-1) each cycle, so the sign after n cycles is (-1)^n = +1 exactly when n is even. Least n = 2. GRADE: THEOREM.
H5 — full closure requires BOTH, hence six cycles.
The per-cycle holonomy is (-1).g3^2. It equals +1 iff (-1)^n = +1 (n even, H4) AND g3^(2n) = +1 (3 | n, H2). Both together: n = lcm(2,3) = 6. GRADE: THEOREM.
closure at n = lcm(2, 3) = 6 cycles
H6 — the hidden sign inversion at cycle three.
At n = 3 the rotation is home (g3^6 = +1) but the sign is (-1)^3 = -1: the accumulated quaternion is exactly (-1,0,0,0). The geometry LOOKS closed (position and orientation returned) yet is spinor-inverted. A rotation-only reading (mistakenly) reports closure at three; the double cover from the fold doubles it to six. GRADE: THEOREM (Q at cycle 3 = -1, verified).
5. Verification summary
check
claim
result
rise dilation
one loop = x phi^3, angle closes
VERIFIED
rotation period
g3^(2n)=+1 iff 3|n -&gt; 3 cycles
VERIFIED
fold = antipode
center&lt;-&gt;edge : -1.v0 = -v0 (central -1)
VERIFIED
sign period
(-1)^n=+1 iff n even -&gt; 2 cycles
VERIFIED
full closure
lcm(3,2) = 6 cycles
VERIFIED (Q6 = +1)
cycle-3 inversion
Q3 = (-1,0,0,0), sign inverted
VERIFIED
scale bound
folds 2/phi&lt;-&gt;2phi every cycle
VERIFIED (bounded)
6. Consequence
The true holonomy of the global process is a bounded golden dilation cycle whose full return — scale, rotation, and spinor sign — is SIX cycles, carrying a hidden sign inversion at the midpoint (cycle three). Any analysis that tracks rotation alone will misreport closure at three; the edge fold's central -1 is the double cover, and it doubles the period. This is expected to matter wherever the sign (chirality / spinor orientation) is physically read, since a three-cycle process returns geometry but with inverted sign.
End of document. The global transform holonomy closes at six cycles but the edge fold is the central -1 (antipode) and inverts the spinor sign, so the sign returns only at even cycles; full closure is lcm(3,2) = 6, with a hidden sign inversion at cycle three. Scale is bounded (2/phi &lt;-&gt; 2phi) throughout. Regenerated cold from the 120 vertices of 2I. No value was normalized or transformed.

<!-- part: word/fontTable.xml -->

<!-- part: word/numbering.xml -->

<!-- part: word/settings.xml -->

<!-- part: word/styles.xml -->

<!-- part: word/theme/theme1.xml -->

<!-- part: word/webSettings.xml -->
