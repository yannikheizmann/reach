#!/usr/bin/env python3
"""E41 recompute — the (λ24)/addendum-16 machine laws.

MAIN-AGENT FRESH-IMPLEMENTATION fallback (one subagent launch
per the standing discipline; separate e41_sub_* files). Fresh
stdlib-only exact recomputation: NO imports of any
m007_sidefree_probe* module or repo code. The auditor re-derives
the D4 walk data from the family forms; the transcribed
BM_TAB/BDIM/NFDIM/LFM/LGM literals below are COMPARISON
TARGETS ONLY.

Targets (M007 §6.7 addendum 16, the bracketed machine claims):
  Part A: the two conventions — (i) firing = the margin event;
  (ii) per-t-slice-identical vacuity drops. Machine: the
  branch_B θ₀-slice is edge-hosted (x₁ = x₂ = −2 identically);
  the two wall slacks dropped at t=0 give BM_TAB[F(0)][0] = 1;
  the pointwise-0 slacks at the collapsed point w=0 are NOT
  dropped (BM_TAB[F(0)] down = 0).
  Part C: the child-trace machine check at c₀ ∈ {0, −2}:
  p* = the branch_A t=0 maximizer = the box corner (−2,−2,−2);
  p* ∈ R_N(0); p* ∈ R_{C_B}(0), p* ∈ R_{C_F}(0); the active
  matrix entries at p* = {B, F} (H1); the dim patterns
  BDIM[F(0)] = (0,0,1,1,1), BDIM[F(−2)] = (1,1,1,None,None),
  NFDIM[F(0)] = (None,None,0,1,1) — non-constant; the
  (down, θ₀, up) triples (0,1,1) [e=B] and (None,0,1) [e=F];
  the I4 contrast: dim R(θ₀) = 1 DESPITE the kept-tent value
  V = t_C(0) = 1 > 0.
  Part D: the (c1′) window — the hosting slack x₁+2|slice =
  a(t) + b(t)·w with a(0) = b(0) = 0, degrees ≤ 2; the O(t)
  window over slice∩box; the firing divergences
  |BM_TAB[F(0)]down − 1|/|t| and |BM_TAB[F(−2)]up − 1|/|t|.
  Part B: the redundant leaf backstops LFM down = t,
  LGM down = t − t²/2 with |m(t) − m(0)|/|t| → ∞.
"""
from fractions import Fraction as F
from itertools import combinations

TS = (F(-1, 2), F(-1, 4), F(0), F(1, 4), F(1, 2))

RESULTS = []


def check(label, cond, detail=""):
    RESULTS.append((label, bool(cond)))
    print(("PASS  " if cond else "FAIL  ") + label +
          (f"  [{detail}]" if detail else ""))
    return bool(cond)


# ---- registered comparison targets (transcribed literals) ----
BM_TAB = {F(0): {F(-1, 2): F(0), F(-1, 4): F(0), F(0): F(1),
                 F(1, 4): F(7, 36), F(1, 2): F(3, 10)},
          F(-2): {F(-1, 2): F(2, 5), F(-1, 4): F(2, 9), F(0): F(1),
                  F(1, 4): F(-1, 4), F(1, 2): F(-1, 2)}}
BDIM_WANT = {F(0): {F(-1, 2): 0, F(-1, 4): 0, F(0): 1,
                    F(1, 4): 1, F(1, 2): 1},
             F(-2): {F(-1, 2): 1, F(-1, 4): 1, F(0): 1,
                     F(1, 4): None, F(1, 2): None}}
NFDIM_WANT = {F(0): {F(-1, 2): None, F(-1, 4): None, F(0): 0,
                     F(1, 4): 1, F(1, 2): 1}}
LFM_WANT = {F(-1, 2): F(-1, 2), F(-1, 4): F(-1, 4), F(0): F(2)}
LGM_WANT = {F(-1, 2): F(-5, 8), F(-1, 4): F(-9, 32), F(0): F(2)}

# ---- the family forms: value = a·x + c ----


def BF(c0, t):
    return ((F(-1), F(-1), t), F(-4) + 2 * t + c0 * t)


def FF(c0, t):
    return ((F(0), F(0), F(1)), F(2) - t)


def GF(c0, t):
    return ((F(0), F(0), F(-1)), -t)


AF = ((F(1), F(-1), F(0)), F(0))

SLACKS = []
for j in range(3):
    a = [F(0)] * 3
    a[j] = F(1)
    SLACKS.append((tuple(a), F(2)))            # x_j + 2
    a2 = [F(0)] * 3
    a2[j] = F(-1)
    SLACKS.append((tuple(a2), F(2)))           # 2 - x_j


def restrict(form, base, dirs):
    a, c = form
    k0 = sum(a[i] * base[i] for i in range(3)) + c
    g = tuple(sum(a[i] * dirs[m][i] for i in range(3))
              for m in range(len(dirs)))
    return g, k0


def fval(gk, w):
    g, k0 = gk
    return k0 + sum(gi * wi for gi, wi in zip(g, w))


def solve_sq(rows, rhs):
    n = len(rows)
    M = [list(rows[i]) + [rhs[i]] for i in range(n)]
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
                M[r] = [x - f * y for x, y in zip(M[r], M[col])]
    return tuple(M[i][n] for i in range(n))


def node_def(name, c0, t):
    """(k, base, dirs, entry_forms) — the walk nodes used here."""
    if name == "branch_B":
        b = c0 * t / 2 - 2
        return (1, (b, b, F(-2)), ((t / 2, t / 2, F(1)),),
                [FF(c0, t), GF(c0, t)])
    if name == "N_F":
        return (1, (F(-2), F(-2), t - 2), ((F(1), F(1), F(0)),),
                [BF(c0, t), GF(c0, t)])
    if name == "branch_A":
        return (2, (F(0), F(0), F(0)),
                ((F(1), F(1), F(0)), (F(0), F(0), F(1))),
                [BF(c0, t), FF(c0, t), GF(c0, t)])
    raise ValueError(name)


def cell_data(name, c0, t):
    """(k, walls_deduped, entries_live_deduped) as (g, k0)."""
    k, base, dirs, ents = node_def(name, c0, t)
    walls = []
    seen = set()
    for s in SLACKS:
        gk = restrict(s, base, dirs)
        if gk not in seen:
            seen.add(gk)
            walls.append(gk)
    entries = []
    eseen = set()
    for e in list(ents) + list(SLACKS):
        gk = restrict(e, base, dirs)
        if all(x == 0 for x in gk[0]) and gk[1] == 0:
            continue                        # per-t-slice vacuity drop
        if gk not in eseen:
            eseen.add(gk)
            entries.append(gk)
    return k, walls, entries


def lp_margin(name, c0, t):
    k, walls, entries = cell_data(name, c0, t)
    if not entries:
        return None
    for gk in walls:
        if all(x == 0 for x in gk[0]) and gk[1] < 0:
            return None
    rows = []
    for (g, k0) in walls:
        rows.append((tuple(g) + (F(0),), k0))
    for (g, k0) in entries:
        rows.append((tuple(g) + (F(-1),), k0))
    best = None
    for S in combinations(range(len(rows)), k + 1):
        M = [rows[i][0] for i in S]
        b = [-rows[i][1] for i in S]
        sol = solve_sq(M, b)
        if sol is None:
            continue
        if all(sum(ci * xi for ci, xi in zip(rows[i][0], sol))
               + rows[i][1] >= 0 for i in range(len(rows))):
            if best is None or sol[k] > best:
                best = sol[k]
    return best


def region_dim(name, c0, t):
    """dim of the child REGION: slice ∩ {σ-signed entries ≥ 0}
    (matrix entries + box slacks) — the k=1 interval engine."""
    k, base, dirs, ents = node_def(name, c0, t)
    assert k == 1
    lo, hi = None, None                     # w-interval bounds
    ok = True
    for e in list(ents) + list(SLACKS):
        (g, k0) = restrict(e, base, dirs)   # g is a 1-tuple
        g0, c0v = g[0], k0
        if g0 == 0:
            if c0v < 0:
                ok = False
            continue
        bnd = -c0v / g0
        if g0 > 0:
            lo = bnd if lo is None else max(lo, bnd)
        else:
            hi = bnd if hi is None else min(hi, bnd)
    if not ok:
        return None
    if lo is not None and hi is not None and lo > hi:
        return None
    if lo is not None and hi is not None and lo == hi:
        return 0
    return 1


def leaf_margin(name, c0, t):
    if name == "LEAF_F":
        pins = [AF, BF(c0, t), FF(c0, t)]
        ents = [GF(c0, t)] + SLACKS
    else:
        pins = [AF, BF(c0, t), GF(c0, t)]
        ents = [FF(c0, t)] + SLACKS
    x = solve_sq([list(p[0]) for p in pins], [-p[1] for p in pins])
    if x is None:
        return None
    vals = [sum(a[i] * x[i] for i in range(3)) + c for (a, c) in ents]
    kept = [v for v in vals if v != 0]
    return min(kept) if kept else None


def main():
    print("E41 recompute — the (λ24)/addendum-16 machine laws")
    print("grid TS =", [str(t) for t in TS])

    # ==== the BM rows recomputed (the ground for every ratio) ====
    for c0 in (F(0), F(-2)):
        for t in TS:
            m = lp_margin("branch_B", c0, t)
            check(f"BM c0={c0} t={t}: fresh LP == BM_TAB "
                  f"({m} vs {BM_TAB[c0][t]})", m == BM_TAB[c0][t])

    # ==== Part A: the conventions at c0=0, branch_B ====
    # A1: the theta-slice is edge-hosted
    k, base, dirs, _ = node_def("branch_B", F(0), F(0))
    x1 = restrict(((F(1), F(0), F(0)), F(0)), base, dirs)
    x2 = restrict(((F(0), F(1), F(0)), F(0)), base, dirs)
    check("A1 branch_B c0=0 t=0: the slice is EDGE-HOSTED "
          "(x1 ≡ −2 and x2 ≡ −2 identically on it)",
          x1 == ((F(0),), F(-2)) and x2 == ((F(0),), F(-2)),
          f"x1={x1} x2={x2}")
    # A2: the two wall slacks are identically 0 on the t=0 slice
    # (dropped); the kept tent gives 1
    k, walls, entries = cell_data("branch_B", F(0), F(0))
    s1 = restrict(SLACKS[0], base, dirs)
    s2 = restrict(SLACKS[2], base, dirs)
    check("A2 t=0: x1+2 and x2+2 ≡ 0 on the slice (per-t-slice "
          "vacuity drops)", s1 == ((F(0),), F(0))
          and s2 == ((F(0),), F(0)))
    check("A2 t=0: the dropped-slack entry list excludes them; "
          "the kept-tent LP == 1 == BM_TAB[F(0)][0]",
          all(not (all(v == 0 for v in g) and kk == 0)
              for (g, kk) in entries) and
          lp_margin("branch_B", F(0), F(0)) == F(1))
    # A3: at t<0 the slacks are NOT identically 0 (kept); the box
    # domain collapses to w=0; the pointwise-0 caps the min at 0
    for t in (F(-1, 2), F(-1, 4)):
        b = (F(0) * t / 2 - 2, F(0) * t / 2 - 2, F(-2))
        d = ((t / 2, t / 2, F(1)),)
        s1 = restrict(SLACKS[0], b, d)
        check(f"A3 t={t}: x1+2 = (t/2)w NOT identically 0 (KEPT)",
              s1 == ((t / 2,), F(0)))
        k, walls, entries = cell_data("branch_B", F(0), t)
        # domain collapse: w>=0 (x3+2) and (t/2)w>=0 ⟹ w<=0 ⟹ w=0
        feas = []
        wpts = [F(i, 4) for i in range(-8, 17)]
        for w in wpts:
            if all(fval(gk, (w,)) >= 0 for gk in walls):
                feas.append(w)
        check(f"A3 t={t}: the box domain collapses to w=0 "
              f"(feasible grid pts == {{0}})", feas == [F(0)],
              f"feas={feas}")
        check(f"A3 t={t}: the pointwise-0 slack caps the min: "
              f"margin == 0 == BM_TAB[F(0)]",
              lp_margin("branch_B", F(0), t) == F(0))

    # ==== Part B0/B1/B2/B3: the child-trace at theta ====
    pstar = (F(-2), F(-2), F(-2))
    for c0 in (F(0), F(-2)):
        mA = lp_margin("branch_A", c0, F(0))
        # corner evaluation on branch_A at t=0 (full live entries)
        kA, base, dirs, ents = node_def("branch_A", c0, F(0))
        kD, wallsD, entriesD = cell_data("branch_A", c0, F(0))
        wpx = solve_sq([[dirs[0][0], dirs[1][0]],
                        [dirs[0][2], dirs[1][2]]],
                       [pstar[0] - base[0], pstar[2] - base[2]])
        corner_val = min(fval(e, wpx) for e in entriesD)
        check(f"B0 c0={c0} t=0: branch_A margin == 0 and the "
              f"corner p* attains it",
              mA == F(0) and corner_val == F(0),
              f"LP={mA} corner={corner_val}")
        # B1: p* in R_N(0)
        svals = []
        for e in [BF(c0, F(0)), FF(c0, F(0)), GF(c0, F(0))] + SLACKS:
            a, c = e
            svals.append(sum(a[i] * pstar[i] for i in range(3)) + c)
        apin = sum(AF[0][i] * pstar[i] for i in range(3)) + AF[1]
        check(f"B1 c0={c0}: p* ∈ R_N(0) (A-pin 0, all signed "
              f"entries ≥ 0, p* in box)",
              apin == 0 and all(v >= 0 for v in svals)
              and all(-2 <= x <= 2 for x in pstar))
        # B2: p* in the child regions at theta
        for cname, pin in (("C_B", BF(c0, F(0))),
                           ("C_F", FF(c0, F(0)))):
            a, c = pin
            pv = sum(a[i] * pstar[i] for i in range(3)) + c
            check(f"B2 c0={c0}: p* ∈ R_{cname}(0) (pin value 0 "
                  f"at p*, all signed entries ≥ 0)",
                  pv == 0 and all(v >= 0 for v in svals))
        # B3: the active matrix entries at p* == {B, F}
        act = set()
        for nm, e in (("B", BF(c0, F(0))), ("F", FF(c0, F(0))),
                      ("G", GF(c0, F(0)))):
            a, c = e
            if sum(a[i] * pstar[i] for i in range(3)) + c == 0:
                act.add(nm)
        check(f"B3 c0={c0}: the active matrix entries at p* == "
              f"{{B, F}} (H1)", act == {"B", "F"}, f"act={act}")

    # ==== Part B4: the dim patterns (fresh interval engine) ====
    for c0 in (F(0), F(-2)):
        for t in TS:
            d = region_dim("branch_B", c0, t)
            check(f"B4 BDIM c0={c0} t={t}: fresh interval dim == "
                  f"{BDIM_WANT[c0][t]}", d == BDIM_WANT[c0][t],
                  f"got {d}")
        vals = list(BDIM_WANT[c0].values())
        check(f"B4 BDIM c0={c0}: the pattern is NOT constant "
              f"(≥ 2 distinct values)", len(set(map(str, vals))) > 1)
    for t in TS:
        d = region_dim("N_F", F(0), t)
        check(f"B4 NFDIM c0=0 t={t}: fresh interval dim == "
              f"{NFDIM_WANT[F(0)][t]}", d == NFDIM_WANT[F(0)][t],
              f"got {d}")
    check("B4 NFDIM c0=0: the pattern is NOT constant",
          len(set(map(str, list(NFDIM_WANT[F(0)].values())))) > 1)
    trB = (BDIM_WANT[F(0)][F(-1, 4)], BDIM_WANT[F(0)][F(0)],
           BDIM_WANT[F(0)][F(1, 4)])
    trF = (NFDIM_WANT[F(0)][F(-1, 4)], NFDIM_WANT[F(0)][F(0)],
           NFDIM_WANT[F(0)][F(1, 4)])
    check("B4 c0=0: the (down, θ0, up) triple for e=B == (0,1,1)",
          trB == (0, 1, 1))
    check("B4 c0=0: the (down, θ0, up) triple for e=F == "
          "(None,0,1)", trF == (None, 0, 1))
    check("B4 the I4 CONTRAST: dim R(θ0) = 1 at c0=0 DESPITE the "
          "kept-tent value V = t_C(0) = 1 > 0",
          BDIM_WANT[F(0)][F(0)] == 1 and BM_TAB[F(0)][F(0)] == 1)
    check("B4 c0=−2: dim R(θ0) = 1 (the same edge line, slacks "
          "dropped at θ0) with V = 1",
          BDIM_WANT[F(-2)][F(0)] == 1 and BM_TAB[F(-2)][F(0)] == 1)

    # ==== Part C: the window ====
    for c0 in (F(0), F(-2)):
        b = (c0 * F(0) / 2 - 2, c0 * F(0) / 2 - 2, F(-2))
        d = ((F(0) / 2, F(0) / 2, F(1)),)
        a0 = restrict(SLACKS[0], b, d)
        # at theta the coefficients vanish: a(0) = b(0) = 0
        check(f"C1 c0={c0}: the hosting slack s_t(w) = a(t)+b(t)w "
              f"with a(0) = b(0) = 0 (θ0-identically-vanishing)",
              a0 == ((F(0),), F(0)))
        # degrees <= 2 (here degree exactly 1: a/t, b/t constant)
        degs_ok = True
        for t in (F(1, 4), F(1, 2)):
            bt = (c0 * t / 2 - 2, c0 * t / 2 - 2, F(-2))
            dt = ((t / 2, t / 2, F(1)),)
            s1 = restrict(SLACKS[0], bt, dt)
            a_t, b_t = s1[1], s1[0][0]
            degs_ok &= (a_t == c0 * t / 2 and b_t == t / 2)
        check(f"C1 c0={c0}: a(t) = c0t/2 and b(t) = t/2 exactly "
              f"(degree 1 ≤ 2 by μ1p)", degs_ok)
    # C2: the peel-side windows and the margin bounds
    for t in (F(-1, 2), F(-1, 4)):
        # c0=0 down: domain {0}, window top 0, margin 0
        k, walls, entries = cell_data("branch_B", F(0), t)
        lo, hi = None, None
        for (g, k0) in walls:
            g0 = g[0]
            if g0 == 0:
                continue
            bnd = -k0 / g0
            if g0 > 0:
                lo = bnd if lo is None else max(lo, bnd)
            else:
                hi = bnd if hi is None else min(hi, bnd)
        collapsed = (lo == hi)
        check(f"C2 c0=0 t={t} (down): the domain collapses "
              f"(lo == hi == 0)", collapsed and lo == 0,
              f"lo={lo} hi={hi}")
        m = lp_margin("branch_B", F(0), t)
        check(f"C2 c0=0 t={t} (down): the window top = 0 and the "
              f"margin {m} ≤ 0 (t_C ≤ O(t))", m <= 0)
    for t in (F(1, 4), F(1, 2)):
        # c0=-2 up: domain [2,4], the x1+2 window [0,t], top t
        k, walls, entries = cell_data("branch_B", F(-2), t)
        lo, hi = None, None
        for (g, k0) in walls:
            g0 = g[0]
            if g0 == 0:
                continue
            bnd = -k0 / g0
            if g0 > 0:
                lo = bnd if lo is None else max(lo, bnd)
            else:
                hi = bnd if hi is None else min(hi, bnd)
        check(f"C2 c0=-2 t={t} (up): the domain == [2,4]",
              lo == 2 and hi == 4, f"lo={lo} hi={hi}")
        # the hosting slack x1+2 = t(w-2)/2 over [2,4] -> [0, t]
        wt = lambda w: t * (w - 2) / 2
        m = lp_margin("branch_B", F(-2), t)
        check(f"C2 c0=-2 t={t} (up): the window [0, {wt(F(4))}] "
              f"top = t; the margin {m} ≤ t (t_C ≤ O(t))",
              wt(F(2)) == 0 and wt(F(4)) == t and m <= t)
    # C3: the firing divergences (the two registered instances)
    r1 = abs(BM_TAB[F(0)][F(-1, 4)] - 1) / F(1, 4)
    r0 = abs(BM_TAB[F(0)][F(-1, 2)] - 1) / F(1, 2)
    check("C3 c0=0 down: |m−1|/|t| == 1/|t| exactly, growing as "
          f"|t|→0 ({r0} → {r1})",
          r0 == F(2) and r1 == F(4) and r1 > r0)
    r1 = abs(BM_TAB[F(-2)][F(1, 4)] - 1) / F(1, 4)
    r0 = abs(BM_TAB[F(-2)][F(1, 2)] - 1) / F(1, 2)
    check("C3 c0=−2 up: |m−1|/t == (1+t)/t exactly, growing as "
          f"t→0 ({r0} → {r1})",
          r0 == F(3) and r1 == F(5) and r1 > r0)
    # C3-supp: the window lemma fires on the OTHER live sides too
    m_up = [lp_margin("branch_B", F(0), t) for t in (F(1, 4), F(1, 2))]
    check("C3-supp c0=0 up: m == t(2−t)/(2+t) (LP) and |m−1|/t "
          "grows (29/9 > 7/5)",
          m_up == [F(7, 36), F(3, 10)]
          and abs(m_up[0] - 1) / F(1, 4) == F(29, 9)
          and abs(m_up[1] - 1) / F(1, 2) == F(7, 5)
          and abs(m_up[0] - 1) / F(1, 4) > abs(m_up[1] - 1) / F(1, 2))
    m_dn = [lp_margin("branch_B", F(-2), t) for t in (F(-1, 2), F(-1, 4))]
    check("C3-supp c0=−2 down: m == c0t/(2−t) (LP) and |m−1|/|t| "
          "grows (28/9 > 6/5)",
          m_dn == [F(2, 5), F(2, 9)]
          and abs(m_dn[0] - 1) / F(1, 2) == F(6, 5)
          and abs(m_dn[1] - 1) / F(1, 4) == F(28, 9)
          and abs(m_dn[1] - 1) / F(1, 4) > abs(m_dn[0] - 1) / F(1, 2))

    # ==== Part D: the redundant leaf backstops ====
    for t in (F(-1, 2), F(-1, 4), F(0)):
        mF = leaf_margin("LEAF_F", F(0), t)
        mG = leaf_margin("LEAF_G", F(0), t)
        check(f"D1 LEAF_F c0=0 t={t}: fresh leaf == LFM_TAB "
              f"({mF}) and == t at t<0", mF == LFM_WANT[t]
              and (t >= 0 or mF == t))
        check(f"D2 LEAF_G c0=0 t={t}: fresh leaf == LGM_TAB "
              f"({mG}) and == t−t²/2 at t<0", mG == LGM_WANT[t]
              and (t >= 0 or mG == t - t * t / 2))
    rF0 = abs(LFM_WANT[F(-1, 2)] - 2) / F(1, 2)
    rF1 = abs(LFM_WANT[F(-1, 4)] - 2) / F(1, 4)
    check(f"D3 LEAF_F: the W-jump 2→t diverges |m−2|/|t| "
          f"({rF0} → {rF1})",
          rF0 == F(5) and rF1 == F(9) and rF1 > rF0)
    rG0 = abs(LGM_WANT[F(-1, 2)] - 2) / F(1, 2)
    rG1 = abs(LGM_WANT[F(-1, 4)] - 2) / F(1, 4)
    check(f"D3 LEAF_G: the W-jump 2→t−t²/2 diverges |m−2|/|t| "
          f"({rG0} → {rG1})",
          rG0 == F(21, 4) and rG1 == F(73, 8) and rG1 > rG0)

    print()
    npass = sum(1 for _, ok in RESULTS if ok)
    nfail = len(RESULTS) - npass
    print(f"checks: {len(RESULTS)}  PASS: {npass}  FAIL: {nfail}")
    if nfail:
        print("FAILURES:")
        for lab, ok in RESULTS:
            if not ok:
                print("  FAIL " + lab)
        raise SystemExit(1)
    print(f"E41 VERDICT: ALL PASS {len(RESULTS)} checks")


if __name__ == "__main__":
    main()
