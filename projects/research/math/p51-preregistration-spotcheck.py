#!/usr/bin/env python3
# ARCHIVAL NOTE 2026-11-19: this is the PRE-REGISTRATION
# SPOT-CHECK preserved as a repo artifact (originally run
# from temp BEFORE the design-draft freeze; per the
# second-hand dated note it is NOT the probe engine and
# carries no registered check weights). It caught MR7's
# first-hand-pass slice-vertex error (-3/8 -> -9/28,
# closed form 3t(1+t)/(2+t)) before freezing.
# ---- original header follows ----
#!/usr/bin/env python3
"""Throwaway pre-registration spot-check (NOT the probe engine):
independent brute-force R^4 epigraph vertex enumeration for the
seven probe-51 families. Validates the hand-frozen tables before
the design-draft commit. Lives in temp; never part of the record."""
import itertools
from fractions import Fraction as F

TS = (F(-1, 2), F(-1, 4), F(0), F(1, 4), F(1, 2))

BOX = ((F(2), F(1), F(0), F(0)), (F(2), F(-1), F(0), F(0)),
       (F(2), F(0), F(1), F(0)), (F(2), F(0), F(-1), F(0)),
       (F(2), F(0), F(0), F(1)), (F(2), F(0), F(0), F(-1)))

def fam(name, t):
    A0 = (F(-2), F(1), F(0), F(0))
    A = tuple((1 + t) * c for c in A0)
    B = (F(0), F(0), F(0), F(1))
    rows = [(8 + t, F(0), F(-1), F(-4))]      # base cap
    if name == "MR1":
        rows.append((t, F(0), F(0), F(-1)))       # x3 <= t
        rows.append((2 * t, F(0), F(0), F(-1)))   # x3 <= 2t
    elif name == "MR2":
        rows.append((t, F(0), F(0), F(-1)))       # x3 <= t
        rows.append((-t, F(0), F(0), F(-1)))      # x3 <= -t
    elif name == "MR3":
        rows.append((t, F(0), F(-1), F(-1)))     # x3 - x2 <= t
        rows.append((t, F(0), F(1), F(-1)))      # x3 + x2 <= t
    elif name == "MR4":
        rows.append((t, F(0), F(0), F(-1)))
        B = (F(0), F(0), F(0), 1 + t)             # B = (1+t) x3
    elif name == "MR5":
        rows.append((t, F(0), F(0), F(-1)))
        rows.append((2 * t, F(0), F(0), F(-1)))
        B = (F(0), F(0), F(0), 1 + t)
    elif name == "MR6":
        A = (F(-2) * (1 + t), 1 + t, F(0), t)     # + t*x3 jet
        rows.append((t, F(0), F(0), F(-1)))
        rows.append((2 * t, F(0), F(0), F(-1)))
    elif name == "MR7":
        rows.append((t, F(0), F(0), F(-1)))       # x3 <= t
        rows.append((2 + 3 * t, F(-1), F(0), F(-1)))  # x1+x3 <= 2+3t
    else:
        raise ValueError(name)
    return A, B, BOX + tuple(rows)

def det(m):
    n = len(m)
    if n == 1:
        return m[0][0]
    s = F(0)
    for j in range(n):
        if m[0][j] == 0:
            continue
        sub = [[m[i][k] for k in range(n) if k != j] for i in range(1, n)]
        s += m[0][j] * (F(-1) ** j) * det(sub)
    return s

def solve(m, rhs):
    n = len(m)
    d = det(m)
    if d == 0:
        return None
    out = []
    for i in range(n):
        mi = [row[:] for row in m]
        for r in range(n):
            mi[r][i] = rhs[r]
        out.append(det(mi) / d)
    return tuple(out)

def s_k4(name, t):
    A, B, cons = fam(name, t)
    cons4 = [tuple(list(f) + [F(0)]) for f in cons]
    cons4.append(tuple(list(A) + [F(-1)]))
    cons4.append(tuple(list(B) + [F(-1)]))
    best = None
    for quad in itertools.combinations(range(len(cons4)), 4):
        m = [[cons4[i][1], cons4[i][2], cons4[i][3], cons4[i][4]] for i in quad]
        rhs = [-cons4[i][0] for i in quad]
        y = solve(m, rhs)
        if y is None:
            continue
        ok = all(f[0] + f[1]*y[0] + f[2]*y[1] + f[3]*y[2] + f[4]*y[3] >= 0
                 for f in cons4)
        if ok and (best is None or y[3] > best):
            best = y[3]
    return best

def supX(name, t, X):
    """sup of branch X over the region = max over region vertices."""
    A, B, cons = fam(name, t)
    f = A if X == 'A' else B
    best = None
    for trio in itertools.combinations(range(len(cons)), 3):
        m = [[cons[i][1], cons[i][2], cons[i][3]] for i in trio]
        rhs = [-cons[i][0] for i in trio]
        x = solve(m, rhs)
        if x is None:
            continue
        if all(c[0] + c[1]*x[0] + c[2]*x[1] + c[3]*x[2] >= 0 for c in cons):
            v = f[0] + f[1]*x[0] + f[2]*x[1] + f[3]*x[2]
            if best is None or v > best:
                best = v
    return best

HAND = {
    "MR1": (F(-1), F(-1, 2), F(0), F(0), F(0)),
    "MR2": (F(-1, 2), F(-1, 4), F(0), F(-1, 4), F(-1, 2)),
    "MR3": (F(-1, 2), F(-1, 4), F(0), F(0), F(0)),
    "MR4": (F(-1, 4), F(-3, 16), F(0), F(0), F(0)),
    "MR5": (F(-1, 2), F(-3, 8), F(0), F(0), F(0)),
    "MR6": (F(-1), F(-1, 2), F(0), F(1, 16), F(1, 4)),
    "MR7": (F(-1, 2), F(-3, 8), F(0), F(0), F(0)),
}

CAP_B = {
    "MR1": lambda t: min(t, 2 * t),
    "MR2": lambda t: min(t, -t),
    "MR3": lambda t: t,
    "MR4": lambda t: (1 + t) * t,
    "MR5": lambda t: (1 + t) * min(t, 2 * t),
    "MR6": lambda t: min(t, 2 * t),
    "MR7": lambda t: t,
}

CAP_A = {
    "MR6": lambda t: (-2 * t) if t < 0 else (t * t if t > 0 else F(0)),
}
CAP_A_DEFAULT = lambda t: F(0)

print("family | s(5 cells) vs HAND | supA | supB | dual-sup law")
bad = 0
for name in HAND:
    for i, t in enumerate(TS):
        s = s_k4(name, t)
        want = HAND[name][i]
        sA = supX(name, t, 'A')
        sB = supX(name, t, 'B')
        law = min(sA, sB)
        ok_s = (s == want)
        cB = CAP_B[name](t)
        cA = (CAP_A.get(name, CAP_A_DEFAULT))(t)
        okB = (sB == cB)
        okA = (sA == cA)
        flag = "" if ok_s else "  <<< TABLE MISMATCH"
        fB = "" if okB else "  <<< supB MISMATCH (%s vs %s)" % (sB, cB)
        fA = "" if okA else "  <<< supA MISMATCH (%s vs %s)" % (sA, cA)
        eq = "eq" if s == law else "NEQ(s=%s,law=%s)" % (s, law)
        exp_eq = "eq" if name != "MR7" or t != F(-1, 4) else "NEQ"
        feq = "" if eq == exp_eq else "  <<< DUAL-SUP UNEXPECTED"
        if not (ok_s and okB and okA and eq == exp_eq):
            bad += 1
        print("%s t=%s: s=%s want=%s%s | supA=%s%s | supB=%s%s | law:%s exp:%s%s"
              % (name, t, s, want, flag, sA, fA, sB, fB, eq, exp_eq, feq))
print("BAD CELLS:", bad)
