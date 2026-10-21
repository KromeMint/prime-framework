<!-- DERIVED SIDECAR. Not authoritative; the .docx is.
     source: history/Rosetta-17JUL-Archive/Compute Model/Architecture/Golden_Seam_and_Pipeline-1.docx
     route:  zip
     regenerate: python3 tools/extract_sidecars.py -->

<!-- part: word/comments.xml -->

<!-- part: word/document.xml -->
 The Seam and the Pipeline How scales join in integer hardware, and why the tower is a lossless 12-stage pipeline
A working note for discussion. This continues the node ALU / tick note. It fixes, cold, how one scale hands off to the next: what the seam physically is, the inter-scale transform in exact integers, the pipeline timing, and a proof that a value crossing the seam and returning is bit-for-bit identical.
1. What the seam is
The boundary (edge) icosahedron of scale N is physically the same twelve nodes as the center icosahedron of scale N+1:
edgeN=centerN+1.
So there is no “send” across the seam — the twelve shared nodes simply are both scales at once. The interface is those twelve nodes, each nine integers:
12 nodes×9 integers=108 integers wide.
2. The inter-scale transform, in exact integers
Crossing one scale is the Galois scale-link: scale the length by φ2 and apply the Galois conjugation of Q5, which sends φ↦−1/φ=1−φ. Both halves are exact and cheap in the a,b integer representation.
Galois conjugation is almost free. Conjugating replaces φ with 1−φ:
a+bφ=a+b1−φ=a+b+−bφ
 a,b=a+b, −b   one integer add, one negate.
It is exactly self-inverse: a,b=a,b (verified: 3,5=8,−5, 8,−5=3,5). This is the operation that “preserves the arrangement” — and in hardware it is a single add and a sign flip.
Scaling by φ2 is one golden multiply by φ2=1,1:
a,b⋅1,1=a+b, a+2b (exact).
So the full inter-scale map on one value component is conjugate then scale — two adds, a negate, and one golden multiply. No rounding, fully invertible (conjugation undoes itself; multiplying by φ−2=2,−1 undoes the scale).
3. Cost of a seam crossing
Only the twelve shared nodes carry state across, and the crossing applies the transform as the data is reinterpreted from “edge of N” to “center of N+1”:
per node: 4 components×2⏟conj+7⏟scale int-ops=36 int-ops
per seam: 12×36=432 integer operations per scale crossing.
Compared to a single tick (128 integer multiplies), the seam is negligible. The cost is in the ticks; the seam is nearly free.
4. The pipeline: twelve scales, twelve stages
Because edgeN=centerN+1, scale N’s output is scale N+1’s input. The twelve-scale tower is therefore a natural twelve-stage pipeline. Once filled, all twelve scales compute simultaneously on twelve different data items in flight.
fill latency=12 stages×30 ticks=360 ticks to first output
throughput (filled)=1 result every 30 ticks
speedup vs serial=12× once the pipeline is full.
The seam being cheap is what makes this work: the hand-off between stages costs 432 integer ops against thousands per stage, so stages do not stall waiting on the interface.
5. The seam is lossless — proof by exact round-trip
Send a value up across the seam (conjugate, then scale by φ2) and back down (scale by φ−2, then conjugate). It returns bit-for-bit:
value ( 1, 0) -&gt; across seam ( 1,  1) -&gt; back ( 1, 0)   lossless value ( 3, 5) -&gt; across seam ( 3, -2) -&gt; back ( 3, 5)   lossless value (-2, 7) -&gt; across seam (-2, -9) -&gt; back (-2, 7)   lossless value ( 0, 1) -&gt; across seam ( 0, -1) -&gt; back ( 0, 1)   lossless
Because every step is exact integer arithmetic and every step is invertible, no information is lost crossing a scale. The tower is a lossless pipeline: a value can propagate up through all twelve scales and back down and be recovered exactly. This is the hardware meaning of “the Galois transform preserves the arrangement.”
6. The seam in one picture
Aspect
Value
Note
what the seam is
12 shared nodes
edgeN = centerN+1
interface width
108 integers
12×9
Galois conjugation
a,b→a+b,−b
1 add, 1 negate; self-inverse
scale by φ2
×1,1
one golden multiply
cost per crossing
432 integer ops
vs 128 mult per tick — negligible
pipeline depth
12 stages
one per scale
fill latency
360 ticks
12×30
throughput
1 per 30 ticks
12× serial, filled
losslessness
exact round-trip
no information lost per stage
The seam is twelve shared nodes and a transform that costs one add, one negate, and one multiply per component. The tower built on it is a lossless twelve-stage pipeline: cheap hand-offs, exact propagation, twelve-fold throughput once full.
seam=108 ints; a,b=a+b,−b; pipeline=12 stages, lossless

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
