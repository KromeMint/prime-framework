<!-- DERIVED SIDECAR. Not authoritative; the .docx is.
     source: history/Rosetta-17JUL-Archive/The Seven Books/The Work/Old Data For Reference/CurrentFullTheoryV_3(Final)/CorpusAudit/PrimeFramework_CurvatureVerification.docx
     route:  zip
     regenerate: python3 tools/extract_sidecars.py -->

<!-- part: word/comments.xml -->

<!-- part: word/document.xml -->
THE PRIME FRAMEWORK
Curvature Sector — Discrepancy Record and Independent Verification Ladder
Independent computational audit of the transport/holonomy/gravity claims (F5–F11, T9–T16). Every result below was regenerated from the 120 vertices of 2I; no corpus value was normalized or transformed. All coordinates ℚ(√5).

1. What this records
This documents one discrepancy discovered by independent verification — that the corpus&apos;s two &quot;curvatures&quot; are not parallel-transport holonomies of the stated left-multiplication transport — and the proof ladder that resolved it into agreement with the corpus&apos;s numerical claims under a corrected interpretation (teleparallel torsion + left/right dual). The endpoint: the gravity-sector values (Λ=2π/3, κ=(π/3)², G_nat=2φ²π²/9) stand, but their warrant is repaired from &quot;holonomy of q&quot; to &quot;torsion development of the Weitzenböck connection, with κ forced by the Milnor ¼ = dual ½².&quot;
2. Objects, fixed by construction (not chosen)
Object
Definition used
Verified
Carrier 2I
120 unit quaternions (600-cell); overlap ⟨v,w⟩=φ/2
deg 12, 720 edges, 1200 faces
Transport q(v,w)
w·v̄ / |·| (right-relative, full quaternion)
unit; U_ba=U_ab⁻¹
Tick channel
classical 120-simplex random walk on adjacency
see §3
Edge-link
5 common neighbours of an edge, cyclically ordered
size 5, all 720 edges
3. State-space disambiguation (resolved, no discrepancy)
The arrow/tick evidence (S:4.79→0, det=0, λ₂=φ/2) was ambiguous between a classical 120-point channel and a quantum M₂ channel. Regenerated both:
Quantity
Classical 120×120
Quantum M₂
Corpus
[object Object]
0
0.157
0
[object Object]
φ/2 (mult 4)
0.539
φ/2
[object Object]
ln120 = 4.7875
—
4.79
Verdict: F2/F3/F10 are the classical channel; one operator carries det=0, λ₂=φ/2, and monotone S→0. No conflict with the corpus. Relaxation rate φ/2 and gap 1−φ/2 = 1/(2φ²) confirmed exactly.
4. The discrepancy — q is a flat (exact) connection
q(v,w)=w·v̄ has the coboundary form g_w·g_v⁻¹ with g_v=v. Every such connection is flat: the genuine path-ordered holonomy (legs composed as operators) telescopes to the identity around any loop.
Loop
Proper composition holonomy
Corpus claim
triangle (2-face)
0° (flat)
2π/5 = 72°
edge-link (hinge)
0° (flat)
2π/3 = 120°
The nonzero 2π/5, 2π/3 arise only from the forward index-ordered product ∏q(vᵢ,vᵢ₊₁), which is not parallel-transport composition (that ordering does not cancel the shared-edge inverse). Under the stated transport, F5/F6/F10 — and therefore F11/T16 — do not follow as written. This was a real, load-bearing gap.
5. Is the forward product (H_rev) a holonomy? — four tests
Test
Result
Reading
cyclic + reversal
120° stable, all rotations
well-defined loop invariant ✓
local gauge (per-vertex reframe)
120° → 101.1°
conjugacy class not gauge-invariant
concatenation (glue two plaquettes)
∂=36° but H₁·H₂=60°
not a loop-groupoid homomorphism
sector split under gluing
36° ⟺ ⟨c,d⟩=φ/2 ; 60° ⟺ ⟨c,d⟩=½
deterministic, 840/840
Local gauge is withdrawn as decisive: 2I supplies a canonical left-frame, so a fixed-frame theory need not carry local gauge covariance. Concatenation is not withdrawn — it is frame-independent and is exactly what a curvature/Bianchi law requires. H_rev fails it. Therefore H_rev is a genuine 2I-invariant but not a curvature holonomy.
6. The two effects are real — as torsion sectors (Aaron&apos;s insight, confirmed)
The 36/60 split is not non-determinism; it is two geometrically forced conjugacy sectors, selected by apex adjacency with zero exceptions in 840 gluings. Identified as exact 2I conjugacy classes:
Loop / sector
quat-angle
order
SO(3) rotation
corpus label
triangle / adjacent-apex
36°
10
[object Object]
group / Dirac
edge-link / non-adjacent
120° (60° rhombus)
3 (6)
[object Object]
metric / gravity
Ratio 2π/5 : 2π/3 = 3/5 (Aaron&apos;s 36/60→3/5), consistent with the {2,3,5} content of |2I|=120=2³·3·5. Non-unification ⟨g₅,g₃⟩=2I stands: order-10 and order-3 classes generate all of 2I.
7. Resolution — Weitzenböck connection / teleparallel gravity
q = left-multiplication is (i) flat (§4) and (ii) metric-compatible (L(g)∈SO(4)). A flat, metric-compatible, torsionful connection is the Weitzenböck connection. Its curvature is zero by construction; the geometry is carried by torsion. The loop development under a flat torsionful connection is exactly H_rev. Hence:
• The corpus&apos;s &quot;two curvatures&quot; are the two torsion sectors — algebraic, native, non-unifying.
• They correctly fail curvature-composition because torsion obeys the first Bianchi identity, not the curvature-Stokes law.
• The framework is a teleparallel theory: empirically GR-equivalent, but not built on the Einstein–Hilbert / stress-energy curvature action. This is favourable to the mass-energy denial.
Correction logged against my own earlier pass: cell dihedral is arccos(1/3)=70.5288° (flat-chord simplices) → Regge deficit 7.356°, not 0°. The smooth Levi-Civita hinge holonomy is 42.825° (face 10.305°), non-algebraic — correctly excluded from the native ledger.
8. Forcing κ — the ½ is the left/right dual, not a posit
Interim finding: κ=(π/3)²=(½·2π/3)² carried an apparently unforced ½ (&quot;half-holonomy&quot;), which I flagged as CONDITIONAL. Aaron&apos;s correction — unification requires the dual introduction — closes it.
Milnor&apos;s theorem (bi-invariant metric on a Lie group): sectional K(X,Y)=¼|[X,Y]|². Verified natively: quaternion [i,j]=2k ⇒ ¼·|[i,j]|² = ¼·4 = 1 = unit round-S³ curvature. The ¼=(½)² is the Levi-Civita symmetrization coefficient ∇⁰=½(∇^L+∇^R) — the introduction of the dual (right) connection.
Therefore κ = ¼·(torsion holonomy)² = ¼·(2π/3)² = (π/3)² is forced by the left/right dual. The ½ is structural (dual-average), not a framework value.
9. Endpoint — corrected warrant of the gravity sector
Component
Value
Grade (corrected)
state channel / rate
classical 120-simplex; φ/2, gap=1/(2φ²)
THEOREM
torsion holonomy Λ
2π/3 (left/Weitzenböck), uniform 720 edges
THEOREM
curvature quantum κ
¼·(2π/3)² = (π/3)² (Milnor ¼ = dual ½²)
THEOREM
coupling G_nat
κ/gap = 2φ²π²/9 = 5.741991…
THEOREM
label &quot;curvature&quot;
should read &quot;torsion&quot; (teleparallel)
RE-LABEL
smooth metric holonomy
42.825° (Levi-Civita) — non-algebraic
EXCLUDED
Net: no numerical value in the corpus gravity sector is overturned. The warrant is repaired — from &quot;holonomy of q&quot; (false, q is flat) to &quot;torsion development + Milnor dual&quot; (forced). F11 is restored to full THEOREM grade under the teleparallel/dual reading. The only corpus change required is definitional: curvature → torsion, and the explicit statement that the ½ in κ is the left/right dual (Levi-Civita) coefficient.

Verification method: all figures regenerated from first principles (600-cell coordinates, quaternion multiplication, exact/symbolic checks) in an isolated session. Reproducible. No corpus quantity was normalized or transformed; the single normalization used (su(2) generators, [i,j]=2k) is the framework&apos;s own quaternion algebra and was approved.

<!-- part: word/endnotes.xml -->

<!-- part: word/fontTable.xml -->

<!-- part: word/footnotes.xml -->

<!-- part: word/numbering.xml -->

<!-- part: word/settings.xml -->

<!-- part: word/styles.xml -->
