#!/usr/bin/env python3
"""Generate the 21-22 OCT 26 verification-watch milestone as .docx on the Desktop."""
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT

OUT = "/home/huckleberry/Desktop/Icosian_Verification_Watch_Milestone_221030Z.docx"
d = Document()

for s in d.sections:
    s.left_margin = s.right_margin = Inches(0.8)
    s.top_margin = s.bottom_margin = Inches(0.7)
st = d.styles["Normal"]; st.font.name = "Calibri"; st.font.size = Pt(10.5)

def H(t, lvl=1):
    h = d.add_heading(t, level=lvl)
    for r in h.runs: r.font.color.rgb = RGBColor(0x1F, 0x38, 0x64)
    return h

def P(t, bold=False, italic=False, size=None, space_after=6):
    p = d.add_paragraph(); r = p.add_run(t)
    r.bold = bold; r.italic = italic
    if size: r.font.size = Pt(size)
    p.paragraph_format.space_after = Pt(space_after)
    return p

def B(t):
    p = d.add_paragraph(t, style="List Bullet")
    p.paragraph_format.space_after = Pt(3)
    return p

def CODE(lines):
    p = d.add_paragraph()
    r = p.add_run("\n".join(lines))
    r.font.name = "Consolas"; r.font.size = Pt(8.5)
    p.paragraph_format.space_before = Pt(4); p.paragraph_format.space_after = Pt(8)
    p.paragraph_format.left_indent = Inches(0.25)
    return p

def TBL(headers, rows, widths=None):
    t = d.add_table(rows=1, cols=len(headers)); t.style = "Light Grid Accent 1"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    hc = t.rows[0].cells
    for i, h in enumerate(headers):
        hc[i].text = ""
        r = hc[i].paragraphs[0].add_run(h); r.bold = True; r.font.size = Pt(9)
    for row in rows:
        cs = t.add_row().cells
        for i, v in enumerate(row):
            cs[i].text = ""
            r = cs[i].paragraphs[0].add_run(str(v)); r.font.size = Pt(9)
    if widths:
        for row in t.rows:
            for i, w in enumerate(widths): row.cells[i].width = Inches(w)
    d.add_paragraph().paragraph_format.space_after = Pt(2)
    return t

# ───────────────────────────── title ──────────────────────────────────────────
ti = d.add_heading("Verification Watch — What Was Tested, Verified and Compared", level=0)
for r in ti.runs: r.font.color.rgb = RGBColor(0x1F, 0x38, 0x64)
P("Icosian Lattice Computer / IAM · Prime Framework · 21–22 OCT 2026 (211800Z–221030Z)",
  italic=True, size=11)
P("Prepared by HAILO. Every figure below was produced this watch on this machine, or is "
  "explicitly marked NOT MEASURED. Where a result contradicts something previously written "
  "down — including something written down by me — the correction is stated rather than "
  "quietly applied.", size=10)

H("0. Executive summary", 1)
P("Eleven items were tested. Three were confirmations of existing claims by independent "
  "re-derivation, two were cross-checks of a collaborator's parallel work, three were "
  "corrections to our own records, and three were new measurements that change how a "
  "central claim should be stated.", space_after=8)
P("The single most consequential finding:", bold=True, space_after=2)
P("The reported per-solve scaling exponent for second-order training is a property of "
  "float64 arithmetic, not of the model. In exact arithmetic the correct statement is a "
  "theorem — conjugate gradient terminates in at most n steps with residual exactly zero, "
  "independent of condition number — which is stronger than the empirical curve it replaces. "
  "This was already reported on the machine's own arithmetic in IAM_Optimization_On_RTL "
  "(21 SEP); this watch confirms it on the real Gauss-Newton systems and identifies that the "
  "LLM-training document currently leads with the weaker float figure.", space_after=8)
P("The second: the objection that “balance = halt has nothing to halt on” for a realistic "
  "objective is false. It was a halting-predicate error, and the fix is one line.", bold=True)

# ───────────────────────────── 1 ──────────────────────────────────────────────
H("1. Record and provenance — closed", 1)
TBL(["Item", "Result", "Status"],
    [["Physics corpus had no remote",
      "github.com/KromeMint/prime-framework created PRIVATE and pushed. 1,201 tracked files, "
      "444 .docx + 444 derived text sidecars, 31.40 MiB packed. Restore-tested: clone to RAM, "
      "fsck clean, Proof Ladder byte-identical. 1,200 remote blobs = 1,200 local.", "CLOSED"],
     ["Live corpus had silently lost files",
      "Corpus To Be Consolidated/ held 8 files; two external archives held 11, byte-identical "
      "to each other. The live directory contained NO Proof Ladder. Live unnumbered "
      "FieldEquations.docx differs by hash from archived “2 - ” version — a different version, "
      "not a rename. All three recovered under history/; live set left exactly as found.",
      "RECOVERED"],
     ["27 compiler files untracked since 19–20 SEP",
      "Committed and pushed (7444825), CI reproduce green in 4m05s. Included "
      "nested_carrier_test.py — the authority for the 11,160-cell result — which a fresh clone "
      "did not contain.", "CLOSED"],
     ["Provenance five weeks stale",
      "Re-stamped 212358Z. Three manifests (icosian repo-scoped 631 files; prime-framework "
      "repo-scoped 1,201; Desktop disk-scoped 823), both authorities each, signer confirmed by "
      "policy OID, negative control fired on all three. Closes a gap of 1,305 unstamped files.",
      "CLOSED"],
     ["ZCU102 cannot be built for",
      "Part is xczu9eg-ffvb1156-2-e (verified from local board.xml, revs 3.3/3.4 present). "
      "Vivado devint holds only xck24/xck26/xczu3eg/xczu5ev; whole-tree search returns 7 "
      "xczu9eg files, all BSDL/pinout/PS-template. Positive control: xck26 has 11 files "
      "including frameData. Vivado can open a ZCU102 project and cannot place-and-route it.",
      "OPEN — fix before the board lands"]],
    [1.6, 4.4, 1.3])

# ───────────────────────────── 2 ──────────────────────────────────────────────
H("2. Corrections to our own records", 1)

P("2.1  R32 mass bridge — the verifier passed a negative control it should have failed",
  bold=True, space_after=3)
P("The 03 SEP verifier re-ran clean and every expected value landed. It was then fed a "
  "mathematically WRONG Galois pairing (+φ/2 ↔ −φ/2) and still printed "
  "“class-for-class flip: True”. Three defects: the pairing was hardcoded rather than derived "
  "(although the file already contained a correct sigma()); tapval() took max() of a "
  "distribution in which both positive classes tap 0 and both negative tap 5, so the condition "
  "only required the pairing be sign-reversing — any such bijection passes; and one line was "
  "dead code saved only by an “if False”.")
P("R32 itself is not impeached. σ(φ/2) = (1−√5)/4 = −1/(2φ) is correct and the tap tables are "
  "as recorded. What was weak was the proof of one link, and the ledger's wording carried the "
  "overclaim. Fixed in R32_massbridge_verify_HAILO_v2.py: the pairing is derived from σ on real "
  "coordinates and asserted, full tap sets replace max(), and the negative control now fires. "
  "The original is kept unchanged as the dated record.", space_after=8)

P("2.2  The boost-sector verifier had been lost", bold=True, space_after=3)
P("Its ledger cited scripts in /tmp, which does not survive a reboot. R32's script survived "
  "because it sat beside its ledger; this one did not, and the frontier's originating "
  "collaborator is also gone. Rebuilt from the ledger's own values as "
  "BOOST_SECTOR_verify_HAILO_v1.py — every value reproduced:")
CODE(["eta = ln(phi);  cosh(eta) = sqrt5/2;  cosh(2 eta) = 3/2",
      "beta spectrum {0, 1/sqrt5, sqrt5/3, 2/sqrt5}",
      "2 sinh(7 eta) = L_7 = 29   confirmed twice: closed form AND an independent",
      "                            Lucas recurrence",
      "braid = SR-CM verified as an IDENTITY, not a fit:",
      "    max |B' - SR-CM| = 1.665e-16",
      "negative control fires: odd-hop |B-B'| = 0.509, even-hop = 0.000e+00"])
P("Standing rule adopted: a reproduction script lives beside the ledger it proves, never in "
  "/tmp. The φ⁻ⁿ vs ψⁿ fork remains OPEN and nothing here touches it.", space_after=8)

P("2.3  The co-resident audit's stated reason for the 8 divergent nodes is incomplete",
  bold=True, space_after=3)
P("AUDIT_README attributes the 112/120 raw-limb divergence to Galois-fixedness / absence of a "
  "φ-part. Measured from the codebook: b = 0 holds for TWENTY-FOUR vertices, not 8 — the 24 "
  "Hurwitz units stored at scale 2, splitting as 8 permutations of (±2,0,0,0) = Q8 and 16 of "
  "(±1,±1,±1,±1). So b = 0 is necessary, not sufficient. The discriminator is the dyadic "
  "normalize: gcd(limbs) = 2 predicts the divergent set exactly, 8 of 8, with 112 at gcd 1 and "
  "zero divergent.")
P("This makes the claim harder to attack, not weaker — it becomes a fully mechanical "
  "representation detail rather than an appeal to the Galois seam. CROSS 1024/1024 and the "
  "120/120 direction match are untouched. One sentence to fix, in the package built for "
  "outside scrutiny.", space_after=8)

P("2.4  Two flags I had been carrying against our own documents were wrong — retracted",
  bold=True, space_after=3)
B("“IAM_Expanding_Memory_Explainer loses the reach/capacity distinction” — FALSE. §0 says "
  "“addressable memory” (reach, correctly named) and §1 states the distinction head-on. The "
  "line I had grepped sits in §2 Layer 3 and is about nested running engines, not data capacity.")
B("“The E8 claim is a one-line reviewer kill” — FALSE. IAM_Hard_Math_Gauntlet already states "
  "CVP is NP-hard for general lattices and credits Conway–Sloane; e8_lattice_decode.py credits "
  "them in its header.")
B("Surviving item: “C¹⁵ = σ” in IAM_1 §4 and IAM_2 §2 (17 SEP) is loose. Computed this watch: "
  "the fold is fixed-point-free on all 120, σ fixes 24 and ejects 96, and σ(q) = −q for 0 of "
  "120 nodes. The 21 SEP documents already state it correctly (“the fold (−1 = C¹⁵ = "
  "antipode)”), so this is a superseded wording, not a live error.")

# ───────────────────────────── 3 ──────────────────────────────────────────────
H("3. Collaborator cross-check — SPINE (2026-10-19) and Q001B", 1)
P("Both checked cold from the 120 icosians, with no appeal to the collaborator's scripts.",
  italic=True, space_after=6)

P("3.1  SPINE structural claims — 10 AGREE, 0 DISAGREE", bold=True, space_after=3)
TBL(["Claim (as stated in SPINE)", "Result"],
    [["2I is a finite 120-element subgroup of SU(2); closed, all unit", "AGREE"],
     ["600-cell (120) and the 240-root E8 system are DISTINCT", "AGREE"],
     ["Icosahedral kissing-twelve: 12-regular, 720 edges, nn-overlap = φ/2", "AGREE"],
     ["C = L_a R_b, orders 5 and 6, order 30, C¹⁵ = −I", "AGREE"],
     ["T(u,s) = (s, φs − u): 1,440 histories, unique successors", "AGREE"],
     ["144 ten-cycles exactly; T⁵ = antipode; T¹⁰ = identity", "AGREE"],
     ["All 480 order-30 L_a R_b maps commute with T", "AGREE — 480 of 480"],
     ["Galois masses on the matter lattice (1,3,3',5) = 12, 4, 4, 0", "AGREE"]],
    [5.2, 2.1])
P("The strongest is the commutation census. Enumerating every order-30 L_a R_b from the 24 "
  "order-5 and 20 order-6 elements gives exactly 480, and every one commutes with his transit "
  "map. Our compute side already had “480 valid ticks” from the equitable-partition work; he "
  "has the same 480 as the commutant of a map we were not using — two independent routes to "
  "the same number. The mass shells independently confirm the R26 values re-verified in §2.1.",
  space_after=8)

P("3.2  Q001B shared-head coupling — all four parts confirmed", bold=True, space_after=3)
P("Candidate law ΔL = −(λ/2) Σ_s Σ_{h∈★(s)} ‖Ψ_h − Φ̄_s‖², coupling the 12 histories sharing "
  "each current head.")
TBL(["Claim", "Measured"],
    [["120 heads, exactly 12 histories each", "CONFIRMED"],
     ["Cycle-coupling graph is connected — 1 component",
      "CONFIRMED — 3,672 edges, uniform degree 51, ZERO bridges of 3,672"],
     ["Flat zero modes collapse 4,320 → 30 per register",
      "CONFIRMED and derived — coupling form restricted to the cycle-constant subspace is "
      "144×144 with dim ker = 1, next eigenvalue 6.667, kernel projecting onto all-ones at "
      "1.000000000000; 1 × 30 internal = 30"],
     ["Per-cycle charges break; total survives",
      "CONFIRMED as a count: 144 → 1 independent conserved cycle-charge"]],
    [2.6, 4.7])
P("Two points that strengthen his own result: “1 component” undersells it — the connectivity is "
  "degree-51 uniform with no single load-bearing edge; and the collapse is stiff, not marginal, "
  "with a spectral gap of 6.667 rather than a near-zero lift. (B) and (C) are the same claim: "
  "the kernel collapses to 1 if and only if the cycle↔head incidence is connected.", space_after=6)
P("The one objection, as invited: connectivity does not single out the head. The tail-coupling "
  "graph (histories sharing their tail u) has identically 3,672 edges and 1 component. The "
  "head remains the right junction on the stated physical grounds — same frame, same gauge "
  "factor, no link transport, EM-gauge invariant, no new field source — but it is not forced by "
  "the connectivity result, and a referee who checks will find the tail connects too.",
  space_after=6)
P("Adopt from his document: the C2.1 caveat “Not current wave frequency: native massless band "
  "has nonzero wave frequency; uniform zero-frequency mode has native mass 12.” Our R32 ledger "
  "says only that the map to physical mass stays a comparison — a general caution. He has the "
  "specific counterexample that kills the identification. His version is the one to carry.",
  space_after=8)

# ───────────────────────────── 4 ──────────────────────────────────────────────
H("4. Second-order training — reproduction, then reframing", 1)

P("4.1  The published MLP scaling table reproduces independently", bold=True, space_after=3)
P("Re-implemented from the method, not re-run from the script. Against "
  "IAM_LLM_Training_Explainer §4.6:")
TBL(["P", "published CG/solve", "measured", "published CG/P", "measured"],
    [["13", "14.3", "14.3", "1.10", "1.103"],
     ["25", "18.7", "18.6", "0.75", "0.743"],
     ["49", "24.4", "24.2", "0.50", "0.495"],
     ["97", "31.8", "31.9", "0.33", "0.328"],
     ["193", "34.1", "34.0", "0.18", "0.176"],
     ["385", "44.2", "44.0", "0.11", "0.114"],
     ["769", "57.7", "57.4", "0.07", "0.075"]],
    [0.7, 1.7, 1.3, 1.6, 1.3])
P("Fitted exponent 0.326 against the published ~0.34, R² = 0.987 over 7 points. The headline "
  "scaling table in the disclosure package is reproducible by a third party.", space_after=8)

P("4.2  The Gauss-Newton Hessian stays thin on attention", bold=True, space_after=3)
P("Measured directly from the spectrum of G = JᵀJ/m at θ₀ — no optimizer involved, therefore "
  "no dependence on tuning:")
CODE(["model     P    eff-rank   eff/P",
      "MLP      25      1.9      0.077",
      "MLP     385      2.1      0.005      <- flat rank, eff/P falls",
      "ATTN     60      2.8      0.047",
      "ATTN    400      7.8      0.020      <- rank grows ~P^0.54, eff/P STILL falls"])
P("The low-effective-rank condition the mechanism depends on is present on attention as well "
  "as on MLPs. Attention's effective rank grows roughly P^0.54 against the MLP's flat ~2, which "
  "predicts an exponent near 0.5 — in family with the deep-MLP 0.67 and nowhere near linear.",
  space_after=8)

P("4.3  The float64 sweep disagreed with that prediction — and the float64 sweep is the "
  "artifact", bold=True, space_after=3)
CODE(["MLP       (float64):  CG/solve ~ P^0.326   R2=0.987   7 points",
      "ATTENTION (float64):  CG/solve ~ P^1.424   R2=0.955   3 points",
      "  attention convergence: 3/3 -> 2/3 -> 1/3 -> 0/3 seeds by P=228"])
P("A thin Hessian with a rising iteration count is the signature of arithmetic failure, not of "
  "the problem. Conjugate gradient has a finite-termination theorem — in exact arithmetic it "
  "terminates in at most n steps with residual exactly zero, for any condition number. In "
  "floating point the theorem fails: rounding destroys conjugacy of the search directions and "
  "the iteration count becomes condition-number dependent.", space_after=6)
P("Tested on synthetic SPD systems and then on the real Gauss-Newton systems of both models:",
  space_after=3)
TBL(["system", "λ", "cond(G)", "float64 iters", "EXACT iters", "exact residual"],
    [["MLP P=13", "1e-03", "1.98e+03", "8", "13", "EXACTLY 0"],
     ["MLP P=13", "1e-06", "1.98e+06", "12", "13", "EXACTLY 0"],
     ["MLP P=13", "1e-09", "1.98e+09", "19", "13", "EXACTLY 0"],
     ["MLP P=25", "1e-03", "4.09e+03", "9", "25", "EXACTLY 0"],
     ["MLP P=25", "1e-06", "4.09e+06", "15", "25", "EXACTLY 0"],
     ["MLP P=25", "1e-09", "4.09e+09", "30", "25", "EXACTLY 0"],
     ["ATTN P=28", "1e-03", "8.06e+02", "7", "28", "EXACTLY 0"],
     ["ATTN P=28", "1e-06", "8.05e+05", "15", "28", "EXACTLY 0"],
     ["ATTN P=28", "1e-09", "8.05e+08", "23", "28", "EXACTLY 0"],
     ["synthetic n=12", "—", "1e+02", "15", "12", "EXACTLY 0"],
     ["synthetic n=12", "—", "1e+06", "35", "12", "EXACTLY 0"],
     ["synthetic n=12", "—", "1e+10", "96", "12", "EXACTLY 0"]],
    [1.5, 0.8, 1.1, 1.3, 1.1, 1.3])
P("Float iteration count grows with conditioning and exceeds n (30 iterations for a 25-"
  "dimensional system at λ = 1e-9, reaching 1e-14 rather than zero). Exact arithmetic "
  "terminates at exactly n with residual identically zero at every condition number.",
  space_after=6)
P("Consequence for how the claim should be stated.", bold=True, space_after=2)
P("P^0.326 and P^1.424 are both measurements of float64 degradation — milder on the MLP, "
  "severe on attention. The exponent does not exist in the machine's arithmetic. The correct "
  "statement is not a regression but a guarantee: CG terminates in ≤ n steps with residual "
  "exactly zero, independent of condition number. IAM_Optimization_On_RTL already reports this "
  "(fixed-point 4/5/18 at κ = 1e2/1e3/1e4 versus golden-exact exactly 2 at every κ); "
  "IAM_LLM_Training_Explainer §4.6 currently leads with the float curve instead. "
  "Recommendation: lead with the theorem and the κ-independence table, and demote P^0.34 to a "
  "labelled float64 baseline. The GPU's difficulty is not that second-order is expensive — it "
  "is that second-order in floating point is condition-number dependent. Removing that "
  "dependence is a structural advantage, not a measured slope.", space_after=6)
P("Honest cost caveat: exact rational arithmetic pays coefficient growth — the largest "
  "numerator reached 12,850 bits at P = 25. ℤ[φ] with the dyadic normalize bounds this, which "
  "is what golden_opt.sv and cg_native.sv exist to demonstrate; the Fraction stand-in used here "
  "does not model it. This watch proves the ITERATION claim, not the per-iteration cost.",
  italic=True, space_after=8)

# ───────────────────────────── 5 ──────────────────────────────────────────────
H("5. The halting predicate — a standing objection removed", 1)
P("The objection: on a realistic objective the loss has an irreducible floor, so "
  "“balance = halt” has nothing to halt on. Tested on a reversible group-action net (every "
  "layer an orthogonal action, adjoint = inverse layer, zero stored activations) against a "
  "target with additive noise, halting on loss versus on gradient norm:")
TBL(["noise", "halt predicate", "GN steps", "final loss", "final |grad|"],
    [["0.0", "loss", "7", "3.34e-11", "2.18e-06"],
     ["0.0", "balance", "8", "2.26e-17", "8.15e-10"],
     ["0.01", "loss", "NO HALT (400)", "4.05e-05", "1.63e-11"],
     ["0.01", "balance", "9", "4.05e-05", "1.63e-11"],
     ["0.05", "loss", "NO HALT (400)", "1.01e-03", "6.25e-13"],
     ["0.05", "balance", "9", "1.01e-03", "4.85e-10"]],
    [0.9, 1.5, 1.5, 1.4, 1.4])
P("At non-zero noise the loss predicate runs all 400 steps while the gradient sits at 1.6e-11 "
  "— the solve had fully converged and was spinning because the test watched the wrong "
  "quantity. The balance predicate halts the same state in 9 steps. The objection was a "
  "predicate error, not an architectural one, and the fix is one line. The gradient does reach "
  "zero on a non-realizable objective; only the loss has a floor.", space_after=8)
P("5.1  Step-collapse survives on the reversible net with a non-realizable target",
  bold=True, space_after=3)
TBL(["P", "GN steps", "CG/solve", "CG/P", "SGD steps", "SGD/GN ratio"],
    [["8", "7.7", "5.2", "0.652", "623", "81×"],
     ["16", "8.3", "5.3", "0.329", "284", "34×"],
     ["24", "8.0", "13.1", "0.547", "26,445", "3,306×"],
     ["48", "9.0", "12.4", "0.259", "1,191", "132×"],
     ["64", "10.7", "24.5", "0.383", "10,069", "944×"]],
    [0.7, 1.2, 1.2, 1.0, 1.3, 1.5])
P("Gauss-Newton converges in 7.7–10.7 steps while P grows eightfold — essentially independent "
  "of parameter count — with CG/P falling and SGD requiring one to three orders of magnitude "
  "more steps. Validity for this model was asserted, not assumed: adjoint identity to 4e-16, "
  "gradient match 1.6e-10, stored activations exactly 0, and a sign-flipped adjoint rejected. "
  "The SGD column is instance-noisy and should be read as an order of magnitude, not a ratio.",
  space_after=8)

# ───────────────────────────── 6 ──────────────────────────────────────────────
H("6. The forward/inverse plate weld — solved", 1)
P("Standing open problem. All-forward welds closed; every forward/inverse mix failed, with the "
  "root cause isolated as “C and C⁻¹ vacate different service-fibre targets, overlap 0 of 12”. "
  "Every combiner hypothesis tested had been rejected: constant left or right group multiply, "
  "the antipode, and σ (which leaves the carrier). A note had suggested the fold's own seam, Q8, "
  "on the grounds that Q8 is 8/8 σ-fixed while the H6 service fibres are only 4/12.",
  space_after=6)
P("The criterion, derived rather than searched.", bold=True, space_after=2)
P("Under the weld rule in plate_weld_experiments.py, a seam node routes to the next plate using "
  "that plate's own map. For the whole permutation to be a bijection, arrivals into each plate "
  "must total 120. With plate p−1 running C⁻¹ and plate p running C, plate p receives C⁻¹[S] "
  "from behind and retains C[complement of S], so bijectivity requires C[S] = C⁻¹[S] as sets. "
  "Applying C⁻¹ to both sides gives S = C⁻²[S]:")
CODE(["    THE WELD CLOSES IF AND ONLY IF THE SEAM IS INVARIANT UNDER C-SQUARED",
      "",
      "ord(C) = 30, four 30-cycles;  squaring splits each into two 15-cycles",
      "  => C^2 has order 15 and exactly 8 orbits of 15 nodes",
      "  => those 8 orbits and their unions are the ONLY valid seams"])
TBL(["seam", "|S|", "C²-inv", "all-F 6p", "3F+3I", "F/I alt 6p", "36F+36I"],
    [["FIB1 (H6 service)", "6", "False", "OK", "12c/12u", "36c/36u", "12c/12u"],
     ["FIB1 | FIB2", "12", "False", "OK", "24c/24u", "72c/72u", "24c/24u"],
     ["Q8 (fold seam)", "8", "False", "OK", "16c/16u", "48c/48u", "16c/16u"],
     ["any C² orbit", "15", "True", "OK", "OK", "OK", "OK"],
     ["two C² orbits", "30", "True", "OK", "OK", "OK", "OK"]],
    [1.7, 0.5, 0.8, 0.9, 1.0, 1.1, 1.0])
P("The 72-plate 36F+36I configuration goes from 864 collisions and 864 unreached nodes to zero. "
  "Controls: 400 random seams, the criterion mispredicted closure 0 times; and 0 of 200 random "
  "15-node seams are C²-invariant, so the condition is restrictive rather than vacuous.",
  space_after=6)
P("It also explains the original diagnosis exactly: “C and C⁻¹ vacate different service-fibre "
  "targets” is the same statement as “the H6 service fibres are not C²-invariant”. The fibres "
  "are 6 and 12 nodes and neither is a union of 15s.", space_after=6)
P("Correction to the Q8 lead.", bold=True, space_after=2)
P("The σ-fixed observation identified the right object for the FOLD and the wrong one for the "
  "WELD. |Q8| = 8 cannot be a union of 15-orbits, and Q8 fails in practice (16c/16u at 3F+3I, "
  "48c/48u alternating). A property that selects the correct object for one operator does not "
  "transfer to another operator — which is the same discipline the collaborator states as a "
  "principle in SPINE line 17.", space_after=6)
P("Cost and bounds.", bold=True, space_after=2)
B("Seam width goes from 6 to 15 nodes — 2.5× the cross-plate channel, or 1.25× against the "
  "12-node two-fibre variant already in use. Whether that routes on fabric is UNMEASURED and is "
  "the next step.")
B("This closes BIJECTIVITY, which is what “the weld does not close” meant. It does not establish "
  "the resulting dynamics' order, loop structure, or whether forward and inverse halves remain "
  "coherent.")
B("The derivation is specific to that weld rule. A different routing rule yields a different "
  "criterion.")

# ───────────────────────────── 7 ──────────────────────────────────────────────
H("7. What this watch did NOT establish", 1)
B("Wall-clock on fabric. Everything in §4 and §5 is step counts and per-solve iteration counts "
  "in an exact or float model. No Gauss-Newton step has been timed on silicon. The RTL "
  "engines in IAM_Optimization_On_RTL are Verilator bit-for-bit and not Vivado-synthesised.")
B("Scale. The largest system measured is P ≈ 770 (MLP) and P ≈ 400 (attention) — many orders "
  "of magnitude short of a production model. Sub-linearity at P = 770 is not sub-linearity at "
  "P = 10¹⁰.")
B("Per-iteration cost in ℤ[φ]. The iteration claim is proved; the coefficient-growth cost is "
  "bounded on the machine by the dyadic normalize but was not measured here.")
B("The attention exponent in exact arithmetic. The float figure is now known to be an artifact; "
  "the exact-arithmetic attention sweep has not been run to completion.")
B("φ⁻ⁿ versus ψⁿ. The boost-sector fork is reproduced and still open — decidable from "
  "R22/R25/R28 (spinor versus vector boost), and not by the mass-law analogy.")
B("Routing cost of the 15-node weld seam (§6). Bijectivity is closed; whether a 2.5×-wider "
  "cross-plate channel places and routes on fabric, and what the welded dynamics' order and "
  "loop structure are, is unmeasured.")
B("Q8-seam self-certification has a mapped blind spot: it fires for tick-loops {0,3} and misses "
  "{1,2}, covering 60 of 120 nodes. The four-node-per-loop tap covers 120 of 120. Name which "
  "readout when quoting self-cert.")

# ───────────────────────────── 7 ──────────────────────────────────────────────
H("8. Artefacts produced", 1)
TBL(["File", "Purpose"],
    [["PrimeFramework/R32_massbridge_verify_HAILO_v2.py",
      "Hardened R32 verifier; Galois pairing derived from σ on coordinates and asserted; "
      "negative control fires"],
     ["PrimeFramework/BOOST_SECTOR_verify_HAILO_v1.py",
      "Restored boost-sector verifier; braid = SR-CM as an identity to 1.7e-16"],
     ["PrimeFramework/SPINE_crosscheck_HAILO_v1.py",
      "Cross-check of the collaborator's SPINE, cold from the 120 icosians"],
     ["PrimeFramework/SPINE_Q001B_crosscheck_HAILO.py",
      "Adversarial cross-check of the shared-head coupling, including the tail-coupling "
      "objection"],
     ["PrimeFramework/PROVENANCE/stamp.sh",
      "Repeatable RFC 3161 re-stamp; signer asserted by policy OID; negative control built in"],
     ["PrimeFramework/tools/extract_sidecars.py",
      "Text sidecars for every .docx so prose is diffable; tries both extraction routes and "
      "prints its own denominator"],
     ["compiler/transformer_block_exponent.py",
      "Attention-block scaling harness with hand-derived Jacobians, three validity checks and "
      "an MLP positive control"],
     ["compiler/reversible_nonrealizable_halt.py",
      "Reversible group-action net; loss-versus-balance halting on a non-realizable target"],
     ["compiler/exact_vs_float_gn_solve.py",
      "Exact rational versus float64 CG on the real Gauss-Newton systems"]],
    [3.0, 4.3])

H("9. Method notes", 1)
P("Each result above was produced with a control that can fail, and several of the findings came "
  "from a control rather than from inspection. Specifically: the R32 defect was found by "
  "mutating a correct input and watching the test still pass; a timestamp token mislabelled by "
  "a shell variable collision was caught by reading the policy OID out of the token rather than "
  "trusting the filename; and the attention “finding” in §4.3 was overturned by measuring the "
  "Hessian spectrum, which is tuning-independent, instead of trusting the optimizer sweep.",
  space_after=6)
P("Two false disagreements were generated against the collaborator's work during §3 and caught "
  "before reporting — in both cases the construction tested was not the one described, and the "
  "correct answer was his. Recorded here because the failure mode is specific: testing the "
  "cheapest construction a sentence could mean, rather than the one intended.", space_after=6)
P("A measurement that could not be taken is reported as NOT MEASURED and never as zero.",
  italic=True)

d.save(OUT)
print("WROTE", OUT)
