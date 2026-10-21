"""
Render assertions — what actually reaches the renderer.

WHY THIS EXISTS
---------------
Three rendering defects shipped and were reported as fixed before anyone
noticed, because the existing suite covers the MODEL and not the VIEW:

  1. the single-group view passed lit=None, so it drew no wave at all;
  2. the radial LOD path ignored multi-source colouring entirely;
  3. a patch that was supposed to fix (2) silently failed to apply — the string
     did not match, str.replace returned the text unchanged, and the old
     single-colour code kept running.

Every one of those is invisible to a test that calls a method and checks its
return value. They are only visible by asking the RENDERER what it is holding.
So these tests render, then walk the vtkActors and assert on the colours and
point counts that actually arrived.

If a wave stops advancing, or a view silently drops a colour, or a patch fails
to apply, one of these fails.
"""
import os

import numpy as np
import pytest

pytest.importorskip("PySide6")
from PySide6.QtWidgets import QApplication          # noqa: E402

import chip_studio as CS                            # noqa: E402

# The palette the app declares. Rounded to 2dp because VTK stores floats.
RED, GREEN, BLUE = (1.0, 0.13, 0.13), (0.13, 1.0, 0.13), (0.25, 0.38, 1.0)
YELLOW, MAGENTA, CYAN, WHITE = ((1.0, 1.0, 0.13), (1.0, 0.25, 1.0),
                                (0.13, 1.0, 1.0), (1.0, 1.0, 1.0))
PRIMARIES = {RED: "red", GREEN: "green", BLUE: "blue"}
MIXES = {YELLOW: "R+G", MAGENTA: "R+B", CYAN: "G+B", WHITE: "R+G+B"}
WAVE_SINGLE = {(1.0, 0.88, 0.4), (1.0, 0.82, 0.4), (1.0, 0.95, 0.69)}


@pytest.fixture(scope="module")
def app():
    if not (os.environ.get("DISPLAY") or os.environ.get("WAYLAND_DISPLAY")):
        pytest.skip("no display; render assertions need a live GL context")
    return QApplication.instance() or QApplication([])


@pytest.fixture(scope="module")
def win(app):
    w = CS.ChipStudio()
    w.show()
    return w


def _hex_to_rgb(h: str) -> tuple:
    h = h.lstrip("#")
    return tuple(round(int(h[i:i + 2], 16) / 255.0, 2) for i in (0, 2, 4))


def rendered(win) -> dict:
    """
    {rounded colour: total points} for what the WAVE drew.

    Reads the app's own record of its wave layers rather than scraping every
    actor by colour. Colour-scraping is ambiguous — #ffd166 is both a wave
    trail and the Cell-centres role, and white appears in default actors — so
    it produced false failures on the first run of this file.
    """
    out = {}
    for colour, n in getattr(win, "_wave_actors", []):
        c = _hex_to_rgb(colour)
        out[c] = out.get(c, 0) + n
    return out


def wave_points(win) -> int:
    return sum(n for _c, n in getattr(win, "_wave_actors", []))


TRAIL_COLOURS = {"#8899aa", "#ffd166"}


def front_points(win) -> int:
    """
    Points in the ADVANCING FRONT only, excluding the trail.

    Mutation testing showed why this is needed: freezing the front while the
    trail kept growing passed every total-count assertion. The trail grows
    monotonically whatever the front does, so it cannot witness advance.
    """
    return sum(n for c, n in getattr(win, "_wave_actors", [])
               if c not in TRAIL_COLOURS)


VIEWS = [
    ("Single group (120 nodes)", None),
    ("Tower (stacked scales)", None),
    ("Radial cluster (hub + 12)", 1),
    ("Radial cluster (hub + 12)", 2),
    ("Radial cluster (hub + 12)", 4),
]


def configure(win, view, depth, sources="", t=0, stagger=0):
    """
    stagger defaults to 0 (simultaneous) so colour tests stay independent of it.

    The app's own default is 1, and that is correct behaviour — a staggered
    source has not fired yet at low t, so asserting "all three primaries at
    t=1" fails for a legitimate reason. Six tests here did exactly that after
    staggering was added, because the feature landed without this harness being
    re-run. Colour-mixing and source-ordering are separate claims, so they are
    now separately controlled: these tests pin stagger off, and
    test_stagger_delays_each_source covers the ordering itself.
    """
    win.view_mode.setCurrentText(view)
    if depth is not None:
        win.radial_depth.setValue(depth)
    win.wave_active.setChecked(True)
    win.extra_sources.setText(sources)
    win.stagger.setValue(stagger)
    win.wave_frame = t
    win.render_scene(False)


# --------------------------- the wave exists -------------------------------- #

@pytest.mark.parametrize("view,depth", VIEWS)
def test_every_view_draws_a_wave(win, view, depth):
    """
    Regression 1: the single-group view passed lit=None and drew nothing.
    A view that renders no wave colour at all has silently lost propagation.
    """
    configure(win, view, depth, t=2)
    assert wave_points(win) > 0, f"{view} d={depth} rendered no wave"


@pytest.mark.parametrize("view,depth", VIEWS)
def test_the_wave_advances_with_time(win, view, depth):
    """A frozen wave looks identical to a working one in a screenshot."""
    counts = []
    for t in (0, 2, 4):
        configure(win, view, depth, t=t)
        counts.append(wave_points(win))
    assert counts[-1] > counts[0], f"{view} d={depth} wave did not advance: {counts}"


@pytest.mark.parametrize("view,depth", VIEWS)
def test_the_FRONT_advances_not_just_the_trail(win, view, depth):
    """
    The trail grows no matter what the front does, so a frozen wavefront slips
    past any total-count assertion. Watch the front itself.
    """
    fronts = []
    for t in (1, 2, 3):
        configure(win, view, depth, t=t)
        fronts.append(front_points(win))
    assert len(set(fronts)) > 1, (
        f"{view} d={depth} front never changed across ticks: {fronts}")


def test_wave_disappears_when_switched_off(win):
    configure(win, "Single group (120 nodes)", None, t=3)
    assert wave_points(win) > 0
    win.wave_active.setChecked(False)
    win.render_scene(False)
    assert wave_points(win) == 0


# --------------------------- multi-source colour ---------------------------- #

@pytest.mark.parametrize("view,depth", VIEWS)
def test_three_sources_render_three_primaries(win, view, depth):
    """
    Regressions 2 and 3: the radial paths ignored multi-source colouring, and
    the patch meant to fix it silently failed to apply.
    """
    configure(win, view, depth, sources="0, 40", t=1)
    assert len(win.injection_sources()) == 3
    seen = rendered(win)
    found = {PRIMARIES[c] for c in PRIMARIES if seen.get(c)}
    assert found == {"red", "green", "blue"}, (
        f"{view} d={depth} rendered primaries {found or 'none'}")


def test_overlap_produces_additive_mixes(win):
    """Where two sources meet, the colour must be their sum."""
    configure(win, "Single group (120 nodes)", None, sources="0, 40", t=2)
    seen = rendered(win)
    mixes = {MIXES[c] for c in MIXES if seen.get(c)}
    assert mixes, "no additive mix rendered where waves overlap"
    assert mixes <= {"R+G", "R+B", "G+B", "R+G+B"}


def test_single_source_never_mixes(win):
    """
    BFS shells are disjoint, so one source cannot overlap itself. A mix here
    would mean the colouring is keyed on something other than source identity.
    """
    configure(win, "Single group (120 nodes)", None, sources="", t=3)
    seen = rendered(win)
    assert not {c for c in MIXES if seen.get(c)}


def test_stagger_delays_each_source(win):
    """
    The feature that broke the six colour tests, now covered directly.

    With stagger=1 the sources enter one tick apart, so the count of distinct
    primaries must grow with t rather than all appearing at once. This is the
    assertion whose absence let staggering land without the harness noticing.
    """
    seen_counts = []
    for t in (0, 1, 2):
        configure(win, "Single group (120 nodes)", None,
                  sources="0, 40", t=t, stagger=1)
        seen = rendered(win)
        seen_counts.append(len({c for c in PRIMARIES if seen.get(c)}))
    assert seen_counts == [1, 2, 3], (
        f"staggered sources should enter one at a time, got {seen_counts}")


def test_simultaneous_fires_every_source_at_once(win):
    """stagger=0 is the degenerate case: all three present from the first tick."""
    configure(win, "Single group (120 nodes)", None,
              sources="0, 40", t=1, stagger=0)
    seen = rendered(win)
    assert len({c for c in PRIMARIES if seen.get(c)}) == 3


def test_picking_actors_are_pickable_and_mapped(win):
    """
    Picking was dead: all 13 actors were created pickable=False, so
    enable_point_picking had nothing to hit and on_pick never fired. A test
    that only called on_pick() directly would have passed throughout.
    """
    configure(win, "Radial cluster (hub + 12)", 2)
    pts, ids, groups = win.pick_table()
    assert len(pts) > 0, "no pickable geometry registered"
    assert len(pts) == len(ids) == len(groups)
    assert ids.min() >= 0 and ids.max() <= 119, "node ids outside 0-119"
    assert any(a.GetPickable() for a in win._actors), "no actor is pickable"


def test_pick_table_keeps_group_identity(win):
    """
    Roadmap 6.1. The table used to store only idx % 120, so "which CELL did I
    click" was unanswerable and every cell-level feature (radial moves,
    per-cell highlights) was blocked. Depth 2 draws 157 groups; the table must
    know all of them, and a pick must land in the right one.
    """
    configure(win, "Radial cluster (hub + 12)", 2)
    pts, ids, groups = win.pick_table()
    assert groups.min() == 0, "hub group missing from the pick table"
    assert len(np.unique(groups)) == 157, (
        f"expected 157 distinct groups, table holds {len(np.unique(groups))}")
    probe = len(pts) - 1                      # a node in the last group drawn
    win.on_pick(pts[probe])
    assert win._picked_group == int(groups[probe])
    # The suite shares one window; later tests assert on the DEFAULT injection
    # source, so put back what the pick above changed.
    win.inject_node.setValue(win.pole)


def test_picking_resolves_a_click_to_the_nearest_node(win):
    """Clicking a node's own coordinates must return that node."""
    configure(win, "Single group (120 nodes)", None)
    pts, ids, _groups = win.pick_table()
    for probe in (0, len(pts) // 3, len(pts) - 1):
        win.on_pick(pts[probe])
        assert win.inject_node.value() == int(ids[probe])


@pytest.mark.parametrize("depth", [3, 4])
def test_edges_survive_the_lod_path(win, depth):
    """
    Regression: the LOD renderer drew edges only when len(full) <= 200, so
    depth 2 (157 groups) kept them and depth 3 (1,885) lost every edge. The
    cap must truncate to the nearest groups, not switch edges off wholesale.
    """
    configure(win, "Radial cluster (hub + 12)", depth)
    win.show_edges.setChecked(True)
    win.render_scene(False)
    lines = sum(a.GetMapper().GetInput().GetNumberOfLines()
                for a in win._actors
                if a.GetMapper() is not None and a.GetMapper().GetInput() is not None)
    assert lines > 0, f"depth {depth} rendered no edges at all"


def test_default_source_is_the_pole(win):
    """
    The spinbox once defaulted to node 0, which collided with a user entering
    0 as an extra source and silently gave two sources instead of three.
    """
    assert win.inject_node.value() == win.pole
    win.extra_sources.setText("")
    assert win.injection_sources() == [win.pole]


# ------------------------------- edges -------------------------------------- #

@pytest.mark.parametrize("depth", [1, 2, 4])
def test_edges_reach_the_renderer_at_every_depth(win, depth):
    configure(win, "Radial cluster (hub + 12)", depth)
    win.show_edges.setChecked(False)
    win.render_scene(False)
    off = len(win.plotter.renderer.actors)
    win.show_edges.setChecked(True)
    win.render_scene(False)
    assert len(win.plotter.renderer.actors) > off, f"no edge actor at depth {depth}"


def test_edge_visibility_changes_colour_not_width(win):
    """
    Edge strength is COLOUR and opacity only. Width used to be the primary cue
    (0.8/1.4/2.2), which is unreadable at depth: thin lines alias away once
    thousands overlap, so 'faint' at depth 3 rendered as nothing rather than as
    faint. This asserted widths differ; it now asserts they do not.
    """
    styles = {lvl: (win.edge_strength.setCurrentText(lvl), win.edge_style())[1]
              for lvl in ("faint", "normal", "strong")}
    assert len({s[0] for s in styles.values()}) == 3      # colours differ
    assert len({s[1] for s in styles.values()}) == 1      # widths do NOT
    assert styles["strong"][2] > styles["faint"][2]       # opacity rises


@pytest.mark.parametrize("depth", [1, 2, 3, 4, 5])
def test_every_node_is_the_same_size_and_every_line_the_same_width(win, depth):
    """
    Uniformity is the contract: size and weight carry NO meaning, colour carries
    all of it. Sizes previously ranged 2.5-15.0 and widths 0.8-2.6, so role,
    wave state, LOD tier and edge strength all competed for the same channel
    and depth read as importance.
    """
    configure(win, "Radial cluster (hub + 12)", depth, t=3)
    win.show_edges.setChecked(True)
    win.show_seams.setChecked(True)
    win.render_scene(False)
    sizes, widths = set(), set()
    for a in win._actors:
        m = a.GetMapper()
        if m is None or m.GetInput() is None:
            continue
        prop = a.GetProperty()
        if m.GetInput().GetNumberOfLines() > 0:
            widths.add(round(prop.GetLineWidth(), 2))
        else:
            sizes.add(round(prop.GetPointSize(), 2))
    # GLYPH_SIZE is the one permitted exception, and it is not a violation of
    # uniformity: a glyph is one point standing for a whole 120-node group the
    # budget could not draw, not a vertex. Drawing glyphs at NODE_SIZE put
    # 71,616 8px squares in a ball of radius 7.4 at depth 5 and buried the
    # structure entirely. Every actual VERTEX is still one size.
    assert sizes <= {CS.NODE_SIZE, CS.GLYPH_SIZE}, \
        f"depth {depth} node sizes {sorted(sizes)}"
    assert widths <= {CS.EDGE_WIDTH}, f"depth {depth} line widths {sorted(widths)}"


@pytest.mark.parametrize("depth", [2, 3, 4, 5])
def test_generations_sit_on_separating_shells(win, depth):
    """
    The hairball. Step used to shrink by 0.62 per generation, a convergent
    series, so generations 1-5 all landed between radius 3.2 and 3.86 -- a
    shell thinner than one group's diameter (groups have radius 1.0). Every
    generation overlapped every other one.

    Each shell must now sit strictly outside the last by more than a group
    diameter, or the tree is not readable as a tree.
    """
    win.view_mode.setCurrentText("Radial cluster (hub + 12)")
    win.radial_depth.setValue(depth)
    full, glyphs, _rep, fg, gg, _links, _lg = win.radial_layout_lod()
    radii = []
    for g in range(depth + 1):
        sel = full[fg == g] if (fg == g).any() else (
            glyphs[gg == g] if (len(gg) and (gg == g).any()) else None)
        if sel is not None and len(sel):
            radii.append(float(np.linalg.norm(sel, axis=1).mean()))
    assert len(radii) == depth + 1, f"missing generations: {radii}"
    for a, b in zip(radii, radii[1:]):
        assert b > a + 2.0, f"generations overlap: {[round(r, 1) for r in radii]}"


@pytest.mark.parametrize("depth", [3, 4, 5])
def test_feed_links_are_drawn_in_the_lod_views(win, depth):
    """
    The bug behind 'edge connections still not working in the higher radius
    views'. Seams were drawn in render_tower and render_radial_full but never
    in render_radial_lod, so from depth 3 up every view showed a cloud of
    unconnected groups. Links are cheap (1,884 segments at depth 3 against
    1.36 M lattice edges) so they are built for EVERY group, glyphs included.
    """
    configure(win, "Radial cluster (hub + 12)", depth)
    win.show_seams.setChecked(True)
    win.render_scene(False)
    links = win.radial_layout_lod()[5]
    assert len(links) > 0, f"depth {depth} produced no feed links"
    assert links.shape[1:] == (2, 3), "links must be (M, 2, 3) segments"


@pytest.mark.parametrize("depth", [3, 4, 5])
def test_seams_are_split_by_generation_and_dimmed_outward(win, depth):
    """
    Depth 4 rendered as an opaque orange ball: generation 4 holds 20,736 of the
    22,621 groups, so 92% of the links sat in the outermost shell and drawn in
    one bright hue at full opacity they buried everything inside.

    Each generation must now be its own actor, dimming outward, so near
    structure shows through far structure — using colour and opacity only, with
    line width fixed.
    """
    configure(win, "Radial cluster (hub + 12)", depth)
    win.show_seams.setChecked(True)
    win.render_scene(False)
    link_gen = win.radial_layout_lod()[6]
    assert sorted(set(link_gen.tolist())) == list(range(1, depth + 1))
    # Links per generation are 12x the PARENTS ACTUALLY EXPANDED, which is not
    # 12**g once FRONTIER_CAP bites. An earlier version of this test asserted
    # 12**g and failed at depth 5 (49,152 vs 248,832) — the assertion was wrong,
    # but it exposed that deep views show under 20% of the real tree.
    parents = 1
    for g in range(1, depth + 1):
        expected = parents * 12
        assert int((link_gen == g).sum()) == expected, (
            f"generation {g}: expected {expected:,}")
        parents = min(expected, CS.FRONTIER_CAP)
    alphas = [CS.SEAM_RAMP[min(g, len(CS.SEAM_RAMP)) - 1][1]
              for g in range(1, depth + 1)]
    assert alphas == sorted(alphas, reverse=True), \
        f"seam opacity must fall outward, got {alphas}"


@pytest.mark.parametrize("depth", [3, 4, 5])
def test_renderer_draws_only_full_detail_seams(win, depth):
    """
    Roadmap 1.1, at the renderer. The layout COMPUTES every feed link (22,620
    at depth 4) but the renderer must DRAW only the ones whose child is a
    full-detail group (156) — a 145x count cut and ~1000x ink cut. SEAM_RAMP
    was a factor of ~5 against a 19,000x per-generation ink excess; culling is
    what actually fixes the orange hairball, and this pins it at the layer
    where the three previous failures lived. The pure-side ink bound is
    test_radial_layout.test_drawn_seam_ink_is_bounded_across_depth.
    """
    configure(win, "Radial cluster (hub + 12)", depth)
    win.show_seams.setChecked(True)
    win.render_scene(False)
    computed = len(win.radial_layout_lod()[5])
    assert win._seam_segments == 156, (
        f"depth {depth} drew {win._seam_segments} seams, expected 156")
    assert computed > win._seam_segments * 10, (
        "computed link set collapsed — culling has nothing to choose from")


# --------------------------- colour modes (roadmap 2) ----------------------- #
#
# The base-vertex actors are the PICKABLE point actors: wave layers and glyphs
# are drawn pickable=False, edges and seams are lines. That distinction is what
# lets these tests read "what colour is the lattice itself" off the renderer
# without colour-scraping every actor (the ambiguity that bit rendered()).

def base_vertex_colours(win) -> set:
    cols = set()
    for a in win._actors:
        m = a.GetMapper()
        if m is None or m.GetInput() is None:
            continue
        if m.GetInput().GetNumberOfLines() > 0:
            continue
        if not a.GetPickable():
            continue
        cols.add(tuple(round(c, 2) for c in a.GetProperty().GetColor()))
    return cols


def test_wave_mode_is_the_default_with_true_black_vertices(win):
    """
    Roadmap 2.1: colour is state. In the default mode an inactive vertex is
    #000000 — not dark grey — so the lattice reads as dark until the wave
    lights it, and every visible colour on a vertex MEANS something.
    """
    assert win.colour_mode.currentText().startswith("Wave")
    configure(win, "Single group (120 nodes)", None, t=2)
    assert wave_points(win) > 0, "black base must not suppress the wave itself"
    # The single-group view draws wave layers through _add_points, which is
    # pickable — so read the base with the wave off or the filter sweeps in
    # wave colours and the assertion tests the wrong thing.
    win.wave_active.setChecked(False)
    win.render_scene(False)
    assert base_vertex_colours(win) == {(0.0, 0.0, 0.0)}, (
        "wave mode must draw every base vertex true black")
    win.wave_active.setChecked(True)


def test_black_vertices_stay_pickable_while_invisible(win):
    """
    Roadmap 3.1. VTK picks geometry, not colour, so black-on-black vertices
    should still resolve a click — but that is exactly the kind of claim that
    dies silently, so it is pinned here at the pick table.
    """
    configure(win, "Single group (120 nodes)", None)
    assert win.colour_mode.currentText().startswith("Wave")
    pts, ids, _groups = win.pick_table()
    assert len(pts) > 0, "wave mode registered no pickable geometry"
    probe = len(pts) // 2
    win.on_pick(pts[probe])
    assert win.inject_node.value() == int(ids[probe])
    win.inject_node.setValue(win.pole)          # shared window: restore


def test_roles_mode_restores_role_colours(win):
    """Roadmap 2.3: roles become a mode. Selecting it must bring the old
    role-coloured base back, with no black remaining."""
    win.colour_mode.setCurrentText("Roles (colour base)")
    try:
        configure(win, "Single group (120 nodes)", None)
        win.wave_active.setChecked(False)       # same pickable-wave caveat
        win.render_scene(False)
        cols = base_vertex_colours(win)
        assert (0.0, 0.0, 0.0) not in cols, "roles mode still drew black vertices"
        assert len(cols) >= 3, f"expected several role colours, got {cols}"
    finally:
        win.wave_active.setChecked(True)
        win.colour_mode.setCurrentText("Wave (black base)")


def test_structure_mode_draws_no_wave_and_one_dim_colour(win):
    """Roadmap 2.3: Structure is geometry only — one dim uniform vertex
    colour, and NO wave even while the wave is active."""
    win.colour_mode.setCurrentText("Structure (dim base)")
    try:
        configure(win, "Single group (120 nodes)", None, t=3)
        assert wave_points(win) == 0, "structure mode must not draw the wave"
        cols = base_vertex_colours(win)
        assert len(cols) == 1 and (0.0, 0.0, 0.0) not in cols, (
            f"structure mode wants one dim uniform colour, got {cols}")
    finally:
        win.colour_mode.setCurrentText("Wave (black base)")


def test_wave_mode_floors_faint_edges(win):
    """
    Roadmap 2.2: black vertices make edges the only structural cue, so wave
    mode may not let 'faint' edges (#2f4f7a at 0.35, near invisible on this
    background) stay below its floor. Roles mode keeps the original faint.
    """
    win.edge_strength.setCurrentText("faint")
    try:
        assert win.colour_mode.currentText().startswith("Wave")
        _c, _w, op = win.edge_style()
        assert op >= 0.5, f"wave mode faint edges below the floor: opacity {op}"
        win.colour_mode.setCurrentText("Roles (colour base)")
        c, _w, op = win.edge_style()
        assert (c, op) == ("#2f4f7a", 0.35), "roles mode lost the true faint"
    finally:
        win.colour_mode.setCurrentText("Wave (black base)")
        win.edge_strength.setCurrentText("normal")


def test_wave_mode_dims_unlit_glyphs(win):
    """
    Found by screenshot with 129 tests green: at depth 4 the UNLIT glyphs
    (#7bdff2) were the brightest thing on screen, burying the active core —
    the exact inversion of wave mode's 'colour is state'. Inactive far field
    must be recessive; only lit glyphs may glow.
    """
    bright = _hex_to_rgb("#7bdff2")
    def glyph_cols():
        return {tuple(round(c, 2) for c in a.GetProperty().GetColor())
                for a in win._actors
                if a.GetMapper() is not None
                and a.GetMapper().GetInput() is not None
                and a.GetMapper().GetInput().GetNumberOfLines() == 0
                and round(a.GetProperty().GetPointSize(), 2) == CS.GLYPH_SIZE}
    configure(win, "Radial cluster (hub + 12)", 4, t=0)
    assert win.colour_mode.currentText().startswith("Wave")
    assert bright not in glyph_cols(), (
        "wave mode still draws unlit glyphs at full brightness")
    assert glyph_cols(), "no glyphs drawn at depth 4 — the assertion saw nothing"
    win.colour_mode.setCurrentText("Roles (colour base)")
    try:
        win.render_scene(False)
        assert bright in glyph_cols(), "roles mode lost its bright glyphs"
    finally:
        win.colour_mode.setCurrentText("Wave (black base)")


# ------------------------------- injection ---------------------------------- #

def test_injection_node_changes_which_nodes_light(win):
    """Vertex-transitivity keeps the COUNT equal; the SET must still differ."""
    configure(win, "Single group (120 nodes)", None, t=2)
    win.inject_node.setValue(win.pole)
    a = set(win.lattice.causal_shells(win.pole)[2])
    win.inject_node.setValue(40)
    b = set(win.lattice.causal_shells(40)[2])
    assert len(a) == len(b)
    assert a != b


def test_continuous_injection_puts_several_fronts_in_flight(win):
    win.inject_every.setValue(3)
    live = win.live_depths(9, 5)
    assert len(live) >= 2, f"expected several wavefronts, got {sorted(live)}"
    win.inject_every.setValue(0)
    assert win.live_depths(3, 5) == {0, 1, 2, 3}
