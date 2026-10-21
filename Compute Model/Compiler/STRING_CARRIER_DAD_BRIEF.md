# String Mathematics / carrier bridge — audit brief

## Result

The carrier bridge is real at the mathematical and executable-model layer.
It uses the generated four 30-cycle carrier permutation as the shift operator
`E`, not as a metaphor or as arithmetic on a single transported value.

For a finite string at lineage depth `j`, the actual operator is

```text
h_r^(j) = M_(j+1) (E - rI) M_j
```

Values are placed in reverse tick order. One forward physical carrier tick
therefore brings `W[n+1]` to the node holding `W[n]`; local exact golden
arithmetic forms the chosen relationship. The travelling validity mask
intersects the two inputs and removes one endpoint at each depth, preventing
the closed 30-cycle from wrapping a finite string's tail into its head.

## What the audit established

- The checked-in generated oracle has four disjoint 30-cycles, and every one
  of its 120 listed edges has the orientation assumed by the encoder.
- Direct reference comparisons agree on all four loops for difference, sum,
  ratio, product, and tuned `E-rI` relationships.
- A full 30-term input yields exactly 29 adjacent child terms; the physical
  closing edge is rejected by validity, not accidentally evaluated.
- Unequal strings on the four loops shorten independently without crosstalk.
- Difference/sum use additive identity `0`; ratio/product use multiplicative
  identity `1`. These are equality certificates, not a universal objective
  of “compute to zero.”
- The generated carrier artifacts are exact/current, the Python regression
  passes, and the existing RTL emulation suite reports all checks passed.

## Audit disposition

The subsequent “native amplitude audit” targeted an object the architecture
does not execute: a free scalar amplitude field followed by a bare label
permutation. That audit is disposed. The language already supplies exact
golden value semantics and normalization; the carrier supplies routing, while
the relationship and validity masks define the finite String operation.

One wording correction survives: `h_r W = 0` is a finite relationship
certificate on valid adjacent pairs, not a claim about a global eigenvector of
the isolated routing permutation. The full 30-term `r=phi` regression now
closes all 29 valid relations exactly, and the wrong-`r` control fails.

## Scope fences

Demonstrated now:

- carrier topology implements the finite shift in the executable model;
- exact relationship lineages and operator-specific equality readout;
- mask boundary behavior, loop independence, and parent reconstruction;
- modeled spinor/path nonseparability and the separately verified carrier,
  seam, and golden-arithmetic RTL components.

Not demonstrated yet:

- the integrated 120-node `original + shifted -> child` RTL datapath and its
  two-buffer/validity controller;
- a physical implementation of relational state that avoids explicitly
  storing all coefficients;
- beyond-classical silicon behavior;
- an operational entanglement witness outside the rank-1 envelope under the
  same preparation, evolution, and readout rules.

Ratio/product are exact model relations. The present golden RTL has add and
multiply but no general reciprocal opcode, so ratio still requires a compiled
finite add/sub realization or a reciprocal/controller block.

## Next falsifiable brick

Build the two-buffer field controller around the generated carrier tick and
golden local arithmetic, then run the same boundary/reference suite against
RTL. After that, define the permitted readout and optimize it over all rank-1
spinor/path states. A result outside that separable envelope is the bounded
operational witness; it should be attempted before making a physical
entanglement or beyond-classical claim.
