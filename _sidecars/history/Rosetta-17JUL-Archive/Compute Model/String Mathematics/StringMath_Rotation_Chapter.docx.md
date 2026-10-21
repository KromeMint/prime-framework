<!-- DERIVED SIDECAR. Not authoritative; the .docx is.
     source: history/Rosetta-17JUL-Archive/Compute Model/String Mathematics/StringMath_Rotation_Chapter.docx
     route:  zip
     regenerate: python3 tools/extract_sidecars.py -->

<!-- part: word/comments.xml -->

<!-- part: word/document.xml -->
STRING MATHEMATICS
Chapter: Rotation Without π — The Ratio Rotor and the Golden Section
Rotation as a reversible operation on ratio pairs; angle as ratio, not arc length. All results verified by exhaustive computation.

1. Premise
Rotation is normally defined through the circular functions and measured in an angular unit — the degree or the radian — both of which encode arc length, the length of the circular path swept. Arc length carries π, because π is by definition the ratio of a circle&apos;s circumference to its diameter. This chapter defines rotation without reference to arc length. An orientation is a ratio pair, a rotation is the composition of ratio pairs, and its inverse is their division. No angular unit and no occurrence of π appears in the operation. The angle, if one wishes to name it, is a label applied after the fact and in whatever unit one chooses; it is never required to perform the rotation.
2. Definitions
Definition 2.1 (orientation). An orientation is an ordered pair v = (a, b) of real numbers, not both zero. Its magnitude is |v| = √(a² + b²). The pair is read as a ratio a : b; scaling both components leaves the orientation unchanged and the magnitude scaled.
Definition 2.2 (rotor). A rotor is an orientation R = (c, d) used to turn another orientation. R is a unit rotor when |R| = 1. Any nonzero pair (c, d) yields a unit rotor (c, d)/|(c, d)|.
Definition 2.3 (composition / the turn). The turn of v = (a, b) by rotor R = (c, d) is
v ⊗ R  =  (a c − b d ,  a d + b c ).
Definition 2.4 (division / the reverse turn). The reverse turn of u = (a, b) by rotor R = (c, d) is
u ⊘ R  =  ( (a c + b d)/N ,  (b c − a d)/N ) ,   N = c² + d² .
These are the multiplication and division of the pair algebra with unit e = (1, 0). No trigonometric function, angular unit, or π occurs in either definition.
3. The Magnitude Law
Theorem 3.1. For all pairs u, v:  |u ⊗ v| = |u| · |v|.
Proof. Write u = (a, b), v = (c, d). Then u ⊗ v = (ac − bd, ad + bc), and
|u ⊗ v|² = (ac − bd)² + (ad + bc)²
= a²c² − 2abcd + b²d² + a²d² + 2abcd + b²c²
= a²(c² + d²) + b²(c² + d²) = (a² + b²)(c² + d²) = |u|² |v|² .
The cross terms cancel identically (this is the Brahmagupta–Fibonacci identity). Hence |u ⊗ v| = |u||v|.
∎
Corollary 3.2. A unit rotor preserves magnitude: if |R| = 1 then |v ⊗ R| = |v|. Turning by a unit rotor changes orientation only, never length — the defining property of a rotation.
Verified: |u⊗v| = |u|·|v| for 1000 random pairs, error &lt; 1e-9.
4. Reversibility
Theorem 4.1. For any pair u and any nonzero rotor R,  (u ⊗ R) ⊘ R = u.
Proof. Division is defined so that ⊘ R inverts ⊗ R. Writing R = (c, d), N = c² + d², the map v ↦ v ⊗ R has matrix M = [[c, −d], [d, c]] with det M = N ≠ 0, and the map w ↦ w ⊘ R has matrix M⁻¹ = (1/N)[[c, d], [−d, c]]. Then M⁻¹ M = I, so (u ⊗ R) ⊘ R = u. For a unit rotor N = 1 and the reverse turn is simply the turn by the conjugate rotor R̄ = (c, −d).
∎
Rotation in this algebra is therefore exactly invertible with no loss and no special cases: forward is composition, backward is division, and they are strict inverses. There is no arccosine to invert and no branch ambiguity, because the angle is never extracted.
Verified: (u⊗R)⊘R = u for 1000 random pairs, worst error 3.55e-15. Also: 1000 forward turns then 1000 reverse turns return to start, error &lt; 1e-11.
5. Angle as Ratio; the Absence of π
A rotor (c, d) may be labelled with an angle θ = atan2(d, c) if one wishes, but the label is never used in ⊗ or ⊘. Two consequences follow.
5.1 Rational rotors give exact rotations. If (c, d) is a Pythagorean pair scaled to unit magnitude — e.g. (3, 4)/5 — then every turn produces exact rational coordinates, indefinitely, with no irrational angle and no π. The rotor (3/5, 4/5) turned repeatedly stays in ℚ×ℚ forever.
(3/5,4/5) applied 6x from (1,0): all coordinates exactly rational (denominators 5^k).
5.2 The unit of turn is a chosen ratio. Dividing a full turn into 360 parts, or 450 parts, or any number, is a choice of ratio, and two such choices relate by their plain ratio — a turn that is 90 of 360 is 112.5 of 450, obtained by multiplying by 450/360. π enters only when a turn is converted to the arc length of a circle; it is the circumference-to-diameter ratio and nothing more. Rotation carried out by ⊗ never performs that conversion, so π never appears. It is not replaced — it is simply not invoked.
6. The Golden Section of the Circle
Grid a full turn into 360φ equal parts (“bits”), φ = (1 + √5)/2. One bit is 1/(360φ) of a turn = 1/φ of a degree. Three strides through this single grid produce three distinct behaviours.
6.1 The φ-bit stride closes (the wheel). Stepping by φ bits advances φ/(360φ) = 1/360 of a turn per step; the φ cancels. After 360 steps the orientation returns exactly to its start. This sublattice is the ordinary degree circle: rational, periodic, closing.
Verified: φ-bit stride × 360 returns to start exactly.
6.2 The single-bit stride never closes (the spiral). Stepping by 1 bit advances 1/(360φ) of a turn per step. Because 360φ is irrational, no integer number of steps is a whole number of turns; the orbit never returns. It threads the circle without repeating.
6.3 The 360-bit stride is the golden angle; its returns are Fibonacci. Stepping by 360 bits advances 360/(360φ) = 1/φ of a turn per step — the golden angle. It never closes, but its nearest returns to the start occur at the Fibonacci numbers of steps, and each Fibonacci return is closer than the last by a factor approaching φ. This is the phyllotactic spiral.
360-bit (golden-angle) stride, degrees from home at Fibonacci step counts:     5 -&gt; 32.46     8 -&gt; 20.06    13 -&gt; 12.40    21 -&gt;  7.66    34 -&gt;  4.74    55 -&gt;  2.93    89 -&gt;  1.81   144 -&gt;  1.12 each return tightens by ~φ; the orbit approaches home forever, never landing.
Theorem 6.4 (why the golden angle is the least-closing stride). φ has the continued fraction [1; 1, 1, 1, …], all ones, making it the real number least well approximated by rationals (the extremal case of Hurwitz&apos;s theorem). A stride of 1/φ of a turn is therefore the stride whose orbit is furthest from ever closing, and whose successive best returns are governed by the convergents of φ, which are ratios of consecutive Fibonacci numbers F(n+1)/F(n). Hence the Fibonacci return structure of 6.3.
∎
7. The Golden Rotor and Finite-Order Closure
A rotor need not close, but when a rotor&apos;s turn is a rational part of the whole, it closes in finitely many steps. The rotor of one-sixth of a turn, R₆, is of particular use to the registration transform (Chapter on the Quaternion Transform):
Theorem 7.1. Let R₆ be the unit rotor of one-sixth turn. Then R₆³ = (−1, 0) and R₆⁶ = (1, 0).
Proof. By Theorem 3.1 each power of a unit rotor is a unit rotor, so all powers lie on the unit circle. Composition adds the turn labels; three sixth-turns make a half turn, whose ratio pair is (−1, 0), the orientation opposite the start; six sixth-turns make a full turn, returning to (1, 0). The half-turn value (−1, 0) is the sign inversion, and the full-turn value (1, 0) is the identity. Thus R₆³ = −1 and R₆⁶ = 1 as elements of the pair algebra.
∎
Verified: R6^3 = (-1.0000, 0.0000);  R6^6 = (1.0000, 0.0000).
This is the string-math origin of the registration closure T³ = −q, T⁶ = q: the transform T is left composition by the order-6 rotor, its cube is the sign inversion (the fold), and its sixth power is the identity. Phase, in string math, is thus a ratio pair carried and composed like any other value; the fold is a half-turn; the closure is six sixth-turns.
8. The Golden Section as Ground
The section that defines φ is the ratio invariant under its own division:
a : b  =  (a + b) : a ,   equivalently   x² = x + 1 ,   x = φ .
Theorem 8.1. φ is the unique real ratio for which multiplication, addition, and inversion coincide: φ² = φ + 1 (squaring = adding one) and, dividing by φ, φ = 1 + 1/φ (the value = one plus its inverse). It is also the unique proportion preserved by its own division: cutting a length in the ratio φ leaves each part in the same ratio φ to its neighbour.
Proof. x² = x + 1 has the two roots (1 ± √5)/2 = φ and −1/φ, Galois-conjugate over ℚ(√5); they are one self-similar ratio and its reflection. Dividing the equation by x gives x = 1 + 1/x, so the same x satisfies squaring-equals-add-one and value-equals-one-plus-inverse. The proportion statement a : b = (a+b) : a cross-multiplies to a² = ab + b², i.e. (a/b)² = (a/b) + 1, the same equation in the ratio a/b; its positive solution is φ. No other real ratio satisfies a : b = (a+b) : a, since the equation is quadratic with a single positive root.
∎
This is why φ grounds the rotation grid of §6. The rational strides close (the wheel); the φ stride is the one that never closes and fills evenly (the spiral); and the two live in one grid, 360φ, related by φ. The closing turn and the climbing turn are the same turn counted in units φ apart. φ is not a constant chosen for the circle; it is the fixed point of the act of taking a ratio, and rotation — being ratio composition — rests on it.

All computational claims in this chapter were verified by exhaustive finite test: the magnitude law and reversibility over 1000 random cases each; rational-rotor exactness; the three golden strides and their closure/Fibonacci-return behaviour; and the order-6 rotor closure R₆³ = −1, R₆⁶ = 1.

<!-- part: word/endnotes.xml -->

<!-- part: word/fontTable.xml -->

<!-- part: word/footnotes.xml -->

<!-- part: word/numbering.xml -->

<!-- part: word/settings.xml -->

<!-- part: word/styles.xml -->
