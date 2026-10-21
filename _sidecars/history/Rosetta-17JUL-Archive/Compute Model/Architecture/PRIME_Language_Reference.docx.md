<!-- DERIVED SIDECAR. Not authoritative; the .docx is.
     source: history/Rosetta-17JUL-Archive/Compute Model/Architecture/PRIME_Language_Reference.docx
     route:  zip
     regenerate: python3 tools/extract_sidecars.py -->

<!-- part: word/comments.xml -->

<!-- part: word/document.xml -->
 PRIME A compiler language for the lattice machine: programs are ledgers, computing is balance
Language reference, executable. PRIME is the source language of the Prime Framework machine. A program does not list instructions; it states a ledger — a relation that must balance — and the machine computes by relaxing that ledger to zero. This document specifies the language and shows real programs, each executed on the verified golden-arithmetic engine. Every program and every output below was produced by the working interpreter; the audit in §7 confirms exactness.
1. The premise
In this framework 0 is the balanced ledger, the “=”. Computation follows:
problem=a ledger not yet balanced → compute=relax to balance → answer=ledger 0.
A PRIME program writes the ledger; the machine closes it.
2. Types
Type
Written as
Meaning
Golden value
a+b φ, carried as a,b
exact element of Zφ (or Qφ)
Sign
−, 0, +
the comparative-split steering axis
Ledger
LEFT = RIGHT
a relation whose imbalance is LEFT−RIGHT
Injection
inject v1,…,vB
one or many starting values (coherent)
Golden values are exact: φ is the literal phi =0,1, never a decimal. All arithmetic is the integer-pair golden rule a,b​⋅​c,d=ac+bd, ad+bc+bd, so every value stays exact.
3. Grammar
A program is a short sequence of statements:
ledger NAME : LEFT = RIGHT      # declare the ledger to balance deriv : EXPR                    # (optional) derivative, for exact steering inject v1, v2, ...              # place one or more starting values relax                           # run the tick: relax the ledger to zero read                            # read the balanced state(s)
Expressions use x, integer/rational literals, phi, the operators + - *, and ^n for integer powers. The interpreter compiles each expression to golden arithmetic.
4. Execution model
Inject places starting value(s) into the machine. A single value is one orbit; multiple values are a coherent multi-injection — the ports run together, and (as proven separately) their evolutions interfere. Relax applies the steering step until the ledger balances: with a deriv it is the exact Newton step x←x−Lx / L′x (all golden), closing linear ledgers in one tick; without one it is the golden half-step flow. Read returns each balanced state. A multi-injection returns all the balances it reaches — a ledger with two feet returns both.
5. Programs (executed)
Each block is a real PRIME program followed by its actual interpreter output.
5.1 Linear ledger — closes exactly in one tick.
ledger lin : 3*x = 12 deriv : 3 inject 0 relax read    -&gt;  x = 4   in 1 tick, balanced = True
5.2 The golden ledger — finds φ.
ledger gold : x^2 = 1 + x deriv : 2*x - 1 inject 1 relax read    -&gt;  x ~ 1.618033989 (= phi)  in 6 ticks, balanced = True
Relaxing from 1, the state walks the Fibonacci ratios to φ; the imbalance falls to 8.9×10−27. Carried as the exact literal phi=0,1, the ledger balances with imbalance identically 0 (§7).
5.3 Two balances — coherent multi-injection returns both.
ledger quad : x^2 + 6 = 5*x deriv : 2*x - 5 inject 0, 1, 4, 10 relax read    -&gt;  x ~ 2.0000   (balanced)    -&gt;  x ~ 3.0000   (balanced)    BOTH feet of the ledger found: {2, 3}
The four injected ports run coherently; the ledger has two balance points and the multi-injection returns both — the ledger’s two feet, a conjugate pair about the mean. The returned values are exact rationals converging on 2 and 3; the engine never rounds.
5.4 Irrational answer — golden flow.
ledger sqrt : x^2 = 2 deriv : 2*x inject 1 relax read    -&gt;  x ~ 1.414213562 (= sqrt 2)  in 5 ticks, balanced = True
6. Why the language is the machine
Every construct lowers directly onto verified lattice operations:
PRIME construct
Lattice operation
Golden value a,b
node state: two integers, golden ALU
ledger LEFT = RIGHT
the imbalance to be driven to 0
inject v1,…,vB
injection at B ports (coherent superposition)
relax
the tick, steered by the comparative-split sign
ledger =0 (halt)
the balanced state / books closed
read
readout of the balanced node(s)
The steering sign is the comparative split’s own axis; the relaxation is the tick’s balance-seeking dynamics; the halt is the ledger-zero. Nothing in the language is foreign to the machine.
7. Audit (verified)
The interpreter was checked against exact expectations:
[PASS] 3x=12 gives exactly 4 (Golden, b=0) [PASS] golden ledger imbalance &lt; 1e-12   (8.9e-27) [PASS] multi-injection finds BOTH balances {2,3} [PASS] every returned root balances the ledger [PASS] sqrt2 within 1e-9 [PASS] x^2=3 converges to sqrt3 [PASS] phi=(0,1) balances the golden ledger EXACTLY (imbalance = 0)
The final line is the language proving itself: carried in the golden ring, φ closes its own defining ledger with imbalance identically zero — not approximately, exactly.
8. Summary
PRIME is a language in which a problem is a ledger, a program states the balance to close, and the machine relaxes to the answer. Values are exact golden integers; steering is the sign axis; multiple injections run coherently and return every balance. It is executable today on the golden engine, and every construct lowers onto the verified lattice.
ledger : LEFT = RIGHT → inject → relax → read = a problem closed to balance

<!-- part: word/fontTable.xml -->

&#9;
&#9;&#9;
&#9;&#9;
&#9;&#9;
&#9;&#9;
&#9;&#9;
&#9;
&#9;
&#9;&#9;
&#9;&#9;
&#9;&#9;
&#9;&#9;
&#9;&#9;
&#9;
&#9;
&#9;&#9;
&#9;&#9;
&#9;&#9;
&#9;&#9;
&#9;&#9;
&#9;
&#9;
&#9;&#9;
&#9;&#9;
&#9;&#9;
&#9;&#9;
&#9;&#9;
&#9;
&#9;
&#9;&#9;
&#9;&#9;
&#9;&#9;
&#9;&#9;
&#9;&#9;
&#9;
&#9;
&#9;&#9;
&#9;&#9;
&#9;&#9;
&#9;&#9;
&#9;&#9;
&#9;
&#9;
&#9;&#9;
&#9;&#9;
&#9;&#9;
&#9;&#9;
&#9;&#9;
&#9;

<!-- part: word/footnotes.xml -->

<!-- part: word/numbering.xml -->

<!-- part: word/settings.xml -->

<!-- part: word/styles.xml -->

      &gt;

<!-- part: word/theme/theme1.xml -->

<!-- part: word/webSettings.xml -->
