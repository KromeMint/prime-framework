"""
Prime Framework — Chip Studio

An examinable model of the Golden Lattice compute architecture: the 120-node
group with its functional roles, the 12-scale tower bonded at its 84-bit seams,
the derived silicon budget, and the Lattice Machine ISA emulator with its cost
model.

Structural numbers come from the geometry and are exact. Everything downstream
of a band (transistors, watts, BTU/hr, simulated time) is an ESTIMATE and is
labelled as such in the UI, matching the corpus's own grading.

Run:  python chip_studio.py
"""
from __future__ import annotations

import math
import os
import sys

os.environ.setdefault("QT_API", "pyside6")

import numpy as np
import pyvista as pv
from pyvistaqt import QtInteractor
from PySide6.QtCore import Qt, QTimer
from PySide6.QtGui import QAction, QColor
from PySide6.QtWidgets import (
    QApplication,
    QCheckBox,
    QComboBox,
    QDockWidget,
    QDoubleSpinBox,
    QFormLayout,
    QGridLayout,
    QGroupBox,
    QHBoxLayout,
    QHeaderView,
    QLabel,
    QLineEdit,
    QMainWindow,
    QPlainTextEdit,
    QPushButton,
    QSlider,
    QSpinBox,
    QTableWidget,
    QTableWidgetItem,
    QToolBar,
    QVBoxLayout,
    QWidget,
)

import chip_model as CM                      # also wires sys.path to siblings
import lattice_structure as LS
import radial_layout as RL
from main import (
    build_600_cell_vertices,
    build_edges,
    line_polydata,
    project_4d_to_3d,
    rotate_4d,
)
import Lattice_Machine_emulator as LME

PHI = (1.0 + math.sqrt(5.0)) / 2.0
BG = "#080b14"

# How many groups get a full 720-edge wireframe before the LOD path truncates.
# 200 groups is 144,000 lines, which still renders interactively; the whole of
# depth 3 would be 1.36 M and does not.
EDGE_GROUP_CAP = 200

# EVERY node is drawn at this size and EVERY line at this width. Meaning is
# carried by colour alone. Sizes previously ranged 2.5-15.0 and widths 0.8-2.6,
# which made role, wave state, LOD tier and edge strength all compete for the
# same visual channel: a distant glyph and a wave front differed in size, so
# depth read as importance and the structure was unreadable at depth 3+.
NODE_SIZE = 8.0
EDGE_WIDTH = 1.4

# A GLYPH is not a vertex — it is one point standing for a whole 120-node group
# that the point budget could not draw in full. It gets its own size because it
# means something different. Drawing glyphs at NODE_SIZE put 71,616 8px squares
# into a ball of radius 7.4 at depth 5 and buried the entire structure.
GLYPH_SIZE = 3.0

# Radial-cluster geometry (shell growth, LOD layout, feed links, ink
# accounting) lives in radial_layout.py, where it is pure numpy and testable
# without a window. Re-exported here because they are part of this app's
# public surface and the render tests assert against them.
SHELL_GROWTH = RL.SHELL_GROWTH
FRONTIER_CAP = RL.FRONTIER_CAP

# The inter-group feed links. Distinct hue from the lattice edges because they
# are a different kind of connection: a shared node, not an internal edge.
SEAM_COLOR = "#ffd166"

# Seams are coloured BY GENERATION, dimming outward.
#
# Drawing all of them in one bright hue made depth 4 an opaque orange ball:
# generation 4 holds 20,736 of the 22,621 groups, so 92% of the links are in
# the outermost shell and they buried everything inside. Depth is now the
# colour axis, so the tree's levels are readable and the near structure shows
# through the far one. Weight stays fixed at EDGE_WIDTH throughout.
SEAM_RAMP = [
    ("#ffd166", 0.95),      # generation 1 — off the hub
    ("#f2a65a", 0.62),
    ("#c97b4e", 0.34),
    ("#8f5638", 0.18),
    ("#5e3a28", 0.10),      # generation 5 — the far shell, barely there
]

# Vertex colour modes (roadmap 2). In the default Wave mode an inactive vertex
# is TRUE BLACK — invisible against BG on purpose: the lattice reads as dark
# until the wave lights it, and colour means state and nothing else. Roles mode
# is the old behaviour (role colours as base, wave on top). Structure mode is
# geometry only: one dim uniform vertex colour, no wave drawn at all.
#
# Black-on-near-black makes edges the ONLY structural cue in Wave mode, so that
# mode floors 'faint' edges up to a visible level: #2f4f7a at 0.35 is close to
# invisible against #080b14, and a mode whose vertices are deliberately unseen
# cannot also let its edges vanish, or the view is simply empty.
INACTIVE_VERTEX = "#000000"
STRUCTURE_VERTEX = "#33415e"
WAVE_EDGE_FLOOR = ("#3f6398", 0.55)

# Wave mode's rule extends to glyphs, discovered by screenshot after the
# vertex work was already green: at depth 4 the unlit glyphs (#7bdff2, tens of
# thousands of them) were the brightest thing in the scene — the INACTIVE far
# field burying the active core, the exact inversion of "colour is state".
# Unlit glyphs in Wave mode are therefore near-dark: present as structure,
# recessive as light. Lit glyphs keep their wave colour in every mode.
GLYPH_UNLIT_WAVE = "#1d3a52"

# Demonstration programs for the ISA emulator. Each is (source, checker).
PROGRAMS = {
    "factorial(5) = 120": (
        [("LOADI", 0, 5), ("LOADI", 1, 1), ("LOADI", 2, 1), ("LOADI", 3, 0),
         ("CMP", 0, 3), ("JZ", 9), ("GMUL", 1, 1, 0), ("GSUB", 0, 0, 2),
         ("JMP", 4), ("HALT",)],
        lambda m: (m.val(1), 120.0),
    ),
    "fibonacci(10) = 55": (
        [("LOADI", 0, 0), ("LOADI", 1, 1), ("LOADI", 2, 10), ("LOADI", 3, 1),
         ("LOADI", 4, 0), ("CMP", 2, 4), ("JZ", 13), ("GADD", 5, 0, 1),
         ("MOV", 0, 1), ("MOV", 1, 5), ("GSUB", 2, 2, 3), ("JMP", 5), ("HALT",)],
        lambda m: (m.val(0), 55.0),
    ),
    "golden identity  phi^2 == phi + 1": (
        [("LOADI", 0, 0, 1), ("GMUL", 1, 0, 0), ("LOADI", 2, 1, 1),
         ("CMP", 1, 2), ("HALT",)],
        None,       # verified by the zero flag, not a value
    ),
}


class ChipStudio(QMainWindow):
    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle("Prime Framework — Chip Studio")
        self.resize(1500, 920)

        # ---- carrier and derived structure ---- #
        self.vertices_4d = build_600_cell_vertices()
        self.edges = build_edges(self.vertices_4d)
        self.lattice = LS.Lattice(self.vertices_4d, self.edges)
        self.pole = int(np.argmax(self.vertices_4d[:, 0]))
        self.roles = CM.group_roles(self.lattice, self.pole)
        self.role_of = {}
        for name, members in self.roles:
            for m in members:
                self.role_of[m] = name

        self._actors: list = []
        self._wave_actors: list = []
        self._pick_points: list = []
        self._pick_ids: list = []
        self._pick_groups: list = []
        self._picked_group: int | None = None
        self._seam_segments = 0
        self.wave_frame = 0
        self.wave_running = False

        self.plotter = QtInteractor(self)
        self.setCentralWidget(self.plotter.interactor)
        self.plotter.set_background(BG)

        self.play_timer = QTimer(self)
        self.play_timer.setInterval(320)
        self.play_timer.timeout.connect(self.pipeline_step)

        self.create_toolbar()
        self.create_config_dock()
        self.create_roles_dock()
        self.create_emulator_dock()
        self.create_pipeline_dock()
        self.create_economics_dock()
        self.create_answer_dock()
        self.apply_theme()

        self.refresh_metrics()
        self.render_scene(reset_camera=True)

    # ------------------------------ geometry ------------------------------ #

    def base_points(self) -> np.ndarray:
        angles = {"XY": 0.0, "XZ": 0.0, "XW": self.tilt.value(),
                  "YZ": 0.0, "YW": self.tilt.value() * 0.6, "ZW": 0.0}
        return project_4d_to_3d(rotate_4d(self.vertices_4d, angles),
                                "Orthographic", 3.0)

    def scale_display_radius(self, k: int) -> float:
        """
        Display radius for scale k.

        The physical ratio between adjacent scales is exactly phi^2 (2.618).
        Across 12 scales that is a factor of ~3.5e4 — unrenderable — so the
        'phi^2 (compressed)' mode shows a root of the true ratio purely as a
        visual proxy. 'Uniform' draws every scale the same size.
        """
        if self.size_mode.currentText().startswith("Uniform"):
            return 1.0
        return PHI ** (0.5 * k) / PHI ** (0.25 * (self.scales.value() - 1))

    # ------------------------------- render ------------------------------- #

    def render_scene(self, reset_camera: bool = False) -> None:
        camera = None
        if not reset_camera:
            try:
                camera = self.plotter.camera_position
            except Exception:
                camera = None

        self.plotter.clear()
        self.plotter.set_background(BG)
        self._actors.clear()
        self._wave_actors = []
        self._pick_points: list = []
        self._pick_ids: list = []
        self._pick_groups: list = []
        self._seam_segments = 0

        pts = self.base_points()
        mode = self.view_mode.currentText()
        if mode.startswith("Single group"):
            self.render_group(pts, offset=np.zeros(3), radius=1.0,
                              lit=self.wave_frame
                              if self.wave_active.isChecked() else None)
        elif mode.startswith("Radial"):
            self.render_radial(pts)
        else:
            self.render_tower(pts)

        self.plotter.add_axes(line_width=1, labels_off=True)
        if reset_camera or camera is None:
            self.plotter.reset_camera()
            self.plotter.render()
        else:
            self.plotter.camera_position = camera
            self.plotter.render()

    def edge_style(self) -> tuple:
        """
        (colour, width, opacity) for the base lattice edges.

        Width is FIXED at EDGE_WIDTH — strength is expressed as colour and
        opacity only. Line weight was previously the primary cue (0.8/1.4/2.2),
        which is the least legible channel at depth: thin lines alias away
        entirely once thousands of them overlap, so 'faint' at depth 3 rendered
        as nothing at all rather than as faint.
        """
        colour, opacity = {
            "faint":  ("#2f4f7a", 0.35),
            "normal": ("#4a7fc1", 0.70),
            "strong": ("#7fb3ff", 0.95),
        }[self.edge_strength.currentText()]
        # Wave mode's edge floor (roadmap 2.2): vertices are black there, so
        # edges carry the whole structure and 'faint' must still be visible.
        if (self.colour_mode.currentText().startswith("Wave")
                and self.edge_strength.currentText() == "faint"):
            colour, opacity = WAVE_EDGE_FLOOR
        return colour, EDGE_WIDTH, opacity

    def vertex_colour(self, role_name: str) -> str:
        """
        Base colour of a drawn vertex under the current colour mode.

        Wave      -> INACTIVE_VERTEX (true black; colour is wave state only)
        Roles     -> the role's colour (the pre-roadmap-2 behaviour)
        Structure -> one dim uniform colour, geometry with no state at all

        Every path that draws role members must come through here, or the
        modes drift apart per view exactly the way the wave once did.
        """
        mode = self.colour_mode.currentText()
        if mode.startswith("Wave"):
            return INACTIVE_VERTEX
        if mode.startswith("Structure"):
            return STRUCTURE_VERTEX
        return CM.ROLE_COLORS[role_name]

    def wave_drawn(self) -> bool:
        """Structure mode suppresses the wave entirely; the others draw it."""
        return not self.colour_mode.currentText().startswith("Structure")

    def wave_marks(self, lit_all, front):
        """
        Which nodes to light, and how, for the current wave style.

        Solid   replaces the structure with the wave — the reached set takes
                over the node's colour, so role colours vanish underneath.
        Overlay draws the wave ON TOP of the roles in a distinct hue, so the
                static lattice stays visible while the wave moves.
        Front   lights only the advancing shell, leaving everything already
                reached in its role colour.

        Every layer is drawn at NODE_SIZE; trail and front are separated by
        colour, not by size. Overlay used to draw the trail at 6.0 and the front
        at 13.0, so the front read as "bigger" rather than "newer".
        """
        style = self.wave_style.currentText()
        if style.startswith("Solid"):
            return [(sorted(lit_all), "#ffe066", NODE_SIZE)]
        if style.startswith("Front"):
            return [(sorted(front), "#ffe066", NODE_SIZE)]
        return [(sorted(lit_all), "#ffd166", NODE_SIZE),
                (sorted(front), "#fff3b0", NODE_SIZE)]

    def _add_points(self, pts, idx, color, size):
        idx = [int(i) for i in idx]
        if not idx:
            return
        self._actors.append(self.plotter.add_points(
            pts[np.asarray(idx, dtype=np.int64)], color=color, point_size=size,
            render_points_as_spheres=True, lighting=True, pickable=True))
        self._register_pick(pts, idx)

    def _add_lines(self, pts, pairs, color, width, opacity=1.0):
        pairs = [(int(a), int(b)) for a, b in pairs]
        if not pairs:
            return
        self._actors.append(self.plotter.add_mesh(
            line_polydata(pts, np.asarray(pairs, dtype=np.int64)), color=color,
            line_width=width, opacity=opacity, lighting=False, pickable=False))

    def _register_pick(self, world_pts, idx) -> None:
        """
        Record where each drawn node landed in world space, with its node id.

        Picking was dead for two reasons. Every actor was created with
        pickable=False, so enable_point_picking had nothing to hit and the
        callback never fired at all. And _pick_points was cached from the FIRST
        group rendered and never refreshed, so even had a click landed, a click
        on any other group resolved against the wrong coordinates.

        So the table is rebuilt every render and spans every group drawn: the
        clicked world point maps to the nearest drawn node, and _pick_ids gives
        back its 0-119 index within its group, which is what injection wants.

        _pick_groups keeps the OTHER half of the answer: which drawn group the
        node belongs to (its index in the layout order — hub is 0). The table
        used to store only idx % 120, which made "which cell did I click"
        unanswerable; every cell-level feature (moving a cell, per-cell
        highlights) needs this.
        """
        idx = np.asarray(idx, dtype=np.int64)
        if not idx.size:
            return
        self._pick_points.append(np.asarray(world_pts)[idx])
        self._pick_ids.append(idx % CM.GROUP_NODES)
        self._pick_groups.append(idx // CM.GROUP_NODES)

    def render_group(self, pts, offset, radius, lit) -> None:
        """One 600-cell. `lit` is an optional set of nodes to emphasise."""
        p = pts * radius + offset
        if self.show_edges.isChecked():
            c, wdt, op = self.edge_style()
            self._add_lines(p, self.edges, c, wdt, op)
        for name, members in self.roles:
            if not self.role_visible.get(name, True):
                continue
            self._add_points(p, members, self.vertex_colour(name),
                             NODE_SIZE)
        if lit is not None and self.wave_drawn():
            for idx, colour, size in self.wave_layers(int(lit)):
                if idx:
                    self._wave_actors.append((colour, len(idx)))
                self._add_points(p, idx, colour, size)

    def render_tower(self, pts) -> None:
        n = self.scales.value()
        spacing = self.spacing.value()
        seam_nodes = dict(self.roles)["Cell centres (seam)"]
        bd_t = 5   # a stage hands on after the carrier diameter
        lit_by_scale = {k: self.wave_frame - k * bd_t
                        for k in range(self.scales.value())}

        centres = []
        for k in range(n):
            radius = self.scale_display_radius(k)
            offset = np.array([0.0, 0.0, k * spacing])
            lt = lit_by_scale.get(k)
            self.render_group(pts, offset, radius,
                              lt if (lt is not None and lt >= 0
                                     and self.wave_active.isChecked()) else None)
            centres.append((pts * radius + offset))

        # The seam: scale k's 12 cell-centres are scale k+1's shared icosahedron.
        if self.show_seams.isChecked():
            for k in range(n - 1):
                a = centres[k][np.asarray(seam_nodes, dtype=np.int64)]
                b = centres[k + 1][np.asarray(seam_nodes, dtype=np.int64)]
                merged = np.vstack([a, b])
                pairs = [(i, i + len(seam_nodes)) for i in range(len(seam_nodes))]
                self._actors.append(self.plotter.add_mesh(
                    line_polydata(merged, np.asarray(pairs, dtype=np.int64)),
                    color=SEAM_COLOR, line_width=EDGE_WIDTH, lighting=False, pickable=False))

    # ------------------------------- radial ------------------------------- #
    #
    # All radial GEOMETRY (positions, shells, feed links, ink) lives in
    # radial_layout.py, pure and window-free. The methods here only feed it
    # widget values and turn its arrays into actors.

    def _lod_layout(self) -> RL.LodLayout:
        """
        The level-of-detail layout for the current widget state.

        Geometry, feed links, group identity and the honesty report all come
        from radial_layout.build_lod(); see its docstring for the budget and
        FRONTIER_CAP semantics. This method only reads the widgets.
        """
        budget = int(self.lod_budget.currentText().split()[0]) * 1000
        _members, dirs = CM.cell_directions(self.lattice, self.pole)
        return RL.build_lod(np.asarray(dirs), self.spread.value(),
                            self.radial_depth.value(), budget)

    def radial_layout_lod(self):
        """
        Compatibility shape of _lod_layout(): the historical 7-tuple
        (full_offsets, glyph_positions, report, full_gen, glyph_gen, links,
        link_gen). `links` is EVERY feed link the layout holds; what gets
        DRAWN is the culled subset chosen in render_radial_lod.
        """
        L = self._lod_layout()
        return (L.full, L.glyphs, L.report, L.full_gen, L.glyph_gen,
                L.links, L.link_gen)

    def radial_layout(self) -> list[dict]:
        """
        Exact positions for the hub and EVERY descendant group — the
        non-LOD path, used at depth <= 2 where the whole tree is drawn.
        Each dict's "parent" is an absolute index into the returned list.
        """
        members, dirs = CM.cell_directions(self.lattice, self.pole)
        return RL.build_full(np.asarray(dirs), members,
                             self.spread.value(), self.radial_depth.value())

    def render_radial(self, pts: np.ndarray) -> None:
        if self.radial_depth.value() >= 3:
            return self.render_radial_lod(pts)
        return self.render_radial_full(pts)

    def render_radial_lod(self, pts: np.ndarray) -> None:
        """Full lattices near the hub, glyphs beyond the budget."""
        L = self._lod_layout()
        full, glyphs, report = L.full, L.glyphs, L.report
        full_gen, glyph_gen = L.full_gen, L.glyph_gen
        n = len(pts)
        all_pts = np.vstack([pts + o for o in full]) if len(full) else np.zeros((0, 3))

        # Edges are drawn for the groups NEAREST the hub, not all-or-nothing.
        # This was `len(full) <= 200`, which silently dropped every edge from
        # depth 3 up: depth 2 is 157 groups and passed, depth 3 is 1,885 and
        # failed, so the view lost its edges entirely exactly when the LOD path
        # took over. 720 edges per group makes a full depth-3 wireframe 1.36 M
        # lines, so the cap itself is right — it just has to truncate.
        if self.show_edges.isChecked() and len(full):
            k = min(len(full), EDGE_GROUP_CAP)
            e = np.vstack([self.edges + i * n for i in range(k)])
            c, wdt, op = self.edge_style()
            self._actors.append(self.plotter.add_mesh(
                line_polydata(all_pts[:k * n], e), color=c, line_width=wdt,
                opacity=op, lighting=False, pickable=False))
            if k < len(full):
                report = f"{report}   edges: nearest {k:,} of {len(full):,} groups"

        # The feed links, CULLED to full-detail children (roadmap 1.1). Glyph
        # groups encode the tree in their position — a child sits on a shell
        # outside its parent, in its parent's direction — so their links add
        # little and cost everything: seam ink grows 31x per generation if
        # every link is drawn, and generation 4 alone carries 19,000x the line
        # length of generation 1. No SEAM_RAMP survives that ratio; culling is
        # what makes the ramp work for the links that remain. Depth 4 draws
        # 156 links instead of 22,620.
        if self.show_seams.isChecked() and len(L.links):
            seam_links, seam_gens = L.drawn_links()
            self._seam_segments = len(seam_links)
            if len(seam_links) < len(L.links):
                report = (f"{report}   seams: {len(seam_links):,} of "
                          f"{len(L.links):,} drawn (full-detail groups only)")
            for g in np.unique(seam_gens):
                sel = seam_links[seam_gens == g]
                colour, alpha = SEAM_RAMP[min(int(g), len(SEAM_RAMP)) - 1]
                lp = sel.reshape(-1, 3)
                pairs = np.arange(len(lp)).reshape(-1, 2)
                self._actors.append(self.plotter.add_mesh(
                    line_polydata(lp, pairs), color=colour, opacity=alpha,
                    line_width=EDGE_WIDTH, lighting=False, pickable=False))

        for name, members in self.roles:
            if not self.role_visible.get(name, True) or not len(full):
                continue
            idx = np.concatenate([np.asarray(members) + i * n
                                  for i in range(len(full))])
            self._actors.append(self.plotter.add_points(
                all_pts[idx], color=self.vertex_colour(name),
                point_size=NODE_SIZE,
                render_points_as_spheres=True, lighting=True, pickable=True))
            self._register_pick(all_pts, idx)

        # ---- propagation, LOD-aware ----------------------------------- #
        # radial_lit() enumerates every group, impossible past depth 3.
        # At LOD the wave resolves per GENERATION, and every layer comes
        # from wave_layers() so this path cannot drift from the others.
        reached_gen = -1
        if self.wave_active.isChecked() and self.wave_drawn():
            bd = CM.boundary_depth(self.lattice, self.pole)
            t = self.wave_frame
            reached_gen = t // bd if bd else 0
            merged = {}
            for gi, gen in enumerate(full_gen):
                local = t - bd * int(gen)
                for idx, colour, size in self.wave_layers(local):
                    merged.setdefault((colour, size), []).append(
                        np.asarray(idx, dtype=np.int64) + gi * n)
            for (colour, size), chunks in merged.items():
                idx = np.concatenate(chunks)
                if len(idx):
                    self._wave_actors.append((colour, int(len(idx))))
                    self._actors.append(self.plotter.add_points(
                        all_pts[idx], color=colour, point_size=size,
                        render_points_as_spheres=True, lighting=True,
                        pickable=False))

        if len(glyphs):
            unlit_col = (GLYPH_UNLIT_WAVE
                         if self.colour_mode.currentText().startswith("Wave")
                         else "#7bdff2")
            if reached_gen >= 0 and len(glyph_gen):
                lit_mask = glyph_gen <= reached_gen
                if lit_mask.any():
                    self._actors.append(self.plotter.add_points(
                        glyphs[lit_mask], color="#ffd166", point_size=GLYPH_SIZE,
                        render_points_as_spheres=False, lighting=False,
                        pickable=False))
                if (~lit_mask).any():
                    self._actors.append(self.plotter.add_points(
                        glyphs[~lit_mask], color=unlit_col, point_size=GLYPH_SIZE,
                        render_points_as_spheres=False, lighting=False,
                        pickable=False))
            else:
                self._actors.append(self.plotter.add_points(
                    glyphs, color=unlit_col, point_size=GLYPH_SIZE,
                    render_points_as_spheres=False, lighting=False,
                    pickable=False))

        self._lod_report = report

    def render_radial_full(self, pts: np.ndarray) -> None:
        """
        Batched renderer: depth 2 is 157 groups, so one actor per role for the
        whole cluster rather than per group, or VTK drowns in actors.
        """
        layout = self.radial_layout()
        lit = self.radial_lit(len(layout))
        n = len(pts)

        all_pts = np.vstack([pts + g["offset"] for g in layout])

        if self.show_edges.isChecked():
            e = np.vstack([self.edges + i * n for i in range(len(layout))])
            c, wdt, op = self.edge_style()
            self._actors.append(self.plotter.add_mesh(
                line_polydata(all_pts, e), color=c, line_width=wdt,
                opacity=op, lighting=False, pickable=False))

        for name, members in self.roles:
            if not self.role_visible.get(name, True):
                continue
            idx = np.concatenate([np.asarray(members) + i * n
                                  for i in range(len(layout))])
            self._actors.append(self.plotter.add_points(
                all_pts[idx], color=self.vertex_colour(name),
                point_size=NODE_SIZE,
                render_points_as_spheres=True, lighting=True, pickable=True))
            self._register_pick(all_pts, idx)

        if self.wave_active.isChecked() and self.wave_drawn():
            bd = CM.boundary_depth(self.lattice, self.pole)
            merged: dict[tuple, list] = {}
            for i, g in enumerate(layout):
                local = self.wave_frame - bd * g["gen"]
                for idx, colour, size in self.wave_layers(local):
                    key = (colour, size)
                    merged.setdefault(key, []).append(np.asarray(idx) + i * n)
            for (colour, size), chunks in merged.items():
                idx = np.concatenate(chunks)
                if len(idx):
                    self._wave_actors.append((colour, int(len(idx))))
                    self._actors.append(self.plotter.add_points(
                        all_pts[idx], color=colour, point_size=size,
                        render_points_as_spheres=True, lighting=True,
                        pickable=False))

        # The feed links: parent's boundary node -> child's centre node.
        # layout[i]["parent"] is an absolute index, straight from the module.
        if self.show_seams.isChecked():
            a, b = [], []
            for g in layout:
                if g["parent"] is None:
                    continue
                a.append(pts[g["via"]] + layout[g["parent"]]["offset"])
                b.append(pts[self.pole] + g["offset"])
            if a:
                self._seam_segments = len(a)
                merged = np.vstack([np.asarray(a), np.asarray(b)])
                pairs = np.asarray([(i, i + len(a)) for i in range(len(a))])
                self._actors.append(self.plotter.add_mesh(
                    line_polydata(merged, pairs), color="#ffd166",
                    line_width=EDGE_WIDTH, lighting=False, pickable=False))

    def radial_lit(self, group_count: int) -> dict[int, set[int]]:
        """
        Propagation through the radial cluster.

        A generation's children start when the wave reaches the boundary
        icosahedron at causal depth 4, so generation g begins at t = 4g and
        every group in a generation runs in parallel.
        """
        if not self.wave_active.isChecked():
            return {}
        layout = self.radial_layout()
        shells = self.lattice.causal_shells(self.injection_source())
        diameter = len(shells) - 1
        bd = CM.boundary_depth(self.lattice, self.pole)
        t = self.wave_frame
        out: dict[int, set[int]] = {}
        for i, g in enumerate(layout):
            local = t - bd * g["gen"]
            if local < 0:
                continue
            live = self.live_depths(local, diameter)
            out[i] = {"all": set().union(*[set(shells[d]) for d in
                                           range(min(local, diameter) + 1)]),
                      "front": set().union(*[set(shells[d]) for d in live])
                               if live else set()}
        return out

    # ------------------------------ pipeline ------------------------------ #

    # Additive primaries: a node reached by several sources at once shows the
    # SUM of their colours, so overlap is read directly off the picture.
    #   R      G      B      R+G       R+B        G+B      R+G+B
    #  red   green  blue   yellow   magenta     cyan      white
    WAVE_PRIMARIES = ["#ff2020", "#20ff20", "#4060ff"]
    WAVE_MIXES = {
        (True, False, False): "#ff2020", (False, True, False): "#20ff20",
        (False, False, True): "#4060ff", (True, True, False): "#ffff20",
        (True, False, True): "#ff40ff", (False, True, True): "#20ffff",
        (True, True, True): "#ffffff",
    }

    def wave_layers(self, local_t: int) -> list[tuple]:
        """
        THE single definition of what a wave looks like at local time `local_t`.

        Returns [(node indices, colour, point size), ...]. Every view calls
        this, so single-group, tower, radial and LOD cannot drift apart — which
        they had: the single-group view passed lit=None and drew no wave at
        all, and the radial paths ignored multi-source colouring entirely.
        """
        if not self.wave_active.isChecked() or local_t < 0:
            return []
        srcs = self.injection_sources()
        shells = self.lattice.causal_shells(srcs[0])
        diam = len(shells) - 1
        reached = set().union(*[set(shells[d])
                                for d in range(min(local_t, diam) + 1)])

        if len(srcs) > 1:
            stagger = self.stagger.value() if hasattr(self, "stagger") else 0
            layers = []
            if not self.wave_style.currentText().startswith("Front"):
                seen = set()
                for k, s0 in enumerate(srcs[:3]):
                    lt = local_t - k * stagger
                    if lt < 0:
                        continue
                    sh = self.lattice.causal_shells(s0)
                    seen |= set().union(*[set(sh[d]) for d in
                                          range(min(lt, len(sh) - 1) + 1)])
                layers.append((sorted(seen), "#8899aa", 5.0))
            for colour, nodes in self.wave_front_by_source(local_t).items():
                layers.append((sorted(nodes), colour, 14.0))
            return layers

        live = self.live_depths(local_t, diam)
        front = set().union(*[set(shells[d]) for d in live]) if live else set()
        return [(sorted(a), c, sz)
                for a, c, sz in self.wave_marks(reached, front)]

    def injection_sources(self) -> list[int]:
        """The primary source, plus up to two extras from the text field."""
        out = [self.injection_source()]
        if hasattr(self, "extra_sources"):
            for tok in self.extra_sources.text().replace(",", " ").split():
                try:
                    v = int(tok)
                except ValueError:
                    continue
                if 0 <= v < len(self.vertices_4d) and v not in out:
                    out.append(v)
        return out[:3]

    def wave_front_by_source(self, t: int) -> dict[str, list[int]]:
        """
        Which nodes each source's wavefront occupies, combined additively.

        Returns {colour: [node indices]}. A node carried by two sources at the
        same instant appears in the mixed colour, which is what makes
        multi-injection legible: overlap is a colour, not a guess.
        """
        srcs = self.injection_sources()
        stagger = self.stagger.value() if hasattr(self, "stagger") else 0
        hit = {}
        for k, s0 in enumerate(srcs[:3]):
            # Source k fires `stagger` ticks after source k-1, so the injections
            # go IN ORDER rather than all landing on the same tick. With
            # stagger 0 they are simultaneous, which is the degenerate case.
            local_t = t - k * stagger
            if local_t < 0:
                continue
            shells = self.lattice.causal_shells(s0)
            diam = len(shells) - 1
            for d in self.live_depths(local_t, diam):
                for node in shells[d]:
                    flags = hit.setdefault(node, [False, False, False])
                    flags[k] = True
        groups: dict[str, list[int]] = {}
        for node, flags in hit.items():
            colour = self.WAVE_MIXES.get(tuple(flags))
            if colour:
                groups.setdefault(colour, []).append(node)
        return groups

    def live_depths(self, t: int, diameter: int) -> set[int]:
        """
        Which causal depths carry a wavefront at time t.

        A single pulse lights exactly one depth: d = t. With continuous
        injection every N ticks, every depth d with (t - d) divisible by N is
        carrying its own wave, so several are in flight at once. Full coverage
        of a group takes 5 steps, so N <= 5 keeps the group permanently busy —
        that is the pipeline running full.
        """
        every = self.inject_every.value() if hasattr(self, "inject_every") else 0
        if every <= 0:
            return {d for d in range(diameter + 1) if d <= t}
        return {d for d in range(diameter + 1)
                if d <= t and (t - d) % every == 0}

    def injection_source(self) -> int:
        """The node the wave is injected at. Defaults to the +x0 pole."""
        if hasattr(self, "inject_node"):
            return int(self.inject_node.value())
        return self.pole

    def injection_changed(self, *_args) -> None:
        i = self.injection_source()
        v = self.vertices_4d[i]
        shells = self.lattice.causal_shells(i)
        ladder = "-".join(str(len(sh)) for sh in shells)
        role = self.role_of.get(i, "?")
        self.inject_label.setText(
            f"node {i}  ({v[0]:+.3f}, {v[1]:+.3f}, {v[2]:+.3f}, {v[3]:+.3f})   "
            f"role: {role}\ncausal ladder from here: {ladder}   "
            f"antipode {int(self.lattice.antipode[i])}")
        self.render_scene(reset_camera=False)

    def toggle_picking(self, on: bool) -> None:
        """Click a node in the 3D view to inject there."""
        if not on:
            try:
                self.plotter.disable_picking()
            except Exception:
                pass
            self.pick_button.setText("Pick in view")
            return
        self.pick_button.setText("Picking - click a node")
        try:
            self.plotter.enable_point_picking(
                callback=self.on_pick, show_message=False, show_point=False,
                left_clicking=True, use_picker=True)
        except Exception as exc:                       # pragma: no cover
            self.pick_button.setChecked(False)
            self.inject_label.setText(f"picking unavailable: {exc}")

    def pick_table(self) -> tuple:
        """
        (world points, node ids, group indices) for everything currently
        drawn. Node id is the 0-119 index within its group (what injection
        wants); group index says WHICH drawn group, hub = 0 (what any
        cell-level feature wants). The table used to drop the group half.
        """
        if not self._pick_points:
            return (np.zeros((0, 3)), np.zeros(0, dtype=np.int64),
                    np.zeros(0, dtype=np.int64))
        return (np.vstack(self._pick_points),
                np.concatenate(self._pick_ids),
                np.concatenate(self._pick_groups))

    def on_pick(self, picked, *_args) -> None:
        pts, ids, groups = self.pick_table()
        if picked is None or not len(pts):
            return
        pt = np.asarray(picked, dtype=float).ravel()
        if pt.size < 3:
            return
        hit = int(np.argmin(np.linalg.norm(pts - pt[:3], axis=1)))
        node = int(ids[hit])
        self._picked_group = int(groups[hit])
        self.inject_node.setValue(node)
        self.inject_label.setText(
            f"picked node {node} (group {self._picked_group})")

    def pipeline_lit(self) -> dict[int, set[int]]:
        """
        Which nodes are active at the current pipeline frame.

        A signal injected at a scale's centre reaches its edge in 5 steps
        (the causal diameter); the edge IS the next scale's centre, so the
        tower is a 12-stage pipeline and one full pass is 12 x 5 = 60 steps —
        exactly the 60-tick full cycle.
        """
        if not self.wave_active.isChecked():
            return {}
        shells = self.lattice.causal_shells(self.injection_source())
        depth = len(shells) - 1                 # 5
        out: dict[int, set[int]] = {}
        t = self.wave_frame
        for k in range(self.scales.value()):
            start = k * depth
            local = t - start
            if local < 0:
                continue
            live = self.live_depths(local, depth)
            out[k] = {"all": set().union(*[set(shells[d]) for d in
                                           range(min(local, depth) + 1)]),
                      "front": set().union(*[set(shells[d]) for d in live])
                               if live else set()}
        return out

    def is_radial(self) -> bool:
        return self.view_mode.currentText().startswith("Radial")

    def view_changed(self, *_args) -> None:
        self.refresh_metrics()
        self.refresh_economics()
        self.refresh_pipeline_label()
        self.render_scene(reset_camera=True)

    def propagation_limit(self) -> int:
        if self.is_radial():
            return self.radial_cluster().latency_full_coverage
        return self.scales.value() * 5

    def radial_cluster(self) -> CM.RadialCluster:
        return CM.RadialCluster(
            depth=self.radial_depth.value(),
            boundary_depth=CM.boundary_depth(self.lattice, self.pole),
            carrier_diameter=len(self.lattice.causal_shells(self.pole)) - 1,
        )

    def pipeline_step(self) -> None:
        limit = self.propagation_limit()
        self.wave_frame = (self.wave_frame + 1) % (limit + 1)
        self.refresh_pipeline_label()
        self.render_scene(reset_camera=False)

    def pipeline_toggle(self) -> None:
        if self.play_timer.isActive():
            self.play_timer.stop()
            self.play_button.setText("Play")
        else:
            self.wave_active.setChecked(True)
            self.play_timer.start()
            self.play_button.setText("Pause")

    def pipeline_reset(self) -> None:
        self.play_timer.stop()
        self.play_button.setText("Play")
        self.wave_frame = 0
        self.refresh_pipeline_label()
        self.render_scene(reset_camera=False)

    def refresh_pipeline_label(self) -> None:
        t = self.wave_frame
        if self.is_radial():
            r = self.radial_cluster()
            gen = min(t // r.boundary_depth, r.depth)
            chain = r.linear_equivalent_latency()
            self.pipeline_label.setText(
                f"step {t} of {r.latency_full_coverage}   ·   generation "
                f"{gen} of {r.depth}\n"
                f"{r.groups:,} groups · {r.distinct_nodes:,} nodes · "
                f"{r.node_updates_per_tick:,} node-updates per tick\n"
                f"full coverage in {r.latency_full_coverage} steps; a chain of "
                f"{r.groups} groups would need {chain} "
                f"({chain / r.latency_full_coverage:.1f}x)\n"
                f"hub fan-out: 12 x {r.seam_bits_per_child} = "
                f"{r.hub_seam_bits} bits — same width as the linear seam"
            )
            return
        depth = 5
        n = self.scales.value()
        stage = min(t // depth, n - 1)
        local = t - stage * depth
        tower = CM.Tower(n)
        self.pipeline_label.setText(
            f"step {t} of {n * depth}   ·   stage {stage} of {n - 1}, "
            f"causal depth {min(local, depth)}/{depth}\n"
            f"{tower.node_updates_per_tick:,} node-updates per tick   ·   "
            f"full cycle {CM.TICKS_PER_CYCLE} ticks = "
            f"{tower.node_ops_per_cycle:,} node-ops\n"
            f"seam between stages: {tower.seam_bits} bits "
            f"({CM.SEAM_NODES} nodes x {CM.BITS_PER_NODE})"
        )

    # -------------------------------- docks ------------------------------- #

    def create_toolbar(self) -> None:
        bar = QToolBar("Main", self)
        bar.setMovable(False)
        reset = QAction("Reset view", self)
        reset.triggered.connect(lambda: self.render_scene(reset_camera=True))
        bar.addAction(reset)
        self.addToolBar(bar)

    def create_config_dock(self) -> None:
        dock = QDockWidget("Chip configuration", self)
        dock.setObjectName("configDock")
        panel = QWidget()
        layout = QVBoxLayout(panel)

        form = QGroupBox("Geometry")
        gf = QFormLayout(form)
        self.view_mode = QComboBox()
        self.view_mode.addItems([
            "Single group (120 nodes)",
            "Tower (stacked scales)",
            "Radial cluster (hub + 12)",
        ])
        self.view_mode.setCurrentIndex(2)      # radial: the architecture that won
        self.view_mode.currentTextChanged.connect(self.view_changed)
        gf.addRow("View", self.view_mode)

        self.radial_depth = QSpinBox()
        self.radial_depth.setRange(0, 6)
        self.radial_depth.setValue(1)
        self.radial_depth.valueChanged.connect(self.config_changed)
        gf.addRow("Radial depth", self.radial_depth)

        self.lod_budget = QComboBox()
        self.lod_budget.addItems(["50 k points", "200 k points", "500 k points"])
        self.lod_budget.setCurrentIndex(1)
        self.lod_budget.currentTextChanged.connect(lambda _: self.render_scene(True))
        gf.addRow("LOD budget", self.lod_budget)

        self.spread = QDoubleSpinBox()
        self.spread.setRange(1.0, 12.0)
        self.spread.setValue(3.2)
        self.spread.setSingleStep(0.2)
        self.spread.valueChanged.connect(lambda _: self.render_scene(False))
        gf.addRow("Radial spread", self.spread)

        self.scales = QSpinBox()
        self.scales.setRange(1, 12)
        self.scales.setValue(12)
        self.scales.valueChanged.connect(self.config_changed)
        gf.addRow("Scales", self.scales)

        self.size_mode = QComboBox()
        self.size_mode.addItems(["Uniform", "phi^2 (compressed proxy)"])
        self.size_mode.currentTextChanged.connect(lambda _: self.render_scene(True))
        gf.addRow("Scale size", self.size_mode)

        self.spacing = QDoubleSpinBox()
        self.spacing.setRange(0.5, 12.0)
        self.spacing.setValue(2.6)
        self.spacing.setSingleStep(0.2)
        self.spacing.valueChanged.connect(lambda _: self.render_scene(False))
        gf.addRow("Stage spacing", self.spacing)

        self.tilt = QDoubleSpinBox()
        self.tilt.setRange(0.0, 90.0)
        self.tilt.setValue(20.0)
        self.tilt.valueChanged.connect(lambda _: self.render_scene(False))
        gf.addRow("4D tilt", self.tilt)

        self.show_edges = QCheckBox("Show 720 edges")
        self.show_edges.setChecked(True)
        self.show_edges.toggled.connect(lambda _: self.render_scene(False))
        gf.addRow(self.show_edges)

        self.edge_strength = QComboBox()
        self.edge_strength.addItems(["faint", "normal", "strong"])
        self.edge_strength.setCurrentIndex(1)
        self.edge_strength.currentTextChanged.connect(lambda _: self.render_scene(False))
        gf.addRow("Edge visibility", self.edge_strength)

        self.wave_style = QComboBox()
        self.wave_style.addItems(["Solid (replace)",
                                  "Overlay (keep structure)",
                                  "Front only"])
        self.wave_style.setCurrentIndex(1)
        self.wave_style.currentTextChanged.connect(lambda _: self.render_scene(False))
        gf.addRow("Wave style", self.wave_style)

        # Roadmap 2.3: role colouring is a MODE, not the default. Roles and
        # wave state used to compete for the one channel that carries meaning.
        self.colour_mode = QComboBox()
        self.colour_mode.addItems(["Wave (black base)",
                                   "Roles (colour base)",
                                   "Structure (dim base)"])
        self.colour_mode.setCurrentIndex(0)     # black base: colour is state
        self.colour_mode.currentTextChanged.connect(lambda _: self.render_scene(False))
        gf.addRow("Vertex colour", self.colour_mode)

        self.show_seams = QCheckBox("Show 84-bit seams")
        self.show_seams.setChecked(True)
        self.show_seams.toggled.connect(lambda _: self.render_scene(False))
        gf.addRow(self.show_seams)
        layout.addWidget(form)

        silicon = QGroupBox("Silicon (ESTIMATE)")
        sf = QFormLayout(silicon)
        self.band = QComboBox()
        self.band.addItems(list(CM.BANDS))
        self.band.setCurrentText("moderate")
        self.band.currentTextChanged.connect(self.config_changed)
        sf.addRow("Band", self.band)

        self.die_budget = QComboBox()
        self.die_budget.addItems(list(CM.DIE_BUDGETS))
        self.die_budget.setCurrentText("mid (50 B)")
        self.die_budget.currentTextChanged.connect(self.config_changed)
        sf.addRow("Die budget", self.die_budget)

        self.chips = QSpinBox()
        self.chips.setRange(1, 12)
        self.chips.setValue(1)
        self.chips.valueChanged.connect(self.config_changed)
        sf.addRow("Chips", self.chips)
        layout.addWidget(silicon)

        self.metrics = QTableWidget(0, 2)
        self.metrics.setHorizontalHeaderLabels(["quantity", "value"])
        self.metrics.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.metrics.verticalHeader().setVisible(False)
        layout.addWidget(self.metrics, 1)

        note = QLabel(
            "Structural rows are exact — they follow from the geometry. Rows "
            "marked ESTIMATE depend on the band and are unverified engineering "
            "figures, as the corpus states."
        )
        note.setWordWrap(True)
        note.setObjectName("muted")
        layout.addWidget(note)

        dock.setWidget(panel)
        self.addDockWidget(Qt.LeftDockWidgetArea, dock)

    def create_roles_dock(self) -> None:
        dock = QDockWidget("Node roles", self)
        dock.setObjectName("rolesDock")
        panel = QWidget()
        layout = QVBoxLayout(panel)

        self.role_visible: dict[str, bool] = {}
        self.role_table = QTableWidget(len(self.roles), 3)
        self.role_table.setHorizontalHeaderLabels(["role", "nodes", "bits"])
        self.role_table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.role_table.verticalHeader().setVisible(False)
        for row, entry in enumerate(CM.role_summary(self.lattice, self.pole)):
            name = entry["role"]
            self.role_visible[name] = True
            item = QTableWidgetItem(name)
            item.setForeground(QColor(CM.ROLE_COLORS[name]))
            item.setFlags(item.flags() | Qt.ItemIsUserCheckable)
            item.setCheckState(Qt.Checked)
            self.role_table.setItem(row, 0, item)
            self.role_table.setItem(row, 1, QTableWidgetItem(f"{entry['nodes']}"))
            self.role_table.setItem(row, 2, QTableWidgetItem(f"{entry['bits']:.0f}"))
        self.role_table.itemChanged.connect(self.role_toggled)
        layout.addWidget(self.role_table, 1)

        note = QLabel(
            "Roles are the nine latitude shells from the centre pole: "
            "1-12-20-12-30-12-20-12-1. Poles 2, belt 30, compute shells 88 "
            "(4x12 icosahedral + 2x20 dodecahedral). The belt carries a 5-frame "
            "address and 3-type tag as well, so ~10.91 bits rather than 7.\n\n"
            "The 25-node conserved kernel is counted in capacity but the corpus "
            "does not specify which 25 nodes, so it is not drawn."
        )
        note.setWordWrap(True)
        note.setObjectName("muted")
        layout.addWidget(note)

        dock.setWidget(panel)
        self.addDockWidget(Qt.RightDockWidgetArea, dock)

    def create_emulator_dock(self) -> None:
        dock = QDockWidget("ISA emulator", self)
        dock.setObjectName("emuDock")
        panel = QWidget()
        layout = QVBoxLayout(panel)

        self.program = QComboBox()
        self.program.addItems(list(PROGRAMS))
        layout.addWidget(self.program)

        run = QPushButton("Run program")
        run.clicked.connect(self.run_program)
        layout.addWidget(run)

        self.emu_output = QPlainTextEdit()
        self.emu_output.setReadOnly(True)
        self.emu_output.setPlainText(
            "Runs on the exact golden ALU: a datum is (a, b) meaning a + b·phi\n"
            "with integer a, b. No rounding occurs at any point.\n\n"
            "Choose a program and press Run."
        )
        layout.addWidget(self.emu_output, 1)

        dock.setWidget(panel)
        self.addDockWidget(Qt.RightDockWidgetArea, dock)

    def create_pipeline_dock(self) -> None:
        dock = QDockWidget("Pipeline / tick", self)
        dock.setObjectName("pipeDock")
        panel = QWidget()
        layout = QVBoxLayout(panel)

        inj = QHBoxLayout()
        inj.addWidget(QLabel("Inject at node"))
        self.inject_node = QSpinBox()
        self.inject_node.setRange(0, 119)
        self.inject_node.setValue(int(np.argmax(self.vertices_4d[:, 0])))
        self.inject_node.valueChanged.connect(self.injection_changed)
        inj.addWidget(self.inject_node, 1)
        self.pick_button = QPushButton("Pick in view")
        self.pick_button.setCheckable(True)
        self.pick_button.toggled.connect(self.toggle_picking)
        inj.addWidget(self.pick_button)
        layout.addLayout(inj)

        self.inject_label = QLabel()
        self.inject_label.setWordWrap(True)
        self.inject_label.setObjectName("muted")
        layout.addWidget(self.inject_label)

        src = QHBoxLayout()
        src.addWidget(QLabel("Extra sources"))
        self.extra_sources = QLineEdit()
        self.extra_sources.setPlaceholderText("e.g. 40, 100  (blank = one source)")
        self.extra_sources.editingFinished.connect(lambda: self.render_scene(False))
        src.addWidget(self.extra_sources, 1)
        layout.addLayout(src)

        stg = QHBoxLayout()
        stg.addWidget(QLabel("Stagger sources"))
        self.stagger = QSpinBox()
        self.stagger.setRange(0, 10)
        self.stagger.setValue(1)
        self.stagger.setSpecialValueText("simultaneous")
        self.stagger.setSuffix(" ticks apart")
        self.stagger.valueChanged.connect(lambda _: self.render_scene(False))
        stg.addWidget(self.stagger, 1)
        layout.addLayout(stg)

        rate = QHBoxLayout()
        rate.addWidget(QLabel("Inject every"))
        self.inject_every = QSpinBox()
        self.inject_every.setRange(0, 10)
        self.inject_every.setValue(0)
        self.inject_every.setSpecialValueText("once")
        self.inject_every.setSuffix(" ticks")
        self.inject_every.valueChanged.connect(lambda _: self.render_scene(False))
        rate.addWidget(self.inject_every, 1)
        layout.addLayout(rate)

        self.wave_active = QCheckBox("Show propagation")
        self.wave_active.setChecked(True)
        self.wave_active.toggled.connect(lambda _: self.render_scene(False))
        layout.addWidget(self.wave_active)

        buttons = QGridLayout()
        self.play_button = QPushButton("Play")
        step = QPushButton("Step")
        reset = QPushButton("Reset")
        self.play_button.clicked.connect(self.pipeline_toggle)
        step.clicked.connect(self.pipeline_step)
        reset.clicked.connect(self.pipeline_reset)
        buttons.addWidget(self.play_button, 0, 0)
        buttons.addWidget(step, 0, 1)
        buttons.addWidget(reset, 0, 2)
        layout.addLayout(buttons)

        speed = QSlider(Qt.Horizontal)
        speed.setRange(60, 900)
        speed.setValue(320)
        speed.setInvertedAppearance(True)
        speed.valueChanged.connect(lambda v: self.play_timer.setInterval(int(v)))
        layout.addWidget(speed)

        self.pipeline_label = QLabel()
        self.pipeline_label.setWordWrap(True)
        self.pipeline_label.setObjectName("muted")
        layout.addWidget(self.pipeline_label)

        dock.setWidget(panel)
        self.addDockWidget(Qt.LeftDockWidgetArea, dock)
        self.refresh_pipeline_label()

    def create_economics_dock(self) -> None:
        """Cost, power and footprint, driven by the band and die-budget above."""
        dock = QDockWidget("Economics — cost, power, footprint", self)
        dock.setObjectName("econDock")
        panel = QWidget()
        layout = QVBoxLayout(panel)

        self.econ_table = QTableWidget(0, 9)
        self.econ_table.setHorizontalHeaderLabels([
            "chips", "node-ops/s", "silicon $", "ops per $",
            "area ft2", "ops per ft2", "watts", "W per ft2", "BTU/hr"])
        self.econ_table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.econ_table.verticalHeader().setVisible(False)
        layout.addWidget(self.econ_table, 1)

        note = QLabel(
            "ESTIMATE throughout. Silicon only, at volume on a mature node: "
            "$100 per large die, 800 mm2 per die. Excludes packaging, assembly, "
            "board, cooling and NRE. Every figure also inherits the band's "
            "unverified transistor and energy parameters, so these are "
            "planning-grade comparisons, not quotes.")
        note.setWordWrap(True)
        note.setObjectName("muted")
        layout.addWidget(note)

        dock.setWidget(panel)
        self.addDockWidget(Qt.RightDockWidgetArea, dock)
        self.refresh_economics()

    def refresh_economics(self) -> None:
        if not hasattr(self, "econ_table"):
            return
        band = CM.BANDS[self.band.currentText()]
        budget = CM.DIE_BUDGETS[self.die_budget.currentText()]
        unit = (self.radial_cluster() if self.is_radial()
                else CM.Tower(self.scales.value()))
        die = CM.Die(budget, band, unit)

        rows = [1, 2, 6, 12]
        self.econ_table.setRowCount(len(rows))
        for r, chips in enumerate(rows):
            e = CM.economics(die, chips)
            cells = [
                f"{chips}",
                CM.human(e["node_ops_per_sec"], "op/s"),
                f"${e['silicon_cost_usd']:,.0f}",
                CM.human(e["ops_per_dollar"], "op/s/$"),
                f"{e['area_sqft']:.4f}",
                CM.human(e["ops_per_sqft"], "op/s/ft2"),
                f"{e['watts']:,.0f}",
                f"{e['watts_per_sqft']:,.0f}",
                f"{e['btu_per_hour']:,.0f}",
            ]
            for c, text in enumerate(cells):
                item = QTableWidgetItem(text)
                if c == 0:
                    item.setForeground(QColor("#9fd0f0"))
                self.econ_table.setItem(r, c, item)

    def create_answer_dock(self) -> None:
        """Cost per ANSWER — lattice against a measured CPU baseline."""
        dock = QDockWidget("Cost per answer", self)
        dock.setObjectName("answerDock")
        panel = QWidget()
        layout = QVBoxLayout(panel)

        row = QHBoxLayout()
        self.workload = QComboBox()
        self.workload.addItems(["x^2 = 1 + x", "x^3 = x", "x^4 = 5x^2 - 4"])
        row.addWidget(QLabel("Workload"))
        row.addWidget(self.workload, 1)
        go = QPushButton("Compute")
        go.clicked.connect(self.compute_cost_per_answer)
        row.addWidget(go)
        layout.addLayout(row)

        self.answer_table = QTableWidget(0, 6)
        self.answer_table.setHorizontalHeaderLabels(
            ["stage", "roots", "time", "energy", "$ / answer", "answers / $"])
        self.answer_table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.answer_table.verticalHeader().setVisible(False)
        layout.addWidget(self.answer_table, 1)

        self.answer_note = QLabel(
            "Press Compute. The CPU row is MEASURED on this machine; the "
            "lattice rows are ESTIMATE from the band's unverified clock and "
            "joules-per-op. Evaluation is costed through the golden ALU "
            "(mul = 4 int-mult + 3 int-add) — the carrier compares the two "
            "ledger sides but does not evaluate them.")
        self.answer_note.setWordWrap(True)
        self.answer_note.setObjectName("muted")
        layout.addWidget(self.answer_note)

        dock.setWidget(panel)
        self.addDockWidget(Qt.LeftDockWidgetArea, dock)

    def compute_cost_per_answer(self) -> None:
        import sys as _sys
        from pathlib import Path as _Path
        comp = _Path(__file__).resolve().parent.parent / "Compiler"
        for extra in (str(comp),
                      str(comp.parent / "Topological ISA"),
                      str(comp.parent / "Coherence")):
            if extra not in _sys.path:
                _sys.path.insert(0, extra)
        import cost_per_answer as CPA
        import emulate as EM

        name = self.workload.currentText()
        spec = next(p for p in CPA.PROBLEMS if p[0] == name)
        _n, left, right, lo, hi, expect, muls, adds = spec

        band = CM.BANDS[self.band.currentText()]
        budget = CM.DIE_BUDGETS[self.die_budget.currentText()]
        unit = (self.radial_cluster() if self.is_radial()
                else CM.Tower(self.scales.value()))
        die = CM.Die(budget, band, unit)
        econ = CM.economics(die, self.chips.value())

        topology = ("radial depth 2" if self.is_radial() and
                    self.radial_depth.value() >= 2 else
                    "radial depth 1" if self.is_radial() else "linear tower")
        emu = EM.Emulator(topology=topology)

        self.answer_note.setText(f"computing {name} on {topology} ...")
        QApplication.processEvents()

        roots_l, st = emu.sweep(left, right, lo, hi, 4000)
        t_prop = st.simulated_seconds(band.clock_hz)
        t_eval = CPA.evaluation_seconds(4000, emu.width, muls, adds,
                                        band.clock_hz)
        t_lat = t_prop + t_eval
        d_lat = CPA.dollars(t_lat, econ["watts"], econ["silicon_cost_usd"])
        roots_c, _e, t_cpu = CPA.measure_cpu(left, right, lo, hi, repeats=60)
        d_cpu = CPA.dollars(t_cpu, CPA.CPU_TDP_WATTS, CPA.CPU_PRICE_USD)

        rows = [
            ("propagate (carrier)", "", t_prop, None, None, None),
            ("evaluate (golden ALU)", "", t_eval, None, None, None),
            ("LATTICE total", len(roots_l), t_lat, d_lat["energy_j"],
             d_lat["total"], 1 / d_lat["total"]),
            (f"CPU ({CPA.CPU_NAME})", len(roots_c), t_cpu, d_cpu["energy_j"],
             d_cpu["total"], 1 / d_cpu["total"]),
        ]
        self.answer_table.setRowCount(len(rows))
        for r, (stage, nroots, t, e, dollars_, per) in enumerate(rows):
            cells = [stage, "" if nroots == "" else str(nroots),
                     f"{t*1e6:,.2f} us",
                     "" if e is None else f"{e*1e6:,.2f} uJ",
                     "" if dollars_ is None else f"{dollars_:.2e}",
                     "" if per is None else f"{per:,.3g}"]
            for c, text in enumerate(cells):
                item = QTableWidgetItem(text)
                if stage.startswith("LATTICE"):
                    item.setForeground(QColor("#06d6a0"))
                elif stage.startswith("CPU"):
                    item.setForeground(QColor("#ffd166"))
                self.answer_table.setItem(r, c, item)

        speed = t_cpu / t_lat if t_lat else float("inf")
        energy = d_cpu["energy_j"] / d_lat["energy_j"] if d_lat["energy_j"] else 0
        cheap = d_cpu["total"] / d_lat["total"] if d_lat["total"] else 0
        bound = ("evaluation-bound" if t_eval > t_prop else "transport-bound")
        self.answer_note.setText(
            f"{name} on {topology}, {self.band.currentText()} band — "
            f"time {speed:,.0f}x, energy {energy:,.0f}x, dollars {cheap:,.0f}x. "
            f"This workload is {bound} "
            f"(evaluate {t_eval*1e6:.2f} us vs propagate {t_prop*1e6:.2f} us).\n\n"
            "CPU row MEASURED here; lattice rows ESTIMATE from unverified band "
            "parameters. Capital amortised over 3 y at 100% utilisation, which "
            "flatters whichever machine is faster — read the dollar column as a "
            "shape, not a price. The two do not return the same thing: the "
            "lattice returns every balance at sweep resolution; Newton returns "
            "machine precision but can miss roots.")

    # ------------------------------ callbacks ----------------------------- #

    def role_toggled(self, item) -> None:
        if item.column() != 0:
            return
        self.role_visible[item.text()] = item.checkState() == Qt.Checked
        self.render_scene(reset_camera=False)

    def config_changed(self, *_args) -> None:
        self.refresh_metrics()
        self.refresh_economics()
        self.refresh_pipeline_label()
        self.render_scene(reset_camera=False)

    def refresh_metrics(self) -> None:
        band = CM.BANDS[self.band.currentText()]
        budget = CM.DIE_BUDGETS[self.die_budget.currentText()]

        if self.is_radial():
            unit = self.radial_cluster()
            chain = unit.linear_equivalent_latency()
            head = [
                ("topology", f"radial, depth {unit.depth}"),
                ("groups", f"{unit.groups:,}"),
                ("distinct nodes", f"{unit.distinct_nodes:,}"),
                ("bits", f"{unit.bits:,}"),
                ("seam per child", f"{unit.seam_bits_per_child} bits (1 node)"),
                ("hub fan-out width", f"{unit.hub_seam_bits} bits (12 x 7)"),
                ("conserved kernel", f"{unit.kernel_dims} dims"),
                ("node-updates / tick", f"{unit.node_updates_per_tick:,}"),
                ("node-ops / 60-tick cycle", f"{unit.node_ops_per_cycle:,}"),
                ("full-coverage latency", f"{unit.latency_full_coverage} steps"),
                ("same count as a chain", f"{chain} steps "
                                          f"({chain / unit.latency_full_coverage:.1f}x slower)"),
            ]
            # does this cluster fit on the selected die?
            probe = CM.Die(budget, band, unit)
            cap = CM.Die(budget, band, CM.Tower(12)).nodes
            dies = unit.distinct_nodes / cap if cap else float("inf")
            if dies <= 1.0:
                head.append(("die occupancy",
                             f"{dies*100:.2f}% of one die (logic)"))
            else:
                head.append(("die occupancy",
                             f"MULTI-DIE: {dies:.2f} dies required"))
                head.append(("partition",
                             f"cut at generation 1 -> 12 subtrees of "
                             f"{CM.RadialCluster(depth=max(unit.depth-1,0)).groups:,} groups"))
                head.append(("inter-die links",
                             f"12 links (same node count as one linear seam)"))
        else:
            unit = CM.Tower(self.scales.value())
            head = [
                ("topology", f"linear tower, {unit.scales} scales"),
                ("nodes per group", f"{CM.GROUP_NODES}"),
                ("distinct nodes in tower", f"{unit.distinct_nodes:,}"),
                ("bits in tower", f"{unit.bits:,}"),
                ("seam width", f"{unit.seam_bits} bits"),
                ("conserved kernel", f"{unit.kernel_dims} dims"),
                ("node-updates / tick", f"{unit.node_updates_per_tick:,}"),
                ("node-ops / 60-tick cycle", f"{unit.node_ops_per_cycle:,}"),
                ("injection ports",
                 f"{unit.injection_ports} ({unit.injection_bits} bits)"),
                ("config space", f"~10^{unit.config_space_log10:,.0f}"),
            ]

        die = CM.Die(budget, band, unit)
        cluster = CM.Cluster(die, self.chips.value())
        tower = unit          # naming below is topology-agnostic

        rows = head + [
            ("— ESTIMATE below —", ""),
            ("transistors / unit", f"{tower.transistors(band):,}"),
            ("units / die", f"{die.towers:,}"),
            ("nodes / die", f"{die.nodes:,}"),
            ("node-ops / sec (1 die)", CM.human(die.node_ops_per_sec, "op/s")),
            ("power (1 die)", f"{die.watts:,.0f} W"),
            ("thermal (1 die)", f"{die.btu_per_hour:,.0f} BTU/hr"),
            (f"node-ops / sec ({cluster.chips} chips)",
             CM.human(cluster.node_ops_per_sec, "op/s")),
            (f"efficiency ({cluster.chips} chips)",
             f"{cluster.efficiency:.2f}  (GPU ref {cluster.gpu_reference_efficiency:.2f})"),
            (f"power ({cluster.chips} chips)", f"{cluster.watts:,.0f} W"),
        ]
        self.metrics.setRowCount(len(rows))
        for r, (k, v) in enumerate(rows):
            key = QTableWidgetItem(k)
            if k.startswith("—"):
                key.setForeground(QColor("#ffd166"))
            self.metrics.setItem(r, 0, key)
            self.metrics.setItem(r, 1, QTableWidgetItem(v))

    def run_program(self) -> None:
        name = self.program.currentText()
        source, checker = PROGRAMS[name]
        machine = LME.run(source)
        counts = machine.cost.counts()

        lines = [f"program: {name}", ""]
        if checker is not None:
            got, want = checker(machine)
            ok = abs(got - want) < 1e-9
            lines.append(f"result   : {got:.0f}   expected {want:.0f}   "
                         f"{'CORRECT' if ok else 'WRONG'}")
        else:
            lines.append(f"phi^2    : {machine.reg[1]}")
            lines.append(f"phi + 1  : {machine.reg[2]}")
            lines.append(f"zero flag: {machine.flags['zero']}   "
                         f"({'EXACT in Z[phi]' if machine.flags['zero'] else 'not equal'})")
        lines += ["", "lattice-hardware cost:"]
        for k, v in counts.items():
            lines.append(f"   {k:<10s} {v:,}")
        lines += ["", "simulated hardware time (ESTIMATE):"]
        for band_name, hz in LME.BANDS.items():
            ns = LME.sim_time_ns(counts, hz)
            lines.append(f"   {band_name:<13s} {ns:8.1f} ns  @ {hz/1e9:.0f} GHz")
        lines += ["", "Serial code runs at ordinary CPU speed; the machine's win",
                  "is width — up to 1,440 lanes on a single plate."]
        self.emu_output.setPlainText("\n".join(lines))

    # -------------------------------- theme ------------------------------- #

    def apply_theme(self) -> None:
        self.setStyleSheet("""
            QMainWindow, QWidget { background: #141a24; color: #dce6f2; }
            QDockWidget::title { background: #1c2533; padding: 6px; }
            QGroupBox { border: 1px solid #2b3647; border-radius: 6px;
                        margin-top: 10px; padding-top: 10px; }
            QGroupBox::title { subcontrol-origin: margin; left: 8px;
                               color: #9fd0f0; }
            QPushButton { background: #26344a; border: 1px solid #35485f;
                          border-radius: 5px; padding: 5px 10px; }
            QPushButton:hover { background: #31435e; }
            QComboBox, QSpinBox, QDoubleSpinBox, QPlainTextEdit, QTableWidget {
                background: #1b2430; border: 1px solid #2f3d4f;
                border-radius: 4px; padding: 3px; }
            QHeaderView::section { background: #1c2533; border: 0px;
                                   padding: 4px; color: #9fd0f0; }
            QPlainTextEdit { font-family: monospace; }
            QLabel#muted { color: #92a2b8; }
        """)


def main() -> int:
    app = QApplication(sys.argv)
    app.setApplicationName("Prime Framework Chip Studio")
    window = ChipStudio()
    window.show()
    return app.exec()


if __name__ == "__main__":
    raise SystemExit(main())
