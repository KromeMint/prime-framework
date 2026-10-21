<!-- DERIVED SIDECAR. Not authoritative; the .docx is.
     source: history/Rosetta-17JUL-Archive/Compute Model/Architecture/Golden_Node_ALU_and_Tick.docx
     route:  zip
     regenerate: python3 tools/extract_sidecars.py -->

<!-- part: word/comments.xml -->

<!-- part: word/document.xml -->
 The Golden Node: ALU and Tick Propagation What one node’s arithmetic unit contains, and how a tick moves through it
A working note for discussion. This continues the Golden Arithmetic notes. It fixes, cold, exactly what hardware one node needs (the ALU) and shows how one tick propagates an orientation through it. All operation counts and state values were produced by exact integer computation.
1. What a node holds
A node’s state is one quaternion whose four components are golden pairs:
q=w, x, y, z,  each of w,x,y,z is a pair a,b=a+bφ
So a node is four golden pairs = eight integers, plus one small integer s that records the running power-of-two scale (from the carrier’s 12 factors). Nine integers total describe a node completely — no floats, no decimals.
2. The ALU: three integer primitives
Everything the node computes is built from three operations on golden pairs.
add: a,b+c,d=a+c, b+d  ⇒  2 integer adds
multiply: a,b⋅c,d=ac+bd, ad+bc+bd  ⇒  4 integer multiplies, 3 integer adds
scale / root: φk→φk/2  ⇒  1 right-shift
The four products in the multiply are ac, ad, bc, bd; the three sums are ac+bd, ad+bc, and the extra +bd that carries φ2=φ+1 into the second lane. There is no divider, no floating-point unit, and no square-root unit anywhere in the node. The square root is a shift; division by the half-factor is a shift.
3. The tick core: one quaternion multiply
A quaternion multiply is four terms per lane across four lanes: 16 golden-multiplies and 12 golden-adds. In integer operations:
16×4 mult+3 add + 12×2 add = 64 integer multiplies+72 integer adds
That block — 64 integer multipliers and 72 integer adders (or fewer, time-multiplexed) — is the entire node ALU. Nothing else is required to compute a quaternion product.
4. The real tick: C=g5 q g6
The framework’s tick is two-sided: left-multiply by the order-5 generator g5 and right-multiply by the order-6 generator g6. That is two quaternion multiplies per tick:
step A: t=g5⋅q  step B: q′=t⋅g6
one tick=2 qmul=128 integer multiplies+144 integer adds
The tick advances the orientation by 144∘ (the golden angle), reaches the fold at
C15=−I  and returns at  C30=+I.
A full cycle is 30 ticks.
5. Tick propagation, watched exactly
Applying the generator to a node repeatedly (integer arithmetic, scale tracked as a power of two). Each entry shows the scalar of its golden pair; here the imaginary parts stay 0 because the generator carries no φ:
start:  state = ( 1,  0,  0,  0 ) / 2^0     (= +I) tick 1: state = ( 1, -1, -1, -1 ) / 2^1 tick 2: state = (-2, -2, -2, -2 ) / 2^2 tick 3: state = (-8,  0,  0,  0 ) / 2^3     = -I   (the fold) tick 4: state = (-8,  8,  8,  8 ) / 2^4 tick 5: state = (16, 16, 16, 16 ) / 2^5 tick 6: state = (64,  0,  0,  0 ) / 2^6     = +I   (return)
At every step the state is exact integers over an exact power of two. At tick 3 it lands on −I exactly (the fold); at tick 6 on +I exactly (the return). The propagation never rounds and never drifts — the loop closes because integer arithmetic is exact.
6. Cost of a full cycle, and the parallelism
One node, one full 30-tick cycle:
30 ticks×2 qmul×64 mult+72 add=3,840 integer multiplies+4,320 integer adds.
All 120 nodes of a scale tick in parallel, so per scale per cycle:
120×30×2=7,200 quaternion multiplies=460,800 int-mult+518,400 int-add.
Because every node runs the same tick on its own eight integers, the scale is a single wide SIMD step: one instruction, 120 lanes.
7. Inter-node I/O: what crosses the wires
The tick needs only a node’s own state and its nearest neighbours’ current states — nearest-neighbour wiring only, no global fetch. A single inter-node message is one quaternion plus its scale:
8 integers (the quaternion)+1 integer (the scale)=9 integers.
Between scales, only the 12-node shared icosahedral seam crosses, so the inter-scale interface is 12×9=108 integers wide. Readout of a final value is one right-shift (divide by 2s) to remove the accumulated half-factor.
8. The node in one picture
Part
Size
Built from
node state
8 integers (4 golden pairs) + 1 scale int
—
golden multiply
4 int-mult + 3 int-add
the φ2 rule
tick core (1 qmul)
64 int-mult + 72 int-add
16 gmul + 12 gadd
one real tick (g5qg6)
128 int-mult + 144 int-add
2 qmul
full cycle (30 ticks)
3,840 mult + 4,320 add
exact, closes to +I
inter-node message
9 integers
nearest-neighbour only
inter-scale seam
108 integers
the 12-node icosahedron
root / half-factor
1 right-shift
no divider, no FPU, no sqrt unit
A node is nine integers and an ALU of integer multipliers and adders. A tick is two quaternion multiplies. A cycle is thirty ticks that return to +I exactly. The machine has no divider, no floating-point, and no square-root hardware — only integer multiply, integer add, and bit-shift.
node=9 ints; tick=2 qmul; cycle=30 ticks→+I exact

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
