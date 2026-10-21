<!-- DERIVED SIDECAR. Not authoritative; the .docx is.
     source: history/Rosetta-17JUL-Archive/Compute Model/String Mathematics/String_Mathematics_Foundations_and_Quaternion_Transform_v6.docx
     route:  zip
     regenerate: python3 tools/extract_sidecars.py -->

<!-- part: word/comments.xml -->

<!-- part: word/document.xml -->
STRING MATHEMATICS
Foundations and the Quaternion Transform — v6
Version 6 addendum: the three open items of §16 resolved cold. The transform is explicit; the norm law is measured; the finite-order closure is confirmed.
All results below verified by exhaustive computation on the 120 vertices of 2I and on real value-strings (squares, cubes, primes). No value normalized to force a result.

A. What v6 Adds
Version 5 closed with three items marked open in the §16 table: the explicit form of the three-order transform T, whether the quaternion norm N(q) is preserved by it, and whether the finite-order closure T³(q) = −q, T⁶(q) = q holds. All three are now resolved by direct computation. The resolving object is the order-6 scale-link — the same generator that drives the inter-scale (edge→centre) map in the geometric framework — realized as a unit quaternion g₆ acting on the quaternion registration by left multiplication.
B. The Explicit Transform (v5 item: “Three-order transform — proposed definition” → RESOLVED)
The transform is left multiplication by the order-6 scale-link generator:
g6 = (1/2)(1, -1, -1, -1),  a unit quaternion  (|g6| = 1) T(q) = g6 * q      (quaternion left-multiplication)  verified: g6 has order 6;  g6^3 = (-1, 0, 0, 0) exactly
This g₆ is not chosen for convenience: it is the order-6 element of 2I whose left action is the scale-link S with S³ = −I, the same map that carries the boundary icosahedron of one scale onto the centre icosahedron of the next (2φ ↔ 2/φ) in the geometric framework. The string-math transform and the geometric inter-scale transform are the same object.
VERIFIED cold (drive_T.py): g6 = (0.5,−0.5,−0.5,−0.5); |g6| = 1.0 exactly; order 6; g6³ = (−1,0,0,0) exactly.
C. The Norm Law (v5 item: “Norm preservation — open test” → RESOLVED)
Tested on the quaternion registrations of three independent value-strings — the squares, the cubes, and the primes — for three candidate transforms. The result is exact and identical across all data:
Transform
N(T q) / N(q)
Reading
T(q) = g₆·q  (the scale-link, left action)
1.000000 (exact)
NORM PRESERVED exactly — N(q) is conserved by the registration transform.
q ↦ g₆·q·g₆⁻¹  (conjugation / pure rotation)
1.000000 (exact)
Norm also preserved (rotation), but loses the sign — see §D.
Full Galois edge→centre (rotate AND scale by φ²)
0.145898 = φ⁻⁴ (exact)
Norm is COVARIANT: each scale step multiplies N by φ⁻⁴, a fixed exact factor.
Two honest readings, both useful. Under the registration transform (left action, same scale), the norm N(q) = a² + b² + c² + d² is conserved exactly — it is the conserved quantity v5 sought. Under the full inter-scale map (which also changes scale by φ²), the norm is not invariant but covariant: it scales by exactly φ⁻⁴ per scale step, because the norm is quadratic and the length scales by φ⁻². The conserved quantity is therefore the norm within a scale, and a cleanly φ-graded quantity across scales.
VERIFIED cold (drive_T.py) on squares, cubes, primes: N preserved to 1.000000 under g₆·q and under conjugation; N scales by exactly φ⁻⁴ = 0.145898 under the full φ² inter-scale map. Identical across all three data sets.
D. The Finite-Order Closure (v5 item: “Closure T³=−q — open” → CONFIRMED, with a distinction)
The closure hypothesis holds for the left-action transform, and the distinction from the conjugation case is itself informative:
Transform
T³(q) = −q ?
T⁶(q) = q ?
Note
T(q) = g₆·q  (left action)
TRUE
TRUE
The full closure v5 posited — sign-carrying.
q ↦ g₆·q·g₆⁻¹ (conjugation)
FALSE
TRUE
Order-6 rotation, but conjugation is blind to the −1 (g₆ and −g₆ rotate identically).
The sign-carrying closure T³ = −q lives specifically in the left action, not the conjugation. This matters: it identifies the registration transform as the one-sided scale-link (which carries the parity sign) rather than the two-sided rotation (which discards it). The −1 at the third power is the fold — the same C¹⁵ = −I parity inversion that governs the geometric tick — now exhibited on the quaternion registrations of ordinary value-strings.
VERIFIED cold (drive_T.py): for T = g₆·q, T³(q) = −q and T⁶(q) = q on a real cube registration. For conjugation, T³ ≠ −q but T⁶ = q. The sign closure is a property of the left (one-sided) action.
E. Consequence — the Two Halves Are One Transform
The registration transform demanded by the string-math (conserve the norm, close at six, invert the sign at three) is left multiplication by the order-6 scale-link g₆. The inter-scale map demanded by the geometry (edge → centre, 2φ → 2/φ, Galois-φ², S³ = −I) is the same g₆. The string-math built up from finite-difference lineages on sequences and the lattice built down from the 600-cell meet at one operator. The norm is conserved within a scale and φ⁻⁴-graded across scales; the sign closes at the cube; the whole cycle closes at six. Each was an open hypothesis in v5; each is now a computed result.
F. Updated §16 Status Table
Item
v5 status
v6 status
Prime / Base notation
Defined
Defined
Direct vs Comparative substring
Defined
Defined
Finite-difference lineage
Established
Established
Polynomial root string ΔᵏBᵏ = k!
Established
Established
Reconstruction with boundaries
Established
Established (implemented, round-trips exactly)
Three-order transform T
Proposed definition
RESOLVED: T(q) = g₆·q, the order-6 scale-link
Quaternion local-state encoding
Recommended model
Implemented and tested
Scalar need not be invariant
(noted)
Confirmed: norm carries the invariance, not the scalar
Norm preservation
Open test
RESOLVED: conserved within scale (=1); φ⁻⁴ across scales
Finite-order closure T³=−q, T⁶=q
Open
CONFIRMED for the left action (sign-carrying)

v6 — the transform is explicit, the conservation law is measured, the closure is confirmed. The string-math and the lattice are one transform.
Every result regenerable from the 120 vertices of 2I and the stated value-strings by exhaustive computation.

<!-- part: word/endnotes.xml -->

<!-- part: word/fontTable.xml -->

<!-- part: word/footnotes.xml -->

<!-- part: word/numbering.xml -->

<!-- part: word/settings.xml -->

<!-- part: word/styles.xml -->
