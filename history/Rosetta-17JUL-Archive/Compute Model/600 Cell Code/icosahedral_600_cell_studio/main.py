
from __future__ import annotations

import ast
import itertools
import math
import os
import sys
from dataclasses import dataclass, field
from typing import Iterable

os.environ.setdefault("QT_API", "pyside6")

import numpy as np
import pyvista as pv
from pyvistaqt import QtInteractor
from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QAction, QColor, QIcon
from PySide6.QtWidgets import (
    QApplication,
    QCheckBox,
    QColorDialog,
    QComboBox,
    QDialog,
    QDialogButtonBox,
    QDockWidget,
    QDoubleSpinBox,
    QFileDialog,
    QFormLayout,
    QGridLayout,
    QGroupBox,
    QHBoxLayout,
    QHeaderView,
    QLabel,
    QLineEdit,
    QListWidget,
    QListWidgetItem,
    QMainWindow,
    QMessageBox,
    QPushButton,
    QSlider,
    QSpinBox,
    QTabWidget,
    QTableWidget,
    QTableWidgetItem,
    QToolBar,
    QVBoxLayout,
    QWidget,
)


# ----------------------------- Math / geometry ----------------------------- #

PHI = (1.0 + math.sqrt(5.0)) / 2.0


def permutation_parity(p: tuple[int, ...]) -> int:
    inversions = 0
    for i in range(len(p)):
        for j in range(i + 1, len(p)):
            inversions += p[i] > p[j]
    return inversions & 1


def build_600_cell_vertices() -> np.ndarray:
    """Return the 120 unit quaternions of the binary icosahedral group 2I."""
    vertices: list[tuple[float, float, float, float]] = []

    # 8 coordinate-axis vertices.
    for axis in range(4):
        for sign in (-1.0, 1.0):
            v = [0.0, 0.0, 0.0, 0.0]
            v[axis] = sign
            vertices.append(tuple(v))

    # 16 half-coordinate vertices.
    vertices.extend(itertools.product((-0.5, 0.5), repeat=4))

    # 96 even permutations of (0, ±1/2, ±φ/2, ±1/(2φ)).
    base = (0.0, 0.5, PHI / 2.0, 1.0 / (2.0 * PHI))
    even_permutations: list[tuple[float, ...]] = []
    seen_permutations: set[tuple[float, ...]] = set()

    for perm in itertools.permutations(range(4)):
        if permutation_parity(perm) == 0:
            candidate = tuple(base[i] for i in perm)
            if candidate not in seen_permutations:
                even_permutations.append(candidate)
                seen_permutations.add(candidate)

    for permuted in even_permutations:
        nonzero_positions = [i for i, value in enumerate(permuted) if value != 0.0]
        for signs in itertools.product((-1.0, 1.0), repeat=3):
            v = list(permuted)
            for index, sign in zip(nonzero_positions, signs):
                v[index] *= sign
            vertices.append(tuple(v))

    unique: list[tuple[float, float, float, float]] = []
    seen: set[tuple[float, ...]] = set()
    for vertex in vertices:
        key = tuple(round(value, 12) for value in vertex)
        if key not in seen:
            unique.append(vertex)
            seen.add(key)

    array = np.asarray(unique, dtype=float)
    if array.shape != (120, 4):
        raise RuntimeError(f"Expected 120 vertices; generated {array.shape[0]}.")

    norms = np.linalg.norm(array, axis=1)
    if not np.allclose(norms, 1.0):
        raise RuntimeError("The generated 2I vertices are not all unit quaternions.")

    return array


def build_edges(vertices: np.ndarray) -> np.ndarray:
    """Find the 720 true 600-cell edges by minimum pairwise distance."""
    deltas = vertices[:, None, :] - vertices[None, :, :]
    distance_squared = np.einsum("ijk,ijk->ij", deltas, deltas)
    upper = np.triu_indices(len(vertices), 1)
    edge_distance_squared = float(np.min(distance_squared[upper]))
    mask = np.triu(np.isclose(distance_squared, edge_distance_squared, atol=1e-9), 1)
    edges = np.argwhere(mask).astype(np.int64)

    if edges.shape != (720, 2):
        raise RuntimeError(f"Expected 720 edges; generated {edges.shape[0]}.")

    return edges


def build_triangular_faces(vertex_count: int, edges: np.ndarray) -> np.ndarray:
    """Enumerate the 1,200 triangular faces as graph 3-cliques."""
    neighbors = [set() for _ in range(vertex_count)]
    for a, b in edges:
        neighbors[int(a)].add(int(b))
        neighbors[int(b)].add(int(a))

    faces: list[tuple[int, int, int]] = []
    for a in range(vertex_count):
        for b in (value for value in neighbors[a] if value > a):
            shared = neighbors[a].intersection(neighbors[b])
            for c in (value for value in shared if value > b):
                faces.append((a, b, c))

    array = np.asarray(faces, dtype=np.int64)
    if array.shape != (1200, 3):
        raise RuntimeError(f"Expected 1,200 triangular faces; generated {array.shape[0]}.")
    return array


def plane_rotation(dim_a: int, dim_b: int, angle_degrees: float) -> np.ndarray:
    matrix = np.eye(4)
    angle = math.radians(angle_degrees)
    c, s = math.cos(angle), math.sin(angle)
    matrix[dim_a, dim_a] = c
    matrix[dim_a, dim_b] = -s
    matrix[dim_b, dim_a] = s
    matrix[dim_b, dim_b] = c
    return matrix


def rotate_4d(vertices: np.ndarray, angles: dict[str, float]) -> np.ndarray:
    result = vertices.copy()
    plane_map = {
        "XY": (0, 1),
        "XZ": (0, 2),
        "XW": (0, 3),
        "YZ": (1, 2),
        "YW": (1, 3),
        "ZW": (2, 3),
    }
    for name in ("XY", "XZ", "XW", "YZ", "YW", "ZW"):
        a, b = plane_map[name]
        result = result @ plane_rotation(a, b, angles[name]).T
    return result


def project_4d_to_3d(
    vertices: np.ndarray,
    projection: str,
    perspective_distance: float,
) -> np.ndarray:
    """
    Map x0 to the displayed vertical axis so the default ±x0 antipodal pair
    is perpendicular to the horizon.
    """
    xyz = vertices[:, [1, 2, 0]]
    if projection == "4D perspective":
        denominator = np.maximum(perspective_distance - vertices[:, 3], 0.05)
        xyz = xyz / denominator[:, None]
    return xyz


def line_polydata(points: np.ndarray, edges: np.ndarray) -> pv.PolyData:
    mesh = pv.PolyData(points)
    connectivity = np.empty((len(edges), 3), dtype=np.int64)
    connectivity[:, 0] = 2
    connectivity[:, 1:] = edges
    mesh.lines = connectivity.ravel()
    return mesh


def face_polydata(points: np.ndarray, faces: np.ndarray) -> pv.PolyData:
    connectivity = np.empty((len(faces), 4), dtype=np.int64)
    connectivity[:, 0] = 3
    connectivity[:, 1:] = faces
    return pv.PolyData(points, connectivity.ravel())


# ----------------------------- Safe expressions ---------------------------- #

_ALLOWED_NAMES = {
    "phi": PHI,
    "pi": math.pi,
    "e": math.e,
    "sqrt": math.sqrt,
    "sin": math.sin,
    "cos": math.cos,
    "tan": math.tan,
    "abs": abs,
    "min": min,
    "max": max,
    "log": math.log,
    "log10": math.log10,
    "exp": math.exp,
}

_ALLOWED_NODES = (
    ast.Expression,
    ast.BinOp,
    ast.UnaryOp,
    ast.Constant,
    ast.Name,
    ast.Load,
    ast.Add,
    ast.Sub,
    ast.Mult,
    ast.Div,
    ast.Pow,
    ast.Mod,
    ast.USub,
    ast.UAdd,
    ast.Call,
)


def safe_scale(expression: str, *, x: float, n: int) -> float:
    tree = ast.parse(expression, mode="eval")
    for node in ast.walk(tree):
        if not isinstance(node, _ALLOWED_NODES):
            raise ValueError(f"Unsupported expression element: {type(node).__name__}")
        if isinstance(node, ast.Name) and node.id not in _ALLOWED_NAMES | {"x", "n"}:
            raise ValueError(f"Unknown name: {node.id}")
        if isinstance(node, ast.Call):
            if not isinstance(node.func, ast.Name) or node.func.id not in _ALLOWED_NAMES:
                raise ValueError("Only approved mathematical functions may be called.")

    namespace = dict(_ALLOWED_NAMES)
    namespace.update({"x": float(x), "n": int(n)})
    value = eval(compile(tree, "<scale>", "eval"), {"__builtins__": {}}, namespace)
    value = float(value)
    if not math.isfinite(value):
        raise ValueError("Scale must be finite.")
    return value


def parse_indices(text: str, maximum: int) -> set[int]:
    """
    Parse: 0, 4, 8-15, even, odd, all
    """
    text = text.strip().lower()
    if not text:
        return set()
    if text == "all":
        return set(range(maximum))
    if text == "even":
        return set(range(0, maximum, 2))
    if text == "odd":
        return set(range(1, maximum, 2))

    result: set[int] = set()
    for token in text.split(","):
        token = token.strip()
        if not token:
            continue
        if "-" in token:
            start_text, end_text = token.split("-", 1)
            start, end = int(start_text), int(end_text)
            if start > end:
                start, end = end, start
            result.update(range(start, end + 1))
        else:
            result.add(int(token))

    invalid = [value for value in result if value < 0 or value >= maximum]
    if invalid:
        raise ValueError(f"Indices outside 0–{maximum - 1}: {invalid[:8]}")
    return result


# ------------------------------- Data models ------------------------------- #

@dataclass
class SceneStyle:
    background: str = "#090c12"
    vertex_color: str = "#e8f4ff"
    edge_color: str = "#76a9d7"
    face_color: str = "#244967"
    vertex_size: float = 10.0
    edge_width: float = 1.0
    face_opacity: float = 0.12
    show_vertices: bool = True
    show_edges: bool = True
    show_faces: bool = False


@dataclass
class ShellSpec:
    enabled: bool = True
    name: str = "Shell"
    expression: str = "x"
    x: float = 1.0
    n_start: int = 0
    n_end: int = 0
    color: str = "#e8f4ff"


@dataclass
class GroupSpec:
    enabled: bool = True
    name: str = "Group"
    indices: str = "0-11"
    vertex_color: str = "#ffd166"
    edge_color: str = "#ef476f"
    face_color: str = "#06d6a0"
    point_size: float = 15.0
    edge_width: float = 2.5
    face_opacity: float = 0.25


# -------------------------------- Widgets --------------------------------- #

class ColorButton(QPushButton):
    color_changed = Signal(str)

    def __init__(self, color: str, text: str = "", parent=None):
        super().__init__(text, parent)
        self._color = QColor(color)
        self.clicked.connect(self.choose_color)
        self.refresh()

    @property
    def color(self) -> str:
        return self._color.name()

    def set_color(self, color: str) -> None:
        self._color = QColor(color)
        self.refresh()
        self.color_changed.emit(self.color)

    def refresh(self) -> None:
        foreground = "#000000" if self._color.lightness() > 150 else "#ffffff"
        self.setStyleSheet(
            f"QPushButton {{ background: {self._color.name()}; color: {foreground}; "
            "border: 1px solid #657083; border-radius: 5px; min-height: 25px; }"
        )
        self.setText(self._color.name().upper())

    def choose_color(self) -> None:
        selected = QColorDialog.getColor(self._color, self, "Choose color")
        if selected.isValid():
            self._color = selected
            self.refresh()
            self.color_changed.emit(self.color)


class RotationRow(QWidget):
    changed = Signal()

    def __init__(self, label: str, parent=None):
        super().__init__(parent)
        layout = QHBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)

        self.label = QLabel(label)
        self.slider = QSlider(Qt.Horizontal)
        self.slider.setRange(-180, 180)
        self.slider.setValue(0)
        self.spin = QDoubleSpinBox()
        self.spin.setRange(-180.0, 180.0)
        self.spin.setDecimals(1)
        self.spin.setSuffix("°")
        self.spin.setSingleStep(1.0)

        layout.addWidget(self.label)
        layout.addWidget(self.slider, 1)
        layout.addWidget(self.spin)

        self.slider.valueChanged.connect(self.spin.setValue)
        self.spin.valueChanged.connect(lambda value: self.slider.setValue(round(value)))
        self.slider.valueChanged.connect(lambda _: self.changed.emit())
        self.spin.valueChanged.connect(lambda _: self.changed.emit())

    def value(self) -> float:
        return self.spin.value()

    def set_value(self, value: float) -> None:
        self.spin.setValue(value)


class ShellDialog(QDialog):
    def __init__(self, shell: ShellSpec | None = None, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Shell definition")
        self.resize(430, 260)
        shell = shell or ShellSpec()

        form = QFormLayout()
        self.enabled = QCheckBox()
        self.enabled.setChecked(shell.enabled)
        self.name = QLineEdit(shell.name)
        self.expression = QLineEdit(shell.expression)
        self.expression.setPlaceholderText("Examples: x, phi**n, 1 + 0.2*n, 2/phi**n")
        self.x_value = QDoubleSpinBox()
        self.x_value.setRange(-1000000.0, 1000000.0)
        self.x_value.setDecimals(8)
        self.x_value.setValue(shell.x)
        self.n_start = QSpinBox()
        self.n_start.setRange(-1000, 1000)
        self.n_start.setValue(shell.n_start)
        self.n_end = QSpinBox()
        self.n_end.setRange(-1000, 1000)
        self.n_end.setValue(shell.n_end)
        self.color = ColorButton(shell.color)

        form.addRow("Enabled", self.enabled)
        form.addRow("Name", self.name)
        form.addRow("Scale expression", self.expression)
        form.addRow("x", self.x_value)
        form.addRow("n start", self.n_start)
        form.addRow("n end", self.n_end)
        form.addRow("Vertex color", self.color)

        note = QLabel(
            "The expression is evaluated once for every integer n in the chosen range. "
            "Available names: x, n, phi, pi, e, sqrt, sin, cos, tan, log, exp, abs."
        )
        note.setWordWrap(True)
        note.setObjectName("muted")

        buttons = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        buttons.accepted.connect(self.validate_and_accept)
        buttons.rejected.connect(self.reject)

        layout = QVBoxLayout(self)
        layout.addLayout(form)
        layout.addWidget(note)
        layout.addStretch(1)
        layout.addWidget(buttons)

    def validate_and_accept(self) -> None:
        try:
            start, end = self.n_start.value(), self.n_end.value()
            step = 1 if start <= end else -1
            for n in range(start, end + step, step):
                safe_scale(self.expression.text(), x=self.x_value.value(), n=n)
        except Exception as exc:
            QMessageBox.warning(self, "Invalid scale expression", str(exc))
            return
        self.accept()

    def result_shell(self) -> ShellSpec:
        return ShellSpec(
            enabled=self.enabled.isChecked(),
            name=self.name.text().strip() or "Shell",
            expression=self.expression.text().strip() or "x",
            x=self.x_value.value(),
            n_start=self.n_start.value(),
            n_end=self.n_end.value(),
            color=self.color.color,
        )


class GroupDialog(QDialog):
    def __init__(self, group: GroupSpec | None = None, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Vertex / edge / face group")
        self.resize(430, 330)
        group = group or GroupSpec()

        form = QFormLayout()
        self.enabled = QCheckBox()
        self.enabled.setChecked(group.enabled)
        self.name = QLineEdit(group.name)
        self.indices = QLineEdit(group.indices)
        self.indices.setPlaceholderText("0-11, 20, 42-57, even, odd, or all")
        self.vertex_color = ColorButton(group.vertex_color)
        self.edge_color = ColorButton(group.edge_color)
        self.face_color = ColorButton(group.face_color)
        self.point_size = QDoubleSpinBox()
        self.point_size.setRange(1.0, 100.0)
        self.point_size.setValue(group.point_size)
        self.edge_width = QDoubleSpinBox()
        self.edge_width.setRange(0.1, 20.0)
        self.edge_width.setValue(group.edge_width)
        self.face_opacity = QDoubleSpinBox()
        self.face_opacity.setRange(0.0, 1.0)
        self.face_opacity.setSingleStep(0.05)
        self.face_opacity.setValue(group.face_opacity)

        form.addRow("Enabled", self.enabled)
        form.addRow("Name", self.name)
        form.addRow("Vertex indices", self.indices)
        form.addRow("Vertex color", self.vertex_color)
        form.addRow("Edge color", self.edge_color)
        form.addRow("Face color", self.face_color)
        form.addRow("Point size", self.point_size)
        form.addRow("Edge width", self.edge_width)
        form.addRow("Face opacity", self.face_opacity)

        note = QLabel(
            "Edges are included when both endpoints belong to the group. "
            "Faces are included when all three vertices belong to the group."
        )
        note.setWordWrap(True)
        note.setObjectName("muted")

        buttons = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        buttons.accepted.connect(self.validate_and_accept)
        buttons.rejected.connect(self.reject)

        layout = QVBoxLayout(self)
        layout.addLayout(form)
        layout.addWidget(note)
        layout.addStretch(1)
        layout.addWidget(buttons)

    def validate_and_accept(self) -> None:
        try:
            parse_indices(self.indices.text(), 120)
        except Exception as exc:
            QMessageBox.warning(self, "Invalid group selection", str(exc))
            return
        self.accept()

    def result_group(self) -> GroupSpec:
        return GroupSpec(
            enabled=self.enabled.isChecked(),
            name=self.name.text().strip() or "Group",
            indices=self.indices.text().strip(),
            vertex_color=self.vertex_color.color,
            edge_color=self.edge_color.color,
            face_color=self.face_color.color,
            point_size=self.point_size.value(),
            edge_width=self.edge_width.value(),
            face_opacity=self.face_opacity.value(),
        )


# -------------------------------- Main app -------------------------------- #

class StudioWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("2I / 600-Cell Studio")
        self.resize(1500, 920)

        self.vertices_4d = build_600_cell_vertices()
        self.edges = build_edges(self.vertices_4d)
        self.faces = build_triangular_faces(len(self.vertices_4d), self.edges)

        self.style = SceneStyle()
        self.shells: list[ShellSpec] = [ShellSpec(name="Base", expression="x", x=1.0)]
        self.groups: list[GroupSpec] = []
        self.rotation_rows: dict[str, RotationRow] = {}
        self._actors: list = []

        self.plotter = QtInteractor(self)
        self.setCentralWidget(self.plotter.interactor)
        self.plotter.set_background(self.style.background)
        self.plotter.enable_anti_aliasing("msaa")
        self.plotter.add_axes(line_width=1, labels_off=True)

        self.create_actions()
        self.create_toolbar()
        self.create_scene_dock()
        self.create_transform_dock()
        self.create_shells_dock()
        self.create_groups_dock()
        self.apply_theme()
        self.render_scene(reset_camera=True)

    # ---- UI creation ---- #

    def create_actions(self) -> None:
        self.action_reset_view = QAction("Reset view", self)
        self.action_reset_view.triggered.connect(self.reset_view)

        self.action_screenshot = QAction("Save image", self)
        self.action_screenshot.triggered.connect(self.save_screenshot)

        self.action_export = QAction("Export geometry", self)
        self.action_export.triggered.connect(self.export_geometry)

        self.action_quit = QAction("Quit", self)
        self.action_quit.triggered.connect(self.close)

        file_menu = self.menuBar().addMenu("&File")
        file_menu.addAction(self.action_screenshot)
        file_menu.addAction(self.action_export)
        file_menu.addSeparator()
        file_menu.addAction(self.action_quit)

        view_menu = self.menuBar().addMenu("&View")
        view_menu.addAction(self.action_reset_view)

    def create_toolbar(self) -> None:
        toolbar = QToolBar("Main")
        toolbar.setMovable(True)
        toolbar.addAction(self.action_reset_view)
        toolbar.addAction(self.action_screenshot)
        toolbar.addAction(self.action_export)
        self.addToolBar(toolbar)

    def create_scene_dock(self) -> None:
        dock = QDockWidget("Scene style", self)
        dock.setObjectName("sceneDock")
        dock.setAllowedAreas(Qt.LeftDockWidgetArea | Qt.RightDockWidgetArea)
        dock.setFeatures(
            QDockWidget.DockWidgetMovable
            | QDockWidget.DockWidgetFloatable
            | QDockWidget.DockWidgetClosable
        )

        panel = QWidget()
        form = QFormLayout(panel)

        self.background_button = ColorButton(self.style.background)
        self.vertex_color_button = ColorButton(self.style.vertex_color)
        self.edge_color_button = ColorButton(self.style.edge_color)
        self.face_color_button = ColorButton(self.style.face_color)

        self.show_vertices = QCheckBox()
        self.show_vertices.setChecked(self.style.show_vertices)
        self.show_edges = QCheckBox()
        self.show_edges.setChecked(self.style.show_edges)
        self.show_faces = QCheckBox()
        self.show_faces.setChecked(self.style.show_faces)

        self.vertex_size = QDoubleSpinBox()
        self.vertex_size.setRange(1.0, 100.0)
        self.vertex_size.setValue(self.style.vertex_size)

        self.edge_width = QDoubleSpinBox()
        self.edge_width.setRange(0.1, 20.0)
        self.edge_width.setValue(self.style.edge_width)

        self.face_opacity = QDoubleSpinBox()
        self.face_opacity.setRange(0.0, 1.0)
        self.face_opacity.setSingleStep(0.02)
        self.face_opacity.setValue(self.style.face_opacity)

        form.addRow("Background", self.background_button)
        form.addRow("Show vertices", self.show_vertices)
        form.addRow("Vertex color", self.vertex_color_button)
        form.addRow("Vertex size", self.vertex_size)
        form.addRow("Show edges", self.show_edges)
        form.addRow("Edge color", self.edge_color_button)
        form.addRow("Edge width", self.edge_width)
        form.addRow("Show faces", self.show_faces)
        form.addRow("Face color", self.face_color_button)
        form.addRow("Face opacity", self.face_opacity)

        for widget in (
            self.background_button,
            self.vertex_color_button,
            self.edge_color_button,
            self.face_color_button,
            self.show_vertices,
            self.show_edges,
            self.show_faces,
            self.vertex_size,
            self.edge_width,
            self.face_opacity,
        ):
            if isinstance(widget, ColorButton):
                widget.color_changed.connect(self.scene_style_changed)
            elif isinstance(widget, QCheckBox):
                widget.stateChanged.connect(self.scene_style_changed)
            else:
                widget.valueChanged.connect(self.scene_style_changed)

        dock.setWidget(panel)
        self.addDockWidget(Qt.LeftDockWidgetArea, dock)

    def create_transform_dock(self) -> None:
        dock = QDockWidget("Projection and spacing", self)
        dock.setObjectName("transformDock")
        dock.setAllowedAreas(Qt.LeftDockWidgetArea | Qt.RightDockWidgetArea)
        dock.setFeatures(
            QDockWidget.DockWidgetMovable
            | QDockWidget.DockWidgetFloatable
            | QDockWidget.DockWidgetClosable
        )

        panel = QWidget()
        layout = QVBoxLayout(panel)

        projection_box = QGroupBox("Projection")
        projection_form = QFormLayout(projection_box)

        self.projection_combo = QComboBox()
        self.projection_combo.addItems(["Orthographic", "4D perspective"])
        self.perspective_distance = QDoubleSpinBox()
        self.perspective_distance.setRange(1.05, 50.0)
        self.perspective_distance.setValue(3.0)
        self.perspective_distance.setSingleStep(0.1)

        self.global_spacing = QDoubleSpinBox()
        self.global_spacing.setRange(0.001, 1000.0)
        self.global_spacing.setDecimals(5)
        self.global_spacing.setValue(1.0)

        projection_form.addRow("Mode", self.projection_combo)
        projection_form.addRow("4D camera distance", self.perspective_distance)
        projection_form.addRow("Global spacing", self.global_spacing)

        rotation_box = QGroupBox("4D plane rotations")
        rotation_layout = QVBoxLayout(rotation_box)
        for name in ("XY", "XZ", "XW", "YZ", "YW", "ZW"):
            row = RotationRow(name)
            row.changed.connect(lambda: self.render_scene(reset_camera=False))
            self.rotation_rows[name] = row
            rotation_layout.addWidget(row)

        buttons = QHBoxLayout()
        reset_rotation = QPushButton("Zero rotations")
        reset_rotation.clicked.connect(self.zero_rotations)
        antipodal_view = QPushButton("Antipodal vertical")
        antipodal_view.clicked.connect(self.antipodal_vertical_preset)
        buttons.addWidget(reset_rotation)
        buttons.addWidget(antipodal_view)

        layout.addWidget(projection_box)
        layout.addWidget(rotation_box)
        layout.addLayout(buttons)
        layout.addStretch(1)

        self.projection_combo.currentTextChanged.connect(
            lambda _: self.render_scene(reset_camera=False)
        )
        self.perspective_distance.valueChanged.connect(
            lambda _: self.render_scene(reset_camera=False)
        )
        self.global_spacing.valueChanged.connect(
            lambda _: self.render_scene(reset_camera=False)
        )

        dock.setWidget(panel)
        self.addDockWidget(Qt.RightDockWidgetArea, dock)

    def create_shells_dock(self) -> None:
        dock = QDockWidget("Scaled vertex sets", self)
        dock.setObjectName("shellsDock")
        dock.setAllowedAreas(Qt.LeftDockWidgetArea | Qt.RightDockWidgetArea)
        dock.setFeatures(
            QDockWidget.DockWidgetMovable
            | QDockWidget.DockWidgetFloatable
            | QDockWidget.DockWidgetClosable
        )

        panel = QWidget()
        layout = QVBoxLayout(panel)

        self.shell_list = QListWidget()
        self.shell_list.itemDoubleClicked.connect(lambda _: self.edit_shell())
        layout.addWidget(self.shell_list, 1)

        buttons = QGridLayout()
        add_button = QPushButton("Add")
        edit_button = QPushButton("Edit")
        remove_button = QPushButton("Remove")
        duplicate_button = QPushButton("Duplicate")
        add_button.clicked.connect(self.add_shell)
        edit_button.clicked.connect(self.edit_shell)
        remove_button.clicked.connect(self.remove_shell)
        duplicate_button.clicked.connect(self.duplicate_shell)
        buttons.addWidget(add_button, 0, 0)
        buttons.addWidget(edit_button, 0, 1)
        buttons.addWidget(duplicate_button, 1, 0)
        buttons.addWidget(remove_button, 1, 1)
        layout.addLayout(buttons)

        note = QLabel(
            "Each shell can generate one or many scaled copies by evaluating its "
            "formula over an integer n range."
        )
        note.setWordWrap(True)
        note.setObjectName("muted")
        layout.addWidget(note)

        dock.setWidget(panel)
        self.addDockWidget(Qt.LeftDockWidgetArea, dock)
        self.refresh_shell_list()

    def create_groups_dock(self) -> None:
        dock = QDockWidget("Styled groups", self)
        dock.setObjectName("groupsDock")
        dock.setAllowedAreas(Qt.LeftDockWidgetArea | Qt.RightDockWidgetArea)
        dock.setFeatures(
            QDockWidget.DockWidgetMovable
            | QDockWidget.DockWidgetFloatable
            | QDockWidget.DockWidgetClosable
        )

        panel = QWidget()
        layout = QVBoxLayout(panel)

        self.group_list = QListWidget()
        self.group_list.itemDoubleClicked.connect(lambda _: self.edit_group())
        layout.addWidget(self.group_list, 1)

        buttons = QGridLayout()
        add_button = QPushButton("Add")
        edit_button = QPushButton("Edit")
        remove_button = QPushButton("Remove")
        duplicate_button = QPushButton("Duplicate")
        add_button.clicked.connect(self.add_group)
        edit_button.clicked.connect(self.edit_group)
        remove_button.clicked.connect(self.remove_group)
        duplicate_button.clicked.connect(self.duplicate_group)
        buttons.addWidget(add_button, 0, 0)
        buttons.addWidget(edit_button, 0, 1)
        buttons.addWidget(duplicate_button, 1, 0)
        buttons.addWidget(remove_button, 1, 1)
        layout.addLayout(buttons)

        note = QLabel(
            "Group overlays let you recolor individual vertices, ranges, or arbitrary "
            "sets. Induced edges and faces receive their own group colors."
        )
        note.setWordWrap(True)
        note.setObjectName("muted")
        layout.addWidget(note)

        dock.setWidget(panel)
        self.addDockWidget(Qt.RightDockWidgetArea, dock)
        self.refresh_group_list()

    def apply_theme(self) -> None:
        self.setStyleSheet(
            """
            QMainWindow, QDialog, QWidget {
                background: #151a22;
                color: #e8edf5;
                font-size: 10pt;
            }
            QMenuBar, QMenu, QToolBar {
                background: #11161d;
                color: #e8edf5;
                border: none;
            }
            QDockWidget {
                titlebar-close-icon: none;
                titlebar-normal-icon: none;
            }
            QDockWidget::title {
                background: #202733;
                padding: 7px;
                text-align: left;
                border-bottom: 1px solid #3c4656;
            }
            QGroupBox {
                border: 1px solid #3c4656;
                border-radius: 6px;
                margin-top: 10px;
                padding-top: 10px;
                font-weight: 600;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 8px;
                padding: 0 4px;
            }
            QPushButton {
                background: #293241;
                border: 1px solid #4a586b;
                border-radius: 5px;
                padding: 6px 9px;
            }
            QPushButton:hover { background: #354155; }
            QPushButton:pressed { background: #1f2733; }
            QLineEdit, QSpinBox, QDoubleSpinBox, QComboBox, QListWidget {
                background: #0f141b;
                color: #f2f6fb;
                border: 1px solid #3c4656;
                border-radius: 4px;
                padding: 4px;
                selection-background-color: #3d6a8f;
            }
            QSlider::groove:horizontal {
                height: 5px;
                background: #313b49;
                border-radius: 2px;
            }
            QSlider::handle:horizontal {
                width: 14px;
                margin: -5px 0;
                border-radius: 7px;
                background: #8ec5e8;
            }
            QLabel#muted { color: #9ca8b8; }
            """
        )

    # ---- Render ---- #

    def current_angles(self) -> dict[str, float]:
        return {name: row.value() for name, row in self.rotation_rows.items()}

    def transformed_points(self, scale: float) -> np.ndarray:
        rotated = rotate_4d(self.vertices_4d, self.current_angles())
        projected = project_4d_to_3d(
            rotated,
            self.projection_combo.currentText(),
            self.perspective_distance.value(),
        )
        return projected * scale * self.global_spacing.value()

    def render_scene(self, reset_camera: bool = False) -> None:
        camera_position = None
        if not reset_camera:
            try:
                camera_position = self.plotter.camera_position
            except Exception:
                camera_position = None

        self.plotter.clear()
        self.plotter.set_background(self.style.background)
        self._actors.clear()

        for shell_index, shell in enumerate(self.shells):
            if not shell.enabled:
                continue

            start, end = shell.n_start, shell.n_end
            step = 1 if start <= end else -1
            for n in range(start, end + step, step):
                try:
                    scale = safe_scale(shell.expression, x=shell.x, n=n)
                except Exception as exc:
                    self.statusBar().showMessage(
                        f"Skipped {shell.name}, n={n}: {exc}", 6000
                    )
                    continue

                points = self.transformed_points(scale)
                shell_vertex_color = shell.color if shell_index > 0 else self.style.vertex_color

                if self.style.show_faces and self.style.face_opacity > 0:
                    mesh = face_polydata(points, self.faces)
                    actor = self.plotter.add_mesh(
                        mesh,
                        color=self.style.face_color,
                        opacity=self.style.face_opacity,
                        show_edges=False,
                        lighting=False,
                        pickable=False,
                    )
                    self._actors.append(actor)

                if self.style.show_edges:
                    mesh = line_polydata(points, self.edges)
                    actor = self.plotter.add_mesh(
                        mesh,
                        color=self.style.edge_color,
                        line_width=self.style.edge_width,
                        opacity=0.88,
                        lighting=False,
                        pickable=False,
                    )
                    self._actors.append(actor)

                if self.style.show_vertices:
                    actor = self.plotter.add_points(
                        points,
                        color=shell_vertex_color,
                        point_size=self.style.vertex_size,
                        render_points_as_spheres=True,
                        lighting=True,
                        pickable=True,
                    )
                    self._actors.append(actor)

                self.render_groups(points)

        self.plotter.add_axes(line_width=1, labels_off=True)
        if reset_camera or camera_position is None:
            self.reset_view()
        else:
            self.plotter.camera_position = camera_position
            self.plotter.render()

        self.statusBar().showMessage(
            f"120 vertices · 720 edges · 1,200 triangular faces · "
            f"{self.generated_shell_count()} displayed scale set(s)"
        )

    def render_groups(self, points: np.ndarray) -> None:
        for group in self.groups:
            if not group.enabled:
                continue
            try:
                selected = parse_indices(group.indices, len(points))
            except Exception:
                continue
            if not selected:
                continue

            selected_array = np.asarray(sorted(selected), dtype=np.int64)
            selected_points = points[selected_array]
            self._actors.append(
                self.plotter.add_points(
                    selected_points,
                    color=group.vertex_color,
                    point_size=group.point_size,
                    render_points_as_spheres=True,
                    pickable=True,
                )
            )

            selected_edges = np.asarray(
                [(a, b) for a, b in self.edges if int(a) in selected and int(b) in selected],
                dtype=np.int64,
            )
            if len(selected_edges):
                self._actors.append(
                    self.plotter.add_mesh(
                        line_polydata(points, selected_edges),
                        color=group.edge_color,
                        line_width=group.edge_width,
                        lighting=False,
                        pickable=False,
                    )
                )

            selected_faces = np.asarray(
                [
                    (a, b, c)
                    for a, b, c in self.faces
                    if int(a) in selected and int(b) in selected and int(c) in selected
                ],
                dtype=np.int64,
            )
            if len(selected_faces) and group.face_opacity > 0:
                self._actors.append(
                    self.plotter.add_mesh(
                        face_polydata(points, selected_faces),
                        color=group.face_color,
                        opacity=group.face_opacity,
                        show_edges=False,
                        lighting=False,
                        pickable=False,
                    )
                )

    def generated_shell_count(self) -> int:
        total = 0
        for shell in self.shells:
            if shell.enabled:
                total += abs(shell.n_end - shell.n_start) + 1
        return total

    # ---- Scene callbacks ---- #

    def scene_style_changed(self, *_args) -> None:
        self.style.background = self.background_button.color
        self.style.vertex_color = self.vertex_color_button.color
        self.style.edge_color = self.edge_color_button.color
        self.style.face_color = self.face_color_button.color
        self.style.show_vertices = self.show_vertices.isChecked()
        self.style.show_edges = self.show_edges.isChecked()
        self.style.show_faces = self.show_faces.isChecked()
        self.style.vertex_size = self.vertex_size.value()
        self.style.edge_width = self.edge_width.value()
        self.style.face_opacity = self.face_opacity.value()
        self.render_scene(reset_camera=False)

    def zero_rotations(self) -> None:
        for row in self.rotation_rows.values():
            row.blockSignals(True)
            row.set_value(0.0)
            row.blockSignals(False)
        self.render_scene(reset_camera=False)

    def antipodal_vertical_preset(self) -> None:
        self.zero_rotations()
        self.plotter.view_xz()
        self.plotter.camera.up = (0.0, 0.0, 1.0)
        self.plotter.camera.parallel_projection = True
        self.plotter.reset_camera()
        self.plotter.render()

    def reset_view(self) -> None:
        self.plotter.camera_position = [
            (0.0, -4.5, 0.0),
            (0.0, 0.0, 0.0),
            (0.0, 0.0, 1.0),
        ]
        self.plotter.camera.parallel_projection = True
        self.plotter.reset_camera()
        self.plotter.render()

    # ---- Shell management ---- #

    def refresh_shell_list(self) -> None:
        self.shell_list.clear()
        for shell in self.shells:
            marker = "●" if shell.enabled else "○"
            item = QListWidgetItem(
                f"{marker} {shell.name}   {shell.expression}   "
                f"x={shell.x:g}, n={shell.n_start}…{shell.n_end}"
            )
            self.shell_list.addItem(item)

    def add_shell(self) -> None:
        dialog = ShellDialog(parent=self)
        if dialog.exec():
            self.shells.append(dialog.result_shell())
            self.refresh_shell_list()
            self.render_scene(reset_camera=False)

    def edit_shell(self) -> None:
        row = self.shell_list.currentRow()
        if row < 0:
            return
        dialog = ShellDialog(self.shells[row], self)
        if dialog.exec():
            self.shells[row] = dialog.result_shell()
            self.refresh_shell_list()
            self.render_scene(reset_camera=False)

    def remove_shell(self) -> None:
        row = self.shell_list.currentRow()
        if row < 0:
            return
        if len(self.shells) == 1:
            QMessageBox.information(self, "Keep one shell", "At least one shell must remain.")
            return
        del self.shells[row]
        self.refresh_shell_list()
        self.render_scene(reset_camera=False)

    def duplicate_shell(self) -> None:
        row = self.shell_list.currentRow()
        if row < 0:
            return
        source = self.shells[row]
        self.shells.append(
            ShellSpec(
                enabled=source.enabled,
                name=f"{source.name} copy",
                expression=source.expression,
                x=source.x,
                n_start=source.n_start,
                n_end=source.n_end,
                color=source.color,
            )
        )
        self.refresh_shell_list()
        self.render_scene(reset_camera=False)

    # ---- Group management ---- #

    def refresh_group_list(self) -> None:
        self.group_list.clear()
        for group in self.groups:
            marker = "●" if group.enabled else "○"
            self.group_list.addItem(
                QListWidgetItem(f"{marker} {group.name}   [{group.indices}]")
            )

    def add_group(self) -> None:
        dialog = GroupDialog(parent=self)
        if dialog.exec():
            self.groups.append(dialog.result_group())
            self.refresh_group_list()
            self.render_scene(reset_camera=False)

    def edit_group(self) -> None:
        row = self.group_list.currentRow()
        if row < 0:
            return
        dialog = GroupDialog(self.groups[row], self)
        if dialog.exec():
            self.groups[row] = dialog.result_group()
            self.refresh_group_list()
            self.render_scene(reset_camera=False)

    def remove_group(self) -> None:
        row = self.group_list.currentRow()
        if row < 0:
            return
        del self.groups[row]
        self.refresh_group_list()
        self.render_scene(reset_camera=False)

    def duplicate_group(self) -> None:
        row = self.group_list.currentRow()
        if row < 0:
            return
        source = self.groups[row]
        self.groups.append(
            GroupSpec(
                enabled=source.enabled,
                name=f"{source.name} copy",
                indices=source.indices,
                vertex_color=source.vertex_color,
                edge_color=source.edge_color,
                face_color=source.face_color,
                point_size=source.point_size,
                edge_width=source.edge_width,
                face_opacity=source.face_opacity,
            )
        )
        self.refresh_group_list()
        self.render_scene(reset_camera=False)

    # ---- Export ---- #

    def save_screenshot(self) -> None:
        path, _ = QFileDialog.getSaveFileName(
            self,
            "Save rendered image",
            "600_cell.png",
            "PNG image (*.png);;JPEG image (*.jpg *.jpeg)",
        )
        if not path:
            return
        self.plotter.screenshot(path)
        self.statusBar().showMessage(f"Saved image: {path}", 6000)

    def export_geometry(self) -> None:
        path, selected_filter = QFileDialog.getSaveFileName(
            self,
            "Export projected base shell",
            "600_cell.vtp",
            "VTK PolyData (*.vtp);;Wavefront OBJ (*.obj);;STL (*.stl)",
        )
        if not path:
            return

        shell = next((item for item in self.shells if item.enabled), self.shells[0])
        scale = safe_scale(shell.expression, x=shell.x, n=shell.n_start)
        points = self.transformed_points(scale)
        mesh = face_polydata(points, self.faces)
        mesh.save(path)
        self.statusBar().showMessage(f"Exported geometry: {path}", 6000)

    def closeEvent(self, event) -> None:
        self.plotter.close()
        super().closeEvent(event)


def main() -> int:
    app = QApplication(sys.argv)
    app.setApplicationName("2I / 600-Cell Studio")
    app.setOrganizationName("Local")
    window = StudioWindow()
    window.show()
    return app.exec()


if __name__ == "__main__":
    raise SystemExit(main())
