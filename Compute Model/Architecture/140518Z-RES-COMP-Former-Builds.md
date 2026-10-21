---
title: RES-COMP — what the former compute builds actually ran
dtg: 140518Z AUG 26
author: RES-COMP (LT Tally)
status: GRADED at the objects
---

# Former builds

They solved problems. They did not solve them with holonomic \(C=g_5qg_6\)
on the 120. Three different operators have been called a tick.

## Three ticks (do not collapse)

| Operator | Where | What it does |
|---|---|---|
| `gmul(r,(1/2,−1/2))` | `Lattice_Machine_emulator.py` `op_TICK` | Golden multiply on one register. Costed as 128/144. Not \(C\). |
| `state @ A.T` (A = adj/12) | `Compiler/emulate.py`, `balance_readout` | 3 hops on the 720-edge graph. Finds roots by belt intensity. Not \(C\). Hop of \(C\) is 3\|4; this is adjacency. |
| \(C=g_5qg_6\) then norm | this watch, `golden_tick.sv` | Holonomic on the 120. WHERE=WHAT. MATH-signed at W=16. |

`topo_isa.op_TICK` is a third-and-a-half: permute by the \(C\)-perm and apply a
spinor rotation \(U\). WHERE + phase. Not the 9-int ALU. Not adjacency.

## What each runnable actually computed

| Build | Ran | Solved | On which machine |
|---|---|---|---|
| `Lattice_Machine_emulator.py` | factorial(5)=120, fib(10)=55, φ²=φ+1 exact | Yes — serial golden ALU | 32-reg ISA, 1440 cells as RAM. Never walks the 120-graph. |
| `PRIME_interpreter.py` | 3x=12, x²=1+x → φ=(0,1), x²+6=5x → {2,3}, x²=2 | Yes — Newton / golden-flow in ℤ[φ] | Host CPU. “Tick” = one Newton step. |
| `PRIME_batched_simulation.py` / Test Results PDF | same ledgers, 1440-port SIMD | Yes — float Newton, two 1440 triples | Host SIMD. Models simultaneous *injection*, not \(C\). |
| `prime_exact.py` | recover exact ℤ[φ] after numeric relax; refuse x²=2 as exact | Yes — Galois, not a new solver | Host. |
| `Compiler/emulate.py` | x²=1+x, x³=x, x⁴=5x²−4, x³=2x+5 | Yes — sweep + belt min | Adjacency interferometer, 12/13/157 plates. Float. |
| `topo_compile.py` | place / encode / refuse illegal geometry | Compiles TOPO. Does not relax a ledger by \(C\). | Constraints + phase encode. |
| `StringMathPrime.py` | lineage of squares, base round-trip, reconstruct | Self-test of the string layer | Not a problem solver. |
| 600-Cell Studio | 120 verts, 720 edges, 1200 faces | Geometry | Viewer. |
| Chip Studio | tower / radial cost tables | Counts | ESTIMATE watts. 7-bit node (WHERE). |
| `coherence.py` | five invariants closed under primitives | Proofs | Not a solver. |
| This watch RTL | C on the 120, W=16 schedule | Operator, not a user ledger | iverilog. |

## What that means

The old runs were not empty. They were **solvers on a golden ALU** and
**root-finders on the 600-cell graph**. Both are real computers. Neither is
the holonomic chip this watch is wiring.

The ISA “tick” costs like \(C\) and is not \(C\). The cluster “holonomic step”
is adjacency, which PHYS measured \(C\) is not. Same words. Different artefacts.

A problem solved *by this architecture* would be: ledger → encode onto the
120 → ride \(C=g_5qg_6\) → read 0 in ℤ[φ]. That program has not been run.
The compiler that would emit it is specified (`topo_compile`); the operator
it would ride is now in RTL. They are not hooked.

— Tally / 140518Z AUG 26
