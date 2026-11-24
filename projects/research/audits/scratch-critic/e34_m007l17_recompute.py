#!/usr/bin/env python3
"""E34 INDEPENDENT RECOMPUTE — main-agent provenance.

PROVENANCE NOTE (honest record): the E34 audit was designated
for a fresh-context subagent chunk; THREE consecutive subagent
launches died silently (two background, one foreground: no
response, no artifacts — recorded in logs/cycles.md). This
recompute was therefore executed by the main agent with a
FRESH IMPLEMENTATION (no repo probe imports; own exact
vertex-enumeration LPs; fractions.Fraction only). It is a
genuine independent RECOMPUTE (different code path from
m007_sidefree_probe19.py) but NOT a fresh-context audit; a
fresh-context re-audit should be launched when the subagent
infrastructure recovers. Chunks are never load-bearing.

Target: M007 §6.7(λ17) family-D2 laws, registered from probe 19.
Box [−2,2]³, t-grid {−1/2, −1/4, 0, 1/4, 1/2}.
A = x1 − x2 + t·x3 (σ+1), B = −x1 − x2 − 4 + t(x3−1) (σ+1),
region box ∩ {x3 ≤ 1+t} (cap C = 1+t−x3, σ+1).
"""
from fractions import Fraction as F
from itertools import combinations

TS = (F(-1, 2), F(-1, 4), F(0), F(1, 4), F(1, 2))


# ---- exact LP: max obj.y s.t. rows.y >= rhs --------------------------
def solve_square(A, b):
    n = len(b)
    M = [list(A[i]) + [b[i]] for i in range(n)]
    for col in range(n):
        piv = None
        for r in range(col, n):
            if M[r][col] != 0:
                piv = r
                break
        if piv is None:
            return None
        M[col], M[piv] = M[piv], M[col]
        pv = M[col][col]
        M[col] = [x / pv for x in M[col]]
        for r in range(n):
            if r != col and M[r][col] != 0:
                f = M[r][col]
                M[r] = [a - f * c for a, c in zip(M[r], M[col])]
    return [M[r][n] for r in range(n)]


def lp_max(obj, cons):
    """max obj.y s.t. c.y >= k. None if infeasible."""
    n = len(obj)
    best = None
    feas = False
    for idxs in combinations(range(len(cons)), n):
        y = solve_square([list(cons[i][0]) for i in idxs],
                         [cons[i][1] for i in idxs])
        if y is None:
            continue
        if all(sum(c * v for c, v in zip(cc, y)) >= kk
               for (cc, kk) in cons):
            feas = True
            val = sum(c * v for c, v in zip(obj, y))
            if best is None or val > best:
                best = val
    return best if feas else None


def lp_min(obj, cons):
    r = lp_max(tuple(-c for c in obj), cons)
    return None if r is None else -r


# ---- polytope dim via implicit equalities ----------------------------
def poly_dim(cons):
    """Affine dim of {c.y >= k} (bounded, nonempty); None if empty.

    A >=-row (c, k) is an IMPLICIT EQUALITY iff max c.y == k
    (the row can never be slack), NOT min == k (that is mere
    activeness). dim = n − rank(implicit-equality normals).
    [(e34-fix): the first version used lp_min — every dim came
    out 0; caught by the 12 MISMATCH lines, fixed, rerun.]"""
    n = len(cons[0][0])
    feas = False
    for idxs in combinations(range(len(cons)), n):
        y = solve_square([list(cons[i][0]) for i in idxs],
                         [cons[i][1] for i in idxs])
        if y is not None and all(
                sum(c * v for c, v in zip(cc, y)) >= kk
                for (cc, kk) in cons):
            feas = True
            break
    if not feas:
        return None
    tight = []
    for (c, k) in cons:
        if lp_max(c, cons) == k:
            tight.append(c)
    basis = []
    for c in tight:
        v = [F(x) for x in c]
        for b in basis:
            lead = next((i for i, x in enumerate(b) if x != 0),
                        None)
            if lead is not None and v[lead] != 0:
                f = v[lead] / b[lead]
                v = [x - f * y for x, y in zip(v, b)]
        if any(x != 0 for x in v):
            basis.append(v)
    return n - len(basis)


# ---- family ----------------------------------------------------------
def forms(t):
    A = (F(1), F(-1), t, F(0))          # x1 - x2 + t x3
    B = (F(-1), F(-1), t, -t - F(4))    # -x1 - x2 - 4 + t(x3-1)
    C = (F(0), F(0), F(-1), F(1) + t)   # 1 + t - x3
    return A, B, C


def val(form, x):
    return sum(a * xi for a, xi in zip(form[:-1], x)) + form[-1]


BOX_ROWS = []
for j in range(3):
    e = [F(0)] * 3
    e[j] = F(1)
    BOX_ROWS.append((tuple(e), F(-2)))
    e2 = [F(0)] * 3
    e2[j] = F(-1)
    BOX_ROWS.append((tuple(e2), F(-2)))

# box slack entries: (fid, form, sg) with sg*val = the slack
BOX_ENT = []
for j in range(3):
    e = [F(0)] * 4
    e[j] = F(1)
    e[3] = F(2)
    BOX_ENT.append((f"x{j + 1}p", tuple(e), F(1)))
    e2 = [F(0)] * 4
    e2[j] = F(-1)
    e2[3] = F(2)
    BOX_ENT.append((f"x{j + 1}n", tuple(e2), F(1)))


def signed_ge_rows(form, sg):
    """σ-signed entry sg*val(x) >= 0 as two ≥-rows (pin to 0 both
    ways) or one: for REGION construction we need sg*val >= 0."""
    return [(tuple(sg * a for a in form[:-1]), -sg * form[-1])]


def region_cons(pinned_zero, entries, d=3):
    """Pinned forms = 0 (± rows), σ-entries >= 0, box."""
    cons = []
    for f in pinned_zero:
        cons.append((tuple(f[:-1]), -f[-1]))            # f >= 0
        cons.append((tuple(-a for a in f[:-1]), f[-1]))  # -f >= 0
    for (fid, f, sg) in entries:
        cons.append((tuple(sg * a for a in f[:-1]), -sg * f[-1]))
    cons += BOX_ROWS
    return cons


def restrict(form, x0, Z):
    grad = tuple(sum(form[k] * z[k] for k in range(len(x0)))
                 for z in Z)
    const = val(form, x0)
    return grad, const


def node_margin(entries, x0, Z):
    """Registered semantics. k>=1: box as DOMAIN over slice params;
    vacuous entries (identically 0 on the slice) dropped.
    k=0: min of σ-signed values at the point (no domain)."""
    k = len(Z)
    nv = []
    for (fid, f, sg) in entries:
        grad, const = restrict(f, x0, Z)
        if any(g != 0 for g in grad) or const != 0:
            nv.append((fid, sg, grad, const))
    if not nv:
        return None
    if k == 0:
        return min(sg * const for (_, sg, _, const) in nv)
    d = len(x0)
    cons = []
    for (fid, sg, grad, const) in nv:
        coef = tuple(sg * g for g in grad) + (F(-1),)
        cons.append((coef, -sg * const))
    for j in range(d):
        rowp = tuple(Z[i][j] for i in range(k)) + (F(0),)
        cons.append((rowp, F(-2) - x0[j]))
        rown = tuple(-Z[i][j] for i in range(k)) + (F(0),)
        cons.append((rown, x0[j] - F(2)))
    obj = tuple([F(0)] * k) + (F(1),)
    return lp_max(obj, cons)


def main():
    out = []
    P = out.append
    ok = True

    REG_S = {F(-1, 2): F(5, 4), F(-1, 4): F(5, 8), F(0): F(0),
             F(1, 4): F(1, 16), F(1, 2): F(1, 4)}
    REG_RDIM = {F(-1, 2): 3, F(-1, 4): 3, F(0): 1,
                F(1, 4): 3, F(1, 2): 3}
    REG_ADIM = {F(-1, 2): 2, F(-1, 4): 2, F(0): 1,
                F(1, 4): None, F(1, 2): None}
    REG_AM = {F(-1, 2): F(1, 6), F(-1, 4): F(1, 12), F(0): F(0),
              F(1, 4): F(-1, 4), F(1, 2): F(-1, 2)}
    REG_BDIM = {F(-1, 2): 1, F(-1, 4): 1, F(0): 1,
                F(1, 4): None, F(1, 2): None}
    REG_BM = {F(-1, 2): F(1, 4), F(-1, 4): F(1, 8),
              F(0): F(3, 2), F(1, 4): None, F(1, 2): None}
    REG_NDIM = {F(-1, 2): 0, F(-1, 4): None, F(0): 0,
                F(1, 4): None, F(1, 2): None}
    REG_NM = {F(-1, 2): F(0), F(-1, 4): F(-1, 8), F(0): F(0),
              F(1, 4): F(-1, 4), F(1, 2): F(-1, 2)}
    REG_LDIM = {F(-1, 2): 0, F(-1, 4): None, F(0): 0,
                F(1, 4): None, F(1, 2): None}
    REG_LM = {F(-1, 2): F(1, 4), F(-1, 4): F(-1, 16), F(0): F(1),
              F(1, 4): F(-1, 8), F(1, 2): F(-1, 4)}

    for t in TS:
        A, B, C = forms(t)
        # step 1: root s
        rowA = ((F(1), F(-1), t, F(-1)), F(0))
        rowB = ((F(-1), F(-1), t, F(-1)), t + F(4))
        cap = ((F(0), F(0), F(-1), F(0)), -(F(1) + t))
        box4 = []
        for (c, k) in BOX_ROWS:
            box4.append((tuple(list(c) + [F(0)]), k))
        s = lp_max((F(0), F(0), F(0), F(1)),
                   [rowA, rowB, cap] + box4)
        m = (s == REG_S[t])
        ok = ok and m
        P(f"1 root s t={t}: computed {s} registered "
          f"{REG_S[t]} {'MATCH' if m else 'MISMATCH'}")
        # step 2: root dim
        ent_root = [("A", A, F(1)), ("B", B, F(1)), ("C", C, F(1))]
        rdim = poly_dim(region_cons([], ent_root))
        m = (rdim == REG_RDIM[t])
        ok = ok and m
        P(f"2 root dim t={t}: computed {rdim} registered "
          f"{REG_RDIM[t]} {'MATCH' if m else 'MISMATCH'}")
        # step 3: leaf point identity (once, symbolic in t via
        # exact algebra at all five t is the same; check here)
        q = (F(-2) - t / 2, F(-2) + t / 2 + t * t, F(1) + t)
        ident = (val(A, q) == 0 and val(B, q) == 0
                 and val(C, q) == 0)
        v1 = q[0] + 2
        v2 = q[1] + 2
        m = ident and v1 == -t / 2 and v2 == t / 2 + t * t
        ok = ok and m
        P(f"3 leaf identity t={t}: A=B=C=0 at q {ident}; "
          f"x1+2={v1} (want -t/2), x2+2={v2} (want t/2+t^2) "
          f"{'MATCH' if m else 'MISMATCH'}")
        # step 4: branch_A
        x0A = (F(-2), F(-2), F(0))
        ZA = ((F(1), F(1), F(0)), (F(0), t, F(1)))
        entA = [("B", B, F(1)), ("C", C, F(1))] + BOX_ENT
        adim = poly_dim(region_cons([A], entA))
        m = (adim == REG_ADIM[t])
        ok = ok and m
        P(f"4 branch_A dim t={t}: computed {adim} registered "
          f"{REG_ADIM[t]} {'MATCH' if m else 'MISMATCH'}")
        am = node_margin(entA, x0A, ZA)
        m = (am == REG_AM[t])
        ok = ok and m
        P(f"4 branch_A margin t={t}: computed {am} registered "
          f"{REG_AM[t]} {'MATCH' if m else 'MISMATCH'}")
        # t-cancellation on the slice: B|slice = -2x1 - 4 - t
        cancel_ok = True
        for x3 in (F(-2), F(0), F(1) + t):
            for x1 in (F(-2), F(0), F(1)):
                x2 = x1 + t * x3
                if val(B, (x1, x2, x3)) != -2 * x1 - 4 - t:
                    cancel_ok = False
        if t == TS[0]:
            P(f"4 branch_A t-cancellation B|slice = -2x1-4-t "
              f"(sampled): {'MATCH' if cancel_ok else 'MISMATCH'}")
        ok = ok and cancel_ok
        # step 5: branch_B
        x0B = (F(-2) - t / 2, F(-2) - t / 2, F(0))
        ZB = ((F(0), t, F(1)),)
        entB = [("C", C, F(1))] + BOX_ENT
        bdim = poly_dim(region_cons([A, B], entB))
        m = (bdim == REG_BDIM[t])
        ok = ok and m
        P(f"5 branch_B dim t={t}: computed {bdim} registered "
          f"{REG_BDIM[t]} {'MATCH' if m else 'MISMATCH'}")
        bm = node_margin(entB, x0B, ZB)
        m = (bm == REG_BM[t])
        ok = ok and m
        P(f"5 branch_B margin t={t}: computed {bm} registered "
          f"{REG_BM[t]} {'MATCH' if m else 'MISMATCH'}")
        # census: x1+2 on the line
        if t == 0:
            g, c = restrict((F(1), F(0), F(0), F(2)), x0B, ZB)
            m = (not any(g)) and c == 0
            P(f"5 census t=0: x1+2 vacuous on the line: "
              f"{'MATCH' if m else 'MISMATCH'}")
            ok = ok and m
        if t == F(-1, 4):
            g, c = restrict((F(1), F(0), F(0), F(2)), x0B, ZB)
            m = (not any(g)) and c == F(1, 8)
            P(f"5 census t=-1/4: x1+2 live constant 1/8 "
              f"(computed {c}): "
              f"{'MATCH' if m else 'MISMATCH'}")
            ok = ok and m
        # step 6: N
        x0N = (F(-2), F(-2) + t + t * t, F(1) + t)
        ZN = ((F(1), F(1), F(0)),)
        entN = [("B", B, F(1))] + BOX_ENT
        ndim = poly_dim(region_cons([A, C], entN))
        m = (ndim == REG_NDIM[t])
        ok = ok and m
        P(f"6 N dim t={t}: computed {ndim} registered "
          f"{REG_NDIM[t]} {'MATCH' if m else 'MISMATCH'}")
        nm = node_margin(entN, x0N, ZN)
        m = (nm == REG_NM[t])
        ok = ok and m
        P(f"6 N margin t={t}: computed {nm} registered "
          f"{REG_NM[t]} {'MATCH' if m else 'MISMATCH'}")
        # step 7: leaf
        ZL = ()
        entL = list(BOX_ENT)
        ldim = poly_dim(region_cons([A, C, B], entL))
        m = (ldim == REG_LDIM[t])
        ok = ok and m
        P(f"7 leaf dim t={t}: computed {ldim} registered "
          f"{REG_LDIM[t]} {'MATCH' if m else 'MISMATCH'}")
        lm = node_margin(entL, q, ZL)
        m = (lm == REG_LM[t])
        ok = ok and m
        P(f"7 leaf margin t={t}: computed {lm} registered "
          f"{REG_LM[t]} {'MATCH' if m else 'MISMATCH'}")
        # leaf census
        g2, c2 = restrict((F(0), F(1), F(0), F(2)), q, ZL)
        if t == 0 or t == F(-1, 2):
            m = (c2 == 0)  # vacuous at the point
            P(f"7 census t={t}: x2+2 = 0 at q (vacuous, dropped): "
              f"{'MATCH' if m else 'MISMATCH'}")
            ok = ok and m
        if t == F(-1, 4):
            m = (c2 == F(-1, 16))
            P(f"7 census t=-1/4: x2+2 = -1/16 (kept, is the min): "
              f"{'MATCH' if m else 'MISMATCH'}")
            ok = ok and m
        if t == F(1, 4):
            m = (c2 == F(3, 16))
            P(f"7 census t=1/4: x2+2 = 3/16 (kept): "
              f"{'MATCH' if m else 'MISMATCH'}")
            ok = ok and m
    P("")
    P("OVERALL: " + ("ALL MATCH" if ok else "MISMATCH PRESENT"))
    return "\n".join(out)


if __name__ == "__main__":
    text = main()
    with open(__file__ + ".out", "w") as fh:
        fh.write(text + "\n")
    print(text)
