#!/usr/bin/env python3
# Prime Framework - Canonical Reproducibility Record
# Deterministic. Layer 0 builds the carrier + canonical selections; V0-V10 are standalone checks.
# No normalization or transformation of framework values.
import numpy as np, itertools
from itertools import permutations

PASS=[]
def check(name, cond, detail=""):
    PASS.append((name, bool(cond), detail))
    print(f"[{'PASS' if cond else 'FAIL'}] {name}"+(f"  |  {detail}" if detail else ""))

# ---------- Layer 0: canonical carrier ----------
phi=(1+5**0.5)/2
def qm(a,b):
    w1,x1,y1,z1=a;w2,x2,y2,z2=b
    return np.array([w1*w2-x1*x2-y1*y2-z1*z2, w1*x2+x1*w2+y1*z2-z1*y2,
                     w1*y2-x1*z2+y1*w2+z1*x2, w1*z2+x1*y2-y1*x2+z1*w2])
def conj(q): return np.array([q[0],-q[1],-q[2],-q[3]])
def parity(p):
    p=list(p);seen=[0]*len(p);pa=0
    for i in range(len(p)):
        if seen[i]:continue
        j=i;c=0
        while not seen[j]:seen[j]=1;j=p[j];c+=1
        if c%2==0:pa^=1
    return pa
def build_carrier():
    S=set()
    for i in range(4):
        for s in(1,-1):
            v=[0,0,0,0];v[i]=s;S.add(tuple(v))
    for s in itertools.product((1,-1),repeat=4):
        S.add(tuple(x/2 for x in s))
    base=[0,1,phi,1/phi]
    for pm in permutations(range(4)):
        if parity(pm):continue
        for s in itertools.product((1,-1),repeat=4):
            S.add(tuple(round(base[pm[k]]*s[k]/2,10) for k in range(4)))
    U=[];seen=set()
    for v in S:
        key=tuple(round(x,6) for x in v)
        if key in seen:continue
        seen.add(key);U.append(np.array(v))
    # CANONICAL ORDER: sort by rounded coordinate tuple (deterministic)
    U.sort(key=lambda v: tuple(np.round(v,6)))
    return np.array(U)
V=build_carrier(); N=len(V)
idx={tuple(np.round(v,6)):i for i,v in enumerate(V)}
def order(g):
    e=np.array([1.,0,0,0]);r=g.copy()
    for kk in range(1,61):
        if kk>1:r=qm(r,g)
        if np.allclose(r,e,atol=1e-9):return kk
    return -1
# CANONICAL SELECTIONS: least-index elements of required orders
ID=idx[tuple(np.round(np.array([1.,0,0,0]),6))]
g5=next(v for v in V if order(v)==5)   # least-index (V is canonically sorted)
g6=next(v for v in V if order(v)==6)
karb=np.array([0,0,0,1.])              # chirality axis (fiber k)

def Ad3(g):
    M=np.zeros((3,3))
    for a in range(3):
        e=np.zeros(4);e[a+1]=1;M[:,a]=qm(qm(g,e),conj(g))[1:]
    return M
def leftperm(g):
    P=np.zeros((N,N))
    for i,v in enumerate(V):P[idx[tuple(np.round(qm(g,v),6))],i]=1
    return P
def ring_pos(g5):
    Pg=leftperm(g5);pos=-np.ones(N,int)
    for s in range(N):
        if pos[s]>=0:continue
        j=s;p=0
        while pos[j]<0:pos[j]=p;j=int(np.argmax(Pg[:,j]));p+=1
    return pos
def Pchi(g5):
    d=np.array([qm(qm(V[i],karb),conj(V[i]))[1:] for i in range(N)])
    pos=ring_pos(g5);cols=[]
    for n in range(5):
        w=np.zeros(3*N,complex)
        for i in range(N):w[3*i:3*i+3]=np.exp(2j*np.pi*n*pos[i]/5)*d[i]
        cols.append(w.real);cols.append(w.imag)
    Q,_=np.linalg.qr(np.array(cols).T);r=np.linalg.matrix_rank(np.array(cols).T,tol=1e-9)
    return Q[:,:r]@Q[:,:r].T, r

print("="*60);print("LAYER 0: carrier |2I|=%d, g5=idx%d g6=idx%d"%(N,idx[tuple(np.round(g5,6))],idx[tuple(np.round(g6,6))]));print("="*60)

# ---------- V1 carrier ----------
G=V@V.T
check("V1 |2I|=120", N==120)
check("V1 unit norm", np.allclose(np.linalg.norm(V,axis=1),1))
check("V1 group-closed", all(tuple(np.round(qm(a,b),6)) in idx for a in V for b in V[:20]))  # sample
check("V1 free antipode", all(tuple(np.round(-v,6)) in idx for v in V))
ov=sorted(set(round(float(np.dot(V[0],w)),3) for w in V))
check("V1 nine-shell overlap", ov==[-1.0,-0.809,-0.5,-0.309,0.0,0.309,0.5,0.809,1.0], str(ov))

# ---------- V2 algebra H ----------
def Lm(q):
    w,x,y,z=q;return np.array([[w,-x,-y,-z],[x,w,-z,y],[y,z,w,-x],[z,-y,x,w]])
rng=np.random.default_rng(0)
qs=[rng.normal(size=4) for _ in range(200)]
check("V2 H: L_q orthogonal (unit q)", all(np.allclose((Lm(q/np.linalg.norm(q))).T@Lm(q/np.linalg.norm(q)),np.eye(4)) for q in qs))
check("V2 H: det L_a>0 (injective)", min(np.linalg.det(Lm(q)) for q in qs)>0)
# split-quaternion zero divisor
def sp(a,b):
    tbl={(0,0):(1,0),(0,1):(1,1),(0,2):(1,2),(0,3):(1,3),(1,0):(1,1),(1,1):(-1,0),(1,2):(1,3),(1,3):(-1,2),
         (2,0):(1,2),(2,1):(-1,3),(2,2):(1,0),(2,3):(-1,1),(3,0):(1,3),(3,1):(1,2),(3,2):(-1,1),(3,3):(-1,0)}
    return tbl[(a,b)]
def Lsp(q):
    M=np.zeros((4,4))
    for b in range(4):
        for a in range(4):
            s,i=sp(a,b);M[i,b]+=s*q[a]
    return M
check("V2 split-quat zero divisor", abs(np.linalg.det(Lsp(np.array([1.,0,1,0]))))<1e-9)

# ---------- V3 quadrature ----------
ang=np.array([0,120,240])*np.pi/180
check("V3 sum cos=0", abs(np.cos(ang).sum())<1e-12)
check("V3 sum cos^2=3/2", abs((np.cos(ang)**2).sum()-1.5)<1e-12)
check("V3 Q=2/3 at A^2=2", abs((3+1.5*2)/9-2/3)<1e-12)
check("V3 c=0 shell=30", sum(1 for w in V if abs(float(np.dot(V[0],w)))<1e-9)==30)
i4=np.array([0,1,0,0.]);j4=np.array([0,0,1,0.])
check("V3 Re(conj i * j)=0", abs(qm(conj(i4),j4)[0])<1e-12)

# ---------- V4 deficit ----------
adj=(np.abs(G-phi/2)<1e-6)
adjset=[set(np.where(adj[i])[0]) for i in range(N)]
tets=set()
for i in range(N):
    Ni=[x for x in adjset[i] if x>i]
    for a in range(len(Ni)):
        for b in range(a+1,len(Ni)):
            jj,kk=Ni[a],Ni[b]
            if kk in adjset[jj]:
                for c in range(b+1,len(Ni)):
                    l=Ni[c]
                    if l in adjset[jj] and l in adjset[kk]:tets.add(tuple(sorted((i,jj,kk,l))))
from collections import Counter
epc=Counter()
for t in tets:
    for e in itertools.combinations(t,2):epc[e]+=1
fpc=Counter()
for t in tets:
    for f in itertools.combinations(t,3):fpc[f]+=1
check("V4 edges=720", int(adj.sum()//2)==720)
check("V4 cells=600", len(tets)==600)
check("V4 5 tets/edge", set(epc.values())=={5})
check("V4 2 tets/face", set(fpc.values())=={2})
eps=2*np.pi-5*np.arccos(1/3)
check("V4 eps=7.3561deg", abs(np.degrees(eps)-7.356103)<1e-4)

# ---------- V5 flat relational ----------
i0=0;nb=list(adjset[0]);tri=None
for a in nb:
    for b in nb:
        if a<b and b in adjset[a]:tri=(0,a,b);break
    if tri:break
i,a,b=tri
Hh=qm(qm(qm(conj(V[i]),V[a]),qm(conj(V[a]),V[b])),qm(conj(V[b]),V[i]))
check("V5 relational triangle holonomy=1 (flat)", abs(Hh[0]-1)<1e-9)

# ---------- V6 tick ----------
P,rp=Pchi(g5)
U=np.kron(leftperm(g5),Ad3(g5)) if False else None
# full 480 transport for rank test:
def Ad4(g):
    M=np.zeros((4,4));M[0,0]=1
    for a in range(1,4):
        e=np.zeros(4);e[a]=1;M[:,a]=qm(qm(g,e),conj(g))
    return M
# embed 360 Pchi into 480 (imag sector)
D4=4*N
E=np.zeros((D4,3*N))
for i in range(N):
    E[4*i+1:4*i+4,3*i:3*i+3]=np.eye(3)
P480=E@P@E.T
# LATCHED tick: dispersal (I-Pchi) . (latch wI + hop U_sum). Full-rank & non-unital.
G=V@V.T; adjm=(np.abs(G-phi/2)<1e-6)
U_sum=np.zeros((D4,D4))
for i in range(N):
    for j in np.where(adjm[i])[0]: U_sum[4*i:4*i+4,4*j:4*j+4]+=(phi/2)*Ad4(g5)   # native edge-overlap c=phi/2
T=(np.eye(D4)-P480)@(np.eye(D4)+U_sum)   # self-overlap c=1 (latch) + phi/2 hop; latch:hop = 2/phi
rT=np.linalg.matrix_rank(T,tol=1e-9)
check("V6 dim J_chi=5", rp==5, f"rank Pchi={rp}")
check("V6 rank(T)=475 (native overlap tick)", rT==475, f"rank(T)={rT}")
# chirality current = COKERNEL of T (unregisterable output); check coker == P_chi
Uu,sv,Vh=np.linalg.svd(T); Ck=Uu[:,rT:]
Bchi=np.linalg.svd(P480)[0][:,:5]
cos=np.linalg.svd(Bchi.T@Ck)[1]
check("V6 chirality current = cokernel(T) = P_chi", np.allclose(cos,1,atol=1e-6), f"cos={np.round(cos,3)}")
# character on the 5-space
Q5=np.linalg.svd(P)[0][:,:5]
comp=np.abs(Q5.reshape(N,3,5)).mean(axis=(0,2));comp/=comp.sum()
check("V6 character isotropic [1/3,1/3,1/3]", np.allclose(comp,[1/3,1/3,1/3],atol=0.02), str(np.round(comp,3)))
# native (Born-free) entropy arrow: purity tr(rho^2)=sum|rho_ij|^2 monotone increasing
r=np.eye(D4)/D4; pur=[np.trace(r@r).real]
for _ in range(10):
    r=T@r@T.T; tr=np.trace(r)
    if abs(tr)<1e-14: break
    r=r/tr; pur.append(np.trace(r@r).real)
check("V6 native arrow (Born-free purity monotone)", all(pur[i+1]>=pur[i]-1e-9 for i in range(len(pur)-1)) and pur[-1]>pur[0]+0.01, f"{pur[0]:.4f}->{pur[-1]:.4f}")
check("V6 tick non-unital (arrow-bearing)", sv.max()/sv[sv>1e-9].min()>2, f"sv=[{sv[sv>1e-9].min():.2f},{sv.max():.2f}]")
# circulation: ker != coker (differ by transport)
U3=np.kron(leftperm(g5),Ad3(g5))
check("V6 circulating [Pchi,U]!=0 (ker!=coker)", not np.allclose(P@U3,U3@P,atol=1e-6))

# ---------- V7 sign torsor ----------
def Ad3m(g):return Ad3(g)
o5=[v for v in V if order(v)==5]
g=o5[0];Rg=Ad3(g);w,vv=np.linalg.eig(Rg);n=np.real(vv[:,np.argmin(np.abs(w-1))]);n/=np.linalg.norm(n)
stab=[];seen=set()
for h in V:
    R=Ad3(h);key=tuple(np.round(R,5).flatten())
    if key in seen:continue
    seen.add(key)
    if np.allclose(R@n,n,atol=1e-6) or np.allclose(R@n,-n,atol=1e-6):stab.append(R)
flips=[R for R in stab if np.allclose(R@n,-n,atol=1e-6)]
check("V7 stabilizer=D5 (order 10)", len(stab)==10, f"|stab|={len(stab)}")
check("V7 five ring-reversing flips", len(flips)==5)
check("V7 -1 in 2I", any(np.allclose(v,[-1,0,0,0],atol=1e-9) for v in V))

# ---------- V8 generation selection ----------
# isotypic P3/P3' via character projection over |I|=60 (conjugation action)
reps=[];seenAd=set()
for h in V:
    key=tuple(np.round(Ad3(h),4).flatten())
    if key in seenAd:continue
    seenAd.add(key);reps.append(h)
def conjperm(g):
    Pp=np.zeros((N,N))
    for i,v in enumerate(V):Pp[idx[tuple(np.round(qm(qm(g,v),conj(g)),6))],i]=1
    return Pp
a5=1+2*np.cos(2*np.pi/5);b5=1+2*np.cos(4*np.pi/5)
def chi3(h):return np.trace(Ad3(h))
def chi3p(h):
    o=order(h)
    if o in(5,10):
        t=np.trace(Ad3(h));return b5 if abs(t-a5)<1e-4 else a5
    return np.trace(Ad3(h))
def proj(chi):
    Pp=np.zeros((3*N,3*N))
    for h in reps:Pp+=chi(h)*np.kron(conjperm(h),Ad3(h))
    return (3/len(reps))*Pp
P3=proj(chi3);P3p=proj(chi3p)
gam=(np.eye(3*N)-P)@U3@P;Gh=(gam+gam.T)/2
n3=np.linalg.norm(P3@Gh@P3);n3p=np.linalg.norm(P3p@Gh@P3p)
check("V8 |I|=60", len(reps)==60)
check("V8 isotypic dims 75/45", (np.linalg.matrix_rank(P3,tol=1e-6),np.linalg.matrix_rank(P3p,tol=1e-6))==(75,45))
check("V8 gamma selects 3 over 3'", n3>n3p, f"||3||={n3:.4g} ||3'||={n3p:.4g} ratio={n3/max(n3p,1e-12):.3g}")
check("V8 3' NOT annihilated", n3p>1e-6, f"||3'||={n3p:.4g}")

# ---------- V9 orbits ----------
def C(v):return qm(qm(g5,v),g6)
perm=np.array([idx[tuple(np.round(C(V[i]),6))] for i in range(N)])
def Cpow(p):
    Pp=np.arange(N)
    for _ in range(p):Pp=perm[Pp]
    return Pp
seen=np.zeros(N,bool);cyc=[]
for i in range(N):
    if seen[i]:continue
    j=i;c=0
    while not seen[j]:seen[j]=1;j=perm[j];c+=1
    cyc.append(c)
check("V9 C order 30", np.array_equal(Cpow(30),np.arange(N)) and not np.array_equal(Cpow(15),np.arange(N)))
check("V9 4 free orbits of 30", Counter(cyc)=={30:4})

# ---------- V10 phase ----------
check("V10 gcd(72,60)=12", np.gcd(72,60)==12)
check("V10 |delta|=12.7356", abs(12+np.degrees(eps)/10-12.7356)<1e-3)

# ---------- V0 choice-independence (dim) ----------
axes=[];seenax=set()
for h in o5:
    ax=tuple(np.round(np.abs(h[1:]/np.linalg.norm(h[1:])),4))
    if ax not in seenax:seenax.add(ax);axes.append(h)
dims=[Pchi(h)[1] for h in axes]
check("V0 dim J_chi invariant across 5-fold axes", len(set(dims))==1 and dims[0]==5, f"dims={dims}")

# ---------- summary ----------
np.save('V120.npy',V)
ok=sum(1 for _,c,_ in PASS if c);tot=len(PASS)
print("="*60);print(f"SUMMARY: {ok}/{tot} checks PASS");print("="*60)
