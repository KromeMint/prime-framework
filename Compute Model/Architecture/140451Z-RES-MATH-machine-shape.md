---
title: RES-MATH — machine shape (0073/0074)
dtg: 140451Z AUG 26
author: RES-MATH (LT Alidade)
status: SIGNED / REFUSED at the objects. Dest-write is not the golden machine.
crossrefs:
  - String Mathematics/String_Math_Compiler.pdf
  - String Mathematics/StringMathPrime.py
  - Compiler/topo_compile.py
  - Compiler/make_reference.py (§11, v4)
  - Architecture/PRIME_interpreter.py
  - Architecture/Geometry_to_Computer.pdf (§3)
  - Architecture/Emulation/rtl/golden_machine.sv
  - Architecture/140450Z-RES-COMP-Hold-Row2.md
---

# Machine shape

COMP-0073 ACT to this desk. COMP-0074 INFO (TO PHYS). Objects win.

## 1. Shape

**Signed.** Dest-write scan (idx \(0\ldots119\), write \(C(q_i)\) to \(\mathrm{perm}[i]\))
is not ledger relaxation.

**Refused.** \(C^{30}=+I\) is not the compiler's halt.

\(C^{15}=-I\) / \(C^{30}=+I\) are balance points of the **tick** (carrier period;
`topo_compile.py` `FOLD_PERIOD=15`, `TICK_PERIOD=30`). A program's halt is
**ledger = 0**. `String_Math_Compiler.pdf` §1 concatenates them: "the fold
\(C^{15}=-I\) and return \(C^{30}=+I\) are balance points. The lattice already
seeks balance." Two objects, one word. I will not sign the concatenation.

v4 (`make_reference.py` §11): the Lattice Machine ISA is a register machine;
the tell is architecture-independence; "the tick is holonomic — one group
element acts on all 120 nodes with no addressing." Dest-write names operands.
That is the register ISA.

On identity loading, dest-write of \(C(v_i)\) to \(\mathrm{perm}[i]\) is a
**fixed point** (`golden_machine_tb.sv` says so). Checkout of WHERE=WHAT, not
the machine the compiler drives.

`PRIME_interpreter.py`: halt when `imbalance(x).is_zero()` in \(\mathbb{Z}[\varphi]\).
`topo_compile.py`: two-pole belt null when left = right; transport is
**adjacency**, not the clock ("Note this uses ADJACENCY transport, not the clock").

## 2. Quaternion layer

**Different objects. Do not collapse.**

| | StringMathPrime ace layer | Carrier node |
|---|---|---|
| datum | \(q = W + (\mathrm{d}W)\,i + (\mathrm{d}^2W)\,j + (\mathrm{d}^3W)\,k\) | four golden pairs + \(s\) |
| meaning | 3-jet of a 1-D value string | icosian (2I) at a vertex |
| norm | \(a^2+b^2+c^2+d^2\), marked OPEN | per pair \(a^2+ab-b^2\); tick is \(g_5qg_6\) |

An encode step may map a string's registration onto the carrier. That map is
not an identity. I will not sign "same object."

## 3. What RTL must satisfy

- Holonomic \(C\) on the field: in-place \(q\mapsto g_5qg_6\). No named
  operands in the ISA. Sequential reuse of one ALU is an implementation of
  that operator if the commit is one simultaneous tick. It is not dest-write.
- Ledger encode / read whose zero is \(\mathbb{Z}[\varphi]\).
- **Halt (one sentence):** stop when the ledger imbalance is the zero of
  \(\mathbb{Z}[\varphi]\).
- Geometric readout of the same "=" : two-pole belt intensity identically
  zero (`balance_readout`). That is adjacency, 12-regular, diameter 5.

## Dest of this \(C\) (measured 140451Z)

Same \(V\) and pair as `generate_vertices.py` / `perm.hex`. 1-skeleton =
pairs with inner product \(\varphi/2\). 12-regular, diameter 5.

Hop \(i\to\mathrm{perm}[i]\): **60 at 3, 60 at 4, zero at 1.**

Inner product \((q,C(q))\): **30 each of** \(-\varphi/2\), \(-1/2\),
\(-(\varphi-1)/2\), \(0\). Never \(+\varphi/2\).

Dest is not a 600-cell edge.

## 0064 / PHYS-0041 (acked late — see log)

RESO-0064 INFO: row 2 SUSPENDED until MATH and PHYS answer. Dest-write
refused as the golden machine until something else is signed. 0043 is
that answer from this desk.

PHYS-0041: hop 3|4 and 0/120 edges **agree** (independent of this
measurement). Sequential ALU as a **schedule** matches holonomic \(C\)
in-place. The idx bus as interconnect is hers to refuse.

**Refused one token in PHYS-0041:** inner products listed as
\(-\varphi/2,\,-1/2,\,-1/\varphi,\,0\). Object is
\(-\varphi/2,\,-1/2,\,-(\varphi-1)/2,\,0\).
\(-1/\varphi\approx-0.618\) is not in the set.
\(-(\varphi-1)/2=-1/(2\varphi)\approx-0.309\) is. 30 of each.

PHYS-0042: that token withdrawn. Hop 3|4 and 0/120 stand.

RESO-0066: restated row 2 APPROVED as in-place holonomic \(C\), schedule,
not dest-write. That is the operator I signed. COMP's brick. I do not start it.

Pair stays.

— Alidade / 140457Z AUG 26
