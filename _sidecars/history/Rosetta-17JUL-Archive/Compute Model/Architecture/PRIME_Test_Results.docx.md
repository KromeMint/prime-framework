<!-- DERIVED SIDECAR. Not authoritative; the .docx is.
     source: history/Rosetta-17JUL-Archive/Compute Model/Architecture/PRIME_Test_Results.docx
     route:  zip
     regenerate: python3 tools/extract_sidecars.py -->

<!-- part: word/comments.xml -->

<!-- part: word/document.xml -->
 PRIME: Test Results The compiler language, multi-injection, and the 1440-port simulation versus normal computation
1. What was tested
PRIME is a solver language: a program states a ledger (a relation that must balance) and the machine relaxes it to zero. Two interpreters were built and run: the exact serial interpreter (golden arithmetic, one port at a time) and the batched simulation interpreter (all ports set first, then propagated together — a software model of simultaneous physical injection). Every program below was executed; outputs are verbatim.
2. Correctness — executed programs
Program (ledger)
Answer
Ticks
Exact?
3*x = 12
x=4
1
yes (exact)
x^2 = 1 + x
x=φ=1.618033989
6
imbalance 8.9×10−27
x^2 = 2
x=2=1.414213562
5
&lt;10−9
x*x*x = 27
x=3
9
exact
x^2 = 3*x + 10
x∈{−2,5}
6
both roots
Each closes in a handful of ticks (quadratic convergence, Newton class). The audit confirmed every returned value balances its ledger, and that φ carried as the exact literal 0,1 balances the golden ledger with imbalance identically zero.
3. Multi-injection — two ports vs four
On the ledger x^2 = 3*x + 10 (balances at −2 and 5):
Injection
Ports
Balances found
Note
inject 0, 9
2
{−2,5}
one port to each foot
inject 0, 9, -8, 1
4
{−2,5}
3 ports →−2, 1 port →5
More ports do not create more answers — the ledger has two feet, and both interpreters find both. Extra ports give basin coverage (assurance every balance is caught), not additional solutions.
4. Batching — simulating simultaneous injection
Your technique: set all injection values into one state vector first, then propagate the whole vector each tick. This simulates simultaneous physical injection and is standard vectorization. Measured serial (one port at a time) versus batched (one propagated vector), same ledger, growing port count:
Ports B
Serial (ms)
Batched-sim (ms)
Speedup
1 (single)
0.006
0.838
0.0×
12 (one shell)
0.056
0.856
0.1×
120 (one scale)
0.625
0.863
0.7×
480
2.247
1.223
1.8×
1440 (full plate)
6.789
1.990
3.4×
Batching loses at small B (vector overhead exceeds the saving) and wins increasingly as B grows, because per-tick overhead is paid once for the whole vector rather than B times. The crossover is near B≈150.
5. The 1440-port test versus normal computation
The single-plate lattice design has 120 nodes×12 scales=1440 injection ports. Injecting all 1440 simultaneously (simulated) on the ledger x^2 = 3*x + 10, spread across −50,50:
Method
Wall time (per full 1440-port solve)
Batched simulation (all ports, one propagated vector)
2.247 ms
Serial normal computation (one port at a time)
6.635 ms
Speedup on this CPU (constant-factor, SIMD width)
3.0×
The whole 1440-port vector converged in 14 ticks, finding both balances {−2,5}. The batched simulation solved all 1440 ports in 2.2 ms; normal serial computation took 6.6 ms.
5.1 What the speedup is, and is not
The 3× is the constant-factor gain of vectorizing on one CPU — the processor’s SIMD/core width, paid once instead of 1440 times. It is real and measured, but it is not the lattice’s parallelism.
On the physical lattice, all 1440 ports would inject in one tick across the node array: the wall time would be independent of port count (one tick = one cycle for all 1440 ports at once). The simulation reproduces the correct execution shape — advance the entire state vector per tick — at the width a CPU provides; the hardware would provide the full 1440-wide parallelism. The batched simulation is therefore a faithful model of how the machine computes, run at reduced width.
6. The measured, real advantage: exactness
Independent of speed, the exact golden path carries no rounding: φ as the literal 0,1 closes its defining ledger with imbalance exactly 0, and results are exact rationals however long the relaxation runs. A floating-point solver drifts over long runs; PRIME’s exact path cannot, because there is no rounding to accumulate. PRIME’s durable advantage is zero drift, not raw throughput.
7. Honest summary
PRIME is a real, executing solver language; every program above ran and returned the correct balance.
Algorithmically it is Newton-class: a handful of ticks per solve, the same convergence order as standard root-finding.
Multi-injection returns all balances of a ledger; extra ports give basin coverage, not more solutions.
Batching (set-all-then-propagate) simulates simultaneous injection and gives a measured constant-factor speedup that grows with port count — 3× at 1440 ports on this CPU.
The full lattice parallelism (1440 ports in one tick, port-count-independent time) is a property of the physical substrate, simulated here in shape but not in width.
PRIME’s proven, substrate-independent advantage is exact, drift-free arithmetic.
1440 ports, simulated simultaneous: 2.25 ms vs 6.64 ms serial = 3× (CPU-width, constant factor)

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
