<!-- DERIVED SIDECAR. Not authoritative; the .docx is.
     source: history/Rosetta-17JUL-Archive/Compute Model/Architecture/Geometry_to_Computer.docx
     route:  zip
     regenerate: python3 tools/extract_sidecars.py -->

<!-- part: word/comments.xml -->

<!-- part: word/document.xml -->
 From Geometry to Computer How the lattice carries bits, how it wires, and what every component is
Reference document. This turns the 120-vertex geometry into a machine: what carries a bit, how a node’s bits are laid out radially, how nodes connect, and every component with its exact vertex set. Structural facts (bit layout, wiring, vertex sets) are computed cold from the geometry and verified. The physical medium that realizes a bit is an implementation choice, marked as such — the framework fixes the structure, not the substrate material.
1. What carries a bit
The structural answer (fixed by the framework). A bit is not stored in a wire; it is a position in the carrier. The unit of state is a node — one of the 120 vertices — and its value is a golden datum a,b=a+bφ carried as two exact integers. The framework fixes:
the node is a vertex (one of 120);
its datum is a golden-integer pair (9 integers total per node: 4 golden components × 2, plus 1 scale integer);
a bit is one binary place of that integer state — specifically, a node’s position is encoded as its radial shell (6 levels) plus a sign (1), giving the 7-bit node.
The physical answer (implementation-open).  The framework does not force a physical medium. A node’s state could be realized as charge (voltage on a capacitor), magnetic domain, photonic mode, or any bistable/multistable element. What the framework fixes is that the medium must (i) hold an exact integer pair, (ii) support the golden multiply/add/shift, and (iii) preserve state across a tick without erasure (the machine is reversible, dodging Landauer erasure cost). Any medium meeting these carries the bits; the choice is an engineering decision, not a framework result.
2. How the radial bits work
The carrier stratifies by the w-coordinate into 9 radial shells (the pole-to-pole ladder). These are the machine’s radial positions:
radial level
w
nodes
role
0
+1.000
1
CENTER (radial origin / injection)
1
+0.809
12
cell-centers (scale anchors)
2
+0.500
20
inner body
3
+0.309
12
inner transport
4
+0.000
30
equator (exchange bus)
5
−0.309
12
outer transport
6
−0.500
20
outer body
7
−0.809
12
mirror anchors
8
−1.000
1
FOLD (radial antipode)
The radial bit is which shell a node occupies. Reading center-to-edge, there are 6 radial steps (depth 5 from centre to the far pole), so a node’s radial address is a 6-level value; with the ± sign that is the 7-bit node address. The radial direction is the computational depth: a signal injected at the centre (level 0) propagates outward level by level, one radial step per tick, reaching the far edge in 5 steps.
What carries the radial bit: the node’s own golden datum. Moving a value radially inward/outward is applying the inter-scale transform (Galois conjugate + scale by φ2), which in integers is one add, one negate, one multiply — so the radial bit is carried by, and advanced through, the golden ALU itself. There is no separate bus for the radial bit; the radial position is transported by the arithmetic.
3. How the connections work
Every node connects to exactly 12 neighbours (the 600-cell is 12-regular): 120×12/2=720 connections total. Connections are of two kinds, classified by the radial shells they join:
Lateral (intra-shell) edges — join nodes in the same radial shell; carry within-radius exchange (e.g. the 30 equator nodes form the exchange bus over lateral edges).
Radial-jump edges — join nodes in adjacent (jump-1) or next-adjacent (jump-2) shells; carry signals inward/outward between radii.
The full census of all 720 edges by type is Appendix F; the complete adjacency list (every node’s 12 wires) is Appendix G. Two consequences:
Centre fan-out. The CENTER node connects to exactly the 12 cell-centres (indices 107–118). Injecting at the centre feeds all 12 scale anchors in one hop — the machine’s input distribution network.
Nearest-neighbour only. Every connection is between adjacent vertices; there are no long wires. A tick needs only a node and its 12 neighbours, so the wiring is entirely local — essential for a physical build.
4. The components (each with its vertex set)
Component
Vertices
Function
CENTER (injection)
119
input; reaches all in depth 5
Cell-centers (anchors)
107–118 (12)
the 12 scale seeds
Inner body
87–106 (20)
inner computation
Inner transport
75–86 (12)
inward/outward transport
Exchange bus (equator)
45–74 (30)
inter-cell exchange
Outer transport
33–44 (12)
transport shell
Outer body
13–32 (20)
outer computation
Mirror anchors
1–12 (12)
south cell-centers
FOLD
0
sign-flip / CPT antipode
(Exact membership per component, in index order, is Appendix B of the architecture document; the shells above use the canonical index.) Functional overlays:
Clocks (4). The tick partitions all 120 nodes into 4 helical clock loops of 30, each a 30-tick cycle. Every node’s clock and phase are in Appendix A of the architecture document.
Seam (inter-scale). The 12 cell-centres (107–118) are shared between consecutive scales (edge of N = centre of N+1); this is the tower’s connection between plates, 108 integers wide.
Injection ports. The centre (119) is the primary port; each of the 12 cell-centres is a port into its scale, giving the fractal port set (1440 sites on the single plate).
5. How it becomes a computer
Putting §1–§4 together:
State lives in nodes (vertices), each an exact golden datum — the registers/memory.
Bits are radial positions plus sign (7-bit node), carried by the golden datum itself.
Wiring is the 720 nearest-neighbour edges — lateral (exchange) and radial (transport), all local.
Operation is the tick: every node steps one place along its clock loop, advancing state through the golden ALU (integer add/multiply/shift, no divider, no FPU).
Input is injection at the centre or a cell-centre; output is readout at the target nodes; control is the comparative-split sign flag driving branches.
Timing is the 4 clocks (30-tick period, fold at 15); the 12-scale tower pipelines through the seam.
This is a computer: state, operations, wiring, I/O, clocking, and control, all fixed by the geometry — with the single open choice being the physical medium that realizes a node’s bistable state.
node = vertex; bit = radial position+sign; wire = 600-cell edge; op = tick
Appendix F. Connection census (all 720 edges)
Every node connects to exactly 12 neighbours (the 600-cell is 12-regular), giving 120×12/2=720 undirected connections. Edges are classified by the radial shells they join.
shells joined
count
type
shell 0 ↔ shell 1
12
radial jump 1
shell 1 ↔ shell 1
30
lateral (intra-shell)
shell 1 ↔ shell 2
60
radial jump 1
shell 1 ↔ shell 3
12
radial jump 2
shell 2 ↔ shell 2
30
lateral (intra-shell)
shell 2 ↔ shell 3
60
radial jump 1
shell 2 ↔ shell 4
60
radial jump 2
shell 3 ↔ shell 4
60
radial jump 1
shell 3 ↔ shell 5
12
radial jump 2
shell 4 ↔ shell 4
60
lateral (intra-shell)
shell 4 ↔ shell 5
60
radial jump 1
shell 4 ↔ shell 6
60
radial jump 2
shell 5 ↔ shell 6
60
radial jump 1
shell 5 ↔ shell 7
12
radial jump 2
shell 6 ↔ shell 6
30
lateral (intra-shell)
shell 6 ↔ shell 7
60
radial jump 1
shell 7 ↔ shell 7
30
lateral (intra-shell)
shell 7 ↔ shell 8
12
radial jump 1
Lateral edges carry within-radius (same-shell) exchange; radial-jump edges carry signals inward/outward between radii. The mix of jump-1 and jump-2 edges is what gives causal depth 5 from center to edge.
Appendix G. Adjacency list (every node’s 12 connections)
For each node, its 12 neighbour indices (the wires leaving that node).
node
12 neighbours
0
1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12
1
0, 2, 3, 4, 5, 6, 13, 14, 15, 16, 19, 33
2
0, 1, 3, 4, 7, 8, 13, 14, 17, 18, 20, 34
3
0, 1, 2, 5, 7, 9, 13, 15, 17, 21, 23, 35
4
0, 1, 2, 6, 8, 10, 14, 16, 18, 22, 24, 36
5
0, 1, 3, 6, 9, 11, 15, 19, 21, 25, 27, 37
6
0, 1, 4, 5, 10, 11, 16, 19, 22, 25, 28, 38
7
0, 2, 3, 8, 9, 12, 17, 20, 23, 26, 29, 39
8
0, 2, 4, 7, 10, 12, 18, 20, 24, 26, 30, 40
9
0, 3, 5, 7, 11, 12, 21, 23, 27, 29, 31, 41
10
0, 4, 6, 8, 11, 12, 22, 24, 28, 30, 32, 42
11
0, 5, 6, 9, 10, 12, 25, 27, 28, 31, 32, 43
12
0, 7, 8, 9, 10, 11, 26, 29, 30, 31, 32, 44
13
1, 2, 3, 14, 15, 17, 33, 34, 35, 45, 46, 48
14
1, 2, 4, 13, 16, 18, 33, 34, 36, 45, 47, 49
15
1, 3, 5, 13, 19, 21, 33, 35, 37, 46, 50, 54
16
1, 4, 6, 14, 19, 22, 33, 36, 38, 47, 51, 55
17
2, 3, 7, 13, 20, 23, 34, 35, 39, 48, 52, 56
18
2, 4, 8, 14, 20, 24, 34, 36, 40, 49, 53, 57
19
1, 5, 6, 15, 16, 25, 33, 37, 38, 50, 51, 58
20
2, 7, 8, 17, 18, 26, 34, 39, 40, 52, 53, 61
21
3, 5, 9, 15, 23, 27, 35, 37, 41, 54, 59, 62
22
4, 6, 10, 16, 24, 28, 36, 38, 42, 55, 60, 63
23
3, 7, 9, 17, 21, 29, 35, 39, 41, 56, 59, 64
24
4, 8, 10, 18, 22, 30, 36, 40, 42, 57, 60, 65
25
5, 6, 11, 19, 27, 28, 37, 38, 43, 58, 66, 67
26
7, 8, 12, 20, 29, 30, 39, 40, 44, 61, 68, 69
27
5, 9, 11, 21, 25, 31, 37, 41, 43, 62, 66, 70
28
6, 10, 11, 22, 25, 32, 38, 42, 43, 63, 67, 71
29
7, 9, 12, 23, 26, 31, 39, 41, 44, 64, 68, 72
30
8, 10, 12, 24, 26, 32, 40, 42, 44, 65, 69, 73
31
9, 11, 12, 27, 29, 32, 41, 43, 44, 70, 72, 74
32
10, 11, 12, 28, 30, 31, 42, 43, 44, 71, 73, 74
33
1, 13, 14, 15, 16, 19, 45, 46, 47, 50, 51, 75
34
2, 13, 14, 17, 18, 20, 45, 48, 49, 52, 53, 76
35
3, 13, 15, 17, 21, 23, 46, 48, 54, 56, 59, 77
36
4, 14, 16, 18, 22, 24, 47, 49, 55, 57, 60, 78
37
5, 15, 19, 21, 25, 27, 50, 54, 58, 62, 66, 79
38
6, 16, 19, 22, 25, 28, 51, 55, 58, 63, 67, 80
39
7, 17, 20, 23, 26, 29, 52, 56, 61, 64, 68, 81
40
8, 18, 20, 24, 26, 30, 53, 57, 61, 65, 69, 82
41
9, 21, 23, 27, 29, 31, 59, 62, 64, 70, 72, 83
42
10, 22, 24, 28, 30, 32, 60, 63, 65, 71, 73, 84
43
11, 25, 27, 28, 31, 32, 66, 67, 70, 71, 74, 85
44
12, 26, 29, 30, 31, 32, 68, 69, 72, 73, 74, 86
45
13, 14, 33, 34, 46, 47, 48, 49, 75, 76, 87, 88
46
13, 15, 33, 35, 45, 48, 50, 54, 75, 77, 87, 89
47
14, 16, 33, 36, 45, 49, 51, 55, 75, 78, 88, 90
48
13, 17, 34, 35, 45, 46, 52, 56, 76, 77, 87, 91
49
14, 18, 34, 36, 45, 47, 53, 57, 76, 78, 88, 92
50
15, 19, 33, 37, 46, 51, 54, 58, 75, 79, 89, 93
51
16, 19, 33, 38, 47, 50, 55, 58, 75, 80, 90, 93
52
17, 20, 34, 39, 48, 53, 56, 61, 76, 81, 91, 94
53
18, 20, 34, 40, 49, 52, 57, 61, 76, 82, 92, 94
54
15, 21, 35, 37, 46, 50, 59, 62, 77, 79, 89, 95
55
16, 22, 36, 38, 47, 51, 60, 63, 78, 80, 90, 96
56
17, 23, 35, 39, 48, 52, 59, 64, 77, 81, 91, 97
57
18, 24, 36, 40, 49, 53, 60, 65, 78, 82, 92, 98
58
19, 25, 37, 38, 50, 51, 66, 67, 79, 80, 93, 99
59
21, 23, 35, 41, 54, 56, 62, 64, 77, 83, 95, 97
60
22, 24, 36, 42, 55, 57, 63, 65, 78, 84, 96, 98
61
20, 26, 39, 40, 52, 53, 68, 69, 81, 82, 94, 100
62
21, 27, 37, 41, 54, 59, 66, 70, 79, 83, 95, 101
63
22, 28, 38, 42, 55, 60, 67, 71, 80, 84, 96, 102
64
23, 29, 39, 41, 56, 59, 68, 72, 81, 83, 97, 103
65
24, 30, 40, 42, 57, 60, 69, 73, 82, 84, 98, 104
66
25, 27, 37, 43, 58, 62, 67, 70, 79, 85, 99, 101
67
25, 28, 38, 43, 58, 63, 66, 71, 80, 85, 99, 102
68
26, 29, 39, 44, 61, 64, 69, 72, 81, 86, 100, 103
69
26, 30, 40, 44, 61, 65, 68, 73, 82, 86, 100, 104
70
27, 31, 41, 43, 62, 66, 72, 74, 83, 85, 101, 105
71
28, 32, 42, 43, 63, 67, 73, 74, 84, 85, 102, 106
72
29, 31, 41, 44, 64, 68, 70, 74, 83, 86, 103, 105
73
30, 32, 42, 44, 65, 69, 71, 74, 84, 86, 104, 106
74
31, 32, 43, 44, 70, 71, 72, 73, 85, 86, 105, 106
75
33, 45, 46, 47, 50, 51, 87, 88, 89, 90, 93, 107
76
34, 45, 48, 49, 52, 53, 87, 88, 91, 92, 94, 108
77
35, 46, 48, 54, 56, 59, 87, 89, 91, 95, 97, 109
78
36, 47, 49, 55, 57, 60, 88, 90, 92, 96, 98, 110
79
37, 50, 54, 58, 62, 66, 89, 93, 95, 99, 101, 111
80
38, 51, 55, 58, 63, 67, 90, 93, 96, 99, 102, 112
81
39, 52, 56, 61, 64, 68, 91, 94, 97, 100, 103, 113
82
40, 53, 57, 61, 65, 69, 92, 94, 98, 100, 104, 114
83
41, 59, 62, 64, 70, 72, 95, 97, 101, 103, 105, 115
84
42, 60, 63, 65, 71, 73, 96, 98, 102, 104, 106, 116
85
43, 66, 67, 70, 71, 74, 99, 101, 102, 105, 106, 117
86
44, 68, 69, 72, 73, 74, 100, 103, 104, 105, 106, 118
87
45, 46, 48, 75, 76, 77, 88, 89, 91, 107, 108, 109
88
45, 47, 49, 75, 76, 78, 87, 90, 92, 107, 108, 110
89
46, 50, 54, 75, 77, 79, 87, 93, 95, 107, 109, 111
90
47, 51, 55, 75, 78, 80, 88, 93, 96, 107, 110, 112
91
48, 52, 56, 76, 77, 81, 87, 94, 97, 108, 109, 113
92
49, 53, 57, 76, 78, 82, 88, 94, 98, 108, 110, 114
93
50, 51, 58, 75, 79, 80, 89, 90, 99, 107, 111, 112
94
52, 53, 61, 76, 81, 82, 91, 92, 100, 108, 113, 114
95
54, 59, 62, 77, 79, 83, 89, 97, 101, 109, 111, 115
96
55, 60, 63, 78, 80, 84, 90, 98, 102, 110, 112, 116
97
56, 59, 64, 77, 81, 83, 91, 95, 103, 109, 113, 115
98
57, 60, 65, 78, 82, 84, 92, 96, 104, 110, 114, 116
99
58, 66, 67, 79, 80, 85, 93, 101, 102, 111, 112, 117
100
61, 68, 69, 81, 82, 86, 94, 103, 104, 113, 114, 118
101
62, 66, 70, 79, 83, 85, 95, 99, 105, 111, 115, 117
102
63, 67, 71, 80, 84, 85, 96, 99, 106, 112, 116, 117
103
64, 68, 72, 81, 83, 86, 97, 100, 105, 113, 115, 118
104
65, 69, 73, 82, 84, 86, 98, 100, 106, 114, 116, 118
105
70, 72, 74, 83, 85, 86, 101, 103, 106, 115, 117, 118
106
71, 73, 74, 84, 85, 86, 102, 104, 105, 116, 117, 118
107
75, 87, 88, 89, 90, 93, 108, 109, 110, 111, 112, 119
108
76, 87, 88, 91, 92, 94, 107, 109, 110, 113, 114, 119
109
77, 87, 89, 91, 95, 97, 107, 108, 111, 113, 115, 119
110
78, 88, 90, 92, 96, 98, 107, 108, 112, 114, 116, 119
111
79, 89, 93, 95, 99, 101, 107, 109, 112, 115, 117, 119
112
80, 90, 93, 96, 99, 102, 107, 110, 111, 116, 117, 119
113
81, 91, 94, 97, 100, 103, 108, 109, 114, 115, 118, 119
114
82, 92, 94, 98, 100, 104, 108, 110, 113, 116, 118, 119
115
83, 95, 97, 101, 103, 105, 109, 111, 113, 117, 118, 119
116
84, 96, 98, 102, 104, 106, 110, 112, 114, 117, 118, 119
117
85, 99, 101, 102, 105, 106, 111, 112, 115, 116, 118, 119
118
86, 100, 103, 104, 105, 106, 113, 114, 115, 116, 117, 119
119
107, 108, 109, 110, 111, 112, 113, 114, 115, 116, 117, 118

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
