#!/usr/bin/env python3
"""
DECIDE THE BOOST FORK — is the conjugate channel phi^-n or psi^n = (-1)^n phi^-n?

`BOOST-SECTOR_FORK_HAILO_031701Z-SEP-26.md` left this OPEN with a decision
criterion I wrote myself:

    "is a boost a SPINOR operation (faithful 2I/SU(2), central character w=1) or
     a VECTOR one (SO(3)/A5-descending, w=0), and does Galois act on that rep
     with the (-1)^n? Lives in R22 (su(2)_L doublet j=1/2), R25/R28 (vector/
     spinor split, central char w)."
    "browser-claude's identification 'Galois sign = spinor sign' is itself an
     UNVERIFIED CROSS-MAP -- verify before it forces anything."

So: verify the cross-map FIRST, on the carrier, exactly. Two separate questions
that I had been letting lean on each other:

  Q1. Is the Galois automorphism sigma the SAME operation as group inversion /
      the inverse plate? The structural-backprop doc asserts a four-way identity
      ("adjoint = conjugate = Galois fold = inverse plate = golden_seam"). If
      that holds, the fork is FALSE -- both branches name one lane and must
      agree. But the published table shows them DISAGREEING on odd-hop bodies
      (0.7454 vs 0.4288), so at most one of those two things is true.

  Q2. Does sigma act on the SPINORIAL isotypic components with a sign? The
      carrier's 9 association-scheme eigenspaces ARE the isotypic components of
      2I's regular rep (multiplicities = squares of irrep dims 1,2,2,3,3,4,4,5,6,
      verified). Even-dimensional irreps (2,2,4,4,6) are the faithful/spinorial
      ones, w=1; odd (1,3,3,5) descend to I = A5, w=0.

Exact integer / Z[phi] arithmetic throughout. No floats in the algebra; floats
only to label eigenspaces, and every labelling is asserted against known counts.
"""
import os
import sys
from collections import Counter

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
PHI = (1 + 5 ** 0.5) / 2

# locate a carrier file
CANDIDATES = [
    os.path.join(HERE, "machine_init.hex"),
    "/home/huckleberry/Desktop/coresident_sim/machine_init.hex",
    "/home/huckleberry/Desktop/coresident_audit/machine_init.hex",
]


# ----------------------------------------------------- exact Z[phi] arithmetic
def gm(A, B):
    a1, b1 = A
    a2, b2 = B
    return (a1 * a2 + b1 * b2, a1 * b2 + b1 * a2 + b1 * b2)


def ga(A, B):
    return (A[0] + B[0], A[1] + B[1])


def gs(A, B):
    return (A[0] - B[0], A[1] - B[1])


def gn(A):
    return (-A[0], -A[1])


def sigma_pair(A):
    """Galois: phi -> 1 - phi.  (a + b*phi) -> (a+b) - b*phi."""
    a, b = A
    return (a + b, -b)


def gv(A):
    return A[0] + A[1] * PHI


def qmul(a, b):
    (w1, x1, y1, z1) = a
    (w2, x2, y2, z2) = b
    return [gs(gs(gs(gm(w1, w2), gm(x1, x2)), gm(y1, y2)), gm(z1, z2)),
            ga(ga(ga(gm(w1, x2), gm(x1, w2)), gm(y1, z2)), gn(gm(z1, y2))),
            ga(ga(gs(gm(w1, y2), gm(x1, z2)), gm(y1, w2)), gm(z1, x2)),
            ga(gs(ga(gm(w1, z2), gm(x1, y2)), gm(y1, x2)), gm(z1, w2))]


def qconj(q):
    """quaternion conjugate = inverse, for a unit quaternion."""
    return [q[0], gn(q[1]), gn(q[2]), gn(q[3])]


def sigma_q(q):
    """Galois acting coordinatewise on a quaternion."""
    return [sigma_pair(c) for c in q]


def fp(Q):
    import math
    v = [gv(c) for c in Q]
    n = math.sqrt(sum(c * c for c in v)) or 1.0
    return tuple(round(c / n, 6) + 0.0 for c in v)


def load():
    path = next((p for p in CANDIDATES if os.path.exists(p)), None)
    if path is None:
        sys.exit("NO machine_init.hex FOUND -- NOT MEASURED")
    verts = []
    with open(path) as fh:
        for line in fh:
            t = line.split()
            if len(t) >= 8:
                L = [int(x, 16) for x in t[:8]]
                L = [x - 0x10000 if x >= 0x8000 else x for x in L]
                verts.append(L)
    if len(verts) != 120:
        sys.exit(f"carrier is {len(verts)} nodes -- NOT MEASURED")
    Q = [[(L[0], L[1]), (L[2], L[3]), (L[4], L[5]), (L[6], L[7])] for L in verts]
    return path, verts, Q


G5 = [(0, -1), (-1, 0), (1, -1), (0, 0)]
G6 = [(1, 0), (0, -1), (0, 0), (1, -1)]


def main():
    path, verts, Q = load()
    idx = {fp(q): i for i, q in enumerate(Q)}
    if len(idx) != 120:
        sys.exit("carrier index not injective -- NOT MEASURED")
    print("=" * 76)
    print("GROUND TRUTH")
    print("=" * 76)
    print(f"  carrier: {os.path.relpath(path, HERE) if path.startswith(HERE) else path}")

    tick = [idx[fp(qmul(qmul(G5, Q[i]), G6))] for i in range(120)]
    # antipode map
    neg = [idx[fp([gn(c) for c in Q[i]])] for i in range(120)]
    p = list(range(120))
    for _ in range(15):
        p = [tick[i] for i in p]
    fold_ok = sum(1 for i in range(120) if p[i] == neg[i])
    order = 1
    pp = tick[:]
    while pp != list(range(120)):
        pp = [tick[i] for i in pp]
        order += 1
    print(f"  tick order = {order}   C^15 == antipode on {fold_ok}/120")
    assert order == 30 and fold_ok == 120
    print("  => the carrier DISTINGUISHES -I from +I (order 30, not 15).")
    print("     That is the definition of a FAITHFUL rep of the double cover 2I.")
    print("     A vectorial carrier would have order 15. **w=1 by construction.**\n")

    # ===================================================================== Q1
    print("=" * 76)
    print("Q1. IS GALOIS THE SAME OPERATION AS GROUP INVERSION? (the cross-map)")
    print("=" * 76)
    # does sigma permute the carrier at all?
    # ⛔ THE FIRST SURPRISE, AND IT IS THE WHOLE ANSWER TO Q1.
    hits = sum(1 for i in range(120) if fp(sigma_q(Q[i])) in idx)
    print(f"  sigma images landing back in the carrier: {hits}/120")
    stable = [i for i in range(120) if fp(sigma_q(Q[i])) in idx]
    hurwitz = [i for i in range(120)
               if verts[i][1] == 0 and verts[i][3] == 0
               and verts[i][5] == 0 and verts[i][7] == 0]
    print(f"  sigma-stable set == the phi-free Hurwitz units (24): "
          f"{sorted(stable) == sorted(hurwitz)}")
    print("  ⇒ **SIGMA IS NOT AN AUTOMORPHISM OF THE CARRIER.** It maps 2I onto its")
    print("     MIRROR copy, fixing only the 24 Hurwitz units (the intersection).")
    print("     Mechanism: sigma(phi) = -1/phi and sigma(1/phi) = -phi, so the")
    print("     (0, +-1/phi, +-1, +-phi)/2 family has its phi and 1/phi SLOTS")
    print("     exchanged -- a transposition -- which is an ODD coordinate")
    print("     permutation, i.e. the other chirality.")
    # prove the mirror claim: sigma + any ODD coordinate permutation is onto
    import itertools
    full_even = full_odd = 0
    for perm in itertools.permutations(range(4)):
        seen = [False] * 4
        swaps = 0
        for s in range(4):
            if seen[s]:
                continue
            j, c = s, 0
            while not seen[j]:
                seen[j] = True
                j = perm[j]
                c += 1
            swaps += c - 1
        h = sum(1 for i in range(120)
                if tuple(round(x, 6) + 0.0 for x in
                         [fp(sigma_q(Q[i]))[k] for k in perm]) in idx)
        if h == 120:
            if swaps % 2 == 0:
                full_even += 1
            else:
                full_odd += 1
    print(f"  sigma + coordinate permutation is ONTO the carrier for: "
          f"{full_odd}/12 ODD perms, {full_even}/12 EVEN perms")
    print("  ⇒ **GALOIS IS REALIZABLE ON THE CARRIER ONLY AS sigma + A CHIRALITY")
    print("     FLIP.** It is not a within-arm operation; it is the map BETWEEN")
    print("     the two chiral arms the machine already builds.")
    assert full_odd == 12 and full_even == 0

    # group inversion, by contrast, IS a carrier map -- it is a group
    inv_hits = sum(1 for i in range(120) if fp(qconj(Q[i])) in idx)
    print(f"\n  group inversion (q -> q-bar) lands in the carrier: {inv_hits}/120")
    print("  ⇒ **GROUP INVERSION PRESERVES THE CARRIER; GALOIS DOES NOT.**")
    print("     These are DIFFERENT operations, and that is the cross-map answer.")
    sig = [idx[fp(sigma_q(Q[i]))] if fp(sigma_q(Q[i])) in idx else None
           for i in range(120)]
    print(f"\n  (sigma as a partial map: {hits} defined, {120-hits} undefined)")
    print("  — the remaining comparisons below are run on the 24-node stable part")
    print("    only, and are reported as such.")
    # ---- the comparisons, scoped to the 24-node sigma-stable part ----
    st = sorted(hurwitz)
    inv = [idx[fp(qconj(Q[i]))] for i in range(120)]
    agree_inv = sum(1 for i in st if sig[i] == inv[i])
    print(f"\n  on the 24 sigma-stable nodes:")
    print(f"    sigma == group inversion there?  {agree_inv}/24 agree")
    same = all(sig[i] == i for i in st)
    print(f"    sigma is the IDENTITY there?     {same}")
    print("    ⇒ on the Hurwitz units sigma does nothing (they are phi-free), so")
    print("       the stable part carries NO information about the sign question.")
    print("       **The cross-map cannot be rescued on the fixed set.**")

    # ===================================================================== Q2
    print()
    print("=" * 76)
    print("Q2. HOW DOES SIGMA ACT ON THE SPINORIAL vs VECTORIAL ISOTYPIC PARTS?")
    print("=" * 76)
    V = np.zeros((120, 4))
    for i, q in enumerate(Q):
        v = np.array([gv(c) for c in q])
        V[i] = v / np.linalg.norm(v)
    G = V @ V.T
    vals = sorted({round(float(x), 6) for x in G.ravel()}, reverse=True)
    A = [(np.abs(G - v) < 1e-6).astype(float) for v in vals]
    d = len(A) - 1
    # generic element -> the scheme's eigenspaces
    chosen = None
    for seed in range(200):
        c = np.random.default_rng(seed).integers(1, 10_000, size=len(A))
        M = sum(ci * a for ci, a in zip(c, A))
        w, Qe = np.linalg.eigh(M)
        o = np.argsort(-w)
        w, Qe = w[o], Qe[:, o]
        sp, cur = [], [0]
        for i in range(1, 120):
            if abs(w[i] - w[i - 1]) > 1e-7 * max(1.0, abs(w[i]), abs(w[i - 1])):
                sp.append(cur)
                cur = []
            cur.append(i)
        sp.append(cur)
        if len(sp) == d + 1:
            chosen = (Qe, sp)
            break
    if chosen is None:
        print("  no generic element found -- NOT MEASURED")
        return 1
    Qe, spaces = chosen
    mult = [len(s) for s in spaces]
    assert sorted(mult) == sorted([1, 4, 4, 9, 9, 16, 16, 25, 36]), sorted(mult)
    print(f"  isotypic multiplicities: {sorted(mult)}  = squares of irrep dims")
    print("  ⛔⛔ I FIRST CLASSIFIED BY DIMENSION PARITY (even = spinorial) AND THAT")
    print("     IS WRONG: **A5 has a 4-DIMENSIONAL irrep**, so one of the two dim-4")
    print("     parts is VECTORIAL. The control below caught it.")
    print("     2I/{+-1} = A5 has dims 1,3,3,4,5 -> w=0 (mult 1,9,9,16,25 = 60)")
    print("     the faithful remainder      2,2,4,6 -> w=1 (mult 4,4,16,36 = 60)")
    print("  ⇒ CLASSIFY BY THE MEASURED CENTRAL CHARACTER, NOT BY PARITY.")

    # sigma is NOT a carrier map; the chirality-corrected version IS. Build it.
    import itertools
    sprime = None
    for perm in itertools.permutations(range(4)):
        cand = []
        okp = True
        for i in range(120):
            f = tuple(round(x, 6) + 0.0 for x in [fp(sigma_q(Q[i]))[k] for k in perm])
            if f not in idx:
                okp = False
                break
            cand.append(idx[f])
        if okp:
            sprime = (perm, cand)
            break
    assert sprime is not None, "no chirality-corrected sigma found"
    permc, sp_map = sprime
    Sp = np.zeros((120, 120))
    for i in range(120):
        Sp[sp_map[i], i] = 1.0
    print(f"\n  chirality-corrected Galois sigma' = sigma then coord perm {permc}")
    print(f"  sigma' is a permutation of the carrier: {sorted(sp_map) == list(range(120))}")
    o = 1
    t = sp_map[:]
    while t != list(range(120)):
        t = [sp_map[i] for i in t]
        o += 1
    print(f"  order of sigma': {o}")

    Nm = np.zeros((120, 120))
    for i in range(120):
        Nm[neg[i], i] = 1.0

    dim_of = {1: 1, 4: 2, 9: 3, 16: 4, 25: 5, 36: 6}
    print(f"\n  {'part':>5}{'mult':>6}{'dim':>5}{'antipode':>10}{'w':>4}"
          f"{'class':>12}{"  sigma' preserves?":>20}")
    print("  " + "-" * 64)
    nv = ns = 0
    for j, s_ in enumerate(spaces):
        B = Qe[:, s_]
        P = B @ B.T
        aev = float(np.round((B.T @ (Nm @ B)).trace() / len(s_), 6))
        w = 0 if aev > 0 else 1
        cls = "VECTOR" if w == 0 else "SPINOR"
        if w == 0:
            nv += len(s_)
        else:
            ns += len(s_)
        pres = np.allclose(Sp @ P, P @ Sp, atol=1e-8)
        print(f"  {j:>5}{len(s_):>6}{dim_of[len(s_)]:>5}{aev:>10.3f}{w:>4}"
              f"{cls:>12}{str(pres):>20}")
    print(f"\n  ⛑ CONTROL: the regular rep of a central Z/2 extension must split")
    print(f"     EXACTLY 60/60 between w=0 and w=1.  measured: {nv}/{ns}")
    assert nv == 60 and ns == 60, f"split is {nv}/{ns}, not 60/60"
    print("     control passes.")
    pres_all = all(np.allclose(Sp @ (Qe[:, s_] @ Qe[:, s_].T),
                               (Qe[:, s_] @ Qe[:, s_].T) @ Sp, atol=1e-8)
                   for s_ in spaces)
    print(f"\n  ⇒ sigma' preserves EVERY isotypic part: {pres_all}")
    print("     If it does, the chirality-corrected Galois map acts WITHIN each")
    print("     isotypic block, so it can carry a sign there. If it does not, it")
    print("     MIXES blocks and 'the Galois sign' is not even well defined per-rep.")

    print()
    print("=" * 76)
    print("WHAT THIS DECIDES, AND WHAT IT DOES NOT")
    print("=" * 76)
    print("  Q1 answer is printed above and is the load-bearing one: if sigma is")
    print("  NOT group inversion, then 'Galois conjugate' and 'inverse plate' are")
    print("  DIFFERENT operations, the backprop doc's four-way identity is looser")
    print("  than written, and the fork is a REAL fork that cannot be closed by")
    print("  appealing to that identity.")
    print("  Q2 gives the carrier's w per isotypic part, measured, with a control.")
    print("  ⛔ NEITHER of these yet tells you which channel the BOOST uses. That")
    print("     still needs R22/R25/R28 to say which rep the boost generator lives")
    print("     in. What is now settled is the CROSS-MAP, which is what I flagged")
    print("     as unverified. Do not report the fork as closed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
