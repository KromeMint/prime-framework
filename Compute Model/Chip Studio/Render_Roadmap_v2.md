# Chip Studio render roadmap — v2

Written 2026-08-02, after three rounds of seam fixes that each traded one
failure for another. This is a plan derived from measurement, not another patch.

**Changes from v1:** added section 6, "Moving cells in a radius", and folded it
into the order of work in section 5. Everything else is unchanged from v1.

---

## 0. What is actually wrong, measured

### 0.1 Seam ink grows ~31x per generation

Feed links are drawn parent-centre to child-centre. Both terms grow with depth:
count as `12^g`, length as `SHELL_GROWTH^(g-1)`. Measured at depth 4:

| gen | links  | length each | total ink |
|-----|--------|-------------|-----------|
| 1   | 12     | 3.2         | 38        |
| 2   | 144    | 5.1         | 734       |
| 3   | 1,728  | 13.3        | 22,982    |
| 4   | 20,736 | 34.6        | 717,466   |

Generation 4 carries **19,000x** the line-length of generation 1, in a scene
whose whole extent is ~55 units. The seams are not decorating the structure;
by drawn length they ARE the structure.

**Consequence: the opacity ramp cannot work.** `SEAM_RAMP` dims generation 4 to
0.18 — a factor of ~5 against a 19,000x excess. Three attempts have now failed
for this reason and a fourth tuning of colour or alpha will fail the same way.
The fix must reduce COUNT or LENGTH.

### 0.2 The two failures were the same bug seen from opposite ends

- Before `SHELL_GROWTH`: step shrank by `0.62^(g-1)`, a convergent series, so
  every generation landed at radius 3.2-3.86 and groups of radius 1.0 all
  interpenetrated. Seams were short; the *nodes* were the hairball.
- After `SHELL_GROWTH = 2.6`: generations separate properly (3.2, 5.8, 14.2,
  36.7, 95.2) but seam length grows at the same rate as the radius, so the
  *seams* became the hairball.

Both are the same underlying fact: **a 12-ary tree of depth 4+ has no readable
3-D spatial embedding at uniform scale.** 22,621 groups cannot be shown as
22,621 positioned objects with their connections. Any layout either overlaps
them or spreads them until the links dominate.

So the roadmap stops trying to find the layout that works, and instead makes
depth a thing you *navigate* rather than a thing you *render all of*.

### 0.3 Tests have been green through all three failures

Every round passed a growing suite (36 -> 44 -> 48 -> 51) while the view was
unusable, because the assertions count geometry: seam segments exist, widths are
uniform, shells separate. None measures whether the result can be READ. Two
screenshots caught what 51 tests did not. Section 4 addresses this directly.

---

## 1. Seams — reduce count and length, not alpha

**Target: total seam ink bounded and roughly constant across depth**, instead of
growing 31x per generation.

### 1.1 Seams only for full-detail groups (default)

Groups drawn as glyphs already encode the tree in their POSITION — a child sits
on a shell outside its parent, in its parent's direction. The link adds little
and costs everything. At depth 4 this is 156 seams instead of 22,620: a **145x**
ink reduction, and it is the single highest-value change.

### 1.2 Stub seams for glyph generations (optional, off by default)

When the far links are wanted, draw only a short segment leaving the child
toward its parent — length capped at ~1 group radius rather than 34.6. Direction
and fan-out stay legible; the line stops before it crosses the interior. Ink
becomes `12^g x 1.0` instead of `12^g x 34.6`, a 35x cut on top of any culling.

### 1.3 A seam-depth control

Spinbox "seams to generation N", default = the deepest full-detail generation.
Makes the trade explicit and user-owned instead of a constant I keep guessing.

### 1.4 Keep, but demote, the generation ramp

`SEAM_RAMP` stays for the few generations still drawn — it is genuinely useful
at 156 seams. It was never the wrong idea, only wildly insufficient alone.

---

## 2. Vertex colouring — black base, colour is state

### 2.1 The model

- **Inactive = true black `#000000`.** Not dark grey.
- A vertex takes colour ONLY from wave state.
- Sources are additive primaries; overlaps mix (R+G = yellow, R+G+B = white).
  This machinery already exists in `wave_layers()` and is tested.

### 2.2 The consequence to accept deliberately

Background is `#080b14`, so true-black vertices are **invisible against it**.
That is the point — the lattice reads as dark until the wave lights it — but it
means **edges become the only structural cue**. Two requirements follow:

- Edges must stay on by default in this mode, or the view is empty.
- Edge colour must be visible against near-black: the current `faint` `#2f4f7a`
  at 0.35 is close to invisible. This mode needs its own edge floor.

### 2.3 Role colouring becomes a mode, not the default

Roles (centre, seam, belt, fold...) are a different question from wave state and
they currently compete for the same channel. Make it an explicit selector:

| mode | inactive vertex | lit vertex |
|------|-----------------|------------|
| Wave (new default) | `#000000` | source colour, additive |
| Roles | role colour | wave colour on top |
| Structure | dim uniform | none |

### 2.4 Do not regress the additive mixing

`test_overlap_produces_additive_mixes` and the primaries tests must keep
passing. Black is a new base, not a replacement for the mixing logic.

---

## 3. Interaction — preserve picking, ADD loops

### 3.1 Vertex picking for injection — preserve

Working now: actors are `pickable=True`, `_pick_points`/`_pick_ids` rebuild each
render, `on_pick` maps a click to a 0-119 node index. Two risks from this
roadmap:

- Section 2 makes vertices black; they must stay **pickable while invisible**.
  VTK picks geometry, not colour, so this works — but it needs a test, because
  a user cannot click what they cannot see. Consider a hover highlight.
- Section 1 changes actor composition; `_register_pick` must keep being called
  from every point path.

### 3.2 Loop selection — this does NOT exist in Chip Studio

Correcting an assumption rather than quietly implementing: `grep -n "loop"
chip_studio.py` returns **nothing**. Loop highlighting lives in the 600-Cell
Studio (`show_loop_check`, "Clock loops (4 x 30)") and the primitive is
`Lattice.loop_of(i)` in `lattice_structure.py`.

So this is a **port, not a preservation**. Plan:

- Add "Highlight clock loop of selected node" to Chip Studio.
- On pick, offer both: inject here, and/or show this node's 30-loop.
- Loop drawn as a distinct hue at `EDGE_WIDTH`, consistent with colour-only
  encoding.
- At depth >= 3, highlight the loop in the hub group only — 22,621 copies of a
  30-cycle is exactly the ink problem of section 0.1 again.

---

## 4. Verification — assert legibility, not just existence

The gap that let three failures ship. New assertion classes:

### 4.1 Ink budget

Total drawn line length, per generation and overall, must stay under a bound
that scales with scene extent rather than with `12^g`. This one test would have
caught all three seam failures.

### 4.2 Occlusion

Fraction of full-detail group points that are unoccluded from the default
camera. The orange ball would have failed instantly.

### 4.3 Screenshot checkpoints

Render offscreen to PNG at depths 1-5 and keep them in the repo. Cheap, and the
only thing that has actually caught these failures so far.

### 4.4 Honesty checks

Report must state truncation wherever it happens: `FRONTIER_CAP` (depth 5 shows
under 20% of the true tree), `EDGE_GROUP_CAP`, LOD glyph sampling, and any new
seam culling from section 1.

---

## 5. Order of work

1. **1.1 seams for full-detail groups only** — 145x ink cut, smallest change,
   fixes the reported symptom
2. **4.1 ink-budget assertion** — lock it in before building further
3. **6.1 group identity in the pick table** — prerequisite for 6 and cheap
4. **2.1-2.3 black base + wave colour + mode selector**
5. **3.1 picking test while invisible** — before the black base can regress it
6. **6.2 per-shell radial scrub** — the highest-value half of section 6
7. **3.2 loop port from the 600-Cell Studio**
8. **6.3 move a selected cell along its radius**
9. **1.2-1.3 stub seams and seam-depth control**
10. **4.2-4.3 occlusion and screenshot checkpoints**

Steps 1-2 address what the screenshot showed. Steps 3-8 are the requested
feature work. Steps 9-10 are what stops the next round of this.

---

## 6. Moving cells in a radius

Requested after the depth-4 screenshot. It is also the honest answer to section
0.2: there is no single correct layout, so the layout should be **adjustable by
the person looking at it** rather than fixed by a constant I keep re-guessing.
`SHELL_GROWTH` has now been wrong in both directions (0.62 collapsed the tree,
2.6 stretched the seams). A control replaces the guess.

### 6.1 Prerequisite — the pick table discards group identity

Today `_register_pick` stores only the node index within its group:

```python
self._pick_ids.append(idx % CM.GROUP_NODES)      # 0-119, group identity lost
```

That is correct for injection, which wants a 0-119 node, but it makes "which
CELL did I click" unanswerable. Before anything in this section works, the table
needs a parallel `_pick_groups` array holding the group index, and `on_pick`
needs to return both. Small change, blocks everything below, worth doing first.

### 6.2 Per-shell radial scrub — move a whole generation in or out

A per-generation radius multiplier, applied on top of `SHELL_GROWTH`:

```
r_g_effective = r_g * shell_scale[g]        # default 1.0
```

Exposed as one slider per generation (depth is at most 6, so at most 7 sliders),
or a single slider that applies to the selected generation. Dragging generation
4 inward collapses the long seams; dragging it outward separates the shells.

This is the highest-value half of the section, because it directly attacks the
ink problem of 0.1: seam length is proportional to shell separation, so scrubbing
a generation inward cuts its seam ink proportionally. It gives you a live handle
on exactly the trade I have been guessing at.

### 6.3 Move an individual cell along its radius

With 6.1 in place: click a cell, then move it in or out along its own radial
direction (the vector from the hub through its centre). Stored as a sparse
override, since 22,621 groups cannot each carry state:

```
self._cell_offsets: dict[int, float] = {}     # group index -> radial delta
```

Applied after layout, before rendering. Empty by default, so the default view is
exactly what it is today.

Radial-only movement is deliberate. Free 3-D dragging needs a drag plane, depth
disambiguation, and undo, and it would let cells be placed in positions that
misrepresent the geometry. Sliding along the radius keeps every cell on its own
spoke, so the picture stays true to the architecture while decluttering.

### 6.4 What must follow a moved cell

- **Seam endpoints.** Feed links are parent-centre to child-centre; both ends
  must track overrides or the links will point into empty space.
- **Descendants.** Moving a cell should move its subtree, or the tree visibly
  tears. Needs the parent map that 6.1's group identity provides.
- **The pick table.** Rebuilt each render, so it follows automatically — but
  only if overrides are applied BEFORE `_register_pick`, not after.
- **Nothing in the model.** This is presentation only. No layout override may
  reach `chip_model.py`, the round counts, or the economics — moving a cell on
  screen must never change a reported number.

### 6.5 Reset, and honesty

- A "reset layout" button clearing all overrides.
- When any override is active, the report must say so. A moved layout is no
  longer the architecture's own geometry, and a screenshot of it should not be
  mistakable for one. Same rule as 4.4.

### 6.6 Open question

"Move cells in a radius" could also mean *select every cell within radius R of a
point and act on them* — a spatial selection tool rather than a movement one.
Sections 6.2-6.3 implement the movement reading. If selection-by-radius is what
is wanted, it is a smaller and separate change: sphere test against the pick
table, then apply role/visibility/highlight to the hit set. Say which and it
gets built; the 6.1 prerequisite is the same either way.
