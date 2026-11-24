#!/usr/bin/env python3
"""E33 INDEPENDENT recompute — M007 §6.7 (λ16), d=3 dihedral edge-segment
laws, family D1 (registered from m007_sidefree_probe18.py).

No repo modules imported. Exact arithmetic only (fractions.Fraction).
Exact LPs by vertex enumeration: max c.y s.t. rows.y >= rhs, all m-subsets,
exact Gaussian solve, full feasibility check. Affine dims via implicit-
equality detection (max of each row over the polytope == its rhs) + rank.

Setup: box [-2,2]^3, t-grid {-1/2,-1/4,0,1/4,1/2},
A = x1 - x2 + t(x3-1), B = -x1 - x2 - 4 + t(x3-1), cap C: 1+t-x3 >= 0,
region = box ∩ {x3 <= 1+t}.
"""
from fractions import Fraction as F
from itertools import combinations

TS = (F(-1, 2), F(-1, 4), F(0), F(1, 4), F(1, 2))

# ---------- exact linear algebra ----------

def solve_square(rows, rhs):
    """Exact solve of n x n system. None if singular."""
    n = len(rows)
    aug = [list(rows[i]) + [rhs[i]] for i in range(n)]
    for col in range(n):
        piv = None
        for r in range(col, n):
            if aug[r][col] != 0:
                piv = r
                break
        if piv is None:
            return None
        aug[col], aug[piv] = aug[piv], aug[col]
        pv = aug[col][col]
        aug[col] = [x / pv for x in aug[col]]
        for r in range(n):
            if r != col and aug[r][col] != 0:
                fct = aug[r][col]
                aug[r] = [a - fct * b for a, b in zip(aug[r], aug[col])]
    return [aug[i][n] for i in range(n)]


def lp_max(obj, cons):
    """max obj.y s.t. cons: [(coef_tuple, rhs)] — exact vertex enumeration."""
    n = len(obj)
    best = None
    feas = False
    for idxs in combinations(range(len(cons)), n):
        y = solve_square([list(cons[i][0]) for i in idxs],
                         [cons[i][1] for i in idxs])
        if y is None:
            continue
        if all(sum(c * v for c, v in zip(cc, y)) >= kk for (cc, kk) in cons):
            feas = True
            val = sum(c * v for c, v in zip(obj, y))
            if best is None or val > best:
                best = val
    return best if feas else None


def rank(rows):
    """Exact rank of row vectors."""
    m = [list(r) for r in rows]
    rk = 0
    ncols = len(m[0]) if m else 0
    for col in range(ncols):
        piv = None
        for r in range(rk, len(m)):
            if m[r][col] != 0:
                piv = r
                break
        if piv is None:
            continue
        m[rk], m[piv] = m[piv], m[rk]
        pv = m[rk][col]
        m[rk] = [x / pv for x in m[rk]]
        for r in range(len(m)):
            if r != rk and m[r][col] != 0:
                fct = m[r][col]
                m[r] = [a - fct * b for a, b in zip(m[r], m[rk])]
        rk += 1
    return rk


def affine_dim(cons):
    """Affine dim of nonempty bounded P = {y: rows.y >= rhs}.
    Implicit equality i : max row_i.y over P == rhs_i."""
    d = len(cons[0][0])
    implicit = []
    for (row, rhs) in cons:
        best = lp_max(list(row), cons)
        assert best is not None, "empty polytope"
        if best == rhs:
            implicit.append(row)
    return d - rank(implicit), implicit


# ---------- forms in x-space (x1,x2,x3): (a1,a2,a3,c), value a.x + c ----------

def eval_form(form, x):
    return sum(a * xi for a, xi in zip(form[:3], x)) + form[3]


def A_form(t): return (F(1), F(-1), t, -t)            # x1-x2+t(x3-1)
def B_form(t): return (F(-1), F(-1), t, -t - F(4))    # -x1-x2-4+t(x3-1)
def C_form(t): return (F(0), F(0), F(-1), F(1) + t)   # 1+t-x3

BOX_FORMS = [  # box slack forms, sigma+1
    ("x1+2",  (F(1), F(0), F(0), F(2))),
    ("2-x1",  (F(-1), F(0), F(0), F(2))),
    ("x2+2",  (F(0), F(1), F(0), F(2))),
    ("2-x2",  (F(0), F(-1), F(0), F(2))),
    ("x3+2",  (F(0), F(0), F(1), F(2))),
    ("2-x3",  (F(0), F(0), F(-1), F(2))),
]

def box_cons_x():  # box rows in 3 vars
    return [((r[0], r[1], r[2]), r[3] * F(-1)) for (_, r) in
            [(n, f) for (n, f) in BOX_FORMS]]

# ---------- node machinery (written independently) ----------

def restrict(form, x0, Z):
    """Restricted (grad, const) of form on {x = x0 + sum w_j Z[j]}."""
    grad = tuple(sum(form[k] * z[k] for k in range(3)) for z in Z)
    return grad, eval_form(form, x0)


def node_margin(entries, x0, Z):
    """Registered node margin, reimplemented: entries = [(name, form)]
    (all sigma+1 here). Drop entries whose restricted form is == 0
    (value-based vacuity: grad == 0 AND const == 0). k >= 1: max over
    slice ∩ box of min over kept entries (box rows as DOMAIN cons);
    k = 0: min over kept values at the point."""
    k = len(Z)
    kept = []
    for (name, form) in entries:
        grad, const = restrict(form, x0, Z)
        if any(g != 0 for g in grad) or const != 0:
            kept.append((name, grad, const))
    dropped = [nm for (nm, form) in entries
               if nm not in [n for (n, _, _) in kept]]
    if k == 0:
        if not kept:
            return None, [], []
        return min(const for (_, _, const) in kept), kept, dropped
    cons = []
    for (_, grad, const) in kept:
        cons.append((tuple(grad) + (F(-1),), -const))
    for j in range(3):  # box domain rows on full coordinates
        rowp = tuple(Z[i][j] for i in range(k)) + (F(0),)
        cons.append((rowp, F(-2) - x0[j]))            # x_j >= -2
        rown = tuple(-Z[i][j] for i in range(k)) + (F(0),)
        cons.append((rown, x0[j] - F(2)))             # x_j <= 2
    obj = tuple([F(0)] * k) + (F(1),)
    m = lp_max(obj, cons)
    return m, kept, dropped


# ---------- STEP 1: root s(t) ----------

def root_s(t):
    cons = []  # vars (x1,x2,x3,v)
    for form in (A_form(t), B_form(t)):
        cons.append((form[:3] + (F(-1),), -form[3]))   # entry - v >= 0
    cons.append(((F(0), F(0), F(-1), F(0)), -(F(1) + t)))  # cap
    for (_, f) in BOX_FORMS:
        cons.append(((f[0], f[1], f[2], F(0)), -f[3]))
    return lp_max((F(0), F(0), F(0), F(1)), cons)


# ---------- main ----------

def main():
    out = []
    P = out.append

    P("=" * 72)
    P("E33 independent recompute — M007 (lambda16), family D1")
    P("=" * 72)

    reg_s = {F(-1, 2): F(3, 2), F(-1, 4): F(3, 4), F(0): F(0),
             F(1, 4): F(1, 16), F(1, 2): F(1, 4)}
    reg_rdim = {F(-1, 2): 3, F(-1, 4): 3, F(0): 1, F(1, 4): 3, F(1, 2): 3}
    reg_bB = {F(-1, 2): F(1), F(-1, 4): F(3, 5), F(0): F(3, 2),
              F(1, 4): F(1, 20), F(1, 2): F(1, 6)}
    reg_leaf = {F(-1, 2): F(1, 4), F(-1, 4): F(1, 16), F(0): F(1),
                F(1, 4): F(1, 16), F(1, 2): F(1, 4)}

    ok = True

    # ---- Step 1: root s + witnesses
    P("")
    P("STEP 1 — root s(t) = max over region of min(A,B)  [4-var exact LP]")
    s_tab = {}
    for t in TS:
        s = root_s(t)
        s_tab[t] = s
        law = (t * t) if t > 0 else (F(-3) * t if t < 0 else F(0))
        st = "OK" if (s == reg_s[t] and s == law) else "MISMATCH"
        if st != "OK":
            ok = False
        P(f"  t={t}: LP s = {s};  law (t^2 up / -3t down / 0) = {law};"
          f"  registered = {reg_s[t]}  -> {st}")
    for t in TS:
        if t < 0:
            xw = (F(-2), F(-2), F(-2))
            want = -3 * t
        else:
            xw = (F(-2), F(-2), F(1) + t)
            want = t * t
        av, bv = eval_form(A_form(t), xw), eval_form(B_form(t), xw)
        inreg = all(x >= -2 and x <= 2 for x in xw) and xw[2] <= 1 + t
        st = "OK" if (av == bv == want == s_tab[t] and inreg) else "MISMATCH"
        if st != "OK":
            ok = False
        P(f"  witness t={t}: x={xw} in-region={inreg}, A={av}, B={bv}"
          f"  -> {st}")

    # ---- Step 2: root dims (R_M = region ∩ {A>=0} ∩ {B>=0}), affine dim
    P("")
    P("STEP 2 — root dims: affine dim of R_M = {A>=0,B>=0,C>=0} ∩ box")
    for t in TS:
        cons = [((F(1), F(-1), t), t), ((F(-1), F(-1), t), t + F(4)),
                ((F(0), F(0), F(-1)), -(F(1) + t))] + box_cons_x()
        dim, implicit = affine_dim(cons)
        st = "OK" if dim == reg_rdim[t] else "MISMATCH"
        if st != "OK":
            ok = False
        names = []
        for row in implicit:
            for (nm, f) in [("A", A_form(t)), ("B", B_form(t)),
                             ("C", C_form(t))] + BOX_FORMS:
                if list(f[:3]) == list(row):
                    names.append(nm)
        P(f"  t={t}: dim(R_M) = {dim}; registered = {reg_rdim[t]}"
          f"  -> {st};  implicit equalities: {names}")
    # t=0 segment claim: x1=x2=-2 forced; x3 range exactly [-2, 1]
    cons0 = [((F(1), F(-1), F(0)), F(0)), ((F(-1), F(-1), F(0)), F(4)),
             ((F(0), F(0), F(-1)), F(-1))] + box_cons_x()
    xmax1 = lp_max((F(1), F(0), F(0)), cons0)   # max x1  (want -2)
    xmax2 = lp_max((F(0), F(1), F(0)), cons0)   # max x2  (want -2)
    x3lo = -lp_max((F(0), F(0), F(-1)), cons0)
    x3hi = lp_max((F(0), F(0), F(1)), cons0)
    st = "OK" if (xmax1 == -2 and xmax2 == -2 and x3lo == -2
                  and x3hi == 1) else "MISMATCH"
    if st != "OK":
        ok = False
    P(f"  t=0 segment claim: max(x1)={xmax1}, max(x2)={xmax2} (both"
      f" -2 => x1=x2=-2 forced), x3 range = [{x3lo}, {x3hi}]"
      f"  (want [-2,1])  -> {st}")
    # bonus: region (M') dim, registered 3 for all t
    for t in TS:
        cons = [((F(0), F(0), F(-1)), -(F(1) + t))] + box_cons_x()
        dim, _ = affine_dim(cons)
        if dim != 3:
            ok = False
        P(f"  bonus t={t}: region (M') dim = {dim} (registered 3)")

    # ---- Step 3: branch_A (pin A): slice, t-cancellation, margin
    P("")
    P("STEP 3 — branch_A margin (pin A; slice {A=0}; entries B, C, box)")
    # my frame: x = (s1, s1 + t(s2-1), s2); x0=(0,-t,0), Z rows below
    for t in TS:
        x0A = (F(0), -t, F(0))
        ZA = ((F(1), F(1), F(0)), (F(0), t, F(1)))
        # frame check: A vanishes on the slice
        for s in [(F(0), F(0)), (F(1), F(-1)), (F(-1), F(2)),
                  (F(3, 2), F(-5, 2))]:
            x = [x0A[j] + s[0] * ZA[0][j] + s[1] * ZA[1][j]
                 for j in range(3)]
            assert eval_form(A_form(t), x) == 0, "frame fail"
        # t-cancellation of B on the slice
        gB, cB = restrict(B_form(t), x0A, ZA)
        cancel_ok = (gB == (F(-2), F(0)) and cB == F(-4))
        # direct sample cross-check of the cancellation
        samp_ok = True
        for s1 in (F(-2), F(-1), F(0), F(1), F(2)):
            for s2 in (F(-2), F(-1), F(0), F(1), F(2)):
                x = (s1, s1 + t * (s2 - 1), s2)
                if eval_form(B_form(t), x) != -2 * s1 - 4:
                    samp_ok = False
        entA = [("B", B_form(t)), ("C", C_form(t))] + \
               [(nm, f) for (nm, f) in BOX_FORMS]
        mA, kept, dropped = node_margin(entA, x0A, ZA)
        st = "OK" if (mA == 0 and cancel_ok and samp_ok) else "MISMATCH"
        if st != "OK":
            ok = False
        P(f"  t={t}: margin = {mA} (registered 0); B|slice grad={gB},"
          f" const={cB} (t-cancel: {cancel_ok}, samples: {samp_ok});"
          f" dropped: {dropped}  -> {st}")

    # ---- Step 4: branch_B (pin A,B): the line, margins
    P("")
    P("STEP 4 — branch_B margin (pin A,B; line entries C, box)")
    for t in TS:
        x0B = (F(-2), F(-2) - t, F(0))
        ZB = ((F(0), t, F(1)),)   # param s = x3: x = (-2, -2+t(s-1), s)
        # frame check: A and B vanish on the line
        for s in (F(0), F(1), F(-1), F(3, 2)):
            x = [x0B[j] + s * ZB[0][j] for j in range(3)]
            assert eval_form(A_form(t), x) == 0, "A frame fail"
            assert eval_form(B_form(t), x) == 0, "B frame fail"
        entB = [("C", C_form(t))] + [(nm, f) for (nm, f) in BOX_FORMS]
        mB, kept, dropped = node_margin(entB, x0B, ZB)
        st = "OK" if mB == reg_bB[t] else "MISMATCH"
        if st != "OK":
            ok = False
        P(f"  t={t}: margin = {mB}; registered = {reg_bB[t]}"
          f"  -> {st};  dropped (vacuous): {dropped}")
        # crossing-law cross-checks
        if t > 0:
            cr = t * t / (1 + t)      # C ∩ x2+2 crossing
            P(f"      up-side C∩(x2+2) crossing value t^2/(1+t) = {cr}"
              f"  (== margin: {cr == mB})")
        if t < 0:
            x3c = (t + 2) / (t - 1)   # x2+2 ∩ (x3+2) crossing
            cr = x3c + 2
            P(f"      down-side (x2+2)∩(x3+2) crossing value = {cr}"
              f"  (== margin: {cr == mB})")
        if t == 0:
            P(f"      t=0 tent min(x3+2, 1-x3) peak = {F(3, 2)}"
              f"  (== margin: {F(3, 2) == mB})")

    # ---- Step 5: branch_B census
    P("")
    P("STEP 5 — branch_B census (x1+2 and x2+2 on the line)")
    for t in TS:
        x0B = (F(-2), F(-2) - t, F(0))
        ZB = ((F(0), t, F(1)),)
        g1, c1 = restrict((F(1), F(0), F(0), F(2)), x0B, ZB)
        v1 = (not any(g1)) and c1 == 0     # x1+2 identically 0 on line
        g2, c2 = restrict((F(0), F(1), F(0), F(2)), x0B, ZB)
        v2 = (not any(g2)) and c2 == 0
        # max of x2+2 over line ∩ box
        cons = []
        x2p = tuple(ZB[i][1] for i in range(1))   # x2 = -2-t + t*s
        cons.append((x2p, F(-2) - x0B[1]))
        cons.append((tuple(-a for a in x2p), x0B[1] - F(2)))
        cons.append(((F(1),), F(-2) - x0B[2]))
        cons.append(((F(-1),), x0B[2] - F(2)))
        g2w = (g2[0],)
        mx2 = lp_max(g2w, cons)
        st = "OK" if v1 else "MISMATCH"
        if not v1:
            ok = False
        P(f"  t={t}: x1+2 vacuous (≡0 on line): {v1} (want True) -> {st};"
          f"  x2+2: vacuous={v2}, max over line∩box = {mx2}"
          f"  ({'live' if not v2 else 'vacuous'})")
    t0, tq = F(0), F(1, 4)
    P(f"  census requirements: t=0 x2+2 vacuous (want True);"
      f"  t=1/4 x2+2 live (want True) — see lines above.")

    # ---- Step 6: N (pin A,C): the chord, margins
    P("")
    P("STEP 6 — N margin (pin A,C; chord entries B, box)")
    for t in TS:
        x0N = (-t * t, F(0), F(1) + t)
        ZN = ((F(1), F(1), F(0)),)   # param w = x2: x = (w-t^2, w, 1+t)
        # frame check: A, C vanish on the chord
        for s in (F(-2), F(0), F(1), F(3, 2)):
            x = [x0N[j] + s * ZN[0][j] for j in range(3)]
            assert eval_form(A_form(t), x) == 0, "A frame fail"
            assert eval_form(C_form(t), x) == 0, "C frame fail"
        gB, cB = restrict(B_form(t), x0N, ZN)
        g1, c1 = restrict((F(1), F(0), F(0), F(2)), x0N, ZN)
        bchord_ok = (gB == (F(-2),) and cB == -F(4) + 2 * t * t)
        x1chord_ok = (g1 == (F(1),) and c1 == F(2) - t * t)
        entN = [("B", B_form(t))] + [(nm, f) for (nm, f) in BOX_FORMS]
        mN, kept, dropped = node_margin(entN, x0N, ZN)
        # endpoint evaluation at w = -2+t^2
        wend = -F(2) + t * t
        pt = (wend - t * t, wend, F(1) + t)
        Bv = eval_form(B_form(t), pt)
        x1v = pt[0] + 2
        others = {nm: eval_form(f, pt) for (nm, f) in BOX_FORMS
                  if nm not in ("x1+2",)}
        endp_ok = (Bv == 0 and x1v == 0 and
                  all(v >= 0 for v in others.values()) and
                  -2 <= pt[0] <= 2 and -2 <= pt[1] <= 2)
        st = "OK" if (mN == 0 and bchord_ok and x1chord_ok and
                      endp_ok) else "MISMATCH"
        if st != "OK":
            ok = False
        P(f"  t={t}: margin = {mN} (registered 0); B|chord = {gB[0]}w"
          f" {cB} (law -2w-4+2t^2: {bchord_ok}); x1+2|chord = w + ({c1})"
          f" (law w-t^2+2: {x1chord_ok}); endpoint w=-2+t^2:"
          f" B={Bv}, x1+2={x1v}, all box slacks >= 0: "
          f"{all(v >= 0 for v in others.values())}  -> {st}")

    # ---- Step 7: LEAF (pin A,C,B): the point q(t)
    P("")
    P("STEP 7 — LEAF margin (pin A,C,B; point q(t); entries: box only)")
    for t in TS:
        # exact solve of A=B=C=0 by my own 3x3 Gaussian
        M = [[F(1), F(-1), t], [F(-1), F(-1), t], [F(0), F(0), F(-1)]]
        rhs = [t, t + F(4), -(F(1) + t)]
        q = solve_square(M, rhs)
        q_ok = (q == [F(-2), F(-2) + t * t, F(1) + t])
        inbox = all(-2 <= c <= 2 for c in q)
        x0L = tuple(q)
        entL = [(nm, f) for (nm, f) in BOX_FORMS]
        mL, kept, dropped = node_margin(entL, x0L, ())
        vals = {nm: const for (nm, _, const) in kept}
        st = "OK" if (mL == reg_leaf[t] and q_ok and inbox) else "MISMATCH"
        if st != "OK":
            ok = False
        P(f"  t={t}: q = {tuple(str(c) for c in q)} (=(-2,-2+t^2,1+t):"
          f" {q_ok}, in box: {inbox}); margin = {mL};"
          f" registered = {reg_leaf[t]}  -> {st}")
        P(f"      kept entries/values: "
          f"{ {k: str(v) for k, v in vals.items()} };"
          f" dropped (vacuous): {dropped}")
        if t == 0:
            want0 = min(F(4), F(4), F(3), F(1))
            P(f"      t=0 kept constants (4,4,3,1) check: "
              f"sorted kept = {sorted(vals.values())}, min = {mL}"
              f" (want exactly 1: {mL == 1 and want0 == 1})")
        if t == F(1, 4):
            P(f"      t=1/4 value exactly 1/16: {mL == F(1, 16)}")

    P("")
    P("OVERALL: " + ("ALL MATCH" if ok else "MISMATCH PRESENT"))
    print("\n".join(out))


if __name__ == "__main__":
    main()
