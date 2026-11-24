#!/usr/bin/env python3
"""
E35 audit recompute — M007 §6.7, (λ18) block (family D3-floor), laws E35-1..E35-12.

INDEPENDENT fresh implementation written by an audit subagent from scratch.
It does NOT import or read any math/m007_*probe*.py code.  Exact rational
arithmetic (fractions.Fraction) everywhere; no floats; no randomness.

Setup (family D3-floor): box = [-2,2]^3, TS = (-1/2,-1/4,0,1/4,1/2),
  A = x1 - x2                          (sigma +1)
  B = -x1 - x2 - 4 + t(x3 + 2)         (sigma +1)
  F = x3 + 2 - t                       (sigma +1)   [constant 2-t, NOT -t]
  M' = box ∩ {x3 >= -2+t}.

Registered F2 semantics implemented exactly as briefed:
  * root s(t): exact 4-dim LP max v s.t. A >= v, B >= v, F >= 0, box rows.
  * dim(entries,d): dimension of {sigma*form >= 0}; None if empty; exact via
    vertex enumeration + rank of vertex differences (valid here: every dim
    region contains the six box rows, hence is bounded, so emptiness <=> no
    basic feasible solution).
  * node_margin_box(entries,x0,Z): vacuous entries (grad == 0 and const == 0)
    dropped; k = 0 pure evaluation (negatives kept, no domain check);
    k >= 1 exact LP over the slice with box-domain rows; None when no kept
    entries remain or the domain is empty.
  * frame_ok(forms,x0,Z): each form vanishes at x0, each gradient orthogonal
    to every row of Z, len(Z) == 3 - len(forms).
"""

from fractions import Fraction
from itertools import combinations

F = Fraction
BIG = F(10**6)
SHELL = F(10**4)

TS = (F(-1, 2), F(-1, 4), F(0), F(1, 4), F(1, 2))


# --------------------------------------------------------------------------
# Exact linear algebra
# --------------------------------------------------------------------------

def solve_square(A, b):
    """Solve the n x n system A x = b exactly.  Return list or None if singular."""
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
                fct = M[r][col]
                M[r] = [x - fct * y for x, y in zip(M[r], M[col])]
    return [M[i][n] for i in range(n)]


def rank(rows, n):
    """Rank of the matrix given by rows (each a length-n list of Fractions)."""
    M = [list(r) for r in rows]
    rk = 0
    for col in range(n):
        piv = None
        for r in range(rk, len(M)):
            if M[r][col] != 0:
                piv = r
                break
        if piv is None:
            continue
        M[rk], M[piv] = M[piv], M[rk]
        pv = M[rk][col]
        M[rk] = [x / pv for x in M[rk]]
        for r in range(len(M)):
            if r != rk and M[r][col] != 0:
                fct = M[r][col]
                M[r] = [x - fct * y for x, y in zip(M[r], M[rk])]
        rk += 1
    return rk


def vertices(rows, n):
    """All vertices (basic feasible solutions) of {a.x >= b} in R^n.

    Assumes the region is bounded (or at least pointed with the optimum
    among vertices); every vertex has n tight rows with independent normals,
    so enumerating all n-subsets of rows and keeping feasible solutions
    yields exactly the vertex set.
    """
    seen = set()
    out = []
    for combo in combinations(range(len(rows)), n):
        A = [rows[i][0] for i in combo]
        b = [rows[i][1] for i in combo]
        x = solve_square(A, b)
        if x is None:
            continue
        ok = True
        for a, rhs in rows:
            if sum(ai * xi for ai, xi in zip(a, x)) < rhs:
                ok = False
                break
        if ok:
            key = tuple(x)
            if key not in seen:
                seen.add(key)
                out.append(x)
    return out


def lp_max(rows, n, obj):
    """Exact max of obj.x over {a.x >= b} in R^n.

    Artificial bounds |x_i| <= BIG are added, making the region a polytope
    (the caller's rows must ensure any true optimum lies strictly inside the
    shell; here all real feasible coordinates are <= 64 in absolute value).
    Returns None if infeasible.  Raises if every optimal vertex touches the
    shell (possible unboundedness).
    """
    aug = list(rows)
    for i in range(n):
        e = [F(0)] * n
        e[i] = F(1)
        aug.append((tuple(e), -BIG))
        e2 = [F(0)] * n
        e2[i] = F(-1)
        aug.append((tuple(e2), -BIG))
    verts = vertices(aug, n)
    if not verts:
        return None
    best = None
    best_set = []
    for x in verts:
        val = sum(o * xi for o, xi in zip(obj, x))
        if best is None or val > best:
            best = val
            best_set = [x]
        elif val == best:
            best_set.append(x)
    if not any(all(abs(c) < SHELL for c in x) for x in best_set):
        raise RuntimeError("lp_max: optimum touches artificial shell; "
                           "possible unboundedness")
    return best


# --------------------------------------------------------------------------
# Registered F2 conventions
# --------------------------------------------------------------------------

D = 3  # ambient dimension


def dim_region(entries, d=D):
    """Dimension of {sigma_i * form_i(x) >= 0} in R^d; None if empty.

    Rows come from the entries (a pinned entry appears twice, sigma +1/-1).
    Every region used in this audit contains the six box rows, hence is
    bounded: nonempty <=> some basic feasible solution exists.
    """
    rows = []
    for form, sigma in entries:
        a = tuple(sigma * form[j] for j in range(d))
        b = -sigma * form[d]
        rows.append((a, b))
    verts = vertices(rows, d)
    if not verts:
        return None
    if len(verts) == 1:
        return 0
    x0 = verts[0]
    diffs = [[v[j] - x0[j] for j in range(d)] for v in verts[1:]]
    return rank(diffs, d)


def node_margin_box(entries, x0, Z):
    """Registered F2 margin at a walk node.  k = len(Z), d = 3.

    Slice x = x0 + Z.w.  Entry restricted: grad_i = a.Z[i], const = a.x0 + c.
    VACUOUS iff grad == 0 and const == 0 (dropped).  No kept entries -> None.
    k = 0: min over kept of sigma*const (pure evaluation, negatives kept).
    k >= 1: box-domain rows on w; margin = max_w min over kept; empty
    domain -> None.
    """
    k = len(Z)
    kept = []
    for form, sigma in entries:
        a = form[:D]
        c = form[D]
        grad = tuple(sum(a[j] * Z[i][j] for j in range(D)) for i in range(k))
        const = sum(a[j] * x0[j] for j in range(D)) + c
        if all(g == 0 for g in grad) and const == 0:
            continue  # vacuous
        kept.append((grad, const, sigma))
    if not kept:
        return None
    if k == 0:
        return min(sigma * const for grad, const, sigma in kept)
    # domain rows: x0_j + sum_i Z[i][j] w_i in [-2, 2]
    lrows = []
    for j in range(D):
        row = tuple(Z[i][j] for i in range(k))
        lrows.append((row + (F(0),), F(-2) - x0[j]))
        lrows.append((tuple(-r for r in row) + (F(0),), x0[j] - F(2)))
    # entry rows in (w, v): sigma*grad.w + sigma*const >= v
    for grad, const, sigma in kept:
        a = tuple(sigma * g for g in grad) + (F(-1),)
        lrows.append((a, -sigma * const))
    return lp_max(lrows, k + 1, tuple([F(0)] * k) + (F(1),))


def frame_ok(forms, x0, Z):
    """Each form vanishes at x0; each gradient orthogonal to every row of Z;
    len(Z) == 3 - len(forms)."""
    if len(Z) != D - len(forms):
        return False
    for f in forms:
        if sum(f[j] * x0[j] for j in range(D)) + f[D] != 0:
            return False
        for i in range(len(Z)):
            if sum(f[j] * Z[i][j] for j in range(D)) != 0:
                return False
    return True


def slice_entry(form, sigma, x0, Z):
    """Restriction of sigma*form to the slice: (grad, const)."""
    k = len(Z)
    grad = tuple(sum(form[j] * Z[i][j] for j in range(D)) for i in range(k))
    const = sum(form[j] * x0[j] for j in range(D)) + form[D]
    return grad, const


def cross3(u, v):
    return (u[1] * v[2] - u[2] * v[1],
            u[2] * v[0] - u[0] * v[2],
            u[0] * v[1] - u[1] * v[0])


# --------------------------------------------------------------------------
# Family D3-floor setup
# --------------------------------------------------------------------------

def forms(t):
    """A, B, F as (a1,a2,a3,c) meaning a.x + c."""
    A = (F(1), F(-1), F(0), F(0))
    B = (F(-1), F(-1), t, 2 * t - 4)   # -x1-x2-4+t(x3+2)
    Ff = (F(0), F(0), F(1), 2 - t)     # x3+2-t  (constant 2-t)
    return A, B, Ff


BOX = [
    (F(1), F(0), F(0), F(2)),    # x1+2
    (F(-1), F(0), F(0), F(2)),   # 2-x1
    (F(0), F(1), F(0), F(2)),    # x2+2
    (F(0), F(-1), F(0), F(2)),   # 2-x2
    (F(0), F(0), F(1), F(2)),    # x3+2
    (F(0), F(0), F(-1), F(2)),   # 2-x3
]
BOX_ENTRIES = [(f, F(1)) for f in BOX]


def root_s(t):
    """Convention 1: s(t) = max over M' of min(A,B); LP over (x1,x2,x3,v)."""
    A, B, Ff = forms(t)
    rows = []
    for form in (A, B):
        rows.append(((form[0], form[1], form[2], F(-1)), -form[3]))
    rows.append(((F(0), F(0), F(1), F(0)), -Ff[3]))  # F >= 0
    for form in BOX:
        rows.append(((form[0], form[1], form[2], F(0)), -form[3]))
    return lp_max(rows, 4, (F(0), F(0), F(0), F(1)))


def pin(form):
    return [(form, F(1)), (form, F(-1))]


def node_x0Z(t):
    A, B, Ff = forms(t)
    x0A, ZA = (F(0), F(0), F(0)), ((F(1), F(1), F(0)), (F(0), F(0), F(1)))
    x0B, ZB = (F(-2), F(-2), F(-2)), ((t / 2, t / 2, F(1)),)
    x0N, ZN = (F(-2), F(-2), F(-2) + t), ((F(1), F(1), F(0)),)
    x0L, ZL = (F(-2) + t * t / 2, F(-2) + t * t / 2, F(-2) + t), ()
    return (x0A, ZA), (x0B, ZB), (x0N, ZN), (x0L, ZL)


# --------------------------------------------------------------------------
# Expected tables (audit brief), cross-checked first-hand against the note's
# Part B (l1)-(l6) statements (M007 §6.7, lines 4236-4296).
# --------------------------------------------------------------------------

EXP = {
    's':       (F(0), F(0), F(0), F(1, 2), F(1)),
    'rootdim': (0, 0, 1, 3, 3),
    'Mpdim':   (3, 3, 3, 3, 3),
    'Adim':    (0, 0, 1, 2, 2),
    'Am':      (F(0), F(0), F(0), F(4, 13), F(4, 7)),
    'Bdim':    (0, 0, 1, 1, 1),
    'Bm':      (F(0), F(0), F(2), F(4, 9), F(4, 5)),
    'Ndim':    (None, None, 0, 1, 1),
    'Nm':      (None, None, F(0), F(1, 48), F(1, 12)),
    'Ldim':    (None, None, 0, 0, 0),
    'Lm':      (F(-1, 2), F(-1, 4), F(4), F(1, 32), F(1, 8)),
}

# E35-12: tables transcribed SEPARATELY from the note text (lines 4236-4296):
#  (l1) s+ = 2t, s- = 0 -> (0,0,0,1/2,1); root dims (0,0,1,3,3)
#  (l2) branch_A dims (0,0,1,2,2); margins (0,0,0,4/13,4/7)
#  (l3) branch_B dims (0,0,1,1,1); margins (0,0,2,4/9,4/5)
#  (l4) N dims (None,None,0,1,1); margins (None,None,0,1/48,1/12)
#  (l5) LEAF dims (None,None,0,0,0); margins (-1/2,-1/4,4,1/32,1/8)
#  (l5) leaf slacks re-enter at (t^2/2, t^2/2, t)
NOTE = {
    's':       (F(0), F(0), F(0), F(1, 2), F(1)),
    'rootdim': (0, 0, 1, 3, 3),
    'Adim':    (0, 0, 1, 2, 2),
    'Am':      (F(0), F(0), F(0), F(4, 13), F(4, 7)),
    'Bdim':    (0, 0, 1, 1, 1),
    'Bm':      (F(0), F(0), F(2), F(4, 9), F(4, 5)),
    'Ndim':    (None, None, 0, 1, 1),
    'Nm':      (None, None, F(0), F(1, 48), F(1, 12)),
    'Ldim':    (None, None, 0, 0, 0),
    'Lm':      (F(-1, 2), F(-1, 4), F(4), F(1, 32), F(1, 8)),
}


# --------------------------------------------------------------------------
# Main audit
# --------------------------------------------------------------------------

def fmt(v):
    if v is None:
        return "None"
    if isinstance(v, (tuple, list)):
        return "(" + ", ".join(fmt(x) for x in v) + ")"
    if isinstance(v, Fraction):
        return str(v)
    return str(v)


def main():
    L = []
    n_pass = [0]
    n_fail = [0]

    def out(s=""):
        L.append(s)

    def emit(s=""):
        L.append(s)
        print(s)

    def check(label, got, exp):
        ok = (got == exp)
        if ok:
            n_pass[0] += 1
        else:
            n_fail[0] += 1
        emit("[{}] {}: computed {} expected {}".format(
            "MATCH" if ok else "MISMATCH", label, fmt(got), fmt(exp)))

    def info(label, got=None):
        if got is None:
            emit("[INFO] {}".format(label))
        else:
            emit("[INFO] {}: {}".format(label, fmt(got)))

    # ---- compute everything ------------------------------------------------
    computed = {key: [] for key in EXP}
    computed['cross'] = []
    census = []       # per t: (x1+2 class, x2+2 class)
    slacks = []       # per t: (x1+2, x2+2, x3+2) at r(t)
    frames = {'A': [], 'B': [], 'N': [], 'L': []}

    for t in TS:
        A, B, Ff = forms(t)
        (x0A, ZA), (x0B, ZB), (x0N, ZN), (x0L, ZL) = node_x0Z(t)

        computed['s'].append(root_s(t))
        computed['rootdim'].append(
            dim_region([(A, F(1)), (B, F(1)), (Ff, F(1))] + BOX_ENTRIES))
        computed['Mpdim'].append(dim_region([(Ff, F(1))] + BOX_ENTRIES))
        computed['cross'].append(cross3(A[:3], B[:3]))

        computed['Adim'].append(
            dim_region(pin(A) + [(B, F(1)), (Ff, F(1))] + BOX_ENTRIES))
        computed['Am'].append(
            node_margin_box([(B, F(1)), (Ff, F(1))] + BOX_ENTRIES, x0A, ZA))

        computed['Bdim'].append(
            dim_region(pin(A) + pin(B) + [(Ff, F(1))] + BOX_ENTRIES))
        computed['Bm'].append(
            node_margin_box([(Ff, F(1))] + BOX_ENTRIES, x0B, ZB))

        computed['Ndim'].append(
            dim_region(pin(A) + [(B, F(1))] + pin(Ff) + BOX_ENTRIES))
        computed['Nm'].append(
            node_margin_box([(B, F(1))] + BOX_ENTRIES, x0N, ZN))

        computed['Ldim'].append(
            dim_region(pin(A) + pin(B) + pin(Ff) + BOX_ENTRIES))
        computed['Lm'].append(node_margin_box(BOX_ENTRIES, x0L, ZL))

        # census of x1+2, x2+2 on the branch_B line
        cens_t = []
        for form in (BOX[0], BOX[2]):  # x1+2, x2+2
            grad, const = slice_entry(form, F(1), x0B, ZB)
            if all(g == 0 for g in grad) and const == 0:
                cens_t.append("vacuous")
            elif any(g != 0 for g in grad):
                cens_t.append("kept-varying")
            else:
                cens_t.append("kept-constant")
        census.append(tuple(cens_t))

        # leaf slacks at r(t)
        slacks.append((sum(BOX[0][j] * x0L[j] for j in range(D)) + BOX[0][D],
                       sum(BOX[2][j] * x0L[j] for j in range(D)) + BOX[2][D],
                       sum(BOX[4][j] * x0L[j] for j in range(D)) + BOX[4][D]))

        frames['A'].append(frame_ok([A], x0A, ZA))
        frames['B'].append(frame_ok([A, B], x0B, ZB))
        frames['N'].append(frame_ok([A, Ff], x0N, ZN))
        frames['L'].append(frame_ok([A, B, Ff], x0L, ZL))

    tstr = {t: str(t) for t in TS}

    emit("E35 audit recompute — M007 §6.7 (λ18) family D3-floor")
    emit("exact Fractions; fresh implementation; t-grid = (-1/2,-1/4,0,1/4,1/2)")
    emit("")

    # frame checks (load-bearing per the note's Part C)
    emit("--- frame checks (all four nodes, all five t) ---")
    for i, t in enumerate(TS):
        check("frame branch_A t={}".format(tstr[t]), frames['A'][i], True)
        check("frame branch_B t={}".format(tstr[t]), frames['B'][i], True)
        check("frame N t={}".format(tstr[t]), frames['N'][i], True)
        check("frame LEAF t={}".format(tstr[t]), frames['L'][i], True)
    emit("")

    # E35-1 root s
    emit("--- E35-1: root s table + closed form ---")
    for i, t in enumerate(TS):
        check("E35-1 s t={}".format(tstr[t]), computed['s'][i], EXP['s'][i])
        cf = 2 * t if t > 0 else F(0)
        check("E35-1 closed-form s t={}".format(tstr[t]),
              computed['s'][i], cf)
    # informational witness check (note l1: witness (-2+2t,-2,2))
    for i, t in enumerate(TS):
        if t > 0:
            A, B, Ff = forms(t)
            w = (F(-2) + 2 * t, F(-2), F(2))
            Av = sum(A[j] * w[j] for j in range(D)) + A[D]
            Bv = sum(B[j] * w[j] for j in range(D)) + B[D]
            Fv = sum(Ff[j] * w[j] for j in range(D)) + Ff[D]
            inbox = all(F(-2) <= w[j] <= F(2) for j in range(D))
            info("E35-1 witness t={}: A={}, B={}, F={}, in-box={}".format(
                tstr[t], Av, Bv, Fv, inbox))
    emit("")

    # E35-2 root dims
    emit("--- E35-2: root dims ---")
    for i, t in enumerate(TS):
        check("E35-2 root dim t={}".format(tstr[t]),
              computed['rootdim'][i], EXP['rootdim'][i])
    emit("")

    # E35-3 M' dims + cross product
    emit("--- E35-3: M' dims + cross product ---")
    for i, t in enumerate(TS):
        check("E35-3 M' dim t={}".format(tstr[t]),
              computed['Mpdim'][i], EXP['Mpdim'][i])
        check("E35-3 gradA x gradB t={}".format(tstr[t]),
              computed['cross'][i], (-t, -t, F(-2)))
    emit("")

    # E35-4 branch_A
    emit("--- E35-4: branch_A dims + margins + closed form ---")
    for i, t in enumerate(TS):
        check("E35-4 A dim t={}".format(tstr[t]),
              computed['Adim'][i], EXP['Adim'][i])
        check("E35-4 A margin t={}".format(tstr[t]),
              computed['Am'][i], EXP['Am'][i])
        if t >= 0:
            check("E35-4 closed-form 4t/(3+t) t={}".format(tstr[t]),
                  computed['Am'][i], 4 * t / (3 + t))
    emit("")

    # E35-5 branch_B
    emit("--- E35-5: branch_B dims + margins + closed form ---")
    for i, t in enumerate(TS):
        check("E35-5 B dim t={}".format(tstr[t]),
              computed['Bdim'][i], EXP['Bdim'][i])
        check("E35-5 B margin t={}".format(tstr[t]),
              computed['Bm'][i], EXP['Bm'][i])
        if t > 0:
            check("E35-5 closed-form 4t/(2+t) t={}".format(tstr[t]),
                  computed['Bm'][i], 4 * t / (2 + t))
    emit("")

    # E35-6 branch_B census
    emit("--- E35-6: branch_B census (x1+2, x2+2 on the line) ---")
    for i, t in enumerate(TS):
        exp = ("vacuous", "vacuous") if t == 0 else ("kept-varying",
                                                     "kept-varying")
        check("E35-6 census t={}".format(tstr[t]), census[i], exp)
        if t == 0:
            grad, const = slice_entry(BOX[0], F(1), node_x0Z(t)[1][0],
                                     node_x0Z(t)[1][1])
            info("E35-6 t=0 restricted x1+2: grad={} const={}".format(
                fmt(grad), fmt(const)))
        else:
            grad, const = slice_entry(BOX[0], F(1), node_x0Z(t)[1][0],
                                       node_x0Z(t)[1][1])
            info("E35-6 t={} restricted x1+2: grad={} const={}".format(
                tstr[t], fmt(grad), fmt(const)))
    emit("")

    # E35-7 N
    emit("--- E35-7: N dims + margins + closed form ---")
    for i, t in enumerate(TS):
        check("E35-7 N dim t={}".format(tstr[t]),
              computed['Ndim'][i], EXP['Ndim'][i])
        check("E35-7 N margin t={}".format(tstr[t]),
              computed['Nm'][i], EXP['Nm'][i])
        if t > 0:
            check("E35-7 closed-form t^2/3 t={}".format(tstr[t]),
                  computed['Nm'][i], t * t / 3)
    emit("")

    # E35-8 LEAF
    emit("--- E35-8: LEAF frame (point identity) + dims + margins ---")
    for i, t in enumerate(TS):
        A, B, Ff = forms(t)
        x0L = node_x0Z(t)[3][0]
        Av = sum(A[j] * x0L[j] for j in range(D)) + A[D]
        Bv = sum(B[j] * x0L[j] for j in range(D)) + B[D]
        Fv = sum(Ff[j] * x0L[j] for j in range(D)) + Ff[D]
        info("E35-8 point identity t={}: A(r)={} B(r)={} F(r)={}".format(
            tstr[t], Av, Bv, Fv))
        check("E35-8 LEAF dim t={}".format(tstr[t]),
              computed['Ldim'][i], EXP['Ldim'][i])
        check("E35-8 LEAF margin t={}".format(tstr[t]),
              computed['Lm'][i], EXP['Lm'][i])
    emit("")

    # E35-9 leaf slacks
    emit("--- E35-9: leaf slack laws at r(t) ---")
    for i, t in enumerate(TS):
        check("E35-9 slacks t={}".format(tstr[t]),
              slacks[i], (t * t / 2, t * t / 2, t))
    emit("")

    # E35-10 all-quiet-collapse chain
    emit("--- E35-10: all-quiet-collapse chain at t in {-1/2, -1/4} ---")
    for i, t in enumerate(TS):
        if t in (F(-1, 2), F(-1, 4)):
            check("E35-10 s=0 t={}".format(tstr[t]),
                  computed['s'][i], F(0))
            check("E35-10 mA=0 t={}".format(tstr[t]),
                  computed['Am'][i], F(0))
            check("E35-10 mB=0 t={}".format(tstr[t]),
                  computed['Bm'][i], F(0))
            check("E35-10 N dim None t={}".format(tstr[t]),
                  computed['Ndim'][i], None)
            check("E35-10 N margin None t={}".format(tstr[t]),
                  computed['Nm'][i], None)
            check("E35-10 leaf margin = t t={}".format(tstr[t]),
                  computed['Lm'][i], t)
    emit("")

    # E35-11 slope identities
    emit("--- E35-11: slope identities ---")
    s = {t: computed['s'][i] for i, t in enumerate(TS)}
    mA = {t: computed['Am'][i] for i, t in enumerate(TS)}
    mB = {t: computed['Bm'][i] for i, t in enumerate(TS)}
    mN = {t: computed['Nm'][i] for i, t in enumerate(TS)}
    mL = {t: computed['Lm'][i] for i, t in enumerate(TS)}
    q = F(1, 4)
    check("E35-11 (s(1/4)-s(0))/(1/4)",
          (s[q] - s[0]) / q, F(2))
    check("E35-11 (mA(1/4)-mA(0))/(1/4)",
          (mA[q] - mA[0]) / q, F(16, 13))
    check("E35-11 (mB(0)-mB(1/4))/(1/4)",
          (mB[0] - mB[q]) / q, F(56, 9))
    check("E35-11 mN(1/4)/(1/4)", mN[q] / q, F(1, 12))
    check("E35-11 (mL(0)-mL(1/4))/(1/4)",
          (mL[0] - mL[q]) / q, F(127, 8))
    check("E35-11 (mL(0)-mL(-1/4))/(1/4)",
          (mL[0] - mL[F(-1, 4)]) / q, F(17))
    check("E35-11 (mL(0)-mL(-1/2))/(1/2)",
          (mL[0] - mL[F(-1, 2)]) / F(1, 2), F(9))
    emit("")

    # E35-12 note Part B cross-check
    emit("--- E35-12: note Part B (l1)-(l6) table cross-check ---")
    prose_discrepancy = False
    for key in ('s', 'rootdim', 'Adim', 'Am', 'Bdim', 'Bm',
                'Ndim', 'Nm', 'Ldim', 'Lm'):
        agree = (NOTE[key] == EXP[key])
        if not agree:
            prose_discrepancy = True
        check("E35-12 note-vs-brief transcription {}".format(key),
              NOTE[key] if agree else (NOTE[key], EXP[key]), EXP[key])
        check("E35-12 computed-vs-note {}".format(key),
              tuple(computed[key]), NOTE[key])
    emit("")

    emit("--- summary ---")
    emit("checks passed: {}".format(n_pass[0]))
    emit("checks failed: {}".format(n_fail[0]))
    emit("verdict: {}".format("PASS" if n_fail[0] == 0 else "FAIL"))


if __name__ == "__main__":
    main()
