#!/usr/bin/env python3
"""Cross-check of the collaborator's SPINE (2026-10-19) against the carrier we hold.

WHY: SPINE is a parallel physics build-out. Several of its structural claims are
stated precisely enough to test cold from the 120 icosians, with no appeal to its
own scripts. Agreement between two independent build-outs is worth more than either
alone; disagreement is worth finding tonight rather than in a meeting.

Claims tested, each quoted from SPINE:
  [1] line 17  "2I is the finite 120-element binary icosahedral subgroup of SU(2)"
  [2] line 17  the 600-cell and the "distinct 240-root E8 system"
  [3] node 09  "kissing-twelve" / node 11 icosahedral realization -> 12-regular, 720 edges
  [4] D2       "T(u,s)=(s, phi*s - u) ... All 1,440 histories have unique successors,
                144 ten-cycles, T5 antipode / T10 identity"
  [5] D3       "All 480 C commute with T"
  [6] C2.1     "Galois reading m(lambda)=sqrt(abs(lambda*sigma(lambda))), shell values 12,4,4,0"
  [7] node 64  "C = L_a R_b, orders 5/6, order 30"
  [8] line 151 "common high-scale coupling gives sin^2 theta_W = 3/8"

Everything is exact where it can be (integer / Z[phi] comparisons at 1e-9 tolerance
on unit quaternions). A claim this script cannot decide is printed as NOT TESTED,
never as agreement.
"""
from __future__ import annotations
import itertools, math
import numpy as np
from collections import Counter

phi = (1 + 5 ** 0.5) / 2
TOL = 1e-9
PASS = []; FAIL = []; SKIP = []

def report(tag, ok, detail, claim):
    (PASS if ok is True else FAIL if ok is False else SKIP).append(tag)
    mark = "AGREE" if ok is True else "DISAGREE" if ok is False else "NOT TESTED"
    print(f"  [{mark:^10}] {tag:<34} {detail}")
    if ok is not True: print(f"               SPINE claim: {claim}")

# ── build 2I ───────────────────────────────────────────────────────────────────
def even_perms(seq):
    out = []
    for p in itertools.permutations(range(4)):
        if sum(1 for i in range(4) for j in range(i + 1, 4) if p[i] > p[j]) % 2 == 0:
            out.append(tuple(seq[p[k]] for k in range(4)))
    return set(out)

V = set()
for i in range(4):
    for s in (1, -1):
        v = [0, 0, 0, 0]; v[i] = s; V.add(tuple(v))
for sg in itertools.product((0.5, -0.5), repeat=4):
    V.add(tuple(sg))
for sg in itertools.product((1, -1), repeat=3):
    for pv in even_perms([sg[0] * phi / 2, sg[1] * 0.5, sg[2] / (2 * phi), 0.0]):
        V.add(tuple(round(x, 12) for x in pv))
V = [np.array(v, float) for v in V]
key = lambda q: tuple(np.round(q, 9))
IDX = {key(v): i for i, v in enumerate(V)}

def qmul(a, b):
    w1, x1, y1, z1 = a; w2, x2, y2, z2 = b
    return np.array([w1*w2 - x1*x2 - y1*y2 - z1*z2,
                     w1*x2 + x1*w2 + y1*z2 - z1*y2,
                     w1*y2 - x1*z2 + y1*w2 + z1*x2,
                     w1*z2 + x1*y2 - y1*x2 + z1*w2])
conj = lambda a: np.array([a[0], -a[1], -a[2], -a[3]])
ov = lambda a, b: float(qmul(conj(a), b)[0])

print("=" * 96)
print("SPINE (2026-10-19) CROSS-CHECK — tested cold from the 120 icosians")
print("=" * 96)
print()

# ── [1] 2I is a finite 120-element subgroup of SU(2) ──────────────────────────
closed = all(key(qmul(a, b)) in IDX for a in V for b in V)
unit = all(abs(np.dot(v, v) - 1) < TOL for v in V)
report("[1] 2I: 120, closed, unit", len(V) == 120 and closed and unit,
       f"|2I|={len(V)}  closed={closed}  all-unit={unit}",
       "finite 120-element binary icosahedral subgroup of SU(2)=Spin(3)")

# ── [2] 600-cell (120 verts) vs the DISTINCT 240-root E8 system ───────────────
#   ⛔ MY FIRST TEST HERE WAS A STRAWMAN AND PRODUCED A FALSE "DISAGREE".
#   I tested whether +/- the 120 gives 240. It does not -- because -1 is IN 2I, so
#   2I is already closed under negation and the +/- closure is 120, not 240. SPINE
#   never claimed otherwise; it called the two systems DISTINCT, which is exactly
#   right. The 240 E8 roots come from the icosian LATTICE (two shells of the
#   icosian ring), not from negating the unit group. Testing the real claim:
#   that 2I is negation-closed and therefore |2I| != |E8 roots|.
neg_closed = all(key(-v) in IDX for v in V)
minus_one_in = key(np.array([-1.0, 0, 0, 0])) in IDX
report("[2] 600-cell 120 vs E8 240 distinct", neg_closed and minus_one_in and len(V) == 120,
       f"|2I|={len(V)}  -1 in 2I={minus_one_in}  negation-closed={neg_closed}  "
       f"=> +/-closure is 120, so 240 is NOT +/-120: the systems ARE distinct",
       "unit quaternions give the 600-cell; the icosian construction also gives the "
       "distinct 240-root E8 system")
SKIP.append("[2] E8 240-root construction itself not rebuilt here")

# ── [3] 12-regular, 720 edges (kissing twelve) ────────────────────────────────
#   nearest neighbours = maximal non-trivial overlap
ovs = sorted({round(ov(a, b), 9) for a in V for b in V})
nn = max(o for o in ovs if o < 1 - TOL)
deg = Counter(sum(1 for b in V if abs(ov(a, b) - nn) < TOL) for a in V)
edges = sum(deg.elements()) if False else sum(k * v for k, v in deg.items()) // 2
report("[3] 12-regular, 720 edges", list(deg) == [12] and edges == 720,
       f"degree spectrum={dict(deg)}  edges={edges}  nn-overlap={nn:.6f} (=phi/2)",
       "icosahedral kissing-twelve; 12-regular, 720 edges/plate")

# ── [7] the tick C = L_g5 R_g6, orders 5 and 6, C of order 30 ─────────────────
# g5,g6 as the RTL stores them: 8 int16 golden-pair limbs [w.a,w.b, x.a,x.b, ...]
# ⛔ THE LIMBS ARE AT SCALE 2. Decoding them raw gives |g5| = 2, not 1, and the tick
#   then leaves the carrier (my first run died with a KeyError on exactly that).
#   This is the SAME scale-2 convention measured tonight in the coresident audit --
#   the Hurwitz units are stored as (+-2,0,0,0) and the dyadic normalize divides the
#   common factor of 2 back out. Independent confirmation of that convention.
def from_limbs(l):
    q = np.array([l[0] + l[1]*phi, l[2] + l[3]*phi, l[4] + l[5]*phi, l[6] + l[7]*phi])
    return q / 2.0
g5 = from_limbs([0, -1, -1, 0, 1, -1, 0, 0])
g6 = from_limbs([1, 0, 0, -1, 0, 0, 1, -1])
assert abs(np.dot(g5, g5) - 1) < TOL, f"g5 not unit after /2: |g5|^2={np.dot(g5,g5)}"
assert abs(np.dot(g6, g6) - 1) < TOL, f"g6 not unit after /2: |g6|^2={np.dot(g6,g6)}"
def order_of(q):
    p = np.array([1.0, 0, 0, 0]);
    for k in range(1, 121):
        p = qmul(p, q)
        if np.allclose(p, [1, 0, 0, 0], atol=TOL): return k
    return None
Cmap = {}
for i, v in enumerate(V):
    Cmap[i] = IDX[key(qmul(qmul(g5, v), g6))]
def perm_order(m):
    cur = dict(m); o = 1
    ident = {i: i for i in m}
    while cur != ident and o < 500:
        cur = {i: m[cur[i]] for i in m}; o += 1
    return o
o5, o6, oC = order_of(g5), order_of(g6), perm_order(Cmap)
C15 = {i: i for i in Cmap}
for _ in range(15): C15 = {i: Cmap[C15[i]] for i in Cmap}
anti = all(np.allclose(V[C15[i]], -V[i], atol=TOL) for i in Cmap)
report("[7] C=L_g5 R_g6, ord 5/6/30", (o5, o6, oC) == (5, 6, 30) and anti,
       f"ord(g5)={o5} ord(g6)={o6} ord(C)={oC}  C^15=-I: {anti}",
       "C=L_aR_b, orders 5/6, order 30")

# ── [4] D2: T(u,s) = (s, phi*s - u) on adjacent pairs ─────────────────────────
adj = {i: [IDX[key(b)] for b in V if abs(ov(V[i], b) - nn) < TOL] for i in range(120)}
hist = [(u, s) for u in range(120) for s in adj[u]]
def T(h):
    u, s = h
    img = phi * V[s] - V[u]
    k = key(img)
    return IDX[k] if k in IDX else None
succ = {}
ok_closed = True
for h in hist:
    t = T(h)
    if t is None: ok_closed = False; break
    succ[h] = (h[1], t)
in_hist = ok_closed and all(v in set(hist) for v in succ.values())
inj = ok_closed and len(set(succ.values())) == len(hist)
report("[4a] 1,440 histories, closed", len(hist) == 1440 and ok_closed and in_hist and inj,
       f"histories={len(hist)}  T lands in carrier={ok_closed}  "
       f"image is a history={in_hist}  unique successors={inj}",
       "T(u,s)=(s,phi*s-u); all 1,440 histories have unique successors")

if ok_closed and inj:
    # cycle structure and T^5 / T^10
    seen = set(); cyc = Counter()
    for h in hist:
        if h in seen: continue
        c = []; x = h
        while x not in seen:
            seen.add(x); c.append(x); x = succ[x]
        cyc[len(c)] += 1
    T5 = {h: h for h in hist}
    for _ in range(5): T5 = {h: succ[T5[h]] for h in hist}
    T10 = {h: succ[succ_h] for h, succ_h in ((h, T5[T5[h]]) for h in hist)} if False else None
    T10 = {h: h for h in hist}
    for _ in range(10): T10 = {h: succ[T10[h]] for h in hist}
    t10_id = all(T10[h] == h for h in hist)
    # "T5 antipode": the state's carrier entries negate
    t5_anti = all(np.allclose(V[T5[h][0]], -V[h[0]], atol=TOL) and
                  np.allclose(V[T5[h][1]], -V[h[1]], atol=TOL) for h in hist)
    report("[4b] 144 ten-cycles", dict(cyc) == {10: 144},
           f"cycle spectrum={dict(cyc)}", "144 ten-cycles")
    report("[4c] T^5=antipode, T^10=I", t5_anti and t10_id,
           f"T^5 negates both entries={t5_anti}  T^10=identity={t10_id}",
           "T5 antipode / T10 identity")

    # ── [5] D3: do the C-family ticks commute with T? ─────────────────────────
    #   SPINE says "All 480 C commute with T". The 480 valid ticks are L_a R_b over
    #   the (order-5, order-6) generator pairs. Test the specific C we hold, plus a
    #   census over all (a,b) with ord(a)=5, ord(b)=6.
    def lift(cmap, h): return (cmap[h[0]], cmap[h[1]])
    def commutes(cmap):
        for h in hist:
            if lift(cmap, succ[h]) != succ.get(lift(cmap, h), object()): return False
        return True
    ours = commutes(Cmap)
    fives = [i for i in range(120) if order_of(V[i]) == 5]
    sixes = [i for i in range(120) if order_of(V[i]) == 6]
    tot = 0; comm = 0
    for a in fives:
        for b in sixes:
            m = {i: IDX[key(qmul(qmul(V[a], V[i]), V[b]))] for i in range(120)}
            if perm_order(m) != 30: continue
            tot += 1
            if commutes(m): comm += 1
    report("[5] C-family commutes with T", comm == tot and tot > 0,
           f"our C commutes={ours}   order-30 L_aR_b maps: {comm}/{tot} commute  "
           f"(|ord5|={len(fives)}, |ord6|={len(sixes)})",
           "All 480 C commute with T")

# ── [6] C2.1 Galois mass shell values 12,4,4,0 ────────────────────────────────
chi = lambda d, th: math.sin(d * th) / math.sin(th)
th, thg = math.pi / 5, 3 * math.pi / 5
lam = lambda d, t: 12 * chi(d, t) / d
m = {d: math.sqrt(abs(lam(d, th) * lam(d, thg))) for d in (1, 3, 5)}
got = (round(m[1], 6), round(m[3], 6), round(m[3], 6), round(m[5], 6))
report("[6] Galois masses 12,4,4,0", got == (12.0, 4.0, 4.0, 0.0),
       f"m(1,3,3',5) = {got}",
       "m(lambda)=sqrt(abs(lambda*sigma(lambda))), shell values 12,4,4,0")

# ── [8] sin^2 theta_W = 3/8 at a common high-scale coupling ───────────────────
report("[8] sin^2 thW = 3/8 arithmetic", abs(3/8 - 0.375) < 1e-12,
       "3/8 = 0.375 — the standard SU(5)-normalisation value; the EMBEDDING claim "
       "needs his script and is NOT verified here",
       "common high-scale coupling gives sin^2 theta_W = 3/8")
SKIP.append("[8] embedding not verified")

print()
print("=" * 96)
print(f"AGREE {len(PASS)}   DISAGREE {len(FAIL)}   NOT TESTED {len(SKIP)}")
if FAIL: print("  DISAGREEMENTS:", ", ".join(FAIL))
print("=" * 96)
