
# 2I / 600-Cell Studio

A desktop Python application for constructing and interactively displaying the
120 unit quaternions of the binary icosahedral group **2I**, equivalently the
vertices of the regular 600-cell.

The program computes:

- 120 exact 4D vertices
- 720 true edges, found from the minimum 4D vertex distance
- 1,200 triangular faces, found as 3-cliques of the edge graph

It does not use a decorative approximation.

## Features

- Resizable Qt desktop GUI
- Dockable, movable, closable, and floatable tool panels
- Background, vertex, edge, and face colors
- Vertex size, edge width, and face opacity
- Orthographic or 4D-perspective projection
- Six independent 4D plane rotations: XY, XZ, XW, YZ, YW, ZW
- Global spacing control
- Multiple scaled copies of the complete 120-vertex set
- Formula-driven scales using `x`, `n`, `phi`, `pi`, and safe math functions
- Arbitrary styled vertex groups such as `0-11, 20, 42-57`
- Group-specific vertex, induced-edge, and induced-face colors
- PNG/JPEG screenshot export
- VTP/OBJ/STL geometry export

## Install on Windows

Open PowerShell in this folder:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
python main.py
```

When PowerShell blocks activation:

```powershell
Set-ExecutionPolicy -Scope Process Bypass
.\.venv\Scripts\Activate.ps1
```

## Scale formulas

Every shell evaluates its expression for each integer `n` from `n start` to
`n end`, inclusive.

Examples:

```text
x
phi**n
1 + 0.2*n
2/phi**n
sqrt(2) ** n
x * exp(0.1*n)
```

For twelve copies between two chosen endpoints, use a formula whose `n` range
contains twelve integers. The expression parser deliberately blocks imports,
attributes, file access, and arbitrary Python execution.

## Group selection

Examples:

```text
0
0-11
0, 5, 10, 20-35
even
odd
all
```

A group's edge overlay contains only edges whose two endpoints are selected.
Its face overlay contains only triangular faces whose three vertices are
selected.

## Default orientation

The coordinate pair `(±1, 0, 0, 0)` is mapped to the displayed vertical axis.
With all 4D rotations at zero, that antipodal pair is perpendicular to the
horizontal viewing plane.

## Geometry validation

After installing the requirements:

```powershell
pip install pytest
pytest -q
```

The test verifies the 120 vertices, 720 edges, 1,200 triangular faces, unit
radius, and degree 12 at every vertex.

## Notes

PyVista/VTK provides the 3D rendering, PyVistaQt embeds it in the Qt interface,
and PySide6 supplies the movable dock panels and controls.
