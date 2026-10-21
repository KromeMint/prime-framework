"""
Legibility assertions on the radial layout — pure, headless, no GL context.

WHY THIS EXISTS
---------------
Three seam-rendering failures shipped while 51 tests stayed green, because
every assertion counted geometry (seams exist, widths uniform, shells
separate) and none measured whether the result could be READ. The killer
number was never computed: total drawn line length grows as
12^g * SHELL_GROWTH^(g-1) — ~31x per generation — so generation 4 carried
19,000x the ink of generation 1 and no opacity ramp could survive it. Two
screenshots caught what the suite did not.

These tests hold the INK BUDGET (roadmap 4.1): the drawn seam ink must be
bounded and roughly constant across depth, instead of exploding with the
group count. They run against radial_layout.py directly, so no window, no
display and no VTK is needed — which is exactly why the geometry was
extracted from chip_studio.py in the first place.
"""
import numpy as np
import pytest

import chip_model as CM
import radial_layout as RL
from lattice_structure import Lattice
from main import build_600_cell_vertices, build_edges

SPREAD = 3.2            # the app's default radial spread
BUDGET = 200_000        # the app's default LOD point budget


@pytest.fixture(scope="module")
def lattice():
    v = build_600_cell_vertices()
    return Lattice(v, build_edges(v))


@pytest.fixture(scope="module")
def pole(lattice):
    return int(np.argmax(lattice.vertices[:, 0]))


@pytest.fixture(scope="module")
def dirs(lattice, pole):
    _members, d = CM.cell_directions(lattice, pole)
    return np.asarray(d)


@pytest.fixture(scope="module")
def members(lattice, pole):
    m, _d = CM.cell_directions(lattice, pole)
    return m


def lod(dirs, depth, budget=BUDGET):
    return RL.build_lod(dirs, SPREAD, depth, budget)


# ------------------------------ ink budget --------------------------------- #

def test_drawn_seam_ink_is_bounded_across_depth(dirs):
    """
    THE test whose absence let three failures ship (roadmap 4.1).

    Uncupped seam ink grows ~31x per generation (38 -> 734 -> 23k -> 717k at
    depths 1-4). The DRAWN set — links to full-detail children only — must
    stay roughly constant once the budget saturates, because the full-detail
    set itself is budget-bounded. If a change makes drawn ink scale with
    12^g again, this fails before a screenshot has to catch it.
    """
    inks = {d: RL.seam_ink(lod(dirs, d).drawn_links()[0]) for d in (2, 3, 4, 5)}
    for d in (3, 4, 5):
        assert inks[d] <= inks[2] * 1.5, (
            f"drawn seam ink grew with depth: {inks}")


def test_drawn_ink_is_a_tiny_fraction_of_uncupped_ink_at_depth_4(dirs):
    """The cut is the point: 156 links of 22,620, ~0.1% of the ink."""
    L = lod(dirs, 4)
    drawn = RL.seam_ink(L.drawn_links()[0])
    total = RL.seam_ink(L.links)
    assert total > 500_000, "uncupped ink lost its meaning as a control"
    assert drawn < total / 100, (
        f"culling no longer cuts ink: drawn {drawn:,.0f} of {total:,.0f}")


def test_uncapped_ink_explosion_is_still_measured(dirs):
    """
    The layout must keep BUILDING every link even though few are drawn:
    culling is a draw decision, and the stub-seam and seam-depth features
    (roadmap 1.2-1.3) need the full set to exist.
    """
    L = lod(dirs, 4)
    assert len(L.links) == 12 + 144 + 1_728 + 20_736
    by_gen = RL.ink_by_generation(L.links, L.link_gen)
    assert by_gen[4] > 100 * by_gen[1], "the measured explosion disappeared"


def test_seam_culling_keeps_only_full_detail_children(dirs):
    """Roadmap 1.1: at depth 4 with the default budget, 156 seams, not 22,620."""
    L = lod(dirs, 4)
    drawn, drawn_gen = L.drawn_links()
    assert len(drawn) == 156
    assert set(drawn_gen.tolist()) == {1, 2}
    # the explicit seam-depth override (roadmap 1.3) widens the set
    to3, _ = L.drawn_links(to_gen=3)
    assert len(to3) == 12 + 144 + 1_728


# ------------------------------- shells ------------------------------------ #

@pytest.mark.parametrize("depth", [2, 3, 4, 5])
def test_generations_sit_on_separating_shells(dirs, depth):
    """
    The hairball, asserted at the pure level. Each generation's mean radius
    must sit outside the last by more than a group diameter.
    """
    L = lod(dirs, depth)
    radii = []
    for g in range(depth + 1):
        sel = (L.full[L.full_gen == g] if (L.full_gen == g).any()
               else L.glyphs[L.glyph_gen == g])
        assert len(sel), f"generation {g} missing"
        radii.append(float(np.linalg.norm(sel, axis=1).mean()))
    for a, b in zip(radii, radii[1:]):
        assert b > a + 2 * RL.GROUP_RADIUS, (
            f"generations overlap: {[round(r, 1) for r in radii]}")


def test_links_join_actual_group_centres(dirs):
    """Every link's endpoints must be real group positions, parent to child."""
    L = lod(dirs, 3)
    centres = {tuple(np.round(p, 6)) for p in
               np.vstack([L.full, L.glyphs])}
    for seg in L.links[:: max(1, len(L.links) // 200)]:      # sample
        assert tuple(np.round(seg[0], 6)) in centres, "link start floats free"
        assert tuple(np.round(seg[1], 6)) in centres, "link end floats free"


# ---------------------------- group identity ------------------------------- #

def test_group_ids_are_unique_and_rooted_at_the_hub(dirs):
    """Roadmap 6.1's prerequisite: every group has a stable identity."""
    L = lod(dirs, 4)
    ids = np.concatenate([L.full_ids, L.glyph_ids])
    assert len(np.unique(ids)) == len(ids), "duplicate group ids"
    assert L.full_ids[0] == 0 and L.full_parent[0] == -1, "hub must be id 0"


def test_parents_are_one_generation_up(dirs):
    L = lod(dirs, 3)
    gen_of = {int(i): int(g) for i, g in
              zip(np.concatenate([L.full_ids, L.glyph_ids]),
                  np.concatenate([L.full_gen, L.glyph_gen]))}
    for ids, gens, parents in ((L.full_ids, L.full_gen, L.full_parent),
                               (L.glyph_ids, L.glyph_gen, L.glyph_parent)):
        for i, g, p in zip(ids, gens, parents):
            if p == -1:
                assert g == 0
            else:
                assert gen_of[int(p)] == int(g) - 1, (
                    f"group {i} (gen {g}) claims parent {p} "
                    f"(gen {gen_of[int(p)]})")


# ---------------------------- exact layout --------------------------------- #

def test_build_full_parents_are_absolute_indices(dirs, members):
    """
    The old layout stored parent as an index within the parent's generation,
    forcing a _parent_index() reconstruction at the call site. Now it must BE
    the index into the list, so seams and cell-moves read it directly.
    """
    groups = RL.build_full(dirs, members, SPREAD, 2)
    assert len(groups) == 1 + 12 + 144
    assert groups[0]["parent"] is None
    for i, g in enumerate(groups[1:], start=1):
        parent = groups[g["parent"]]
        assert parent["gen"] == g["gen"] - 1
        # the child sits exactly one shell step from its parent
        gap = np.linalg.norm(g["offset"] - parent["offset"])
        step = RL.shell_step(g["gen"], SPREAD)
        assert abs(gap - step) < 1e-9, f"group {i} off its shell"


def test_full_and_lod_layouts_agree_where_both_are_exact(dirs, members):
    """Two builders, one geometry: at depth 2 their positions must match."""
    groups = RL.build_full(dirs, members, SPREAD, 2)
    L = lod(dirs, 2)
    a = np.sort(np.linalg.norm([g["offset"] for g in groups], axis=1))
    b = np.sort(np.linalg.norm(L.full, axis=1))
    assert np.allclose(a, b), "exact and LOD layouts drifted apart"


# ------------------------------- honesty ----------------------------------- #

def test_report_declares_frontier_sampling(dirs):
    """
    Depth 5 shows under 20% of the true tree. The layout must SAY so
    (roadmap 4.4), not leave it implied.
    """
    L = lod(dirs, 5)
    assert any("frontier sampled" in str(row) for row in L.report), (
        "no truncation notice in the report")


def test_frames_are_rotations(dirs):
    """Both frame builders must return orthonormal, det=+1 matrices."""
    for d in dirs:
        f = RL.frame_towards(d)
        assert np.allclose(f @ f.T, np.eye(3), atol=1e-9)
        assert np.linalg.det(f) > 0.99
        assert np.allclose(f @ [0, 0, 1], d, atol=1e-9)
    fs = RL.frames_towards(dirs)
    for f, d in zip(fs, dirs):
        assert np.allclose(f @ [0, 0, 1], d, atol=1e-9)
