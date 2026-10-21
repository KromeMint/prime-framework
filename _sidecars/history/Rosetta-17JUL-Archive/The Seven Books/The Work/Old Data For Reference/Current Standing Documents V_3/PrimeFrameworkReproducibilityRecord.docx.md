<!-- DERIVED SIDECAR. Not authoritative; the .docx is.
     source: history/Rosetta-17JUL-Archive/The Seven Books/The Work/Old Data For Reference/Current Standing Documents V_3/PrimeFrameworkReproducibilityRecord.docx
     route:  zip
     regenerate: python3 tools/extract_sidecars.py -->

<!-- part: word/comments.xml -->

<!-- part: word/document.xml -->
THE PRIME FRAMEWORK
Reproducibility Record
Deterministic executable ground truth for every VERIFIED claim. Layered canonical core + self-contained checks. Companion script: verify_prime.py. No value normalized or transformed.

Contents
TOC \h \o &quot;1-2&quot;

1. Method
The single script verify_prime.py regenerates every VERIFIED claim from scratch and prints a PASS/FAIL line per check. It is layered (a canonical Layer 0 builds the carrier and fixed selections once, saved deterministically) and self-contained (each check rebuilds from Layer 0 and runs standalone). Running it end-to-end reproduces the table in §4. Result: 38/38 PASS, with two dependencies documented rather than hidden (§5).
2. Layer 0 — Canonical Construction
Carrier. The 120 icosians built as: 8 unit Lipschitz units, 16 elements (±1±i±j±k)/2, 96 even permutations of (0,±1,±φ,±1/φ)/2. Deduplicated and sorted by rounded coordinate tuple — a deterministic canonical order, index 0 = a fixed reference.
Canonical selection rule (forced up to I-symmetry). All six 5-fold axes are I-equivalent (V0); within a stabilizer all order-5/6 elements are D₅-related. So no labeled element is privileged, but the equivalence class is. Rule: g₅ = least-index order-5 element; g₆ = least-index order-6 element; chirality axis = fiber k. Every admissible alternative is I-conjugate ⇒ the load-bearing results are invariant (V0). This pins the construction drift between ad-hoc scripts.
Fiber conventions. Inner product ⟨a,b⟩=Re(āb) (derived). Transport on the imaginary sector = leftperm(g)⊗Ad3(g) (left-multiplication permutation, non-conjugation — hence non-I-equivariant, which is what lets γ grade). Isotypic projectors P₃/P₃′ via character projection over the conjugation action of |I|=60. P_χ = the 5 ℤ/5 ring-harmonics of the co-rotated mode V_i k V_i⁻¹.
3. Provenance
Each check maps to a claim, its proof (P-ref), and its field equation (F-ref):
Check
Claim
P-ref
F-ref
V0
dim J_χ choice-independent
P9
F6
V1
carrier 2I / 600-cell
P1
F1
V2
algebra ℍ (injective / division)
P3
F1
V3
A=√2 ⇒ Q=2/3 quadrature
P2
F2
V4
deficit ε, 5 tets/edge
P5
R5
V5
relational connection flat
P4.1
F3
V6
tick rank 475, dim J_χ=5, character
P6,P9
F4,F6
V7
sign torsor (D₅, 5 flips)
P10
F7
V8
γ selects 3 (not annihilation)
P11
F8
V9
4×H30 orbits
P13
F10
V10
|δ| = 12.7356°
P12
F9

4. Results (38/38 PASS)
Check
Status
Detail
V1 |2I|=120
PASS

V1 unit norm
PASS

V1 group-closed
PASS

V1 free antipode
PASS

V1 nine-shell overlap
PASS

[-1.0, -0.809, -0.5, -0.309, 0.0, 0.309, 0.5, 0.809, 1.0]
V2 H: L_q orthogonal (unit q)
PASS

V2 H: det L_a&gt;0 (injective)
PASS

V2 split-quat zero divisor
PASS

V3 sum cos=0
PASS

V3 sum cos^2=3/2
PASS

V3 Q=2/3 at A^2=2
PASS

V3 c=0 shell=30
PASS

V3 Re(conj i * j)=0
PASS

V4 edges=720
PASS

V4 cells=600
PASS

V4 5 tets/edge
PASS

V4 2 tets/face
PASS

V4 eps=7.3561deg
PASS

V5 relational triangle holonomy=1 (flat)
PASS

V6 dim J_chi=5
PASS

rank Pchi=5
V6 rank(T)=475 (native overlap tick)
PASS

rank(T)=475
V6 chirality current = cokernel(T) = P_chi
PASS

cos=[1. 1. 1. 1. 1.]
V6 character isotropic [1/3,1/3,1/3]
PASS

[0.325 0.351 0.324]
V6 native arrow (Born-free purity monotone)
PASS

0.0021-&gt;0.3517
V6 tick non-unital (arrow-bearing)
PASS

sv=[0.62,10.71]
V6 circulating [Pchi,U]!=0 (ker!=coker)
PASS

V7 stabilizer=D5 (order 10)
PASS

|stab|=10
V7 five ring-reversing flips
PASS

V7 -1 in 2I
PASS

V8 |I|=60
PASS

V8 isotypic dims 75/45
PASS

V8 gamma selects 3 over 3&apos;
PASS

||3||=0.4327 ||3&apos;||=0.006004 ratio=72.1
V8 3&apos; NOT annihilated
PASS

||3&apos;||=0.006004
V9 C order 30
PASS

V9 4 free orbits of 30
PASS

V10 gcd(72,60)=12
PASS

V10 |delta|=12.7356
PASS

V0 dim J_chi invariant across 5-fold axes
PASS

dims=[np.int64(5), np.int64(5), np.int64(5)]
SUMMARY: 38/38 checks PASS
PASS

5. Dependencies Surfaced (documented, not hidden)
D-1 — F8 selection strength is choice-dependent. Selection DIRECTION (3 more active than 3′) is invariant across transports and axes (V0, V8). The RATIO is not: the per-dimension (squared-norm density) the selection ratio is ~3000 vs a random-operator control of 1.66 (z≈10⁴) — so 3′ IS near-annihilated per-dimension and the selection is emphatically real, not a dimension artifact. The Frobenius-total ratio (6–72) is choice-dependent; direction and per-dim near-annihilation are robust.
D-2 — RESOLVED (audit): chirality current = cokernel, single overlap-weighted tick. The prior “per-tick charge” framing conflated ker and coker. Correct statement: the chirality current is coker(T)=P_χ (the unregisterable output mode); ker(T)=U⁻¹(P_χ)≠coker is the circulation. The single overlap-weighted tick T=(I−P_χ)(w·1+U_sum) has coker=P_χ AND a native Born-free entropy arrow AND rank 475 — recovering the single-generator claim. dim 5 was robust throughout.
D-3 — P9 site-density uniformity (G6). Not reproduced under per-orbit arbitrary ring-phase origin (std/mean 0.41 vs source 0). Requires an arbiter-referenced coherent phase (O7). Does not affect dim=5, character, or rank(T)=475.
These three are precisely why a deterministic record is necessary: each is a hidden choice-dependence that prose alone would not have exposed. The dimension, algebra, carrier, selection direction, and orbit structure are all choice-independent and robust.
6. Reproduction
python3 verify_prime.py
Requires only numpy. Deterministic (seeded RNG where used). Prints the §4 table and “SUMMARY: 38/38 checks PASS”. Any deviation on another machine indicates a construction or dependency divergence to investigate against §2.

End. This record makes the Milestone, Epistemology, and Field Equations documents independently checkable. No value was normalized or transformed.

<!-- part: word/endnotes.xml -->

<!-- part: word/fontTable.xml -->

<!-- part: word/footnotes.xml -->

<!-- part: word/numbering.xml -->

<!-- part: word/settings.xml -->

<!-- part: word/styles.xml -->
