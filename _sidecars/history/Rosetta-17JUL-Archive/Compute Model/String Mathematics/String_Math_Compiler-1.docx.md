<!-- DERIVED SIDECAR. Not authoritative; the .docx is.
     source: history/Rosetta-17JUL-Archive/Compute Model/String Mathematics/String_Math_Compiler-1.docx
     route:  zip
     regenerate: python3 tools/extract_sidecars.py -->

<!-- part: word/comments.xml -->

<!-- part: word/document.xml -->
 The String-Math Compiler Computing as ledger relaxation: problem → imbalance → balance → answer
A working note for discussion. The lattice machine can evolve a state exactly (ticks, seam, holonomy). What was missing was the two ends: how a problem becomes an initial state, and how a final state becomes an answer. This note gives the first working shape of that compiler, built entirely from string math — the substring lineage, the comparative split, and the principle that zero is the balanced ledger. Every result was produced by exact computation.
1. The principle: computing is closing a ledger
In this framework 0 is not absence; it is the balanced ledger — the “=”. That reframes computation:
A problem is an imbalance: a relationship (a ledger) that does not yet sum to zero.
Computing is the system moving to balance the ledger.
The answer is the state at which the ledger reads zero.
Halt is “the books closed” — the equals sign satisfied.
This suits the machine’s own physics: the tick conserves the norm, and the fold C15=−I and return C30=+I are balance points. The lattice already seeks balance; the compiler simply states a problem as an opening imbalance and reads the answer when balance is reached.
2. The four steps
Encode → Relax → Halt → Decode
Encode. Write the problem as a ledger string — a string whose substring lineage does not yet close to zero. Relax. The substring lineage drives the relaxation; the comparative split’s sign axis says which way to move, its magnitude axis says how far. Halt. Stop when the ledger reads zero (the lineage closes / the balance is met). Decode. Read the answer from the balanced string.
The comparative split, which carries the sign on its own axis, is the steering signal: the sign of the ledger imbalance is the direction of the corrective move.
3. Example 1 — lineage balance (find the progression)
Problem: find the sequence whose first difference is constant (an arithmetic progression); balance is when the second difference is zero. Starting from a deliberately broken string and relaxing each interior point toward the average of its neighbours (the discrete balance flow):
start (imbalanced): [0, 1, 3, 4, 9]  iter 0: 2nd diff [1, -1, 4]       ledger = 6  iter 1: 2nd diff [-1/2, 5/2, -1/2] ledger = 7/2  iter 2: 2nd diff [5/4, -1/2, 5/4]  ledger = 3  iter 3: 2nd diff [-1/4, 5/4, -1/4] ledger = 7/4  iter 4: 2nd diff [5/8, -1/4, 5/8]  ledger = 3/2  iter 5: 2nd diff [-1/8, 5/8, -1/8] ledger = 7/8
The ledger (total second-difference imbalance) shrinks toward zero; the first differences converge to a constant. The substring lineage is the relaxation — no external solver is added; the difference structure itself drives the string to balance.
4. Example 2 — the golden ledger X​⋅​X=1+X
This is the equation of the framework, Y​⋅​Y←0→1+Y. Encode the ledger Lx=x2−1+x and relax, moving by the sign of L:
 iter 0: x = 1       ledger = -1       sign -  iter 1: x = 2       ledger =  1       sign +  iter 2: x = 3/2     ledger = -1/4     sign -  iter 3: x = 5/3     ledger =  1/9     sign +  iter 4: x = 8/5     ledger = -1/25    sign -  iter 5: x = 13/8    ledger =  1/64    sign +  iter 6: x = 21/13   ledger = -1/169   sign -  iter 7: x = 34/21   ledger =  1/441   sign +  iter 8: x = 55/34   ledger = -1/1156  sign -
The imbalance shrinks toward zero and the state converges on φ, walking the ratios of consecutive Fibonacci numbers. Note the sign alternates every step (−,+,−,+,…): the comparative-split sign axis oscillates the state inward toward balance. This alternation is the fold — lean out, come back — expressed as the compiler’s steering.
5. Example 3 — a linear ledger closes exactly
Problem: solve 3x=12. Ledger Lx=3x−12, corrective step x→x−L/3:
 iter 0: x = 0 -&gt; move to x = 4, ledger now 0  iter 1: x = 4 -&gt; LEDGER CLOSED. answer x = 4
A linear ledger closes in one exact step; the answer is read from the balanced state, with no rounding.
6. Two convergence regimes — an honest distinction
Rational (finite) answers close exactly. Linear and rational problems reach ledger =0 exactly in finite steps (Example 3).
Irrational answers approach along the golden spiral. The golden ledger (Example 2) converges toward φ but, in rational arithmetic, never lands exactly — because φ has no exact rational form. The imbalance shrinks by a factor approaching φ each step (the Fibonacci returns), the same never-quite-closing golden approach seen in the circle. For such answers there are two honest options:
halt at “ledger below tolerance” (a numerical answer), or
carry the answer in the golden ring Zφ, where φ=0,1 is exact — then the ledger closes exactly, because the answer is representable. The rational relaxation approaches; the golden-ring representation closes.
7. Summary
Compiler step
String-math realization
Encode
problem → ledger string (imbalance, lineage not closed)
Relax
substring lineage + comparative-split sign flow
Halt
ledger =0 (lineage closes / balance met)
Decode
read answer from the balanced string
Linear problems
close exactly in one step
Irrational answers
converge golden; exact in Zφ
The compiler is the machine’s own principle turned into a method: a problem is an open ledger, computing is the relaxation to balance, and the answer is the state where the books close. The steering is the comparative split’s sign; the dynamics are the substring lineage; the halt is 0, the balanced ledger.
problem=imbalance; compute=relax to balance; answer=ledger 0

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
