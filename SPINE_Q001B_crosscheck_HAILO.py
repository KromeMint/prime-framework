#!/usr/bin/env python3
"""Adversarial cross-check of the collaborator's Q001B shared-head coupling claim.

HE ASKED FOR OBJECTIONS ("Proposed for Codex to object to before I build the
harness"), so this tries to BREAK the claim, not confirm it. Everything is built
cold from the 120 icosians and the D2 transit map T(u,s)=(s, phi*s-u).

THE CLAIMS
  (A) a history's "head" is s in (u,s); exactly 12 histories share each head
  (B) the cycle-coupling graph (144 ten-cycles, linked when they share a head)
      is CONNECTED -- 1 component
  (C) therefore flat zero modes collapse 4,320 -> 30 per register
  (D) per-cycle charges break; total and per-content charge survive

WHAT THIS SCRIPT CAN AND CANNOT DECIDE
  (A),(B) are pure combinatorics on the carrier: DECIDABLE here, exactly.
  (C) is decidable AS AN ARITHMETIC CONSEQUENCE of (B) given the stated internal
      dimension 30 (= 15 + conj-15) and the null-space structure of
      dL = -(lambda/2) sum_s sum_{h in star(s)} ||Psi_h - Phibar_s||^2.
      I derive the null space directly rather than trusting the count.
  (D) the COUNTING of independent conserved cycle-charges is decidable (= number of
      components). Whether those are the physical charges is NOT decidable here.

OBJECTIONS PROBED
  O1  Is "shares a head" symmetric and loop-free as a cycle relation?
  O2  Does every cycle have 10 DISTINCT heads? (If heads repeat within a cycle the
      edge count and the quotient argument both change.)
  O3  Is connectivity robust, or does it hinge on a handful of bridge edges? A claim
      that rests on 1-2 edges is fragile to any convention change.
  O4  Is the null space of dL really "globally constant", i.e. exactly dim 30 -- or
      does the mean-field Phibar_s admit extra kernel directions?
  O5  Does the SAME conclusion follow if the junction is the TAIL u instead of the
      head s? If tail-coupling also connects, "the head is the natural junction"
      is still fine as physics but is NOT forced by connectivity.
"""
from __future__ import annotations
import itertools
import numpy as np
from collections import Counter, defaultdict, deque

phi = (1 + 5 ** 0.5) / 2
TOL = 1e-9

def even_perms(seq):
    out = []
    for p in itertools.permutations(range(4)):
        if sum(1 for i in range(4) for j in range(i+1, 4) if p[i] > p[j]) % 2 == 0:
            out.append(tuple(seq[p[k]] for k in range(4)))
    return set(out)

V = set()
for i in range(4):
    for s in (1, -1):
        v = [0, 0, 0, 0]; v[i] = s; V.add(tuple(v))
for sg in itertools.product((0.5, -0.5), repeat=4):
    V.add(tuple(sg))
for sg in itertools.product((1, -1), repeat=3):
    for pv in even_perms([sg[0]*phi/2, sg[1]*0.5, sg[2]/(2*phi), 0.0]):
        V.add(tuple(round(x, 12) for x in pv))
V = [np.array(v, float) for v in V]
key = lambda q: tuple(np.round(q, 9))
IDX = {key(v): i for i, v in enumerate(V)}
assert len(V) == 120

def qmul(a, b):
    w1,x1,y1,z1 = a; w2,x2,y2,z2 = b
    return np.array([w1*w2-x1*x2-y1*y2-z1*z2, w1*x2+x1*w2+y1*z2-z1*y2,
                     w1*y2-x1*z2+y1*w2+z1*x2, w1*z2+x1*y2-y1*x2+z1*w2])
conj = lambda a: np.array([a[0], -a[1], -a[2], -a[3]])
ov = lambda a, b: float(qmul(conj(a), b)[0])

nn = phi / 2
adj = {i: [IDX[key(b)] for b in V if abs(ov(V[i], b) - nn) < TOL] for i in range(120)}
hist = [(u, s) for u in range(120) for s in adj[u]]
H = set(hist)
def T(h):
    u, s = h
    k = key(phi * V[s] - V[u])
    return (s, IDX[k]) if k in IDX else None
succ = {h: T(h) for h in hist}
assert all(v is not None and v in H for v in succ.values())

# cycles
seen = set(); cycles = []
for h in hist:
    if h in seen: continue
    c = []; x = h
    while x not in seen:
        seen.add(x); c.append(x); x = succ[x]
    cycles.append(c)
cyc_of = {h: i for i, c in enumerate(cycles) for h in c}

print("=" * 98)
print("Q001B SHARED-HEAD COUPLING — adversarial cross-check")
print("=" * 98)
print(f"\nbase: |2I|=120  histories={len(hist)}  cycles={len(cycles)}  "
      f"cycle lengths={dict(Counter(len(c) for c in cycles))}")

# ── (A) heads, and 12 per head ────────────────────────────────────────────────
star = defaultdict(list)
for h in hist: star[h[1]].append(h)
sizes = Counter(len(v) for v in star.values())
print(f"\n(A) HEADS: distinct heads={len(star)}  histories-per-head spectrum={dict(sizes)}")
print(f"    claim '12 histories share each current head s' -> "
      f"{'CONFIRMED' if list(sizes)==[12] and len(star)==120 else 'FAILS'}")

# ── O2: are a cycle's 10 heads distinct? ──────────────────────────────────────
dh = Counter(len({h[1] for h in c}) for c in cycles)
print(f"\nO2  distinct heads per 10-cycle: {dict(dh)}  "
      f"-> {'all 10 distinct' if list(dh)==[10] else 'HEADS REPEAT WITHIN A CYCLE (affects the quotient argument)'}")

# ── (B) cycle-coupling graph connectivity ─────────────────────────────────────
cedge = set()
for s, hs in star.items():
    cs = sorted({cyc_of[h] for h in hs})
    for a, b in itertools.combinations(cs, 2): cedge.add((a, b))
g = defaultdict(set)
for a, b in cedge: g[a].add(b); g[b].add(a)

def components(nodes, graph):
    unseen = set(nodes); comps = []
    while unseen:
        r = unseen.pop(); q = deque([r]); comp = {r}
        while q:
            x = q.popleft()
            for y in graph[x]:
                if y not in comp: comp.add(y); unseen.discard(y); q.append(y)
        comps.append(comp)
    return comps

comps = components(range(len(cycles)), g)
print(f"\n(B) CYCLE-COUPLING GRAPH: nodes={len(cycles)}  edges={len(cedge)}  "
      f"components={len(comps)}  sizes={sorted(len(c) for c in comps)}")
print(f"    claim 'connected -- 1 component' -> "
      f"{'CONFIRMED' if len(comps)==1 else 'FAILS'}")
degs = Counter(len(g[i]) for i in range(len(cycles)))
print(f"    cycle degree spectrum={dict(degs)}")

# ── O3: is connectivity fragile? count bridges ────────────────────────────────
def n_components_without(edge):
    g2 = defaultdict(set)
    for a, b in cedge:
        if (a, b) == edge: continue
        g2[a].add(b); g2[b].add(a)
    return len(components(range(len(cycles)), g2))
base_nc = len(comps)
bridges = [e for e in sorted(cedge) if n_components_without(e) > base_nc]
print(f"\nO3  BRIDGE EDGES (removal disconnects): {len(bridges)} of {len(cedge)}")
print(f"    -> {'ROBUST: no single shared-head edge is load-bearing' if not bridges else 'FRAGILE: '+str(bridges[:6])}")

# ── O5: does TAIL coupling also connect? (is the head forced?) ────────────────
startail = defaultdict(list)
for h in hist: startail[h[0]].append(h)
tedge = set()
for u, hs in startail.items():
    cs = sorted({cyc_of[h] for h in hs})
    for a, b in itertools.combinations(cs, 2): tedge.add((a, b))
gt = defaultdict(set)
for a, b in tedge: gt[a].add(b); gt[b].add(a)
tcomps = components(range(len(cycles)), gt)
print(f"\nO5  TAIL-coupling graph: edges={len(tedge)} components={len(tcomps)}")
print(f"    -> head-vs-tail: {'BOTH connect, so connectivity does NOT single out the head' if len(tcomps)==1 else 'only the HEAD connects'}")
print(f"       (his physical argument for the head -- same frame, same gauge factor,")
print(f"        no link transport -- is unaffected either way; it just is not FORCED by (B).)")

# ── O4 / (C) the null space of the coupling term, derived not assumed ─────────
#   dL = -(lambda/2) sum_s sum_{h in star(s)} ||Psi_h - Phibar_s||^2, Phibar_s = mean
#   over star(s). Treat one scalar component (the internal dim factorises), build the
#   quadratic form M on R^1440, and measure dim ker M exactly.
n = len(hist); hi = {h: i for i, h in enumerate(hist)}
M = np.zeros((n, n))
for s, hs in star.items():
    m = len(hs); idx = [hi[h] for h in hs]
    # sum_h ||x_h - mean||^2 = x^T (I - J/m) x  on that block
    for a in idx:
        M[a, a] += 1.0
        for b in idx:
            M[a, b] -= 1.0 / m
w = np.linalg.eigvalsh(M)
nullity = int(np.sum(np.abs(w) < 1e-9))
print(f"\nO4/(C) COUPLING-TERM NULL SPACE (per internal component, derived):")
print(f"    quadratic form on R^{n};  dim ker = {nullity}  "
      f"(smallest |eigs| = {np.sort(np.abs(w))[:3].round(12)})")
print(f"    -> kernel is {'the global constant only' if nullity==1 else str(nullity)+'-dimensional'}")
internal = 30     # 15 + conjugate-15, per SPINE E4 (1,440 x spin2 x 30 = 86,400)
print(f"\n(C) ZERO-MODE ARITHMETIC:")
print(f"    SPINE E6 flat field: 144 cycle-constant x {internal} internal "
      f"= {144*internal} per register   (SPINE says 4,320)  "
      f"{'MATCHES' if 144*internal==4320 else 'MISMATCH'}")
print(f"    after coupling: components({len(comps)}) x {internal} internal = {len(comps)*internal}"
      f"   (he says 30)  {'MATCHES' if len(comps)*internal==30 else 'MISMATCH'}")
print(f"    and the derived kernel above is {nullity} per internal component, "
      f"so {nullity*internal} total -> "
      f"{'CONSISTENT' if nullity*internal==len(comps)*internal else 'INCONSISTENT'}")

# ── (D) how many independent conserved cycle-charges survive? ─────────────────
print(f"\n(D) CONSERVED CYCLE-CHARGE COUNT:")
print(f"    before coupling: one per cycle = {len(cycles)}")
print(f"    after coupling : one per component = {len(comps)}")
print(f"    -> per-cycle charges {'BREAK (144 -> 1), total survives' if len(comps)==1 else 'partially survive'}"
      f"  == the behaviour his issue-1 correction required")
print(f"    ⚠ NOT DECIDED HERE: that these counted invariants ARE the physical")
print(f"      charges, or that per-CONTENT charge survives -- that needs the content")
print(f"      action, not the cycle combinatorics.")

print("\n" + "=" * 98)
print("SUMMARY")
print("=" * 98)
print(f"  (A) 12 per head ............... {'CONFIRMED' if list(sizes)==[12] else 'FAILS'}")
print(f"  (B) 1 component ............... {'CONFIRMED' if len(comps)==1 else 'FAILS'}")
print(f"  (C) 4,320 -> 30 ............... {'CONFIRMED (and derived, not just counted)' if len(comps)*internal==30 and nullity==1 else 'CHECK'}")
print(f"  (D) per-cycle charges break ... {'CONFIRMED as a count' if len(comps)==1 else 'CHECK'}")
print(f"  O2  heads distinct in-cycle ... {'yes' if list(dh)==[10] else 'NO'}")
print(f"  O3  no fragile bridges ........ {'yes, robust' if not bridges else 'NO, '+str(len(bridges))+' bridges'}")
print(f"  O5  head NOT forced by (B) .... {'correct, tail connects too' if len(tcomps)==1 else 'head is forced'}")
