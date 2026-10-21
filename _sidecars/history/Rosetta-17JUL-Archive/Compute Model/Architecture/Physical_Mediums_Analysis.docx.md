<!-- DERIVED SIDECAR. Not authoritative; the .docx is.
     source: history/Rosetta-17JUL-Archive/Compute Model/Architecture/Physical_Mediums_Analysis.docx
     route:  zip
     regenerate: python3 tools/extract_sidecars.py -->

<!-- part: word/comments.xml -->

<!-- part: word/document.xml -->
 Physical Mediums for the Lattice Machine Silicon, spintronic, and photonic realizations — cost, constraints, plate size, and the fourth possibility
1. The three candidate mediums
All three exist today; none requires a physics discovery. They differ in maturity and in how naturally they carry the carrier’s quaternion (rotation) structure.
Silicon (CMOS). The node’s state is integer; CMOS does integer arithmetic better than anything. Most mature, lowest risk. The quaternion structure is emulated in integer logic, not native.
Spintronic (magnetic). Electron spin / magnetic domains are natively orientational — a closer physical match to unit-quaternion state. Exists (MRAM is in production) but less mature for logic.
Photonic (optical). Light’s phase and polarization natively carry rotation; the fold (−1) is a π phase shift, and the proven interference is literal optical interference. Advancing fast; least mature for general logic.
2. Minimum plate size (derived)
A single 600-cell tile is 120 nodes, 720 edges. Each node is a small integer ALU (add/multiply/shift) plus register file: ∼8k–50k transistors (banded), so a tile is ∼1M–6M transistors. Tile logic area by process node (moderate 20k tx/node, 2.4M tx/tile):
Process
Logic area
With 3× routing
Side
180 nm
4.8 mm2
14 mm2
3.8 mm
28 nm
0.24 mm2
0.72 mm2
0.85 mm
7 nm
0.027 mm2
0.08 mm2
0.28 mm
Key result: a chip is pad-limited, not logic-limited. A practical minimum die is ∼1 mm2 (bond pads, dicing, handling). A single 120-node tile fits far under that at modern nodes, so the minimum useful chip tiles multiple 600-cells:
Process (3× routing)
Tiles per mm2
Nodes per mm2
28 nm
∼1
120
7 nm
∼12
1,440
So the minimum plate is one ∼1 mm2 die carrying, at 7 nm, roughly 12 tiled 600-cells (∼1,440 nodes) — which, not coincidentally, matches the single-plate 1440-port figure. At 28 nm a 1 mm2 die carries one tile (120 nodes). The routing overhead (2–5×) is the dominant area cost because the 600-cell is non-planar (4-dimensional) and its 720 edges require multiple metal layers.
2.1 How many plates fit on a full modern chip
A single 1440-node plate is ∼28.8M transistors of logic, ∼86M with 3× routing. Against real die sizes and published densities:
Die (area)
7 nm
5 nm
3 nm
Small SoC (∼100 mm2)
104
150
231
Consumer CPU (∼200 mm2)
208
300
462
Large GPU (∼600 mm2)
625
902
1,388
Reticle limit (∼858 mm2)
893
1,290
1,986
Wafer-scale (∼46,000 mm2)
47,916
69,212
106,481
(Figures are plate counts; multiply by 1,440 for node count.) A high-end single die (GPU-class to reticle limit) holds roughly 600–2,000 plates; wafer-scale silicon holds ∼50,000–100,000 plates (∼70–150 million nodes). Assumes 20k tx/node and 3× routing; the aggressive band (8k tx/node) roughly doubles these counts, the conservative band (50k) roughly halves them.
3. Silicon (CMOS) — the buildable-now option
Cost to design. Anchored to standard digital ASIC flows. A first prototype via an MPW (multi-project wafer) shuttle: design + tools + shuttle slot ≈ $100k–$500k at a mature node (e.g. 65–28 nm), assuming a small team and existing EDA tools. A full dedicated mask set at an advanced node is far more ($1M–$10M+ for masks alone at 7 nm), but is unnecessary for a prototype. Cost to manufacture. MPW prototype run: a few thousand to tens of thousands of dollars for a small number of dice on a shared shuttle. Volume production drops per-unit cost to dollars once masks are amortized. Physical construction constraints. Standard fab — no new materials. The hard part is routing the non-planar 600-cell graph: 720 edges with unavoidable crossings need multiple metal layers, inflating area 2–5×. This is a known, solved class of problem (chips route non-planar graphs daily) but it is the main design effort. Physical engineering constraints. Integer arithmetic is CMOS’s strength; no FPU, no divider needed (the ALU is add/multiply/shift). Reversible/no-erase operation can reduce switching energy below the Landauer floor of erasing machines. Clock at 1–3 GHz is routine. Heat is ordinary-CMOS-level. Maturity: highest. Risk: lowest. This is how the first machine gets built.
4. Spintronic (magnetic) — the natural-fit option
Cost to design. Higher than CMOS: fewer foundries, less mature design tooling. Estimate $500k–$3M for a prototype, [UNKNOWN] at the upper end because logic-grade spintronic design kits are not broadly commercialized. Cost to manufacture. MRAM fabs exist (production memory), but spintronic logic at scale is pre-commercial; per-prototype cost [UNKNOWN], likely well above CMOS until process maturity rises. Physical construction constraints. Requires magnetic-tunnel-junction or domain-wall elements integrated with CMOS control — a hybrid stack. Fewer foundries offer it. Materials exist; integration is the constraint. Physical engineering constraints. The natural fit: spin state is orientational, matching unit-quaternion nodes more directly than voltage. Non-volatile (state persists without power) — a real advantage for a reversible machine. Slower switching than CMOS today (ns range), and read/write energy asymmetry. Lower static power. Maturity: medium (memory yes, logic no). Risk: medium. The fit is better; the ecosystem is younger.
5. Photonic (optical) — the interference-native option
Cost to design. Silicon photonics has MPW shuttles (e.g. via established photonic foundries); prototype design + shuttle ≈ $200k–$1M. Tooling less mature than digital CMOS. Cost to manufacture. Photonic MPW runs: tens of thousands of dollars for a shuttle slot; volume economics less established than CMOS. Physical construction constraints. Waveguides, phase shifters, interferometers on a photonic die. The 600-cell routing becomes optical routing — crossings are handled by waveguide crossovers (low-loss but non-zero). Component size is a constraint: optical elements are large (wavelength-scale, ∼μm) versus nm transistors, so photonic tiles are physically bigger. Physical engineering constraints. The unique advantage: the proven interference is literal. Phase, the fold (π shift), and the multi-injection coherent superposition are native optical operations, not emulated. Potentially very low energy per operation and light-speed propagation (no RC delay). Constraints: optical loss accumulates over long paths, phase stability needs temperature control, and large element size limits node density. Maturity: medium-low for general logic. Risk: medium-high. Native for the interference physics; least mature ecosystem.
6. Comparison

Silicon (CMOS)
Spintronic
Photonic
Exists today
yes (fully)
yes (memory)
yes (advancing)
Carries quaternion natively
no (emulated)
yes (spin)
yes (phase)
Interference native
no
partial
yes (optical)
Design cost (prototype)
$100k–$500k
$500k–$3M
$200k–$1M
Manufacture (prototype)
$k–$10k (MPW)
[UNKNOWN], high
$10k-scale (MPW)
Maturity
highest
medium
medium-low
Risk
lowest
medium
medium-high
Non-planar routing
metal layers (solved)
hybrid stack
waveguide crossings
Node density
highest
medium
low (large elements)
Static power
moderate
low (non-volatile)
low
Switching speed
fast (GHz)
slower (ns)
fast (light-speed)
Best for
first build, density
non-volatile, fit
the interference machine
Reading: Silicon is the clear first build — mature, cheap to prototype, dense, low risk; it emulates the quaternion structure in integer logic, which is fine for the classical machine. Spintronic and photonic are better physical fits (spin and phase are natively rotational) but younger; photonic is uniquely the medium where the proven interference is literal rather than emulated, making it the natural target if the machine’s quantum-like properties are to be realized physically.
7. The fourth possibility — an unfound medium
The three above realize the machine; none realizes it perfectly. A fourth, not-yet-existing medium would be worth finding only if it beat all three on an axis that matters. What such a medium would need, and what would justify the search:
What it would require. A physical element whose native state is a unit quaternion (a 3-sphere point), not a bit, a spin, or a phase — so that the carrier’s 120 states, the tick (a quaternion multiply), and the fold are primitive physical operations rather than constructions. In such a medium a node would not emulate or approximate the group element; it would be one, and a tick would be a single physical event. Candidates for where this might live: a topological/anyonic system whose braiding group contains 2I; a molecular or condensed-matter system with icosahedral symmetry as its ground-state manifold; or a designed metamaterial whose excitations carry 2I representation labels directly.
What would make finding it worth it. The search is justified only if the payoff clears the (large) cost of discovering new physics. The axes:
Faster: if the tick is one physical event (a braid, a symmetry operation) rather than 128 integer multiplies, the per-tick cost collapses — orders of magnitude faster, not a constant factor.
Smaller: if a node is a single molecule / quasiparticle rather than ∼20k transistors, node density rises by orders of magnitude — a full tower in microns.
Cooler / cheaper energy: a symmetry operation dissipates near-zero energy; if the tick is intrinsically reversible at the physical level (not just logically), the machine approaches the thermodynamic floor — radically lower heat and power.
Coherent by nature: if the medium is topologically protected (anyonic), the coherence that silicon and even photonics struggle to maintain would be intrinsic — making the full quantum-interference machine robust rather than fragile. This is the one axis where the fourth medium could enable something the other three cannot: a naturally-coherent lattice.
Honest assessment of the fourth path. Finding it means discovering or engineering a physical system whose symmetry is 2I — a genuine physics research program, not an engineering task, with no guarantee of success and a horizon of years to decades. It is worth pursuing only if (a) the classical machine (silicon) proves the architecture’s value first, and (b) the target is the coherent quantum machine, where topological protection would be transformative. For the classical machine, the fourth medium is unnecessary; silicon suffices. For the quantum machine, the fourth medium may be the only path to a robust build — which is what would make the search worth it.
8. Conclusion
All three existing mediums can build the machine; none requires new physics. The choice is engineering maturity versus physical fit.
Silicon is the first build: cheapest to prototype ($100k–$500k), most mature, densest, lowest risk; a minimum plate is a ∼1 mm2 die carrying ∼12 tiled 600-cells (∼1,440 nodes) at 7 nm.
Spintronic and photonic are better physical fits (native rotation/phase); photonic uniquely makes the proven interference literal.
A fourth, unfound medium — one whose native state is a unit quaternion — would be worth the (large, uncertain) cost of discovery only to enable the intrinsically-coherent quantum machine, and only after silicon proves the architecture.
build on silicon now; target photonics for interference; seek the fourth only for coherent quantum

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
