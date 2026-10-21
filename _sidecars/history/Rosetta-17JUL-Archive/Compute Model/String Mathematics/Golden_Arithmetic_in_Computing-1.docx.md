<!-- DERIVED SIDECAR. Not authoritative; the .docx is.
     source: history/Rosetta-17JUL-Archive/Compute Model/String Mathematics/Golden_Arithmetic_in_Computing-1.docx
     route:  zip
     regenerate: python3 tools/extract_sidecars.py -->

<!-- part: word/comments.xml -->

<!-- part: word/document.xml -->
 Golden Arithmetic in Computing How φ2=φ+1 becomes integer hardware, and how a holonomy loop closes exactly
A working note for discussion. This continues the Golden Arithmetic note. It shows the two representations running as a computer actually executes them — integers only, no floating point, no decimals, no sqrt. Every result here was produced by exact integer computation.
1. The rule: three integer operations, nothing else
A golden number is stored as a pair of integers a,b meaning a+bφ. The value φ is never stored anywhere — it lives entirely in the multiply rule. The whole system is built from exactly three machine operations:
Golden operation
What the hardware does
add / subtract golden numbers
integer add / subtract (two lanes)
multiply golden numbers
integer multiply + add (the φ2 rule)
square root / scale
integer right-shift of an exponent
These are the three things every processor already does perfectly and exactly. No new physics, no exotic component — the golden structure is the arithmetic.
2. The Value World in hardware: a+bφ as two integer lanes
Store a,b. Then:
add: a,b+c,d=a+c, b+d
multiply: a,b⋅c,d=ac+bd, ad+bc+bd
The multiply is three integer multiplies and a few adds; the extra +bd in the second lane is the entire rule φ2=φ+1, made physical. Worked outputs, integer multiply only:
phi         stored as (0, 1)      meaning 0 + 1*phi phi * phi   = (1, 1)              (= 1 + phi ; the rule fired) 1/phi       = (-1, 1)            (= phi - 1, exact, free) phi * (1/phi) = (1, 0)           (= 1 exactly)  powers of phi  (Fibonacci pairs, integer multiply only):   phi^1 = (0, 1)     phi^5 = (3, 5)   phi^2 = (1, 1)     phi^6 = (5, 8)   phi^3 = (1, 2)     phi^7 = (8, 13)   phi^4 = (2, 3)     phi^8 = (13, 21)
Every power of φ is just two Fibonacci integers. The exponent barrier is crossed by integer arithmetic.
3. The Exponent World in hardware: the square root is a bit-shift
Store a number as a power φk by keeping the exponent. To allow half-steps (roots) as integers, store the doubled exponent K=2k, so K=2 means φ1 and K=1 means φ1/2=φ. Then:
multiply: φa⋅φb=φa+b  ⇒  K1+K2 integer add
square root: φk=φk/2  ⇒  K≫1 right bit-shift
reciprocal: 1/φk=φ−k  ⇒  −K negate
The square root — impossible in the value world — is one right-shift of the exponent:
multiply phi^2 * phi^3  -&gt;  add exponents K: 4 + 6 = 10  (= phi^5) sqrt(phi^4, K=4)        -&gt;  halve K:  4 &gt;&gt; 1 = 2   (= phi^1) sqrt(phi,   K=2)        -&gt;  halve K:  2 &gt;&gt; 1 = 1   (= sqrt(phi)) 1/phi (K=2)             -&gt;  negate:  -2  halving K in binary is literally K &gt;&gt; 1:   K=8  (1000) &gt;&gt; 1 = 4 (0100)  -&gt; one square root   K=4  (0100) &gt;&gt; 1 = 2 (0010)  -&gt; one square root   K=2  (0010) &gt;&gt; 1 = 1 (0001)  -&gt; one square root
Recursively, 2mφ=φ1/2m is m right-shifts. Roots are shifting the exponent right — the cheapest operation in binary.
4. Both worlds together: a holonomy loop that closes exactly
Holonomy is carrying an orientation around a loop and asking whether it returns. For the physics to be real, the loop must close exactly. We run the carrier’s order-6 element
g6=121,−1,−1,−1
as a quaternion whose four components are integer pairs a,b.
The one wrinkle — the 12. The carrier elements carry a factor of 12, which is not an integer. We handle it by scaling: store g6 doubled as the integer quaternion 1,−1,−1,−1 and track a running “divide by 2s” as an integer s. Each multiplication by g6 adds one to s; the division is a bit-shift performed only at readout. The datapath stays pure integer.
Raising g6 to successive powers with integer quaternion multiplication:
g6^1: R = ( 1,  -1,  -1,  -1 ) / 2^1 g6^2: R = (-2,  -2,  -2,  -2 ) / 2^2 g6^3: R = (-8,   0,   0,   0 ) / 2^3   = -I  EXACT g6^4: R = (-8,   8,   8,   8 ) / 2^4 g6^5: R = (16,  16,  16,  16 ) / 2^5 g6^6: R = (64,   0,   0,   0 ) / 2^6   = +I  EXACT
(each entry shown is the scalar a of its integer pair; here all b=0 because g6 carries no φ.)
At power 3, R=−8,0,0,0/23=−1,0,0,0=−I exactly — the fold. At power 6, R=64,0,0,0/26=1,0,0,0=+I exactly — the identity. The loop closes exactly, computed with pure integers, the halves tracked as a power-of-2 shift. No float. No drift.
5. Why this matters: exact physics for free
If the lattice were implemented in floating-point decimals, φ would be rounded and every holonomy loop would drift a little each step; the “closure” g66=+I would be +I only approximately, and the error would accumulate around long loops. Implemented in the golden ring — integer pairs for values, an integer exponent for scale/roots, a power-of-2 counter for the halves — every loop closes exactly, because integer arithmetic is exact. The property that makes the physics real (loops closing) is inherited directly from the property that makes the hardware simple (integer-only). They are the same fact.
6. The datapath, in one picture
Quantity
Stored as
Operations used
golden value a+bφ
two integers a,b
int add, int multiply
scale / power φk
one integer K=2k
int add, right-shift
carrier half-factor
one integer s (power of 2)
right-shift at readout
quaternion (a carrier node)
four integer pairs = 8 ints
the above, composed
A single carrier node is eight integers. One tick is integer quaternion multiplication. One holonomy loop is a product of ticks that returns to ±I exactly. The entire machine runs on integer add, integer multiply, and bit-shift — exact, drift-free, and native to hardware that already exists.
value=a,b ints; root=shift; loop closes=exact

<!-- part: word/fontTable.xml -->

&#9;
&#9;&#9;
&#9;&#9;
&#9;&#9;
&#9;&#9;
&#9;&#9;
&#9;
&#9;
&#9;&#9;
&#9;&#9;
&#9;&#9;
&#9;&#9;
&#9;&#9;
&#9;
&#9;
&#9;&#9;
&#9;&#9;
&#9;&#9;
&#9;&#9;
&#9;&#9;
&#9;
&#9;
&#9;&#9;
&#9;&#9;
&#9;&#9;
&#9;&#9;
&#9;&#9;
&#9;
&#9;
&#9;&#9;
&#9;&#9;
&#9;&#9;
&#9;&#9;
&#9;&#9;
&#9;
&#9;
&#9;&#9;
&#9;&#9;
&#9;&#9;
&#9;&#9;
&#9;&#9;
&#9;
&#9;
&#9;&#9;
&#9;&#9;
&#9;&#9;
&#9;&#9;
&#9;&#9;
&#9;

<!-- part: word/footnotes.xml -->

<!-- part: word/numbering.xml -->

<!-- part: word/settings.xml -->

<!-- part: word/styles.xml -->

      &gt;

<!-- part: word/theme/theme1.xml -->

<!-- part: word/webSettings.xml -->
