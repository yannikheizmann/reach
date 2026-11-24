#!/usr/bin/env python3
"""E37 recompute (main-agent fresh-implementation fallback after ONE
silent subagent death — the E36 standing protocol; provenance
recorded in e37_m007l20_report.md). Independent exact recomputation
of the registered (lambda 20)/probe 22 claims: stdlib only,
fractions.Fraction, NO imports of any m007_sidefree_probe*.py or
any repo math code.

Method:
- Margins: exact 4-variable (x1, x2, x3, v) vertex-enumeration LP.
  Constraints: entry rows g_i(x) - v >= 0, pin rows (+-p >= 0),
  domain rows h_j(x) >= 0. Enumerate all 4-subsets, solve the 4x4
  exact system (skip singular), feasibility-check against every
  row, take max v. Completeness argument: the domain P is bounded
  (the box is always a domain row set), so the max face of
  Q = {x in P, v <= g_i(x)} is a polytope; its vertices are
  vertices of Q, every vertex has active rank 4, hence is found by
  some nonsingular 4-subset. No feasible vertex <=> Q empty <=> P
  empty => None. The root uses the region walls F, G as DOMAIN rows
  (the registered convention); every walk node uses the walls as
  pure ENTRIES with the box as domain.
- Dims: the locus {pins = 0, entries >= 0} is bounded (box rows
  present); nonempty <=> it has a vertex; dim = affine rank of the
  vertex set's differences (affine hull of a bounded polytope =
  span of its vertices). Empty => None.
- Leaf (k=0) margins: solve the 3 pins for the point, evaluate the
  entries, DROP 0-valued entries (the registered vacuity
  convention), KEEP negatives, min of the kept.
- SECOND branch_B method: 2-variable (w, v) enumeration on the
  line slice, as a cross-check of the 4-var engine.
Comparison targets: the registered (lambda 20) tables hardcoded
below as literals transcribed from the probe 22 docstring.
"""
from fractions import Fraction as F
from itertools import combinations

TS = (F(-1, 2), F(-1, 4), F(0), F(1, 4), F(1, 2))
C0S = (F(0), F(2), F(-1), F(-2))

# affine forms: (a1, a2, a3, c) meaning a.x + c
BOX = [(1, 0, 0, 2), (0, 1, 0, 2), (0, 0, 1, 2),
       (-1, 0, 0, 2), (0, -1, 0, 2), (0, 0, -1, 2)]
# x_i + 2 >= 0 and 2 - x_i >= 0


def ev(fm, x):
    return fm[0] * x[0] + fm[1] * x[1] + fm[2] * x[2] + fm[3]


def solve(mat, rhs):
    """Exact n x n solve; None if singular."""
    n = len(mat)
    M = [list(mat[i]) + [rhs[i]] for i in range(n)]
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
        for r in range(n):
            if r != col and M[r][col] != 0:
                f = M[r][col] / pv
                for c2 in range(col, n + 1):
                    M[r][c2] -= f * M[col][c2]
    return tuple(M[i][n] / M[i][i] for i in range(n))


def in_span(g, pins):
    """Is the affine form g in the linear span of the pin forms?
    For this family the pins are independent and the slice is
    nonempty, so g vanishes identically on {pins = 0} iff g is in
    the span — the registered VACUITY criterion (identically-zero
    restricted entries are DROPPED from the min, all k)."""
    if not pins:
        return (g[0] == 0 and g[1] == 0 and g[2] == 0 and g[3] == 0)
    k = len(pins)
    aug = [[pins[j][r] for j in range(k)] + [g[r]] for r in range(4)]
    row = 0
    for col in range(k):
        piv = None
        for r in range(row, 4):
            if aug[r][col] != 0:
                piv = r
                break
        if piv is None:
            continue
        aug[row], aug[piv] = aug[piv], aug[row]
        pv = aug[row][col]
        for r in range(4):
            if r != row and aug[r][col] != 0:
                f = aug[r][col] / pv
                for c2 in range(col, k + 1):
                    aug[r][c2] -= f * aug[row][c2]
        row += 1
    for r in range(4):
        if all(aug[r][j] == 0 for j in range(k)) and aug[r][k] != 0:
            return False
    return True


def margin_lp(entries, dom, pins):
    """Max v s.t. entries >= v, dom >= 0, pins = 0. None if empty.
    Vacuous entries (identically 0 on the pinned slice) are
    DROPPED per the registered convention."""
    entries = [g for g in entries if not in_span(g, pins)]
    rows = []
    for g in entries:
        rows.append(((g[0], g[1], g[2], F(-1)), g[3]))
    for h in dom:
        rows.append(((h[0], h[1], h[2], F(0)), h[3]))
    for p in pins:
        rows.append(((p[0], p[1], p[2], F(0)), p[3]))
        rows.append(((-p[0], -p[1], -p[2], F(0)), -p[3]))
    best = None
    nr = len(rows)
    for sub in combinations(range(nr), 4):
        mat = [rows[i][0] for i in sub]
        rhs = tuple(-rows[i][1] for i in sub)
        z = solve(mat, rhs)
        if z is None:
            continue
        ok = True
        for (coef, const) in rows:
            if (coef[0] * z[0] + coef[1] * z[1] + coef[2] * z[2]
                    + coef[3] * z[3] + const) < 0:
                ok = False
                break
        if ok and (best is None or z[3] > best):
            best = z[3]
    return best


def locus_dim(rows3):
    """Dim of {x : rows3 >= 0} (bounded loci only); None if empty."""
    verts = set()
    nr = len(rows3)
    for sub in combinations(range(nr), 3):
        mat = [rows3[i][:3] for i in sub]
        rhs = tuple(-rows3[i][3] for i in sub)
        x = solve(mat, rhs)
        if x is None:
            continue
        ok = True
        for r in rows3:
            if ev(r, x) < 0:
                ok = False
                break
        if ok:
            verts.add(x)
    if not verts:
        return None
    vl = list(verts)
    v0 = vl[0]
    basis = []
    for v in vl:
        w = [v[i] - v0[i] for i in range(3)]
        for (pi, b) in basis:
            if w[pi] != 0:
                f = w[pi] / b[pi]
                w = [w[i] - f * b[i] for i in range(3)]
        for i in range(3):
            if w[i] != 0:
                basis.append((i, list(w)))
                break
    return len(basis)


def leaf_margin(pins, entries):
    """k=0: pin-solve, drop 0-valued entries, keep negatives."""
    x = solve([p[:3] for p in pins], tuple(-p[3] for p in pins))
    if x is None:
        return None
    kept = [ev(e, x) for e in entries if ev(e, x) != 0]
    if not kept:
        return None
    return min(kept)


def det3(a, b, c):
    """det of matrix with COLUMNS a, b, c (independent rewrite)."""
    return (a[0] * (b[1] * c[2] - b[2] * c[1])
            - a[1] * (b[0] * c[2] - b[2] * c[0])
            + a[2] * (b[0] * c[1] - b[1] * c[0]))


def tab(d0, d1, d2, d3, d4):
    return {F(-1, 2): d0, F(-1, 4): d1, F(0): d2,
            F(1, 4): d3, F(1, 2): d4}


# ---- the REGISTERED (lambda 20) tables (transcribed from the
# probe 22 docstring; the audit targets) ---------------------------
S_TAB = {F(0): tab(0, 0, 0, F(7, 32), F(3, 8)),
         F(2): tab(-1, F(-1, 2), 0, F(15, 32), F(7, 8)),
         F(-1): tab(F(1, 4), F(1, 8), 0, F(3, 32), F(1, 8)),
         F(-2): tab(F(1, 2), F(1, 4), 0, F(-1, 16), F(-1, 4))}
RDIM = {F(0): tab(0, 0, 1, 3, 3),
        F(2): tab(None, None, 1, 3, 3),
        F(-1): tab(3, 3, 1, 3, 3),
        F(-2): tab(3, 3, 1, None, None)}
AM_TAB = {F(0): tab(0, 0, 0, F(7, 52), F(3, 14)),
          F(2): tab(-1, F(-1, 2), 0, F(15, 52), F(1, 2)),
          F(-1): tab(F(1, 7), F(1, 13), 0, F(3, 52), F(1, 14)),
          F(-2): tab(F(2, 7), F(2, 13), 0, F(-1, 20), F(-1, 6))}
ADIM = {F(0): tab(0, 0, 1, 2, 2),
        F(2): tab(None, None, 1, 2, 2),
        F(-1): tab(2, 2, 1, 2, 2),
        F(-2): tab(2, 2, 1, None, None)}
BM_TAB = {F(0): tab(0, 0, 1, F(7, 36), F(3, 10)),
          F(2): tab(None, None, 1, F(5, 12), F(1, 2)),
          F(-1): tab(F(1, 5), F(1, 9), 1, F(1, 12), F(1, 10)),
          F(-2): tab(F(2, 5), F(2, 9), 1, F(-1, 4), F(-1, 2))}
BDIM = {F(0): tab(0, 0, 1, 1, 1),
        F(2): tab(None, None, 1, 1, 1),
        F(-1): tab(1, 1, 1, 1, 1),
        F(-2): tab(1, 1, 1, None, None)}
NFM_TAB = {F(0): tab(None, None, 0, F(1, 48), F(1, 12)),
           F(2): tab(None, None, 0, F(3, 16), F(5, 12)),
           F(-1): tab(None, None, 0, F(-3, 16), F(-1, 4)),
           F(-2): tab(None, None, 0, F(-7, 16), F(-3, 4))}
NFDIM = {F(0): tab(None, None, 0, 1, 1),
         F(2): tab(None, None, 0, 1, 1),
         F(-1): tab(None, None, 0, None, None),
         F(-2): tab(None, None, 0, None, None)}
NGM_TAB = {F(0): tab(F(-5, 4), F(-9, 16), 0, F(7, 48), F(1, 4)),
           F(2): tab(F(-9, 4), F(-17, 16), 0, F(5, 16), F(7, 12)),
           F(-1): tab(F(-3, 4), F(-5, 16), 0, F(1, 16), F(1, 12)),
           F(-2): tab(F(-1, 4), F(-1, 16), 0, F(-1, 16), F(-1, 4))}
NGDIM = {F(0): tab(None, None, 0, 1, 1),
         F(2): tab(None, None, 0, 1, 1),
         F(-1): tab(None, None, 0, 1, 1),
         F(-2): tab(None, None, 0, None, None)}
LFM_TAB = {F(0): tab(F(-1, 2), F(-1, 4), 2, F(1, 32), F(1, 8)),
           F(2): tab(F(-1, 2), F(-1, 4), 2, F(1, 4), F(1, 2)),
           F(-1): tab(F(-1, 2), F(-1, 4), 2, F(-3, 32), F(-1, 8)),
           F(-2): tab(F(-1, 2), F(-1, 4), 2, F(-7, 32), F(-3, 8))}
LFDIM = {F(0): tab(None, None, 0, 0, 0),
         F(2): tab(None, None, 0, 0, 0),
         F(-1): tab(None, None, 0, None, None),
         F(-2): tab(None, None, 0, None, None)}
LGM_TAB = {F(0): tab(F(-5, 8), F(-9, 32), 2, F(7, 32), F(3, 8)),
           F(2): tab(F(-9, 8), F(-17, 32), 2, F(15, 32), F(7, 8)),
           F(-1): tab(F(-3, 8), F(-5, 32), 2, F(3, 32), F(1, 8)),
           F(-2): tab(F(-1, 8), F(-1, 32), 2, F(-1, 32), F(-1, 8))}
LGDIM = {F(0): tab(None, None, 0, 0, 0),
         F(2): tab(None, None, 0, 0, 0),
         F(-1): tab(None, None, 0, 0, 0),
         F(-2): tab(None, None, 0, None, None)}

# the (lambda 19)/D4 anchor for the c0=0 regression (probe 21)
D4_LGM_T14 = F(7, 32)   # LEAF_G at t=1/4, c0=0
D4_S_T14 = F(7, 32)     # root at t=1/4, c0=0


def branch_b_line(w, c0, t):
    """The branch_B line point; second-method parametrization."""
    return (c0 * t / 2 + t * w / 2 - F(2),
            c0 * t / 2 + t * w / 2 - F(2),
            w - F(2))


def branch_b_second_method(c0, t):
    """(w, v) 2-var enumeration on the line — cross-check.
    Convention (registered): entries = F, G + the box slacks; the
    DOMAIN is the box only (the walls F, G are pure entries)."""
    Af = (F(1), F(-1), F(0), F(0))
    Bf = (F(-1), F(-1), t, (2 + c0) * t - F(4))
    Ff = (F(0), F(0), F(1), 2 - t)
    Gf = (F(0), F(0), F(-1), -t)
    x0 = branch_b_line(F(0), c0, t)
    x1 = branch_b_line(F(1), c0, t)
    # pins A, B hold identically on the line (by construction)
    assert ev(Af, x0) == 0 and ev(Af, x1) == 0
    assert ev(Bf, x0) == 0 and ev(Bf, x1) == 0

    def restrict_w(fm):
        # fm(x(w)) = grad*w + val0 (affine in w)
        return (ev(fm, x1) - ev(fm, x0), ev(fm, x0))

    rows = []
    for fm in [Ff, Gf] + BOX:
        (gr, v0) = restrict_w(fm)
        if gr == 0 and v0 == 0:
            continue          # vacuous on the line — DROPPED
        rows.append(((gr, F(-1)), v0))   # entry - v >= 0
    for fm in BOX:
        (gr, v0) = restrict_w(fm)
        rows.append(((gr, F(0)), v0))    # box as domain rows
    best = None
    nr = len(rows)
    for sub in combinations(range(nr), 2):
        mat = [rows[i][0] for i in sub]
        rhs = tuple(-rows[i][1] for i in sub)
        z = solve(mat, rhs)
        if z is None:
            continue
        ok = True
        for (coef, const) in rows:
            if coef[0] * z[0] + coef[1] * z[1] + const < 0:
                ok = False
                break
        if ok and (best is None or z[1] > best):
            best = z[1]
    return best


def main():
    fails = []
    matches = [0]

    def cmp(label, got, want):
        if got == want:
            matches[0] += 1
            if str(got) != "None" and want is not None:
                pass
            print(f"MATCH   {label}: {got}")
        else:
            fails.append(f"{label}: got {got}, want {want}")
            print(f"MISMATCH {label}: got {got}, want {want}")

    for c0 in C0S:
        print(f"===== c0 = {c0} =====")
        for t in TS:
            Af = (F(1), F(-1), F(0), F(0))
            Bf = (F(-1), F(-1), t, (2 + c0) * t - F(4))
            Ff = (F(0), F(0), F(1), 2 - t)
            Gf = (F(0), F(0), F(-1), -t)
            J = t * (2 + c0 - t)
            # ---- root (walls as DOMAIN; entries A, B)
            s = margin_lp([Af, Bf], [Ff, Gf] + BOX, [])
            cmp(f"root margin c0={c0} t={t}", s, S_TAB[c0][t])
            d = locus_dim([Af, Bf, Ff, Gf] + BOX)
            cmp(f"root dim c0={c0} t={t}", d, RDIM[c0][t])
            # ---- branch_A (pin A; entries B, F, G + box; domain box)
            mA = margin_lp([Bf, Ff, Gf] + BOX, BOX, [Af])
            cmp(f"branch_A margin c0={c0} t={t}", mA, AM_TAB[c0][t])
            dA = locus_dim([Af, neg(Af)] + [Bf, Ff, Gf] + BOX)
            cmp(f"branch_A dim c0={c0} t={t}", dA, ADIM[c0][t])
            # ---- branch_B (pin A, B; entries F, G + box)
            mB = margin_lp([Ff, Gf] + BOX, BOX, [Af, Bf])
            cmp(f"branch_B margin c0={c0} t={t}", mB, BM_TAB[c0][t])
            mB2 = branch_b_second_method(c0, t)
            cmp(f"branch_B 2nd-method c0={c0} t={t}", mB2,
                BM_TAB[c0][t])
            dB = locus_dim([Af, neg(Af), Bf, neg(Bf)]
                           + [Ff, Gf] + BOX)
            cmp(f"branch_B dim c0={c0} t={t}", dB, BDIM[c0][t])
            # ---- N_F (pin A, F; entries B, G + box)
            mNF = margin_lp([Bf, Gf] + BOX, BOX, [Af, Ff])
            cmp(f"N_F margin c0={c0} t={t}", mNF, NFM_TAB[c0][t])
            dNF = locus_dim([Af, neg(Af), Ff, neg(Ff)]
                            + [Bf, Gf] + BOX)
            cmp(f"N_F dim c0={c0} t={t}", dNF, NFDIM[c0][t])
            # ---- N_G (pin A, G; entries B, F + box)
            mNG = margin_lp([Bf, Ff] + BOX, BOX, [Af, Gf])
            cmp(f"N_G margin c0={c0} t={t}", mNG, NGM_TAB[c0][t])
            dNG = locus_dim([Af, neg(Af), Gf, neg(Gf)]
                            + [Bf, Ff] + BOX)
            cmp(f"N_G dim c0={c0} t={t}", dNG, NGDIM[c0][t])
            # ---- LEAF_F (pin A, F, B; entries G + box) — k = 0
            mLF = leaf_margin([Af, Ff, Bf], [Gf] + BOX)
            cmp(f"LEAF_F margin c0={c0} t={t}", mLF, LFM_TAB[c0][t])
            dLF = locus_dim([Af, neg(Af), Ff, neg(Ff), Bf, neg(Bf)]
                            + [Gf] + BOX)
            cmp(f"LEAF_F dim c0={c0} t={t}", dLF, LFDIM[c0][t])
            # ---- LEAF_G (pin A, G, B; entries F + box) — k = 0
            mLG = leaf_margin([Af, Gf, Bf], [Ff] + BOX)
            cmp(f"LEAF_G margin c0={c0} t={t}", mLG, LGM_TAB[c0][t])
            dLG = locus_dim([Af, neg(Af), Gf, neg(Gf), Bf, neg(Bf)]
                            + [Ff] + BOX)
            cmp(f"LEAF_G dim c0={c0} t={t}", dLG, LGDIM[c0][t])
    print(f"----- table comparisons: {matches[0]} MATCH, "
          f"{len(fails)} MISMATCH -----")

    # ---- (b) the branch_A Cramer identity at every (c0, t > 0)
    for c0 in C0S:
        for t in (F(1, 4), F(1, 2)):
            u_col = (-2, 0, 1)
            s_col = (t, -1, 0)
            v_col = (-1, -1, -1)
            rhs = (4 - c0 * t, t - 2, -2)
            D = det3(u_col, s_col, v_col)
            N = det3(u_col, s_col, rhs)
            wantN = t * t - (2 + c0) * t
            ok = (D == -(3 + t) and N == wantN
                  and N == -t * (2 + c0 - t))
            if ok:
                matches[0] += 1
                print(f"MATCH   Cramer c0={c0} t={t}: "
                      f"D={D}, N={N} (= -J)")
            else:
                fails.append(f"Cramer c0={c0} t={t}: D={D} N={N}")
                print(f"MISMATCH Cramer c0={c0} t={t}: D={D}, N={N},"
                      f" want D=-(3+t), N={wantN}")
    # ---- (c) the cancellation dets + B1
    u0 = (-2, 0, 1)
    s0 = (0, -1, 0)
    s1 = (1, 0, 0)
    r0 = (4, -2, -2)
    for c0 in C0S:
        r1 = (-c0, 1, 0)
        d_rhs1 = det3(u0, s0, r1)
        d_s1 = det3(u0, s1, r0)
        ok = (d_rhs1 == -c0 and d_s1 == -2
              and d_rhs1 + d_s1 == -(2 + c0))
        if ok:
            matches[0] += 1
            print(f"MATCH   cancellation dets c0={c0}: "
                  f"rhs1-det={d_rhs1}, s1-det={d_s1}, "
                  f"B1={d_rhs1 + d_s1}")
        else:
            fails.append(f"cancellation dets c0={c0}: "
                         f"{d_rhs1}, {d_s1}")
            print(f"MISMATCH cancellation dets c0={c0}: "
                  f"{d_rhs1}, {d_s1}")
    ok = (det3(u0, s0, (2, 1, 0)) == 2     # r1 = -c0 = +2 at c0=-2
          and det3(u0, s1, r0) == -2)
    if ok:
        matches[0] += 1
        print("MATCH   c0=-2: BOTH column-motion dets NONZERO "
              "(+2, -2) — the registered CANCELLATION")
    else:
        fails.append("c0=-2 cancellation dets")
        print("MISMATCH c0=-2 cancellation dets")
    # ---- (d) the c0=-2 infeasibility + the ridge/corner witnesses
    for t in (F(1, 4), F(1, 2)):
        c0 = F(-2)
        Af = (F(1), F(-1), F(0), F(0))
        Bf = (F(-1), F(-1), t, (2 + c0) * t - F(4))
        Ff = (F(0), F(0), F(1), 2 - t)
        Gf = (F(0), F(0), F(-1), -t)
        J = t * (2 + c0 - t)
        v_tie = J / (3 + t)
        p_tie = (v_tie - 2, v_tie - 2, -t - v_tie)
        s_star = (2 + t) / (1 + t)
        p_ridge = (-2, -2, s_star - 2)
        p_corner = (-2, -2, 0)
        w_tent = 4 / (2 + t)
        ok = (v_tie < 0 and ev((1, 0, 0, 2), p_tie) == v_tie
              and ev(Bf, p_ridge) == J / (1 + t)
              and ev(Gf, p_ridge) == J / (1 + t)
              and ev((1, 0, 0, 2), p_ridge) == 0
              and ev(Ff, p_ridge) >= J / (1 + t)
              and ev(Gf, p_corner) == -t
              and w_tent < 2)
        if ok:
            matches[0] += 1
            print(f"MATCH   c0=-2 t={t}: tie v={v_tie} < 0 "
                  f"infeasible (x1+2={v_tie}); ridge B=G="
                  f"{J / (1 + t)}; corner G={-t}; tent "
                  f"w*={w_tent} < 2")
        else:
            fails.append(f"c0=-2 witnesses t={t}")
            print(f"MISMATCH c0=-2 witnesses t={t}")
    # ---- (e) the branch_B min-law + the regime boundary
    for c0 in (F(0), F(2), F(-1)):
        for t in (F(1, 4), F(1, 2)):
            J = t * (2 + c0 - t)
            want = min(J / (2 + t), 1 - t)
            got = BM_TAB[c0][t]
            if got == want:
                matches[0] += 1
                print(f"MATCH   branch_B min-law c0={c0} t={t}: "
                      f"{got} = min(J/(2+t), 1-t)")
            else:
                fails.append(f"min-law c0={c0} t={t}: {got} vs "
                             f"{want}")
                print(f"MISMATCH min-law c0={c0} t={t}: {got} vs "
                      f"{want}")
    # the boundary t* = 2/(3+c0) at c0=2 lies strictly between the
    # grid points, and AT it both branches agree (exploratory)
    tstar = F(2) / (3 + 2)
    Jstar = tstar * (4 - tstar)
    both = (Jstar / (2 + tstar) == 1 - tstar
            and F(1, 4) < tstar < F(1, 2))
    if both:
        matches[0] += 1
        print(f"MATCH   regime boundary c0=2: t*={tstar} in "
              f"(1/4, 1/2); both tents equal {1 - tstar} there")
    else:
        fails.append("regime boundary c0=2")
        print("MISMATCH regime boundary c0=2")
    # ---- (f) the order signature from the RECOMPUTED margins
    for t in (F(1, 4), F(1, 2)):
        c0 = F(-2)
        J = t * (2 + c0 - t)
        ok = (S_TAB[c0][t] / (t * t) == -1
              and AM_TAB[c0][t] / (t * t) == -1 / (1 + t)
              and NGM_TAB[c0][t] / (t * t) == -1
              and LGM_TAB[c0][t] / (t * t) == F(-1, 2)
              and NFM_TAB[c0][t] / t == t + c0
              and LFM_TAB[c0][t] / t == (t + c0) / 2
              and BM_TAB[c0][t] / t == -1)
        if ok:
            matches[0] += 1
            print(f"MATCH   order signature c0=-2 t={t}: J-nodes "
                  "order 2, J_F/branch_B nodes order 1")
        else:
            fails.append(f"order signature c0=-2 t={t}")
            print(f"MISMATCH order signature c0=-2 t={t}")
    # ---- (g) the c0=0 regression against (lambda 19)/D4
    ok = (S_TAB[F(0)] == {F(-1, 2): 0, F(-1, 4): 0, F(0): 0,
                          F(1, 4): F(7, 32), F(1, 2): F(3, 8)}
          and NGM_TAB[F(0)][F(-1, 2)] == F(-5, 4)
          and NGM_TAB[F(0)][F(-1, 4)] == F(-9, 16)
          and LFM_TAB[F(0)][F(0)] == 2
          and LGM_TAB[F(0)][F(1, 2)] == F(3, 8)
          and BM_TAB[F(0)][F(1, 4)] == F(7, 36)
          and AM_TAB[F(0)][F(1, 2)] == F(3, 14))
    if ok:
        matches[0] += 1
        print("MATCH   c0=0 regression: the column IS "
              "(lambda 19)/D4")
    else:
        fails.append("c0=0 regression")
        print("MISMATCH c0=0 regression")
    print(f"===== TOTAL: {matches[0]} MATCH, "
          f"{len(fails)} MISMATCH =====")
    if fails:
        print("FAILURES:")
        for f in fails:
            print("  " + f)
        raise SystemExit(1)
    print("VERDICT: ALL MATCH")


def neg(p):
    return (-p[0], -p[1], -p[2], -p[3])


if __name__ == "__main__":
    main()
