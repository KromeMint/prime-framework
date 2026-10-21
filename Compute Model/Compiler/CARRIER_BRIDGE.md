# Additive-ledger carrier transport control

> **Status after the String Mathematics bridge:** this remains a useful exact
> transport/control path, but it is not the general String Mathematics bridge.
> It starts from an already evaluated additive imbalance. See
> `STRING_CARRIER_BRIDGE.md` for the carrier-derived lineage.

## Contract

The implemented path is:

```text
PRIME polynomial ledger + exact candidate
    -> golden-ISA arithmetic
    -> exact imbalance in Q(phi)
    -> scalar quaternion encoding
    -> C(q) = g5 q g6
    -> optional exact plate seams
    -> exact zero readout
```

`carrier_bridge.py` uses the same `g5` and `g6` pair as
`Architecture/Emulation/rtl/golden_tick.sv`. It does not use the old register
ISA `TICK`, adjacency propagation, a TOPO spinor surrogate, Newton relaxation,
or a floating-point tolerance.

## What this closes

- A restricted PRIME source (polynomials over `x`, rational literals, and
  `phi`) lowers to the existing golden arithmetic ISA.
- The arithmetic produces the exact ledger imbalance.
- That result is encoded into the actual holonomic carrier's value domain.
- Carrier ticks and seams preserve the exact balanced/unbalanced verdict.
- The same lowering can run independently on every plate or stack.

## The necessary negative result

The carrier operator is invertible:

```text
C(q) = g5 q g6
```

Therefore `C(q) = 0` if and only if `q = 0`. The carrier cannot turn a
non-zero ledger imbalance into zero by itself. It transports a verdict; it
does not perform relaxation. Any claimed solver that obtains a new zero must
name an additional operation that mixes candidates, erases information, or
updates a candidate from its imbalance.

This is enforced by tests over every tick count from 0 through 30.

## Current limits

- Division and negative powers are refused because the current golden ISA has
  no reciprocal opcode.
- Register allocation is deliberately simple and limited to the physical 32
  registers.
- Candidate generation/search remains a separate stage. This bridge evaluates
  supplied candidates in parallel; it does not claim that `C` discovers them.
- The Python bridge connects already verified models. The RTL controller that
  connects golden-ALU evaluation to `golden_tick` and seam traversal remains
  to be built.
- A carrier-native search requires a separately specified mixing/update
  primitive and a proof that its readout identifies individual balanced
  candidates rather than only an aggregate cancellation.

## Verification

Focused bridge tests cover exact golden roots, rational roots, non-roots,
`C^30`, repeated seams, multiple candidates, unsupported syntax, and the
absence of the false ISA `TICK` from emitted arithmetic programs.
