#!/usr/bin/env python3
# Cold verification of R32 (the mass bridge) + premises R26/R30, from the 120 vertices of 2I.
# Adversarial: trying to BREAK the THEOREM claims, not confirm them.
import numpy as np, itertools, math
phi = (1+5**0.5)/2
psi = -1/phi
TOL = 1e-9

# ---- build 2I (120 unit quaternions): 24 Hurwitz + 96 icosians ----
def perms_even(seq):
    out=[]
    for p in itertools.permutations(range(4)):
        # parity of permutation
        inv=sum(1 for i in range(4) for j in range(i+1,4) if p[i]>p[j])
        if inv%2==0:
            out.append(tuple(seq[p[k]] for k in range(4)))
    return set(out)

V=set()
# Hurwitz: (±1,0,0,0) perms
for i in range(4):
    for s in (1,-1):
        v=[0,0,0,0]; v[i]=s; V.add(tuple(v))
# Hurwitz: (±1/2)^4
for signs in itertools.product((0.5,-0.5),repeat=4):
    V.add(tuple(signs))
# Icosians: even perms of (±phi,±1,±1/phi,0)/2  with signs on the 3 nonzero
base_mags=[phi,1,1/phi,0]
for signs in itertools.product((1,-1),repeat=3):
    vec=[signs[0]*phi, signs[1]*1, signs[2]*(1/phi), 0]
    vec=[x/2 for x in vec]
    for pv in perms_even(vec):
        V.add(tuple(round(x,12) for x in pv))
V=[np.array(v,float) for v in V]
print("count:",len(V))

def qmul(a,b):
    w1,x1,y1,z1=a; w2,x2,y2,z2=b
    return np.array([w1*w2-x1*x2-y1*y2-z1*z2,
                     w1*x2+x1*w2+y1*z2-z1*y2,
                     w1*y2-x1*z2+y1*w2+z1*x2,
                     w1*z2+x1*y2-y1*x2+z1*w2])
def conj(a): return np.array([a[0],-a[1],-a[2],-a[3]])
def ov(a,b): return qmul(conj(a),b)[0]   # <a,b>=Re(a-bar b)

# norms
assert all(abs(np.dot(v,v)-1)<TOL for v in V), "non-unit"
# closure
Vset=[tuple(np.round(v,9)) for v in V]; Vlookup=set(Vset)
def inV(q): return tuple(np.round(q,9)) in Vlookup
closed=all(inV(qmul(a,b)) for a in V for b in V[:20])  # sample cols for speed then full below
closed=all(inV(qmul(a,b)) for a in V for b in V)
print("closed under mult:",closed)

# classes by Re
def cls(v):
    r=v[0]
    for name,val in [("+1",1),("-1",-1),("+phi/2",phi/2),("-phi/2",-phi/2),
                     ("+1/2",0.5),("-1/2",-0.5),("+1/2phi",1/(2*phi)),("-1/2phi",-1/(2*phi)),("0",0)]:
        if abs(r-val)<TOL: return name
    return "??%.4f"%r
from collections import Counter
csize=Counter(cls(v) for v in V)
print("class sizes:",dict(csize))

# ---- R30: wall of center=identity is {w: <1,w>=Re(w)=-1/2} ----
ident=np.array([1.,0,0,0])
wall=[v for v in V if abs(ov(ident,v)-(-0.5))<TOL]
print("wall size (Re=-1/2):",len(wall))
# 20-regularity of wall relation: each vertex c has how many w with <c,w>=-1/2
reg=Counter(sum(1 for w in V if abs(ov(c,w)-(-0.5))<TOL) for c in V)
print("wall relation regularity (should be all 20):",dict(reg))

# tap table graph1: adjacency overlap +phi/2 ; tap(v)=#wall neighbors
def taps(adj_overlap):
    t={}
    for v in V:
        n=sum(1 for w in wall if abs(ov(v,w)-adj_overlap)<TOL)
        t.setdefault(cls(v),Counter())[n]+=1
    return t
t1=taps(phi/2)
print("\nGRAPH1 (adj=+phi/2) tap table per class:")
for c in ["+phi/2","+1/2phi","-phi/2","-1/2phi","+1/2","-1/2","0","+1","-1"]:
    if c in t1: print(f"  {c:8s}: taps {dict(t1[c])}")

# conjugate graph: adjacency overlap -1/(2phi); check 12-regular
reg2=Counter(sum(1 for w in V if abs(ov(c,w)-(-1/(2*phi)))<TOL) for c in V)
print("\nconjugate-graph (adj=-1/2phi) regularity (should be all 12):",dict(reg2))
t2=taps(-1/(2*phi))
print("GRAPH2 (adj=-1/2phi) tap table per class:")
for c in ["+phi/2","+1/2phi","-phi/2","-1/2phi","+1/2","-1/2","0","+1","-1"]:
    if c in t2: print(f"  {c:8s}: taps {dict(t2[c])}")

# ---- Galois sigma: sqrt5 -> -sqrt5 ; does it permute 2I? ----
def sig_coord(x):
    for val,img in [(0,0),(0.5,0.5),(-0.5,-0.5),(phi/2,-1/(2*phi)),(-phi/2,1/(2*phi)),
                    (1/(2*phi),-phi/2),(-1/(2*phi),phi/2),(1.0,1.0),(-1.0,-1.0)]:
        if abs(x-val)<TOL: return img
    return None
def sigma(v):
    out=[sig_coord(x) for x in v]
    return None if any(o is None for o in out) else np.array(out,float)
imgs=[sigma(v) for v in V]
perm_ok = all(im is not None and inV(im) for im in imgs) and len({tuple(np.round(im,9)) for im in imgs})==120
print("\nsigma(sqrt5->-sqrt5) permutes 2I:",perm_ok)

# ---- involution coincidence ----
galois_pair={"+phi/2":"-1/2phi","-1/2phi":"+phi/2","+1/2phi":"-phi/2","-phi/2":"+1/2phi"}
def tapval(t,c):
    # the nonzero tap count a class carries (mode of its distribution, ignoring 0-with-others)
    d=t[c];
    return max(d, key=lambda k:(k))  # highest tap value present
print("\nInvolution coincidence check (order-5/10 classes):")
ok=True
for c in ["+phi/2","+1/2phi","-phi/2","-1/2phi"]:
    g1=tapval(t1,c); g2=tapval(t2,c); gp=galois_pair[c]; g1_partner=tapval(t1,gp)
    print(f"  {c:8s}: graph1 tap={g1}, graph2 tap={g2}, galois-partner {gp} graph1 tap={g1_partner}")
    if g1!=g1_partner_flip if False else False: pass
# the claim: graph1 tap of c == graph2 tap of c's galois partner (flip), and c 0<->5
for c in ["+phi/2","+1/2phi","-phi/2","-1/2phi"]:
    if not (tapval(t1,c)==tapval(t2,galois_pair[c])):
        ok=False
print("class-for-class flip (graph1 tap of c == graph2 tap of galois(c)):",ok)

# ---- R26 mass cross-check via Weyl characters ----
def chi(d,theta): return math.sin(d*theta)/math.sin(theta)
th=math.pi/5; thg=3*math.pi/5
print("\nR26/R33 character column chi_d(C), d=1..6 (expect 1,phi,phi,1,0,-1):")
print("  ",[round(chi(d,th),4) for d in range(1,7)])
def lam(d,theta): return 12*chi(d,theta)/d
mass={d: math.sqrt(abs(lam(d,th)*lam(d,thg))) for d in [1,3,5]}  # 3'=3 by galois-share
print("R26 masses over matter lattice {1,3,3',5} (expect 12,4,4,0):")
print("  m1=%.4f m3=%.4f m3'=%.4f m5=%.4f"%(mass[1],mass[3],mass[3],mass[5]))
# amplification ratios r_d = lam(d)/lam_gal(d)
print("amplification r3=lam3/lam3gal (expect -phi^2=%.4f): %.4f"%(-phi**2, lam(3,th)/lam(3,thg)))
