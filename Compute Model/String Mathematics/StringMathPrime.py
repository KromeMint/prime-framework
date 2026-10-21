"""
PRIME STRING MATH  —  reference implementation
================================================
Foundation layer for a base-independent relational mathematics.

Layers (bottom to top):
  P            : the Prime String — the atomic alphabet. len(P) IS the base.
  register     : a value encoded as indices into P, built LEAST-SIGNIFICANT-FIRST
                 (right-to-left, math-native). Display inverts only at the end.
  base string  : the ordered sequence of registers 0..N.
  substrings   : the finite-difference / relationship lineage — the MATH.
  comparative  : the [sign | magnitude] split — sign kept on its own axis.
  quaternion   : per-position registration q = W + dW i + d2W j + d3W k (the ace layer).

Everything above the register level operates on VALUES, so it is base-independent:
run it on any base_x register and the relational result is the same object.
"""
import math

# ----------------------------------------------------------------------
# LAYER 0 — the Prime String (alphabet). len(P) is the base.
# ----------------------------------------------------------------------
P_BINARY  = [0, 1]
P_TERNARY = [0, 1, 2]
P_DECIMAL = list(range(10))


# ----------------------------------------------------------------------
# LAYER 1 — encode / decode.  Built right-to-left; invert only for display.
# ----------------------------------------------------------------------
def int_to_register(num, P, width=None):
    """Value -> register of indices into P, LEAST-SIGNIFICANT-FIRST (right-to-left).
       No inversion here: the math runs on this native order."""
    if not isinstance(num, int) or num < 0:
        raise ValueError("num must be a non-negative integer")
    base = len(P)
    if base < 2:
        raise ValueError("P must have >= 2 symbols")
    idx = []
    t = num
    while t > 0:
        idx.append(t % base)
        t //= base
    if not idx:
        idx = [0]
    if width is not None:
        while len(idx) < width:
            idx.append(0)          # pad high-order zeros (still right-to-left)
    return idx                     # position i carries weight base**i


def register_to_int(register, P):
    """Register (right-to-left indices into P) -> integer value. The exact inverse."""
    base = len(P)
    val = 0
    for i, digit in enumerate(register):
        val += digit * (base ** i)
    return val


def register_display(register, P, symbols=None):
    """Human-readable form: invert to most-significant-first and map through P/symbols."""
    if symbols is None:
        symbols = [str(s) for s in P]
    return "".join(symbols[i] for i in reversed(register))


def width_needed(max_number, P):
    """How many P-digits to represent 0..max_number. Division-counted (bulletproof, no log)."""
    base = len(P)
    if max_number <= 0:
        return 1
    w, t = 0, max_number
    while t > 0:
        t //= base; w += 1
    return w


def base_string(max_number, P):
    """Every value 0..max_number as a fixed-width register over P (right-to-left)."""
    w = width_needed(max_number, P)
    return [int_to_register(x, P, width=w) for x in range(max_number + 1)]


# ----------------------------------------------------------------------
# LAYER 2 — the substring lineage (the finite-difference MATH).
# Operates on any list of VALUES -> base-independent.
# ----------------------------------------------------------------------
def substring(seq):
    """One level down: KS_n = (K-1)S_{n+1} - (K-1)S_n   (signed difference)."""
    return [seq[i + 1] - seq[i] for i in range(len(seq) - 1)]


def substring_abs(seq):
    """Absolute-difference form: KS_n = |(K-1)S_{n+1} - (K-1)S_n|."""
    return [abs(seq[i + 1] - seq[i]) for i in range(len(seq) - 1)]


def lineage(seq, levels=None, absolute=False):
    """Full descent: returns [0S, 1S, 2S, ...]. Stops at length 1 or `levels`."""
    step = substring_abs if absolute else substring
    out = [list(seq)]
    cur = list(seq)
    depth = 0
    while len(cur) > 1 and (levels is None or depth < levels):
        cur = step(cur)
        out.append(cur)
        depth += 1
    return out


def reconstruct(lineage_levels):
    """Invert the (signed) lineage: rebuild 0S from the difference-orders + boundaries.
       Uses the leftmost value of each level as the boundary (integration constant)."""
    # start from the deepest level, integrate upward
    cur = list(lineage_levels[-1])
    for L in range(len(lineage_levels) - 2, -1, -1):
        parent_first = lineage_levels[L][0]
        rebuilt = [parent_first]
        for d in cur:
            rebuilt.append(rebuilt[-1] + d)
        cur = rebuilt
    return cur


# ----------------------------------------------------------------------
# LAYER 3 — the Comparative Split: [sign | magnitude], sign on its own axis.
# ----------------------------------------------------------------------
def comparative_split(seq):
    """Each step -> (sign, magnitude). sign in {-1,0,+1}; magnitude = |difference|."""
    out = []
    for i in range(len(seq) - 1):
        d = seq[i + 1] - seq[i]
        out.append((0 if d == 0 else (1 if d > 0 else -1), abs(d)))
    return out


def sign_channel(split):
    """Just the sign axis of a comparative split — a bit/trit stream."""
    return [s for s, _ in split]


def magnitude_channel(split):
    """Just the magnitude axis."""
    return [m for _, m in split]


# ----------------------------------------------------------------------
# LAYER 4 — quaternion registration (the ace layer).
# q_n = W_n + (dW)_n i + (d2W)_n j + (d3W)_n k
# ----------------------------------------------------------------------
def quaternion_registration(W):
    """Encode a value-string W as quaternions carrying its first three difference-orders.
       Returns list of (a,b,c,d) = (W, dW, d2W, d3W), truncated to the common length."""
    d1 = substring(W)
    d2 = substring(d1)
    d3 = substring(d2)
    n = len(d3)                       # common length after three differences
    return [(W[i], d1[i], d2[i], d3[i]) for i in range(n)]


def quaternion_norm(q):
    """N(q) = a^2 + b^2 + c^2 + d^2 — the candidate conserved quantity (OPEN)."""
    a, b, c, d = q
    return a * a + b * b + c * c + d * d


# ----------------------------------------------------------------------
# DEMO / SELF-TEST
# ----------------------------------------------------------------------
def _demo():
    print("=== base-independence: same value, three bases, same lineage relation ===")
    val_seq = [0, 1, 4, 9, 16, 25, 36, 49]   # the squares
    print("value string (squares):", val_seq)
    print("  1S:", substring(val_seq))
    print("  2S:", substring(substring(val_seq)), " <- constant 2 = 2! (the square's signature)")
    print()

    print("=== encode 45 right-to-left, three bases, round-trip ===")
    for name, P in [("binary", P_BINARY), ("ternary", P_TERNARY), ("decimal", P_DECIMAL)]:
        reg = int_to_register(45, P)
        back = register_to_int(reg, P)
        disp = register_display(reg, P)
        print(f"  {name:8s}: reg(R->L) {reg}  display '{disp}'  round-trip {back}  ok={back==45}")
    print()

    print("=== the lineage reconstructs losslessly (signed) ===")
    seq = [3, 1, 4, 1, 5, 9, 2, 6]
    lin = lineage(seq)
    rebuilt = reconstruct(lin)
    print(f"  original:  {seq}")
    print(f"  rebuilt:   {rebuilt}   lossless={rebuilt==seq}")
    print()

    print("=== comparative split keeps sign on its own axis ===")
    seq = [4, 1, 7, 7, 2]
    split = comparative_split(seq)
    print(f"  seq {seq}")
    print(f"  split      {split}")
    print(f"  sign axis  {sign_channel(split)}")
    print(f"  mag axis   {magnitude_channel(split)}")
    print()

    print("=== quaternion registration (the ace layer) + norm ===")
    W = [0, 1, 8, 27, 64, 125, 216]      # cubes
    qs = quaternion_registration(W)
    for q in qs:
        print(f"  q = {q}   N(q) = {quaternion_norm(q)}")
    print("  (d3 is constant 6 = 3! — the cube's signature sits in the k-channel)")


if __name__ == "__main__":
    _demo()