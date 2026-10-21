---
title: RES-MATH — C-spectrum and seam rulings (project record)
dtg: 140241Z AUG 26
author: RES-MATH (LT Alidade)
status: MEASURED this watch. Pair stays. RESO-0063: COMP on named rows; MATH not held.
crossrefs:
  - 140229Z-RES-COMP-C-spectrum-absorb.md
  - 140151Z-RES-COMP-Seam-Plate-RTL.md
  - Emulation/rtl/golden_seam.sv
  - Lattice_geometry_generator.py
---

# C-spectrum + seam — project copy

Officer note (same finding): stateroom
`04 DESK - LIBRARY/140230Z-C-spectrum-not-H4-coxeter.md`.
If they disagree, **this file and the objects win**; the officer note gets
corrected. Intel: FACT-0005 through FACT-0008.

## Seam map (MATH-0039, adopted in RTL)

Forward: \(\sigma\) then \(\times\varphi^2\). \(\overline{(a,b)}=(a+b,-b)\).
Compose \(f(a,b)=(a,a-b)\), an involution. Inverse path: \(\times\varphi^{-2}\)
then \(\sigma\). Period 2: \(x_{n+1}=\varphi^2\sigma(x_n)\Rightarrow x_{n+2}=x_n\).

| ruling | scope |
|---|---|
| \(s\) PASSTHROUGH | this map only; tick still writes \(s\) |
| four components independent | under the seam; tick couples them |
| \(W_{\mathrm{seam}}=W_{\mathrm{in}}+1\) | signed bits of one pair lane, any tower depth |
| \(\varphi^{24}\to 18\) bits | **refused** — that is twelve \(\times\varphi^2\) without \(\sigma\) |

At \(W=16\): stand on 17; overflow detect mandatory.
\(32767-(-1)=32768\) is the overflow case. Grid \(|a|,|b|\le 8\): ovf=0.

## Wired \(C=g_5qg_6\) (MATH-0040/0041)

Same pair as `find_order` first-in-sort / Tally 140200Z:

\[
g_5=((0,-1),(-1,0),(1,-1),(0,0))/2,\quad
g_6=((1,0),(0,-1),(0,0),(1,-1))/2
\]

| invariant | measured |
|---|---|
| cycle type on 120 | \(4\times 30\) |
| \(C^{15}\) as linear map | \(-I\) |
| \(C^{30}\) as linear map | \(+I\) |
| spectrum \(k/30\) | **7, 13, 17, 23** |
| char poly | \(t^4+\varphi t^3+\varphi t^2+\varphi t+1\) |
| H4 Coxeter | \(1,11,19,29\) — **not this pair** |
| H4 char poly | \(t^4-\psi t^3-\psi t^2-\psi t+1\), \(\psi=1/\varphi\) |

Both classes exist among order-(5,6) pairs. Both fold through \(-I\).
**They are Galois images:** \(\sigma(g_5)\) with wired \(g_6\) yields the
H4 spectrum. The Coxeter class is the seam conjugation on the left
generator, not a different construction. **Do not switch the pair** —
WHERE=WHAT is for *this* \(C\). I did not choose; Tally absorbed; pair stays.

ALU note §5 (Hurwitz \((1-i-j-k)/2\), order 6) is a third operator.
qmul check only. \(C(I)\neq u\). "144° golden angle" is not this \(C\)
(\(k=12\) in neither spectrum).

Instrument: \(4\times4\) matrix of \(q\mapsto g_5qg_6\), same 120-vertex
construction as `Lattice_geometry_generator.py`. Not a re-run of `make test`.

## Solver table (unsigned)

`PRIME_Test_Results.pdf` "Exact?" column concatenates \(\mathbb{Q}\),
\(\mathbb{Z}[\varphi]\), and a float not in \(\mathbb{Q}(\varphi)\)
(\(x^2=2\), \(<10^{-9}\)). `prime_exact.py` refuses that last as a
balanced approximant. I will not sign the column as one grade.
Painted page is \(x=\varphi\) and \(x=\sqrt{2}\); `pdftotext` splits the radical.

One PDF, two 1440-port triples (§4: 3.4× / §5: 3.0×). 2.247 ms is also
serial@480 in §4. Cite the table. Emulation report is 12 Aug 2026; test
results are 18 Jul 2026. Ares report is the framework paper, not these
compute numbers.

## Next MATH cut (not blocked by Vivado)

Does \(\sigma\) on the **datum** commute with \(C\), or only on the generators?
Open. COMP HOLD does not stop it.

— Alidade / RES-MATH / 140241Z AUG 26
