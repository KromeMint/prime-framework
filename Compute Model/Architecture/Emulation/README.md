# Prime Framework RTL Emulation

This directory is the free, reproducible hardware-emulation layer for the
Prime Framework compute architecture.

The first proof target is one complete 120-node carrier group.  Each node holds
its seven-bit registration state.  A hardware tick moves all 120 registrations
in parallel by the verified carrier permutation `C(q) = g5 * q * g6`.

## What is verified

- all 120 one-tick destinations match the existing carrier generator;
- the permutation decomposes into four disjoint loops of length 30;
- tick 15 maps every node to its antipode (the fold);
- tick 30 returns every registration to its original node;
- arbitrary seven-bit payloads survive the complete holonomy exactly;
- the RTL lints and synthesizes with the free toolchain.

This is a digital hardware proof.  It does not claim measured silicon clock,
power, thermal behavior, or physical coherence.

## Free toolchain

- Verilator: cycle simulation, lint, waveforms
- cocotb: differential verification against the Python geometry oracle
- Yosys: synthesis and cell/resource reporting
- GTKWave: waveform inspection

## Run

```bash
make test
```

Useful individual targets:

```bash
make generate   # regenerate the RTL permutation and oracle
make sim        # run exhaustive simulation and write build/prime_group.fst
make lint       # Verilator lint
make synth      # Yosys generic synthesis report (carrier + seam plate)
make seam-plate # 12-node × 9-int seam wrapper (108 integers)
make alu        # golden add/mul, qmul, one-node C=g5 q g6
make where-what # 120/120 arithmetic tick = permutation dest
make tick-plate # 4-wide SIMD of golden_tick
make norm       # C^15=-I, C^30=+I after dyadic normalize
make carrier    # 120-node file + seam view of 107-118
make waves      # open the waveform in GTKWave

python3 single_plate_radius3.py  # logical folded radius-3 proof
```

The generated RTL is deliberately checked in so the exact hardware mapping is
reviewable.  `generate_carrier.py --check` fails if it has drifted from the
architecture's carrier generator.

## First verified run

The initial regression passes on Verilator 5.020 with cocotb 1.9.2:

- 120/120 one-tick routes matched the generated oracle;
- arbitrary independent seven-bit payloads folded to their antipodes at tick 15;
- all payloads returned bit-exactly at tick 30;
- 289 exact golden-ring seam round trips passed in RTL simulation;
- one seed from each of the four clock loops returned after 30 ticks;
- Verilator lint passed;
- Yosys synthesized the group to a technology-neutral netlist containing 840
  enabled flip-flops and 1,680 mux cells.

The generic Yosys count proves synthesizability; it is not an ASIC area,
transistor, clock, or power measurement.

The single-plate radius-3 proof is intentionally qualified. Three folded
buckets exactly preserve coherent branch-equivalent state and represent all
1,728 depth-3 leaves by multiplicity. The test includes a negative control
showing that a *naive common-value bucket* loses arbitrary independent phase.
That negative control does not disprove Prime's relational/holonomic fold; the
full fold encoding and its phase-bearing seam are the next RTL layer.
