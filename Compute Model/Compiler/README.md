# Compiler / ISA / Architectures reference

`PrimeFramework_Compiler_ISA_Architectures.docx` is **generated**, not
hand-written. Every number, opcode, cost count and program output in it is
produced by executing the model at generation time, so the document cannot
drift away from the code.

## Regenerate

```bash
cd "Compute Model/Compiler"
../../.venv/bin/python make_reference.py
```

Do that after any change to `chip_model.py`, `lattice_structure.py`,
`Lattice_Machine_emulator.py` or the carrier geometry, and the document follows.

Edit `make_reference.py`, never a `.docx` — a hand edit is not picked up by the
generator, and it breaks the guarantee that the figures match the code.

## Versioning

Documents are **never overwritten**. Each run writes the next version:

```
PrimeFramework_Compiler_ISA_Architectures_v1.docx
PrimeFramework_Compiler_ISA_Architectures_v2.docx   <- next run, if content changed
```

If a regeneration produces content byte-identical to the newest version, it
writes nothing and says so — that loses no history and keeps the folder from
filling with duplicates. Old versions are never deleted; delete them yourself
if you decide you no longer want one.

## What it draws from

| source | supplies |
|---|---|
| `../Chip Studio/chip_model.py` | Tower and RadialCluster derivations, bands, roles |
| `../600 Cell Code/.../lattice_structure.py` | carrier, adjacency, causal shells, tick |
| `../600 Cell Code/.../main.py` | the 120 vertices and 720 edges |
| `../Architecture/Lattice_Machine_emulator.py` | ISA, cost model, executed programs |

## Scope note

The document specifies what is **built and running**. It states plainly that
the carrier-targeting compiler — problem → lattice state → readout — does not
exist; section 7 specifies what it would have to do. That matches the corpus's
own Part V.2 gap list. Do not let a future edit quietly upgrade that section
from specification to description.

Dependency: `python-docx` (already in the project venv).
