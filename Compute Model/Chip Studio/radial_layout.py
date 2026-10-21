"""
Radial-cluster geometry — layout, feed links, ink accounting.

Extracted from chip_studio.py (roadmap v2, step 0) after three rounds of seam
fixes each traded one failure for another. Everything here is pure numpy: no
Qt, no VTK, no widgets. That is the point of the extraction — the properties
that failed silently three times (seam ink growing 31x per generation, shells
collapsing into each other) are properties of ARRAYS, and they can only be
asserted cheaply if computing the arrays needs no window and no GL context.
test_radial_layout.py runs headless and holds those assertions.

chip_studio.py consumes this module and keeps everything that is genuinely
view: actors, colours, opacity ramps, picking, docks.

Layout model
------------
The hub group sits at the origin. Each group spawns 12 children along the
boundary-icosahedron directions, rotated into the parent's frame; generation g
sits on a shell of radius spread * SHELL_GROWTH^(g-1). A "feed link" (seam)
runs parent-centre to child-centre.

The measured failure this module exists to prevent: link count grows as 12^g
and link length as SHELL_GROWTH^(g-1), so total seam ink grows ~31x per
generation and generation 4 alone carries 19,000x the line length of
generation 1. No opacity ramp survives that ratio. The fix is COUNT and
LENGTH: `LodLayout.seam_mask()` culls links to full-detail children by
default (156 links at depth 4 instead of 22,620), and `seam_ink()` makes the
total drawn length a number a test can bound.
"""
from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np

# How far each generation sits from the last.
#
# This was 0.62 -- a SHRINKING step, so radii formed a convergent series and
# generations 1-5 all landed between radius 3.2 and 3.86, a shell thinner than
# one group's diameter (groups have radius 1.0). Every generation overlapped
# every other and the tree collapsed into a hairball.
#
# For 12-way branching, generation g holds 12^g groups, so full separation needs
# the shell radius to grow like sqrt(12) ~ 3.46 per generation. That is honest
# but puts depth 5 at radius ~460, where the hub is a speck. 2.6 is the
# compromise: the tree reads as a tree, with some overlap remaining in the
# deepest generation. Raise it toward 3.46 for true scale.
SHELL_GROWTH = 2.6

# How many groups of a glyph generation get EXPANDED into the next generation.
#
# Without it, depth 5 would expand 248,832 origins. With it, generation 4's
# 20,736 groups are sampled down to 4,096 before branching, so generation 5
# shows 4,096 x 12 = 49,152 links out of a true 248,832 — under 20%. The view
# past this point is a REPRESENTATIVE SAMPLE of the tree, not the tree, and
# the layout report says so rather than leaving it implied.
FRONTIER_CAP = 4096

# Display radius of one 120-node group, the yardstick for separation claims.
GROUP_RADIUS = 1.0


# ------------------------------- frames ---------------------------------- #

def frame_towards(d: np.ndarray) -> np.ndarray:
    """
    Rotation carrying +z onto `d`.

    Used to orient each generation's twelve directions relative to its parent,
    so grandchildren splay outward instead of folding back through the hub.
    """
    d = np.asarray(d, dtype=float)
    d = d / np.linalg.norm(d)
    z = np.array([0.0, 0.0, 1.0])
    v = np.cross(z, d)
    c = float(np.dot(z, d))
    if np.linalg.norm(v) < 1e-12:                  # parallel or antiparallel
        return np.eye(3) if c > 0 else np.diag([1.0, -1.0, -1.0])
    vx = np.array([[0.0, -v[2], v[1]],
                   [v[2], 0.0, -v[0]],
                   [-v[1], v[0], 0.0]])
    return np.eye(3) + vx + vx @ vx * (1.0 / (1.0 + c))


def frames_towards(dirs: np.ndarray) -> np.ndarray:
    """Vectorised Rodrigues: rotations carrying +z onto each row of `dirs`."""
    d = dirs / np.linalg.norm(dirs, axis=-1, keepdims=True)
    z = np.array([0.0, 0.0, 1.0])
    v = np.cross(z, d)
    c = d @ z
    n = len(d)
    vx = np.zeros((n, 3, 3))
    vx[:, 0, 1] = -v[:, 2]; vx[:, 0, 2] = v[:, 1]
    vx[:, 1, 0] = v[:, 2];  vx[:, 1, 2] = -v[:, 0]
    vx[:, 2, 0] = -v[:, 1]; vx[:, 2, 1] = v[:, 0]
    denom = np.where(np.abs(1.0 + c) < 1e-12, 1.0, 1.0 + c)
    k = np.where(np.abs(1.0 + c) < 1e-12, 0.0, 1.0 / denom)
    return (np.eye(3) + vx
            + np.einsum("nij,njk,n->nik", vx, vx, k))


# ------------------------------- shells ---------------------------------- #

def shell_radius(gen: int, spread: float, growth: float = SHELL_GROWTH) -> float:
    """Radius of generation `gen`'s shell. The hub (gen 0) is at 0."""
    return 0.0 if gen == 0 else spread * growth ** (gen - 1)


def shell_step(gen: int, spread: float, growth: float = SHELL_GROWTH) -> float:
    """
    Gap between shell gen-1 and shell gen — the distance a child sits from its
    parent, so children land OUTSIDE their parent instead of inside it.
    """
    return (shell_radius(gen, spread, growth)
            - shell_radius(gen - 1, spread, growth))


# ---------------------------- exact layout -------------------------------- #

def build_full(dirs: np.ndarray, members: list[int], spread: float,
               depth: int, growth: float = SHELL_GROWTH) -> list[dict]:
    """
    Positions for the hub and EVERY descendant group — the exact path, used at
    depth <= 2 where the whole tree is drawn.

    Children hang off the twelve boundary-icosahedron directions, which are
    icosahedral in Im H. Each generation is rotated onto its parent's frame so
    the whole arrangement stays radially symmetric.

    Returns a list of dicts in generation order:
      offset  (3,) group centre
      gen     generation number, hub = 0
      parent  ABSOLUTE index into this list of the parent group; None for the
              hub. (This used to be an index within the parent's generation,
              which forced a _parent_index() reconstruction at the call site
              and made "which cell did I click" unanswerable.)
      via     node index on the parent's boundary the feed link leaves from
    """
    dirs = np.asarray(dirs, dtype=float)
    groups = [{"offset": np.zeros(3), "gen": 0, "parent": None, "via": None}]
    frontier = [(0, np.zeros(3), np.eye(3))]        # (absolute index, origin, frame)
    for gen in range(1, depth + 1):
        step = shell_step(gen, spread, growth)
        nxt = []
        for abs_parent, origin, frame in frontier:
            for k in range(len(dirs)):
                d = frame @ dirs[k]
                offset = origin + d * step
                groups.append({
                    "offset": offset, "gen": gen,
                    "parent": abs_parent, "via": members[k],
                })
                nxt.append((len(groups) - 1, offset, frame_towards(d)))
        frontier = nxt
    return groups


# ----------------------------- LOD layout --------------------------------- #

@dataclass
class LodLayout:
    """
    Level-of-detail layout: full 120-node lattices near the hub, one-point
    glyphs beyond the point budget, feed links for every group.

    Group identity: every group created gets a stable id in creation order
    (hub = 0, then generation by generation). Once FRONTIER_CAP samples the
    frontier, deeper ids number the SAMPLED tree, not the true tree — the
    report says when that happens.
    """
    full: np.ndarray            # (F, 3) centres of full-detail groups
    full_gen: np.ndarray        # (F,)   generation of each
    full_ids: np.ndarray        # (F,)   group id
    full_parent: np.ndarray     # (F,)   parent group id; -1 for the hub
    glyphs: np.ndarray          # (G, 3) glyph positions
    glyph_gen: np.ndarray       # (G,)
    glyph_ids: np.ndarray       # (G,)
    glyph_parent: np.ndarray    # (G,)
    links: np.ndarray           # (M, 2, 3) parent-centre -> child-centre
    link_gen: np.ndarray        # (M,)   generation of the CHILD end
    link_child_full: np.ndarray  # (M,)  True where the child is full-detail
    report: list = field(default_factory=list)

    @property
    def deepest_full_gen(self) -> int:
        return int(self.full_gen.max()) if len(self.full_gen) else 0

    def seam_mask(self, to_gen: int | None = None) -> np.ndarray:
        """
        Which feed links to DRAW.

        Default (to_gen=None) keeps only links whose child is a full-detail
        group — roadmap 1.1. Glyph groups already encode the tree in their
        position (a child sits on a shell outside its parent, in its parent's
        direction), so their links add little and cost everything: at depth 4
        this is 156 links instead of 22,620, a 145x ink cut.

        An explicit to_gen keeps links up to that generation instead — the
        user-owned override of roadmap 1.3.
        """
        if to_gen is None:
            return self.link_child_full.copy()
        return self.link_gen <= int(to_gen)

    def drawn_links(self, to_gen: int | None = None):
        """(links, link_gen) after culling — what the renderer should draw."""
        m = self.seam_mask(to_gen)
        return self.links[m], self.link_gen[m]


def build_lod(dirs: np.ndarray, spread: float, depth: int, budget: int,
              growth: float = SHELL_GROWTH,
              frontier_cap: int = FRONTIER_CAP) -> LodLayout:
    """
    Depth 5 is 271,453 groups — 32 million nodes. Nothing renders that
    interactively, so generations are spent against `budget` (points): near
    ones get their full 120-node lattice, distant ones collapse to a single
    glyph each. The tree's SHAPE survives; only its interior detail is
    dropped, and only where it could not have been seen anyway.

    Feed links are built for EVERY group including glyphs — culling is a draw
    decision (`seam_mask`), not a layout one, so tests can measure both the
    true ink and the drawn ink.

    Centre-to-centre is a simplification: the true feed link runs from the
    parent's boundary node to the child's centre, as the exact path draws it.
    At LOD the two endpoints differ by less than a group radius, and the glyph
    groups have no boundary nodes to attach to.
    """
    dirs = np.asarray(dirs, dtype=float)

    full = [np.zeros(3)]
    full_gen = [0]
    full_ids = [0]
    full_parent = [-1]
    glyphs, glyph_gen, glyph_ids, glyph_parent = [], [], [], []
    links, link_gen, link_child_full = [], [], []
    spent = 120
    origins = np.zeros((1, 3))
    origin_ids = np.zeros(1, dtype=np.int64)
    frames = np.eye(3)[None, :, :]
    next_id = 1
    report = [("0", 1, "full")]

    for gen in range(1, depth + 1):
        step = shell_step(gen, spread, growth)
        d = np.einsum("nij,kj->nki", frames, dirs)          # (N,12,3)
        new_origins = (origins[:, None, :] + d * step).reshape(-1, 3)
        count = len(new_origins)
        true_count = 12 ** gen          # what the tree actually holds
        # Which parent each new origin hangs off, for the feed links.
        parent_of = np.repeat(np.arange(len(origins)), dirs.shape[0])
        ids = np.arange(next_id, next_id + count, dtype=np.int64)
        next_id += count

        def _link(child_is_full, sel_idx=None):
            pi = parent_of if sel_idx is None else parent_of[sel_idx]
            ch = new_origins if sel_idx is None else new_origins[sel_idx]
            if len(ch):
                links.append(np.stack([origins[pi], ch], axis=1))
                link_gen.extend([gen] * len(ch))
                link_child_full.extend([child_is_full] * len(ch))

        if spent + count * 120 <= budget:
            full.extend(new_origins)
            full_gen.extend([gen] * count)
            full_ids.extend(ids)
            full_parent.extend(origin_ids[parent_of])
            spent += count * 120
            report.append((str(gen), true_count, "full"))
            _link(True)
            frames = frames_towards(d.reshape(-1, 3))
            origin_ids = ids
        else:
            take = min(count, max(0, budget - spent))
            if take < count:
                idx = np.linspace(0, count - 1, take).astype(int)
                glyphs.append(new_origins[idx])
                glyph_gen.extend([gen] * len(idx))
                glyph_ids.extend(ids[idx])
                glyph_parent.extend(origin_ids[parent_of[idx]])
                _link(False, idx)
                report.append((str(gen), true_count,
                               f"glyph, {take:,} of {true_count:,} sampled"))
            else:
                glyphs.append(new_origins)
                glyph_gen.extend([gen] * count)
                glyph_ids.extend(ids)
                glyph_parent.extend(origin_ids[parent_of])
                _link(False)
                tag = ("glyph" if count == true_count
                       else f"glyph, {count:,} of {true_count:,} sampled")
                report.append((str(gen), true_count, tag))
            spent += take
            if gen < depth:
                keep = min(count, frontier_cap)  # cap the frontier we expand
                if keep < count:
                    report.append(
                        (f"{gen}+", true_count,
                         f"frontier sampled to {keep:,}; deeper generations "
                         f"show ~{keep / count:.0%} of the true tree"))
                sel = np.linspace(0, count - 1, keep).astype(int)
                frames = frames_towards(d.reshape(-1, 3)[sel])
                new_origins = new_origins[sel]
                origin_ids = ids[sel]
            else:
                origin_ids = ids
        origins = new_origins if len(new_origins) else origins

    return LodLayout(
        full=np.asarray(full),
        full_gen=np.asarray(full_gen),
        full_ids=np.asarray(full_ids, dtype=np.int64),
        full_parent=np.asarray(full_parent, dtype=np.int64),
        glyphs=np.vstack(glyphs) if glyphs else np.zeros((0, 3)),
        glyph_gen=np.asarray(glyph_gen, dtype=int),
        glyph_ids=np.asarray(glyph_ids, dtype=np.int64),
        glyph_parent=np.asarray(glyph_parent, dtype=np.int64),
        links=np.vstack(links) if links else np.zeros((0, 2, 3)),
        link_gen=np.asarray(link_gen, dtype=int),
        link_child_full=np.asarray(link_child_full, dtype=bool),
        report=report,
    )


# ---------------------------- ink accounting ------------------------------ #

def seam_ink(links: np.ndarray) -> float:
    """
    Total drawn line length of `links` ((M, 2, 3) segments).

    THE number the three failed rounds never measured. Ink grows as
    12^g * SHELL_GROWTH^(g-1) if every link is drawn — ~31x per generation —
    and no colour or alpha tuning survives that. Legibility claims are bounds
    on this function's result.
    """
    if not len(links):
        return 0.0
    return float(np.linalg.norm(links[:, 1] - links[:, 0], axis=1).sum())


def ink_by_generation(links: np.ndarray, gens: np.ndarray) -> dict[int, float]:
    """Seam ink per generation, for reports and per-generation bounds."""
    return {int(g): seam_ink(links[gens == g]) for g in np.unique(gens)}
