# The Prime Framework

Physics corpus, derivations, epistemology, and the full version lineage — the road to the
current state as well as the current state.

> **Carrier.** Everything is derived cold from the **600-cell**: its 120 vertices are the 120 unit
> icosians, i.e. the binary icosahedral group **2I**, unit quaternions with golden-ratio
> coordinates in ℤ[φ]. Rotation group H4, Coxeter number 30.
>
> **Axiom A1 forbids mass–energy equivalence.** No stress–energy tensor, no `E=mc²`. The entire
> field-equation set was rewritten from scratch to remove it. Nothing in this corpus may be
> founded on a mass–energy quantity, and a derivation that smuggles one in is wrong by
> construction, not by taste.

Author: Aaron Huckleberry. Repository initialised `212355Z OCT 26`. This is a **private**
repository; nothing here has been published.

---

## Why this repo exists

Before this, the corpus was 197 Word documents in nested directories with version control done by
copying folders — `CurrentFullTheoryV_0…V_3`, `CurrentNewTheoryV_4…V_9`,
`CurrentSpatialDocumentsV_0…V_6`, `Current Standing Documents V_1…V_3`. That has two costs, and
the second one had already come due:

1. **No off-disk copy.** The RFC 3161 timestamps in `PROVENANCE/` attest that exact bytes existed
   at an exact time. **They do not store the bytes.** A disk failure loses the corpus outright.
2. **Silent drift, already measured.** `Corpus To Be Consolidated/` held **8** files; two sibling
   archives outside this tree held **11** and were byte-identical to each other. Missing from the
   live set: `2 - FieldEquations`, `5 - ProofLadder`, `6 - ReproductionReference`. **The live
   corpus directory contained no Proof Ladder at all** — the deductive spine. And the live
   unnumbered `C-PrimeFramework_FieldEquations.docx` has a *different hash* from the archived
   `2 - C-PrimeFramework_FieldEquations.docx`: not a rename, a different version, with nothing on
   disk to say which is authoritative.

⇒ **Policy, decided deliberately: every variant is kept and labelled. Nothing is reconciled by
deletion.** When two versions of a document disagree, that disagreement is evidence about how the
thinking moved, and it is the thing this repo is for. "Which one is right" is answered by the
Proof Ladder, not by picking a file.

⚑ **All three missing files are now recovered and tracked**, from both external archives, under
`history/`. The live `Corpus To Be Consolidated/` is still the incomplete 8-file set — it has been
left exactly as it was found rather than quietly topped up, because *which* set is current is the
author's call and not a thing to decide by file copy. Compare before consolidating:

```bash
diff -r "_sidecars/Corpus To Be Consolidated" \
        "_sidecars/history/Rosetta-17JUL-Archive/Corpus To Be Consolidated"
```

---

## Layout

| path | what it is |
|---|---|
| `Corpus To Be Consolidated/` | the live working corpus (⚠ incomplete — see drift above) |
| `CurrentNewTheoryV_9(RealMass)/` | most recent numbered theory set |
| `The Seven Books/` | the structured exposition. `1 - The Math and Geometry/First Pass/` is the geometry book: `1 - Binary_Icosahedral_Group_2I`, `2 - Twelve_Decagons_Hopf_Fibration_2I`, `3 - Five_24Cells_Binary_Tetrahedral`, `4 - Six_Hundred_Tetrahedra`, `5 - Holonomy_Poincare_Sphere`, `6 - Icosians_E8_Lattice`, `12 - The_One_Bit`, `The_Handedness_Theorems` |
| `The Seven Books/The Work/Old Data For Reference/` | **the lineage.** Every superseded version set, kept on purpose |
| `history/Rosetta-17JUL-Archive/` · `history/rosetta-2026-08-04/` | the two external snapshots, brought in. **The only copies of `2 - FieldEquations`, `5 - ProofLadder`, `6 - ReproductionReference`.** Their `Corpus To Be Consolidated/` sets are byte-identical to each other and more complete than the live one |
| `Compute Model/` | geometry→computer: Architecture, Compiler, Coherence, Topological ISA, 600 Cell Code, String Mathematics |
| `Communications Model/` | transpositional modulation work |
| `PROVENANCE/` | RFC 3161 timestamp tokens, manifests, and verification README |
| `_sidecars/` | **derived** plain-text of every `.docx`, so git can diff prose. Never authoritative |
| `tools/` | `extract_sidecars.py` |
| `*_HAILO*.md`, `*verify_HAILO*.py` | cold-audit ledgers and their verifiers (below) |

**Silicon lives elsewhere.** The RTL, bitstreams, captures and routed evidence are in the private
`icosian-lattice-computer` repo, which is separately provenance-stamped. Vivado build products are
`.gitignore`d here rather than duplicated — see `.gitignore` for the reasoning.

---

## Verification — run these, do not cite them

Two rungs have been independently re-derived from the 120 vertices of 2I by a second court, with
ledgers recording scope, method and honest bounds.

```bash
python3 R32_massbridge_verify_HAILO_v2.py     # R32 the mass bridge  (+ premises R26, R30)
python3 BOOST_SECTOR_verify_HAILO_v1.py       # the boost sector / braid = SR-CM
```

**R32 — the mass bridge. THEOREM, confirmed cold. A1 clean.**
The Galois mass-involution √5 ↦ −√5 coincides class-for-class with the 0↔5 wall-tap flip.
Cross-checks: latitude ladder `1-12-20-12-30-12-20-12-1`, wall 20-regular over all 120 centres,
χ_d(C) = `{1, φ, φ, 1, 0, −1}`, matter-lattice masses `{12, 4, 4, 0}`, amplification r₃ = −φ².

> ⛔ **Why there is a `_v2`.** The original 03 SEP verifier (kept unchanged as
> `R32_massbridge_verify_HAILO.py`, the dated record) **passed a negative control it should have
> failed.** Its Galois pairing was *hardcoded* rather than derived, and its tap comparison took
> `max()` of a distribution in which both positive classes tap 0 and both negative tap 5 — so the
> test only required the pairing to be *sign-reversing*, and any such bijection passed. It verified
> a sign-flip **structure** and reported it as a **class-for-class identity**.
> **R32 is not impeached** — the hardcoded table is mathematically correct (σ(φ/2) = (1−√5)/4 =
> −1/(2φ)) and the tap tables are as recorded. What was weak was the *proof of one link*. In `_v2`
> the pairing is an **output**: σ is applied to real coordinates, the induced class map is read off
> the orbit and asserted, full tap sets replace `max()`, and **the negative control now fires.**

**Boost sector — `braid = SR-CM` is a THEOREM, verified as an identity.**
Boost is a scale-hop, η = lnφ. Because φⁿ = e^{nη}, the two-channel braid gives
`(F−G′)/(F+G′) = Σsinh/Σcosh = P/E` — SR centre-of-momentum kinematics *produced* by the
framework's own structure, with no 4-vector imported. Verified to `max|B′ − SR-CM| = 1.7e-16`.
Also exact: cosh(η)=√5/2, cosh(2η)=3/2, β spectrum {0, 1/√5, √5/3, 2/√5},
**2sinh(7η) = φ⁷ − φ⁻⁷ = L₇ = 29** (confirmed twice — closed form and an independent Lucas
recurrence).

> ⛔ **This verifier was lost and has been rebuilt.** Its ledger cited scripts in `/tmp`, which does
> not survive a reboot. R32's script survived because it was kept *beside* its ledger; the boost
> script was not. **Reproduction scripts live next to the ledger they prove. Never in `/tmp`.**

---

## Open and known — read before trusting a document

- ⚠ **THE φ⁻ⁿ vs ψⁿ FORK IS OPEN, and it is decidable, not a taste call.** Does the conjugate
  channel carry **φ⁻ⁿ** (⇒ the framework reproduces SR exactly, full stop) or **ψⁿ = (−1)ⁿφ⁻ⁿ**
  (⇒ odd-hop bodies diverge from p/E by the spinor sign — a native, *falsifiable* prediction)?
  Even-hop aggregates agree under both; odd-hop split. **Decidable from R22 / R25 / R28** — is a
  boost a SPINOR operation (faithful 2I/SU(2), central character w=1) or a VECTOR one
  (SO(3)/A₅-descending, w=0)? ⛔ **It is NOT settled by "the mass law uses ψ, so consistency"** —
  that is a cross-sector analogy, and the "Galois sign = spinor sign" identification is itself an
  unverified cross-map. Not yet worked.
- ⛔ **The `order-6` prose defect. DO NOT GLOBAL-REPLACE IT.** The corpus states
  `order-6 ⇒ Re = +½` and then applies `order-6` to the `Re = −½` class — self-contradictory from
  the text alone. **24 occurrences, only 4 are the defect**: Forward §5.3 · NotationReference
  *Wall W(c)* · ProofLadder R30 · ReproductionReference Stage 13. A literal replace would destroy
  16 true statements. No computed number is affected: R32 consumes `⟨c,w⟩ = −½`, which is stated
  *correctly* in the same sentence that misnames it.
- ⚠ **B1 scale-link is GAUGE / inadmissible under A4** — a redundancy, not an input. The ladder is
  B1-free.
- ⚠ **σ does not permute 2I.** It fixes all **24** Hurwitz units (2T) and ejects the 96 icosians —
  verified numerically in `_v2`. R32 does not rely on a σ-permutation; its mechanism is the
  −1/(2φ) overlap graph *internal* to 2I, which is the stronger reading.
- ⛔ **Seven files named `.docx` are plain UTF-8 text**, in
  `The Seven Books/The Work/Old Data For Reference/CurrentNewTheoryV_7(Dynamo)/` — including a
  92 KB Proof Ladder. `grep` reads them fine and a zip-based extractor skips them **silently**;
  conversely `grep` returns 0 on a real `.docx`, also silently. **Each fix defeats the other.** Any
  corpus-wide search must use both routes and print its own denominator.

---

## Searching this corpus

```bash
grep -ri "600-cell" _sidecars/          # ✅ sidecars are text — search these
grep -ri "600-cell" --include="*.docx" . # ❌ returns 0 SILENTLY on real .docx
```

Always positive-control a search with a token you know is present. A zero from an unvalidated
instrument is not an absence.

---

## Scope note — what is deliberately NOT here

`rosetta-2026-08-04/Resources/` (**1.7 GB**) is excluded from this repo and the decision is
deliberate, not an oversight. It is a collected reference library (IsotoPower, HyperSpectral,
EField, Slingatron, SEALINK, Ken Shoulders / EVO papers) plus
`Z Misc Project Fodder/Toso Files/` — **1.4 GB of apparently third-party working material**
(2011-era Air Force / UAV / LRAD / smart-materials documents, names not the author's). It is not
Prime Framework corpus, it carries third-party rights questions, and some of it is
defense-adjacent. **It belongs in its own container, decided on purpose.** Preserving it is
worthwhile; folding it into the physics record is not.
