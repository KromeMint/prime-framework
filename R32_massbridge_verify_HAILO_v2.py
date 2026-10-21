#!/usr/bin/env python3
# R32 (mass bridge) cold verification -- V2, HARDENED 212345Z OCT 26.
#
# WHY V2 EXISTS. The 03 SEP original (R32_massbridge_verify_HAILO.py) is kept unchanged as the
# dated audit record. Re-running it 212340Z OCT 26 it still passes and every expected value
# lands. But its central claim did NOT survive a negative control:
#
#   I replaced `galois_pair` with a MATHEMATICALLY WRONG pairing (+phi/2 <-> -phi/2) and
#   "class-for-class flip" still printed True.
#
# Root cause, three defects in the original, all mine:
#   1. `galois_pair` (line 108) is HARDCODED -- an input assumption, never derived, even though
#      the file already contains a correct `sigma()`/`sig_coord()` that could derive it.
#   2. `tapval()` takes max() of the tap distribution. In graph1 BOTH positive classes tap 0 and
#      BOTH negative classes tap 5 (graph2 mirrors it). So `tap1(c)==tap2(pair(c))` only requires
#      the pairing to be SIGN-REVERSING. Several bijections satisfy that; only one is Galois.
#      => the original verified a sign-flip STRUCTURE and reported it as a CLASS-FOR-CLASS identity.
#   3. Line 118 is dead code (`if g1!=g1_partner_flip if False else False: pass`) referencing an
#      undefined name; `if False` is the only reason it never raises. Leftover from a rework.
#
# WHAT V2 CHANGES. The pairing becomes an OUTPUT: sigma is applied to real vertex coordinates,
# the induced class map is read off the orbit, and it is asserted against the hardcoded table.
# Then the flip check runs against the DERIVED map. Plus a negative control that must fire.
#
# R32's verdict is NOT impeached by any of this -- the tap tables are as recorded and the Galois
# action is as recorded. What was weak was my proof of one link, and this closes it.
import numpy as np, itertools, math
from collections import Counter

phi = (1+5**0.5)/2
TOL = 1e-9

# ---------- build 2I: 24 Hurwitz + 96 icosians ----------
def perms_even(seq):
    out=[]
    for p in itertools.permutations(range(4)):
        inv=sum(1 for i in range(4) for j in range(i+1,4) if p[i]>p[j])
        if inv%2==0: out.append(tuple(seq[p[k]] for k in range(4)))
    return set(out)

V=set()
for i in range(4):
    for s in (1,-1):
        v=[0,0,0,0]; v[i]=s; V.add(tuple(v))
for signs in itertools.product((0.5,-0.5),repeat=4):
    V.add(tuple(signs))
for signs in itertools.product((1,-1),repeat=3):
    vec=[signs[0]*phi/2, signs[1]*0.5, signs[2]*(1/(2*phi)), 0]
    for pv in perms_even(vec): V.add(tuple(round(x,12) for x in pv))
V=[np.array(v,float) for v in V]
assert len(V)==120, f"expected 120, got {len(V)}"
assert all(abs(np.dot(v,v)-1)<TOL for v in V), "non-unit vertex"

def qmul(a,b):
    w1,x1,y1,z1=a; w2,x2,y2,z2=b
    return np.array([w1*w2-x1*x2-y1*y2-z1*z2, w1*x2+x1*w2+y1*z2-z1*y2,
                     w1*y2-x1*z2+y1*w2+z1*x2, w1*z2+x1*y2-y1*x2+z1*w2])
def conj(a): return np.array([a[0],-a[1],-a[2],-a[3]])
def ov(a,b): return qmul(conj(a),b)[0]

key=lambda v: tuple(np.round(v,9))
Vlookup={key(v) for v in V}
assert all(key(qmul(a,b)) in Vlookup for a in V for b in V), "not closed under multiplication"
print(f"2I built and closed: {len(V)} unit quaternions, closure verified on all 14,400 products")

CLASSES=[("+1",1.0),("-1",-1.0),("+phi/2",phi/2),("-phi/2",-phi/2),
         ("+1/2",0.5),("-1/2",-0.5),("+1/2phi",1/(2*phi)),("-1/2phi",-1/(2*phi)),("0",0.0)]
def cls(v):
    for name,val in CLASSES:
        if abs(v[0]-val)<TOL: return name
    raise ValueError(f"unclassified Re={v[0]!r}")
print("latitude ladder:", {n:c for n,c in
      sorted(Counter(cls(v) for v in V).items(), key=lambda kv:-kv[1])})

# ---------- wall + tap tables ----------
ident=np.array([1.,0,0,0])
wall=[v for v in V if abs(ov(ident,v)+0.5)<TOL]
assert len(wall)==20, f"wall should be 20, got {len(wall)}"

def taps(adj):
    t={}
    for v in V:
        n=sum(1 for w in wall if abs(ov(v,w)-adj)<TOL)
        t.setdefault(cls(v),Counter())[n]+=1
    return t
t1,t2 = taps(phi/2), taps(-1/(2*phi))

def tapset(t,c):
    """FIX for defect 2: return the FULL tap set, not max(). A single integer cannot
       represent a mixed distribution, and max() silently discards the evidence."""
    return frozenset(t[c].keys())

ORD5=["+phi/2","+1/2phi","-phi/2","-1/2phi"]

# ---------- DEFECT 1 FIX: derive the Galois class map from coordinates ----------
def sig_coord(x):
    """sigma: sqrt5 -> -sqrt5.  phi/2=(1+r5)/4 -> (1-r5)/4 = -1/(2phi).  Rationals fixed."""
    for val,img in [(0.0,0.0),(0.5,0.5),(-0.5,-0.5),(1.0,1.0),(-1.0,-1.0),
                    (phi/2,-1/(2*phi)),(-phi/2,1/(2*phi)),
                    (1/(2*phi),-phi/2),(-1/(2*phi),phi/2)]:
        if abs(x-val)<TOL: return img
    return None
def sigma(v):
    out=[sig_coord(x) for x in v]
    return None if any(o is None for o in out) else np.array(out,float)

imgs={key(v): sigma(v) for v in V}
sigma_total = all(im is not None for im in imgs.values())
sigma_perm  = sigma_total and len({key(im) for im in imgs.values()})==120 \
              and all(key(im) in Vlookup for im in imgs.values())
print(f"\nsigma is total on 2I: {sigma_total}")
print(f"sigma PERMUTES 2I:    {sigma_perm}   <- expected False; it fixes 24 Hurwitz, ejects 96")

fixed=[v for v in V if imgs[key(v)] is not None and key(imgs[key(v)]) in Vlookup
       and np.allclose(imgs[key(v)], v, atol=TOL)]
print(f"sigma-fixed vertices: {len(fixed)}  <- expected 24 (= 2T, the Hurwitz units)")

# derive class -> class induced by sigma, from the coordinates themselves
derived={}
for v in V:
    im=imgs[key(v)]
    if im is None: continue
    derived.setdefault(cls(v), Counter())[cls(im)]+=1
derived_map={c: cnt.most_common(1)[0][0] for c,cnt in derived.items()}
well_defined={c: (len(cnt)==1) for c,cnt in derived.items()}

HARDCODED={"+phi/2":"-1/2phi","-1/2phi":"+phi/2","+1/2phi":"-phi/2","-phi/2":"+1/2phi"}
print("\nDERIVED Galois class map (from sigma on coordinates, NOT assumed):")
agree=True
for c in ORD5:
    d=derived_map.get(c); ok=(d==HARDCODED[c]); agree &= ok
    print(f"  sigma({c:8s}) -> {str(d):9s}  hardcoded {HARDCODED[c]:9s}  "
          f"{'MATCH' if ok else 'MISMATCH'}  single-valued={well_defined.get(c)}")
print(f"\nDERIVED MAP == HARDCODED TABLE: {agree}   <- defect 1 closed: pairing is now an OUTPUT")

# ---------- the flip claim, against the DERIVED map, on full tap sets ----------
print("\ntap sets (full distributions, not max):")
for c in ORD5:
    print(f"  {c:8s}  graph1={sorted(tapset(t1,c))}  graph2={sorted(tapset(t2,c))}")
flip = all(tapset(t1,c)==tapset(t2,derived_map[c]) for c in ORD5)
print(f"\nCLASS-FOR-CLASS FLIP vs derived sigma: {flip}")

# ---------- NEGATIVE CONTROL: it must FAIL on the wrong pairing ----------
WRONG={"+phi/2":"-phi/2","-phi/2":"+phi/2","+1/2phi":"-1/2phi","-1/2phi":"+1/2phi"}
wrong_flip = all(tapset(t1,c)==tapset(t2,WRONG[c]) for c in ORD5)
wrong_derived = all(WRONG[c]==derived_map[c] for c in ORD5)
print("\n--- NEGATIVE CONTROL (sign-reversing but NOT Galois) ---")
print(f"  tap-flip test alone accepts the wrong pairing: {wrong_flip}"
      f"   <- True here is WHY v1 was weak")
print(f"  derived-map test REJECTS the wrong pairing:    {not wrong_derived}"
      f"   <- this is the discriminating check")
assert wrong_flip, "tap-flip should still accept the wrong pairing (that was the v1 defect)"
assert not wrong_derived, "NEGATIVE CONTROL FAILED TO FIRE -- derived map did not reject"

# ---------- R26/R33 character cross-check ----------
def chi(d,th): return math.sin(d*th)/math.sin(th)
th, thg = math.pi/5, 3*math.pi/5
col=[round(chi(d,th),4) for d in range(1,7)]
print(f"\nR26/R33 character column chi_d(C) d=1..6: {col}")
assert col==[1.0,1.618,1.618,1.0,0.0,-1.0], "character column drifted"
lam=lambda d,t: 12*chi(d,t)/d
m={d: math.sqrt(abs(lam(d,th)*lam(d,thg))) for d in (1,3,5)}
print(f"R26 masses {{1,3,3',5}} = {m[1]:.4f} {m[3]:.4f} {m[3]:.4f} {m[5]:.4f}  (expect 12,4,4,0)")
r3=lam(3,th)/lam(3,thg)
print(f"amplification r3 = {r3:.4f}  (expect -phi^2 = {-phi**2:.4f})")
assert abs(r3+phi**2)<1e-9, "amplification drifted"

print("\n" + "="*72)
print(f"R32 PREMISES HOLD.  Galois pairing DERIVED (not assumed) and matches: {agree}")
print(f"Class-for-class flip against the derived map:                        {flip}")
print("Negative control FIRED: the wrong pairing is rejected by the derived test.")
print("="*72)
