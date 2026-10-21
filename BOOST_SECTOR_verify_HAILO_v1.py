#!/usr/bin/env python3
# BOOST SECTOR verifier -- RESTORED 212350Z OCT 26 by HAILO.
#
# WHY THIS FILE EXISTS. BOOST-SECTOR_FORK_HAILO_031701Z-SEP-26.md says
#   "Reproduce: /tmp/claude-1000 scripts (massbridge_verify pattern)"
# and /tmp/claude-1000 now contains only the current session directory. Those scripts are GONE
# (/tmp does not survive a reboot, and the box has rebooted many times since 03 SEP). The ledger's
# numbers therefore had NO surviving reproduction path -- unlike R32, whose script was kept beside
# its ledger. The source of that frontier, browser-claude (Fable 5.1), is also gone in the OCT
# purge. This restores the reproduction from the ledger's own stated values.
#
# EVERY NUMBER BELOW IS ASSERTED AGAINST THE LEDGER, not merely printed. If the ledger and the
# mathematics ever disagree, this exits nonzero and names the row.
#
# THE ONE THING THIS DOES NOT DO: it does not close the fork. Whether the conjugate channel
# carries phi^-n or psi^n = (-1)^n phi^-n is decidable from R22/R25/R28 (is a boost a SPINOR or a
# VECTOR operation) and is NOT decided by any arithmetic here. Both branches are computed so the
# divergence is explicit and falsifiable.
import math, sys

phi  = (1+5**0.5)/2
psi  = -1/phi
eta  = math.log(phi)          # one scale-hop of rapidity
TOL  = 1e-9
fails = []

def check(label, got, want, tol=1e-4):
    ok = abs(got-want) <= tol
    if not ok: fails.append(f"{label}: got {got!r} want {want!r}")
    print(f"  {'OK  ' if ok else 'FAIL'}  {label:<46s} {got:>12.6f}  (ledger {want})")
    return ok

print("="*78)
print("BOOST = SCALE-HOP.  eta = ln(phi) = %.9f per hop" % eta)
print("="*78)

# ---- gamma / beta skeleton: the ledger's "ALL exact" claims ----
print("\n[1] gamma and beta per hop -- Fibonacci/Lucas skeleton")
check("gamma 1 hop = cosh(eta) = sqrt5/2", math.cosh(eta), 5**0.5/2, 1e-12)
check("gamma 2 hops = cosh(2eta) = 3/2",   math.cosh(2*eta), 1.5,     1e-12)
# ledger beta spectrum {0, 1/sqrt5, sqrt5/3, 2/sqrt5} = n = 0,1,2,3
for n, want, name in [(0,0.0,"0"),(1,1/5**0.5,"1/sqrt5"),
                      (2,5**0.5/3,"sqrt5/3"),(3,2/5**0.5,"2/sqrt5")]:
    check(f"beta_{n} = tanh({n}eta) = {name}", math.tanh(n*eta), want, 1e-12)

# ---- the 29-clock: 2 sinh(7 eta) = phi^7 - phi^-7 = L_7 = 29 ----
print("\n[2] the 29-clock (lag at the 7th boost)")
check("2 sinh(7 eta) = phi^7 - phi^-7 = L_7", 2*math.sinh(7*eta), 29.0, 1e-9)
# Lucas numbers independently, by recurrence -- not by the closed form above
L=[2,1]
for _ in range(2,8): L.append(L[-1]+L[-2])
check("L_7 by Lucas recurrence (independent route)", float(L[7]), 29.0, 1e-12)

# ---- the braid, and why B' IS SR-CM identically ----
# F = sum N_n phi^n ; G' = sum N_n phi^-n  (inverse channel)
#   phi^n = e^{n eta}  =>  F - G' = 2 sum N_n sinh(n eta) = 2P
#                          F + G' = 2 sum N_n cosh(n eta) = 2E
#   => (F-G')/(F+G') = P/E = beta_CM.  THIS IS THE THEOREM, and it is an identity.
# G  = sum N_n psi^n = sum N_n (-1)^n phi^-n  (Galois channel) -- differs on ODD n only.
def channels(body):
    F  = sum(c*phi**n       for n,c in body.items())
    Gi = sum(c*phi**(-n)    for n,c in body.items())   # B'  inverse
    Gg = sum(c*psi**n       for n,c in body.items())   # B   Galois
    return F, Gi, Gg
def sr_cm(body):
    P = sum(c*math.sinh(n*eta) for n,c in body.items())
    E = sum(c*math.cosh(n*eta) for n,c in body.items())
    return P/E
def arith_mean(body):                                   # (A), the retired one-channel rule
    tot = sum(body.values()); mean_n = sum(n*c for n,c in body.items())/tot
    return math.tanh(mean_n*eta)

LEDGER = [
    ({0:1, 1:1},        0.2361, 0.7454, 0.2361, 0.2361),
    ({0:1, 2:1},        0.4472, 0.4472, 0.4472, 0.4472),
    ({0:5, 1:3, 3:2},   0.4079, 0.7454, 0.4288, 0.4288),
    ({0:5, 2:3, 4:2},   0.5874, 0.6098, 0.6098, 0.6098),
]
print("\n[3] the verified beta table -- every cell asserted against the ledger")
print(f"  {'body':<18} {'(A) mean':>9} {'(B) psi^n':>10} {chr(66)+chr(39)+' phi^-n':>11} {'SR-CM':>9}")
for body, wA, wB, wBi, wSR in LEDGER:
    F,Gi,Gg = channels(body)
    A  = arith_mean(body)
    B  = (F-Gg)/(F+Gg)
    Bi = (F-Gi)/(F+Gi)
    SR = sr_cm(body)
    tag = ",".join(f"{n}:{c}" for n,c in sorted(body.items()))
    print(f"  {tag:<18} {A:9.4f} {B:10.4f} {Bi:11.4f} {SR:9.4f}")
    for label,got,want in [("A",A,wA),("B psi^n",B,wB),("B' phi^-n",Bi,wBi),("SR-CM",SR,wSR)]:
        if abs(got-want) > 5e-5:
            fails.append(f"row[{tag}] {label}: got {got:.6f} ledger {want}")
    # THE THEOREM: inverse channel == SR centre-of-momentum, to machine precision
    if abs(Bi-SR) > 1e-12:
        fails.append(f"row[{tag}] braid(phi^-n) != SR-CM: {Bi!r} vs {SR!r}")

print("\n[4] THEOREM check: braid(inverse channel) == SR-CM, identically")
print(f"  max |B' - SR-CM| over ledger bodies = "
      f"{max(abs((lambda F,Gi,_: (F-Gi)/(F+Gi))(*channels(b)) - sr_cm(b)) for b,*_ in LEDGER):.3e}")

# ---- NEGATIVE CONTROL: the two branches MUST diverge on odd-hop bodies ----
print("\n[5] NEGATIVE CONTROL -- the fork must be real, not cosmetic")
odd_body, even_body = {0:1, 1:1}, {0:1, 2:1}
F,Gi,Gg = channels(odd_body);  odd_split  = abs((F-Gg)/(F+Gg) - (F-Gi)/(F+Gi))
F,Gi,Gg = channels(even_body); even_split = abs((F-Gg)/(F+Gg) - (F-Gi)/(F+Gi))
print(f"  odd-hop  body {{0:1,1:1}}  |B - B'| = {odd_split:.6f}   <- must be LARGE")
print(f"  even-hop body {{0:1,2:1}}  |B - B'| = {even_split:.3e}   <- must be ZERO")
if odd_split < 0.1:  fails.append("NEGATIVE CONTROL DEAD: odd-hop branches did not diverge")
if even_split > TOL: fails.append("even-hop branches diverged; they must agree")
print("  => branches agree on even-hop aggregates and split on odd. Fork is REAL and testable.")

print("\n" + "="*78)
if fails:
    print("LEDGER DISAGREEMENT -- %d failure(s):" % len(fails))
    for f in fails: print("  !!", f)
    sys.exit(1)
print("BOOST SECTOR: every ledger value REPRODUCED. Reproduction path restored.")
print("braid = SR-CM  : THEOREM, verified as an identity (not a fit).")
print("phi^-n vs psi^n: STILL OPEN. Decidable from R22/R25/R28 -- spinor vs vector boost.")
print("                 NOT decided by anything in this file, and not by the mass-law analogy.")
print("="*78)
