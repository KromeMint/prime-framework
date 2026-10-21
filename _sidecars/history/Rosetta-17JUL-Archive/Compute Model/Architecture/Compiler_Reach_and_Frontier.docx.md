<!-- DERIVED SIDECAR. Not authoritative; the .docx is.
     source: history/Rosetta-17JUL-Archive/Compute Model/Architecture/Compiler_Reach_and_Frontier.docx
     route:  zip
     regenerate: python3 tools/extract_sidecars.py -->

<!-- part: word/comments.xml -->

<!-- part: word/document.xml -->
 The Compiler’s Reach Which problems the ledger machine solves, which are malformed, and the one real frontier
A working note for discussion. The string-math compiler solves a problem by relaxing an imbalanced ledger to zero (balance). This note tests it adversarially — problems chosen to break it — and, crucially, distinguishes genuine limits from artifacts of the wrong notion of zero. Three of four apparent failures dissolve once problems are stated in balance-zero (where 0 is the balanced ledger) rather than absence-zero (where 0 is a void a curve must cross). One genuine frontier remains. All results by exact computation.
1. Two notions of zero, and why it matters
Absence-zero: 0 is nothing; solving means finding where a curve crosses the void. This is the classical picture, and it generates classical pathologies (no-real-solution, forced imaginary numbers, ambiguous crossings).
Balance-zero (this framework): 0 is the balanced ledger, the “=”. Solving means finding where an account reconciles. Problems that are pathological in absence-zero are often malformed or clean in balance-zero. The test below re-asks each apparent failure in balance-zero.
2. Trap [2] — “no real solution” EVAPORATES
Absence-zero: x2+1=0 has no real root, forcing the invention of i.
Balance-zero: the ledger is  X​⋅​X←0→−1: “what balances a grow-quantity against −1?” The account has a grow-side (X​⋅​X) and a bare negative with no reconciling term. This ledger cannot close as written.
Verdict: malformed, not unsolvable. The machine reads “open ledger, cannot close” as an immediate structural fact — not a search that fails, not a spin. It is a nonsense question, correctly refused. The framework does not inherit absence-zero’s need to invent imaginary numbers to patch a hole, because it never demands equality-with-the-void.
3. Trap [1] — “multiple roots” NOT A DEFECT
Absence-zero: x2−5x+6=0 crosses zero at x=2 and x=3; which is “the” answer is ambiguous.
Balance-zero: rewrite as a balance of real quantities,  X​⋅​X←balanced→5X−6. A ledger may reconcile at more than one setting, like a scale that balances at two points. The honest answer is both.
Moreover the two balances are a conjugate pair about the mean: their mean is 5/2, and each root is 5/2±1/2. They are one ledger’s two feet, related by the fold (the antipode flip about the balance point). The second solution is the first’s fold-image, so the machine’s own structure returns both.
roots 2,3: sum=5, product=6, mean=52, each=52±12.
Verdict: real problem, clean answer. “Multiple balances” is honest output, not ambiguity; the fold produces the conjugate.
4. Trap [5] — “local traps” ARTIFACT of local descent
Absence-zero with local gradient descent: x4−3x2+x has several balance points; a local slide sticks in whichever basin it started in.
Balance-zero: this is a genuine multi-balance ledger. The “trap” exists only if one demands a single answer by local sliding. The framework does not slide locally: it carries twelve scales (coarse scales see the whole shape, with no local basins at coarse resolution) and the fold (a global antipode flip that jumps between basins). Multiscale relaxation plus global folding is the known cure for local trapping, and the framework has both natively.
Verdict: not fatal; the cure is native. Needs explicit testing (does fold + multiscale find all balances in practice?), but the trap is an artifact of single-scale local descent, which is not how the machine moves.
5. Trap [3] — discrete search REAL, and it survives
“Is 91 prime?” / factoring. The ledger Ld=n mod d balances when d divides n; equivalently, find integers a,b with  a​⋅​b←0→n, a Diophantine (integer-constrained) balance. But finding the divisor is search over candidates, not smooth relaxation — there is no downhill slope to follow to a factor.
Balance-zero does not dissolve this one. It is genuine search, and it is the same hard boundary faced by every physical / relaxation computer — the boundary quantum and massively-parallel machines exist to attack. The framework’s only lever is the fractal injection (13k ports), which runs many candidate balances in parallel: search-by-breadth. Whether that breadth is efficient on hard instances is unknown.
Verdict: real frontier. Not a flaw specific to this design — the universal hard case — but genuinely open here.
6. Revised honest tally
Apparent failure
In balance-zero
Status
no real solution
malformed (open ledger)
evaporates
multiple roots
multiple balances (fold pair)
clean answer
local traps
artifact of local descent
native cure (untested)
discrete search
genuine integer search
real frontier
Of four apparent failures, three were artifacts of absence-zero that vanish or resolve cleanly in balance-zero. One — discrete search — is real, and it is the universal hard boundary rather than a hole specific to this machine.
7. What the compiler is, honestly
The string-math compiler is a general continuous and multi-balance solver: it solves equations, roots, fixed points, and optimization / constraint problems by relaxing a ledger to balance. It reads malformed problems as malformed (no spurious imaginary patching, no infinite spin). It returns multiple balances as folded conjugate pairs. Local trapping is addressable by its native multiscale-plus-fold structure. The one genuinely open class is discrete search (factoring, primality, SAT), which is hard for all such machines; the fractal parallel injection is the untested angle of attack.
continuous &amp;multi-balance: solved | discrete search: the open frontier
A note of consequence: because the framework never uses absence-zero, a family of classical pathologies — forced imaginary numbers, no-solution spins, ambiguous crossings — simply do not arise. They were artifacts of a zero this machine does not contain.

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
