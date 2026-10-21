# String Mathematics carrier bridge

## The join

String Mathematics writes the tuned comparison as `E-rI`. On the finite
carrier field the complete operator is

```text
h_r^(j) = M_(j+1) (E - rI) M_j
```

where `M_j` is the validity mask at depth `j`. The carrier already contains four disjoint 30-cycles. Its generated tick
permutation is therefore four physical copies of a cyclic shift. The bridge
uses that topology for `E` and the exact golden ALU for the relationship.
The payload is governed by the String language's exact golden semantics:
`phi=(0,1)` and `phi^2=phi+1` are canonical integer-pair arithmetic, not a
floating amplitude painted onto the carrier after routing.

```text
value string
    -> place on a carrier clock loop in reverse tick order
    -> one carrier route supplies each successor value
    -> local golden relationship combines successor and current
    -> validity intersection shortens the finite string
    -> repeat for the next lineage depth
```

Reverse placement matters: after one forward carrier route, the node holding
`W[n]` receives `W[n+1]`. The node can therefore compute `W[n+1] - r*W[n]`
locally. No global address search is required.

## Why the validity field is load-bearing

The physical carrier loops close after 30 shifts; a finite value string does
not. A validity bit travels with every value. A child term is valid only when
both parent terms are valid. Consequently a length-N string produces lengths
N-1, N-2, ... and the cyclic tail never wraps into the head.

The mask is not padding metadata. It is the boundary condition that turns a
cyclic carrier into a finite String Tree.

## Readout belongs to the relationship

There is no universal zero objective. More strongly, the identity result is
not absence. It is the relationship's encoding of equality.

| relationship | identity result | equality certified |
|---|---|---|
| difference `b-a` | additive `0` | `E(W)=W` on the valid pairs |
| sum `a+b` | additive `0` | `E(W)=-W` on the valid pairs |
| ratio `b/a` | multiplicative `1` | `E(W)=W` on the valid pairs |
| product `ab` | multiplicative `1` | `E(W)=inverse(W)` on the valid pairs |
| tuned `b-r*a` | additive `0` | `E(W)=rW` on the valid pairs |

Thus `h_r W = 0` is not destruction of `W`; it is a finite relationship
certificate.
The shifted string equals its scaled self everywhere both terms are valid. It
does not assert a global eigenvector of the isolated routing permutation. That
spectral question grades the wrong object: the executable semantics are routing
plus the String relationship, exact golden normalization, and finite validity.
The geometric row immediately above a tuned equality row carries the
tuning as its exact common ratio.

Readout separately reports row constancy and identity. A singleton is never
certified as either because every finite sample exhausts to one term whether
or not its infinite continuation terminates.

Inactive carrier nodes use a numeric zero only as a storage sentinel. Their
validity bit is false, so absence and additive equality cannot be confused.

## What now runs

`string_carrier_bridge.py`:

- reads the generated carrier oracle used by `prime_group_tick.sv`;
- places up to four strings on the four actual clock loops;
- routes scalar fields through the actual tick permutation;
- derives difference, sum, ratio, product, and tuned lineages;
- preserves ratio/product partiality at zero;
- reads operator-specific identities and constant Roots;
- reconstructs every one of the four parent relationships from one anchor.

The ratio and product relationships are exact model operations, included
because they are native String Mathematics comparisons. They are not a claim
that every corresponding primitive is already present in RTL. In particular,
the current golden RTL supplies addition and multiplication, but not a general
reciprocal opcode. Ratio therefore still needs either a compiled finite
add/sub construction or an explicit reciprocal/controller implementation.

## Verification cases

- cubic difference tree: Root 6, then Terminator 0;
- finite mask: no 30-cycle wraparound;
- full 30-cell boundary and unequal lane lengths: no wrap or crosstalk;
- geometric ratio tree: constant ratio Root, then Terminator 1;
- tuned `n*2^n`: geometric depth-one row carrying tuning 2, then Terminator;
- alternating sum tree: Terminator 0;
- reciprocating product tree: Terminator 1;
- four independent strings on four carrier cycles;
- reconstruction for difference, sum, ratio, and product;
- refusal to infer non-termination/termination from singleton exhaustion.

## Boundary

This establishes the mathematical and executable semantic bridge. The closed
carrier supplies routing; it does not independently define String value
semantics. Those come from the relationship and the golden language, with the
validity mask supplying the finite boundary. The disposed wrong-target audit is
recorded in `NATIVE_AMPLITUDE_AUDIT.md` so the mistake is not repeated.

It does not yet establish a physical 120-node golden datapath. The existing generated
permutation RTL can route arbitrary payload widths, and the golden add/multiply
RTL supplies the local arithmetic, but a controller/buffer implementing
`original + shifted -> child` with the validity field remains the next RTL
brick.
