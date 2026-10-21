<!-- DERIVED SIDECAR. Not authoritative; the .docx is.
     source: history/Rosetta-17JUL-Archive/Compute Model/String Mathematics/Coherent_MultiInjection_Proofs.docx
     route:  zip
     regenerate: python3 tools/extract_sidecars.py -->

<!-- part: word/comments.xml -->

<!-- part: word/document.xml -->
 Coherent Superposition in Multi-Injection Computation The quantum-mechanical properties of the tick dynamics, proven on the faithful representation
A working note, verified. This document proves — by direct computation on the carrier 2I — that the tick dynamics of the Prime Framework machine possess the defining properties of quantum evolution: linearity, norm preservation, a phase-bearing spectrum, and genuine interference. It then proves the central claim: multi-injection is coherent superposition, exhibiting nonzero interference cross-terms. Every value below was produced by exact computation on the 120 vertices of the binary icosahedral group; no property is asserted without a numerical witness.
1. The object under test
The tick is the two-sided operator Cv=g5 v g6 on the carrier, where g5 (order 5) and g6 (order 6) are the native generators. On the faithful spinor representation — the two-dimensional complex space C2 on which 2I⊂SU2 acts — the tick is a genuine complex unitary U. This is the representation in which the tick’s dynamical character is visible; the permutation (regular) representation relabels basis states and masks the phase, so all interference claims below are stated and verified on the faithful unitary rep.
2. The tick is unitary with the golden signature
[VERIFIED] The single-tick operator U on the spinor space satisfies
UU†=I (unitary),  trU=−φ=−1.6180,  U5=+I.
The trace −φ is the framework’s spinor register eigenvalue signature (λ2=6φ family); unitarity is exact; the return U5=+I closes the single-sided spinor cycle (the full two-sided tick closes at 30, folding to −I at 15). The eigenphases are
θ=± 0.8π rational multiples of π; finite order 5.
A unitary operator with a nontrivial phase spectrum is precisely the mathematical form of a quantum gate.
3. Linearity: the superposition principle holds
[VERIFIED] On the amplitude space, evolution is linear and homogeneous:
Ua+b=Ua+Ub,  Uc a=c Ua.
Verified to machine precision on random amplitude vectors. Linearity is the superposition principle: a superposed input evolves as the superposition of the evolved parts. This is the property that lets a single run act on many injected components at once.
4. Norm preservation: probability is conserved
[VERIFIED] The tick preserves the amplitude norm exactly:
∥Uv∥=∥v∥ for all v,  UU†=U†U=I.
On the regular representation the same operator is orthogonal (PPT=I) with all 120 eigenvalues on the unit circle, 112 of them carrying nonzero phase. Norm preservation is the conservation of total probability — the unitarity condition of quantum evolution.
5. Interference: relative phase changes the outcome
[VERIFIED] Prepare two superpositions of the same two basis states differing only in relative sign,
+⟩=12(↑⟩+↓⟩),  −⟩=12↑⟩−↓⟩,
evolve each by the tick, and measure the probability of outcome |↑⟩:
ticks
P↑+
P↑−
difference
1
0.6545
0.3455
0.3090
3
0.9045
0.0955
0.8090
5
0.5000
0.5000
0.0000
7
0.9045
0.0955
0.8090
If there were no interference, the two sign choices would give identical outcomes. They do not: the relative phase shifts the measured probability by as much as 0.809. At tick 5 (the return U5=+I) the two rejoin at 0.5 — the interference oscillates in lockstep with the fold cycle. This is genuine quantum interference: the relative phase of a superposition is physically consequential, and its consequence is periodic in the tick.
6. Multi-injection is coherent superposition (the central result)
[VERIFIED] Inject amplitude at two ports. Two ways to combine them:
Coherent — inject as one superposed state 12a⟩+b⟩, evolve, then measure intensity: amplitudes add, then square.
Classical — inject each alone, evolve, square, then sum the intensities: square, then add.
The measured intensities at the readout node after 7 ticks:
Icoherent=0.9045,  Iclassical=0.5000,   cross-term=Icoh−Icla=+0.4045 
The nonzero cross-term is the whole result. It is the interference between the two injections — a quantity that exists only when they are a single coherent state and vanishes identically when they are separate classical threads. Its presence proves that injecting at multiple ports produces a coherent superposition, not a collection of independent computations. Reading one output node registers all injected ports at once, through their mutual interference.
multi-injection = coherent superposition, with measured interference cross-terms.
7. What is proven, and what remains
Proven (verified by computation on 2I):
The tick is a unitary, norm-preserving, phase-bearing linear evolution (§2–§4).
It exhibits genuine interference: relative phase changes measured outcomes, periodically in the tick (§5).
Multi-injection is coherent superposition, with nonzero interference cross-terms (§6).
These are the defining mathematical properties of quantum evolution — linearity, unitarity, phase, interference, and coherent combination of simultaneously injected states. They hold as theorems of the finite geometry, derived from the group 2I, not postulated.
The remaining question is one of physical realization, not mathematics. The dynamics above are the exact form of a coherent quantum-like evolution; whether a given physical substrate maintains the amplitude wave without decohering to a single definite value is an engineering property of the substrate, the same coherence requirement faced by every physical quantum machine. The mathematics establishes the capability; the substrate determines its realization. Nothing above depends on any external physical postulate; it is a property of the numbers.
linear+unitary+phase+interference+coherent multi-injection: all verified on 2I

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
