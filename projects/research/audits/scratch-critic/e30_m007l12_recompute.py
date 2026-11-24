"""E30 independent recompute: M007 §6.7 (λ12) multi-parameter (β) laws.

Exact arithmetic only (fractions.Fraction). No repo probe modules imported.
Exact LP: 3-D vertex enumeration over (x1, x2, v) with constraint rows a·x <= b.
"""
from fractions import Fraction as F
from itertools import combinations

BOX = F(2)


# ---------- exact linear algebra ----------

def solve3(rows, rhs):
    """Solve a 3x3 system exactly; return None if singular."""
    M = [[rows[i][j] for j in range(3)] + [rhs[i]] for i in range(3)]
    for c in range(3):
        piv = None
        for r in range(c, 3):
            if M[r][c] != 0:
                piv = r
                break
        if piv is None:
            return None
        M[c], M[piv] = M[piv], M[c]
        pr = M[c][c]
        M[c] = [x / pr for x in M[c]]
        for r in range(3):
            if r != c and M[r][c] != 0:
                f = M[r][c]
                M[r] = [M[r][j] - f * M[c][j] for j in range(4)]
    return (M[0][3], M[1][3], M[2][3])


def lp_max(obj, cons):
    """Exact max of obj·y over {a·y <= b for (a,b) in cons}, by vertex
    enumeration. cons rows are 3-tuples (coefs) + rhs. Assumes the max is
    attained at a vertex (v is bounded above here). Returns max or None."""
    best = None
    n = len(cons)
    for idxs in combinations(range(n), 3):
        rows = [cons[i][0] for i in idxs]
        rhs = [cons[i][1] for i in idxs]
        y = solve3(rows, rhs)
        if y is None:
            continue
        if all(sum(cons[i][0][j] * y[j] for j in range(3)) <= cons[i][1]
               for i in range(n)):
            val = sum(obj[j] * y[j] for j in range(3))
            if best is None or val > best:
                best = val
    return best


# ---------- shared constraint builders ----------

def box_rows():
    """x1,x2 in [-2,2] as rows in (x1,x2,v)."""
    return [((F(1), F(0), F(0)), BOX),
            ((F(-1), F(0), F(0)), BOX),
            ((F(0), F(1), F(0)), BOX),
            ((F(0), F(-1), F(0)), BOX)]


def max_min_lp(forms, extra_rows):
    """max v s.t. v <= f(x) for each affine form f (coefs (a1,a2,c) meaning
    a1*x1+a2*x2+c), plus extra region rows."""
    cons = []
    for (a1, a2, c) in forms:
        # a1*x1 + a2*x2 + c - v >= 0  ->  (-a1, -a2, 1)·(x1,x2,v) <= c
        cons.append(((F(0) - a1, F(0) - a2, F(1)), c))
    cons += extra_rows
    return lp_max((F(0), F(0), F(1)), cons)


# ---------- STEP 1: Z'' root s = min(t1^2, t2^2) on the 5x5 grid ----------

def zpp_root_s(t1, t2):
    """max over {x2>=t1, x1>=t2} ∩ box of min(-A, -B);
    -A = t1 - (1-t1)x2, -B = t2 - (1-t2)x1."""
    forms = [(F(0), t1 - F(1), t1),          # -A
             (t2 - F(1), F(0), t2)]          # -B
    extra = [((F(0), F(-1), F(0)), F(0) - t1),   # x2 >= t1
             ((F(-1), F(0), F(0)), F(0) - t2)]   # x1 >= t2
    return max_min_lp(forms, extra + box_rows())


# ---------- STEP 2: Z'' branch_A margin on the slice {A=0} ----------
# slice: x2 = t1/(1-t1) fixed; x1 in [t2, t2/(1-t2)].
# entries (affine in x1), with value-based vacuity drop:
#   P  = -B      = t2 - (1-t2)*x1            (grad -(1-t2) != 0, kept)
#   G  = x1 - t2                              (grad 1, kept)
#   F  = x2 - t1 = t1^2/(1-t1)  constant; dropped iff == 0 (t1 = 0)
#   box slacks: 2-x1, x1+2 (kept); 2-x2, x2+2 constant, dropped iff 0

def zpp_branchA_margin(t1, t2):
    x2c = t1 / (F(1) - t1)
    lo, hi = t2, t2 / (F(1) - t2)
    entries = []          # (name, slope, const)
    entries.append(("P(-B)", t2 - F(1), t2))
    entries.append(("G(x1-t2)", F(1), F(0) - t2))
    fval = x2c - t1
    entries.append(("F(x2-t1)", F(0), fval))
    entries.append(("box 2-x1", F(-1), BOX))
    entries.append(("box x1+2", F(1), BOX))
    entries.append(("box 2-x2", F(0), BOX - x2c))
    entries.append(("box x2+2", F(0), x2c + BOX))
    kept = [e for e in entries if e[1] != 0 or e[2] != 0]
    dropped = [e[0] for e in entries if e[1] == 0 and e[2] == 0]

    def val(e, x):
        return e[1] * x + e[2]

    def minat(x):
        return min(val(e, x) for e in kept)

    cands = [lo, hi]
    for e1, e2 in combinations(kept, 2):
        d = e1[1] - e2[1]
        if d != 0:
            x = (e2[2] - e1[2]) / d
            if lo <= x <= hi:
                cands.append(x)
    m = max(minat(x) for x in cands)
    return m, dropped


def zpp_branchA_registered(t1, t2):
    tent = t2 * t2 / (F(2) - t2)
    if t1 == 0:
        return tent
    return min(tent, t1 * t1 / (F(1) - t1))


# ---------- STEP 3: Z'' apex child (k=0) margin ----------

def zpp_apex_child_margin(t1, t2):
    ax, ay = t2 / (F(1) - t2), t1 / (F(1) - t1)
    entries = [("F(x2-t1)", ay - t1), ("G(x1-t2)", ax - t2),
               ("box 2-x1", BOX - ax), ("box x1+2", ax + BOX),
               ("box 2-x2", BOX - ay), ("box x2+2", ay + BOX)]
    kept = [e for e in entries if e[1] != 0]
    dropped = [e[0] for e in entries if e[1] == 0]
    if not kept:
        return None, dropped
    return min(e[1] for e in kept), dropped


def zpp_child_registered(t1, t2):
    f = t1 * t1 / (F(1) - t1)
    g = t2 * t2 / (F(1) - t2)
    if t1 == 0 and t2 == 0:
        return F(2)
    if t1 == 0:
        return g
    if t2 == 0:
        return f
    return min(f, g)


# ---------- STEP 4: T2 (box only), s = t1 - t2 ----------

def t2_svalue(t1, t2):
    s = t1 - t2
    eA = (F(1) + s, F(0) - (F(1) + s), F(-2) - 4 * s)
    eB = (F(-1), F(-1), F(-2) + 2 * s)
    return max_min_lp([eA, eB], box_rows())


def t2_registered(t1, t2):
    s = t1 - t2
    return 2 * s * s / (F(2) + s)


# ---------- STEP 5: T3 (box only) ----------

def t3_svalue(t1, t2):
    eA = (F(1) + t1, F(0) - (F(1) + t1), F(-2) - 4 * t1 + 2 * t2)
    eB = (F(-1), F(-1), F(-2) + 2 * t1 - 2 * t2)
    return max_min_lp([eA, eB], box_rows())


def t3_registered(t1, t2):
    return 2 * t1 * (t1 - t2) / (F(2) + t1)


# ---------- run ----------

G5 = [F(-1, 2), F(-1, 4), F(0), F(1, 4), F(1, 2)]
SIX = [(F(0), F(0)), (F(1, 4), F(0)), (F(0), F(1, 4)),
       (F(1, 4), F(1, 4)), (F(-1, 2), F(1, 2)), (F(1, 2), F(-1, 2))]
T2_PTS = [(F(1, 2), F(0)), (F(1, 4), F(-1, 4)),
          (F(1, 4), F(1, 4)), (F(0), F(-1, 4))]
T3_PTS = [(F(1, 4), F(-1, 4)), (F(1, 4), F(1, 2)),
          (F(1, 4), F(1, 4)), (F(-1, 2), F(-1, 4))]

results = []       # (item, computed, registered, ok)
notes = []

# Step 1
for t1 in G5:
    for t2 in G5:
        c = zpp_root_s(t1, t2)
        r = min(t1 * t1, t2 * t2)
        results.append((f"1:Z\"-root s({t1},{t2})", c, r, c == r))

# Step 2
for (t1, t2) in SIX:
    c, dropped = zpp_branchA_margin(t1, t2)
    r = zpp_branchA_registered(t1, t2)
    results.append((f"2:Z\"-branchA({t1},{t2}) dropped={dropped}",
                    c, r, c == r))

# Step 3
for (t1, t2) in SIX:
    c, dropped = zpp_apex_child_margin(t1, t2)
    r = zpp_child_registered(t1, t2)
    results.append((f"3:Z\"-apexchild({t1},{t2}) dropped={dropped}",
                    c, r, c == r))

# Step 4
for (t1, t2) in T2_PTS:
    c = t2_svalue(t1, t2)
    r = t2_registered(t1, t2)
    results.append((f"4:T2({t1},{t2}) s={t1 - t2}", c, r, c == r))

# Step 5
for (t1, t2) in T3_PTS:
    c = t3_svalue(t1, t2)
    r = t3_registered(t1, t2)
    results.append((f"5:T3({t1},{t2})", c, r, c == r))

nfail = 0
for (item, c, r, ok) in results:
    tag = "MATCH" if ok else "MISMATCH"
    if not ok:
        nfail += 1
    print(f"{tag}  {item}  computed={c}  registered={r}")
print(f"\ntotal={len(results)}  mismatches={nfail}")
