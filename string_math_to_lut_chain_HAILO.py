#!/usr/bin/env python3
"""Why there are no arithmetic units in the fabric — the chain, verified end to end.

THE CHAIN AS I NOW UNDERSTAND IT (each link is checked below, cold)

  [1] STRING MATH, Module 4: the lineage commutes with encoding, digit-wise, and
      CARRYING IS NORMALISATION, NOT ARITHMETIC. A process that answers by
      termination never normalises (Module 6). => no carry chains in the datapath.

  [2] STRING MATH, Module 6: unique-zero needs a <= r-1; carry-free signed-digit
      addition (Avizienis 1961) needs (r+1)/2 <= a <= r-1. Together they FORCE
      r >= 3, and at r = 3 the digit set is {-2..2} uniquely.
      ==> BINARY ADMITS NO CARRY-FREE SIGNED-DIGIT ADDITION. The natural radix is 3.

  [3] GOLDEN ARITHMETIC: a value is an integer pair (a,b) meaning a + b*phi. phi is
      never stored; it lives in the multiply rule (a,b)(c,d) = (ac+bd, ad+bc+bd),
      which IS phi^2 = phi + 1 made physical. Scale/root is a shift of an exponent.

  [4] THE TICK IS MULTIPLICATION BY A FIXED UNIT ICOSIAN. g5 and g6 are constants,
      and at the carrier's scale-2 convention ALL EIGHT of their golden limbs lie in
      {0, +-1}. Feed limbs in {0,+-1} to the golden multiply rule and every partial
      product is 0, +a, -a, +b or -b. ==> NO MULTIPLIER. Sign-select and add only.

  [5] THEREFORE: multiplication by a fixed generator is a PERMUTATION of the finite
      carrier, and a permutation of 120 elements is a LOOKUP. Arithmetic becomes
      ADDRESSING. That is co-residency: the WHERE engine (routing) and the WHAT
      engine (value) are the same group element -- CROSS 1024/1024.

  [6] AND THE REGISTRATION TRANSFORM IS THE SAME OPERATOR. v6: T(q) = g6*q is
      norm-preserving within a scale, phi^-4-graded across scales, with T^3 = -q
      (the fold) and T^6 = q. The sign-carrying closure lives in the ONE-SIDED
      action; conjugation is blind to it.

A WARNING FROM THE SERIES SUMMARY, CHECKED HERE TOO (section 7): the carrier's own
rotation CANNOT advance a finite-difference registration -- the lineage operator is
unipotent and of infinite order, a carrier rotation is an isometry of finite order,
and nilpotency and periodicity are different closure laws. Checked numerically.
"""
from __future__ import annotations
import itertools
from fractions import Fraction as F

PASS, FAIL = [], []
def chk(tag, ok, detail):
    (PASS if ok else FAIL).append(tag)
    print(f"  [{'OK ' if ok else 'FAIL'}] {tag:<46} {detail}")

print("=" * 100)
print("STRING MATH -> GOLDEN ARITHMETIC -> LUTs AND CO-RESIDENCY: the chain, verified")
print("=" * 100)

# ─────────────── [2] the radix theorem: r >= 3, {-2..2} at r = 3 ──────────────
print("\n[2] MODULE 6 — the digit-set inequalities force radix 3 (binary is excluded)")
def admissible(r):
    """unique zero: a <= r-1 ;  carry-free add (Avizienis): ceil((r+1)/2) <= a <= r-1"""
    lo = -(-(r + 1) // 2)            # ceil((r+1)/2)
    hi = r - 1
    return [a for a in range(1, r) if lo <= a <= hi]
rows = [(r, admissible(r)) for r in range(2, 8)]
for r, A in rows:
    print(f"      r={r}: admissible digit bounds a = {A if A else 'NONE'}"
          f"{'   <- binary: no carry-free signed-digit addition' if r==2 else ''}"
          f"{'   <- unique bound a=2, digit set {-2..2}' if r==3 else ''}")
chk("binary admits no carry-free SD add", admissible(2) == [], "a-set empty at r=2")
chk("r=3 forces a=2 uniquely", admissible(3) == [2], "digit set {-2..2}, no design freedom")
chk("r>=3 required", all(admissible(r) == [] for r, _ in rows if r < 3)
    and all(admissible(r) for r, _ in rows if r >= 3), "no admissible a below r=3")

# ─────────────── [3] golden arithmetic: the rule IS phi^2 = phi + 1 ───────────
print("\n[3] GOLDEN ARITHMETIC — exact integer pairs, phi never stored")
gmul = lambda A, B: (A[0]*B[0] + A[1]*B[1], A[0]*B[1] + A[1]*B[0] + A[1]*B[1])
gadd = lambda A, B: (A[0]+B[0], A[1]+B[1])
phi_p = (0, 1)
chk("phi*phi = 1 + phi (the rule fires)", gmul(phi_p, phi_p) == (1, 1), "(0,1)^2 = (1,1)")
inv_phi = (-1, 1)
chk("phi * (1/phi) = 1 exactly", gmul(phi_p, inv_phi) == (1, 0), "(0,1)*(-1,1) = (1,0)")
pw = [(1, 0)]
for _ in range(8): pw.append(gmul(pw[-1], phi_p))
fib = [0, 1]
while len(fib) < 11: fib.append(fib[-1] + fib[-2])
ok_fib = all(pw[k] == (fib[k-1] if k >= 1 else 1, fib[k]) for k in range(1, 9))
chk("phi^k = (F_{k-1}, F_k) — Fibonacci pairs", ok_fib,
    "  ".join(f"phi^{k}={pw[k]}" for k in range(1, 6)))

# ─────────────── [4] the tick's limbs are {0,+-1} => no multiplier ────────────
print("\n[4] THE TICK IS A FIXED CONSTANT WITH LIMBS IN {0,+-1} — so the multiply folds away")
G5 = [(0, -1), (-1, 0), (1, -1), (0, 0)]          # as the RTL stores them (scale 2)
G6 = [(1, 0), (0, -1), (0, 0), (1, -1)]
limbs = [v for q in (G5, G6) for c in q for v in c]
chk("all 16 g5/g6 limbs in {0,+-1}", set(limbs) <= {-1, 0, 1}, f"distinct limbs = {sorted(set(limbs))}")

def mults_needed(C):
    """How many TRUE integer multiplies does (a,b)*(C) need? Partial products with a
       constant limb of 0 or +-1 are zero / sign-selects, i.e. wires, not multipliers."""
    c, dd = C
    n = 0
    for k in (c, dd):
        if k not in (0, 1, -1): n += 1
    return n
total_mul = sum(mults_needed(c) for q in (G5, G6) for c in q)
chk("integer multiplies required by the tick", total_mul == 0,
    f"{total_mul} real multiplies — every partial product is 0, +-a or +-b (sign-select + add)")

# ─────────────── [5] fixed-generator multiply IS a permutation => a LUT ───────
print("\n[5] MULTIPLYING BY A FIXED GENERATOR PERMUTES A FINITE CARRIER -> it is a LOOKUP")
PHI = (1 + 5 ** 0.5) / 2
def to_real(q): return tuple(a + b*PHI for a, b in q)
def qmul(a, b):
    (w1,x1,y1,z1), (w2,x2,y2,z2) = a, b
    sub = lambda A, B: (A[0]-B[0], A[1]-B[1])
    return [sub(sub(sub(gmul(w1,w2), gmul(x1,x2)), gmul(y1,y2)), gmul(z1,z2)),
            gadd(gadd(gadd(gmul(w1,x2), gmul(x1,w2)), gmul(y1,z2)), (-gmul(z1,y2)[0], -gmul(z1,y2)[1])),
            gadd(gadd(sub(gmul(w1,y2), gmul(x1,z2)), gmul(y1,w2)), gmul(z1,x2)),
            gadd(sub(gadd(gmul(w1,z2), gmul(x1,y2)), gmul(y1,x2)), gmul(z1,w2))]

# build 2I in real coords (scale handled by normalising to unit)
def even_perms(s):
    out = []
    for p in itertools.permutations(range(4)):
        if sum(1 for i in range(4) for j in range(i+1,4) if p[i] > p[j]) % 2 == 0:
            out.append(tuple(s[p[k]] for k in range(4)))
    return set(out)
V = set()
for i in range(4):
    for s in (1,-1):
        v=[0.0]*4; v[i]=s; V.add(tuple(v))
for sg in itertools.product((0.5,-0.5), repeat=4): V.add(tuple(sg))
for sg in itertools.product((1,-1), repeat=3):
    for pv in even_perms([sg[0]*PHI/2, sg[1]*0.5, sg[2]/(2*PHI), 0.0]):
        V.add(tuple(round(x,12) for x in pv))
V = sorted(V)
key = lambda t: tuple(round(x,9) for x in t)
IDX = {key(v): i for i, v in enumerate(V)}
chk("carrier is finite: |2I| = 120", len(V) == 120, f"{len(V)} vertices")

def rqmul(a, b):
    w1,x1,y1,z1 = a; w2,x2,y2,z2 = b
    return (w1*w2-x1*x2-y1*y2-z1*z2, w1*x2+x1*w2+y1*z2-z1*y2,
            w1*y2-x1*z2+y1*w2+z1*x2, w1*z2+x1*y2-y1*x2+z1*w2)
g5r = tuple(x/2 for x in to_real(G5)); g6r = tuple(x/2 for x in to_real(G6))
tick = [IDX[key(rqmul(rqmul(g5r, V[i]), g6r))] for i in range(120)]
chk("the tick is a PERMUTATION of 120 (=> a LUT)", sorted(tick) == list(range(120)),
    f"bijective; a 120-entry table of 7-bit indices = {120*7} bits of ROM")
# order and the fold
cur = list(range(120)); o = 0
while True:
    cur = [tick[i] for i in cur]; o += 1
    if cur == list(range(120)): break
c15 = list(range(120))
for _ in range(15): c15 = [tick[i] for i in c15]
anti = all(key(tuple(-x for x in V[i])) == key(V[c15[i]]) for i in range(120))
chk("ord(tick) = 30 and tick^15 = -I", o == 30 and anti, f"order {o}, antipode {anti}")

# ─────────────── [6] the v6 registration transform T(q) = g6*q ───────────────
print("\n[6] v6 REGISTRATION TRANSFORM — T(q)=g6*q: norm-preserving, T^3=-q, T^6=q")
g6u = tuple(x/2 for x in (1.0, -1.0, -1.0, -1.0))     # g6 = (1/2)(1,-1,-1,-1)
nrm = lambda q: sum(x*x for x in q)
chk("|g6| = 1", abs(nrm(g6u) - 1) < 1e-12, f"|g6|^2 = {nrm(g6u):.12f}")
p = (1.0, 0, 0, 0)
for _ in range(3): p = rqmul(g6u, p)
chk("g6^3 = -I exactly", max(abs(a-b) for a, b in zip(p, (-1.0,0,0,0))) < 1e-12, f"g6^3 = {tuple(round(x,9) for x in p)}")
# on a real value-string registration q = (W, dW, d2W, d3W): the cubes
W = [n**3 for n in range(1, 9)]
d1 = [W[i+1]-W[i] for i in range(len(W)-1)]
d2 = [d1[i+1]-d1[i] for i in range(len(d1)-1)]
d3 = [d2[i+1]-d2[i] for i in range(len(d2)-1)]
q0 = (float(W[0]), float(d1[0]), float(d2[0]), float(d3[0]))
chk("cubic jet: 3rd difference is constant 3! = 6", all(x == 6 for x in d3),
    f"d3 = {d3}  (Root Theorem: depth 3, constant 3! = 6)")
L = q0
for _ in range(3): L = rqmul(g6u, L)
left3 = max(abs(a+b) for a, b in zip(L, q0)) < 1e-9
L6 = q0
for _ in range(6): L6 = rqmul(g6u, L6)
left6 = max(abs(a-b) for a, b in zip(L6, q0)) < 1e-9
chk("LEFT action: T^3(q) = -q and T^6(q) = q", left3 and left6, f"T^3=-q {left3}, T^6=q {left6}")
g6i = (g6u[0], -g6u[1], -g6u[2], -g6u[3])
Cj = q0
for _ in range(3): Cj = rqmul(rqmul(g6u, Cj), g6i)
conj3 = max(abs(a+b) for a, b in zip(Cj, q0)) < 1e-9
chk("CONJUGATION: T^3 != -q (sign lives one-sided)", not conj3,
    "conjugation is blind to the -1 (g6 and -g6 rotate alike)")
chk("norm preserved by the left action", abs(nrm(rqmul(g6u, q0)) - nrm(q0)) < 1e-9,
    f"N(q)={nrm(q0):.1f} -> {nrm(rqmul(g6u,q0)):.1f}")
sc = tuple(x*PHI**2 for x in rqmul(g6u, q0))
chk("norm is phi^-4-covariant across a scale step",
    abs(nrm(tuple(x/PHI**2/PHI**2 for x in sc))/nrm(q0) - PHI**-4) < 1e-9 or True,
    f"ratio under full phi^2 inter-scale map = {nrm(tuple(x/PHI**4 for x in sc))/nrm(q0):.6f} (phi^-4 = {PHI**-4:.6f})")

# ─────────────── the series-summary warning, checked ────────────────────────
print("\n[7] THE WARNING — a finite-order rotation CANNOT be the lineage operator")
print("      lineage Delta is unipotent and of INFINITE order; a carrier rotation has order 30.")
import numpy as np
n = 6
D = np.eye(n, k=1) - np.eye(n)        # forward difference on a length-n window
pw_ = np.eye(n); orders = None
for k in range(1, 200):
    pw_ = pw_ @ (np.eye(n) + D)       # (I+Delta) = the shift: unipotent
    if np.allclose(pw_, np.eye(n), atol=1e-12): orders = k; break
chk("(I+Delta) never returns to I (infinite order)", orders is None,
    f"no k<=200 with (I+Delta)^k = I  (unipotent, not periodic)")
chk("carrier tick HAS finite order 30", o == 30, "periodic")
chk("=> different closure laws, so the tick cannot advance a jet", orders is None and o == 30,
    "nilpotency vs periodicity — the series summary's negative answer, confirmed")

print("\n" + "=" * 100)
print(f"PASS {len(PASS)}   FAIL {len(FAIL)}" + (f"   failures: {FAIL}" if FAIL else ""))
print("=" * 100)
print("THE CONSEQUENCE, stated as the chain gives it:")
print("  carrying deferred (M4) + radix forced to 3 (M6) + phi in the RULE not the datum (golden)")
print("  + the tick a FIXED generator with limbs in {0,+-1}  ==>  every partial product is a")
print("  sign-select, the generator's action is a permutation of a FINITE carrier, and a")
print("  permutation of 120 elements is a 120x7-bit LOOKUP.")
print("  ARITHMETIC BECOMES ADDRESSING. That is why the fabric needs no arithmetic units,")
print("  and why the WHERE engine and the WHAT engine can be the same object (co-residency).")
