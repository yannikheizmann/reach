#!/usr/bin/env python3
"""E39 recompute — the (λ22)/probe 24 candidate-comparison laws.
MAIN-AGENT FRESH-IMPLEMENTATION pattern (one subagent launch
attempted per the standing discipline before this fallback;
see the E39 report for provenance). Independent exact
recomputation: stdlib only, fractions.Fraction, NO imports of
any m007_sidefree_probe* or any repo code. The auditor
re-derives the D4 walk frames/entries from the family forms;
the registered tables transcribed below are COMPARISON TARGETS
ONLY.

The re-derived family D4(ν; c₀) (probe 22's docstring):
  A = x₁ − x₂                                    (pin, σ+1)
  B = −x₁−x₂−4+t(x₃+2)+c₀t                       (σ+1)
  F = x₃+2−t                                     (σ+1)
  G = −x₃−t                                      (σ+1)
  box [−2,2]³; the six σ-signed slack entries
  {x_j+2, 2−x_j}; walk-node domain = slice ∩ box
  (walls as pure entries; only the root uses the region).

The re-derived walk frames (probe 22/24):
  branch_A k=2: base (0,0,0), dirs ((1,1,0),(0,0,1)); ents B,F,G
  branch_B k=1: base (c₀t/2−2, c₀t/2−2, −2), dir (t/2,t/2,1); ents F,G
  N_F     k=1: base (−2,−2,t−2), dir (1,1,0); ents B,G
  N_G     k=1: base (−2,−2,−t),  dir (1,1,0); ents B,F
  LEAF_F k=0: pins A,B,F; ents G + slacks
  LEAF_G k=0: pins A,B,G; ents F + slacks

The μ2p-B generator (re-derived): m_cand = max over FEASIBLE
candidates of the capped values; candidates = all SQUARE
(r walls + s entries, r+s = k+1, s ≥ 1) tie systems (nonsingular;
v_c = the common tie value; capped = min over ALL live entries
at the point) + the corner evaluations (k walls; value = the
live-entry min at the vertex). Vacuity: entries identically 0
on the current slice are dropped (per-t-slice); at k=0 this is
the value-based drop. Duplicate wall/entry functions deduped.
Constant wall < 0 ⟹ empty domain ⟹ None.

The comparison LP (re-derived): max v s.t. entry_i(w) ≥ v ∀
live entries, walls ≥ 0 — exact vertex enumeration over all
(k+1)-subsets of the combined row set (the E37 architecture,
rewritten fresh).
"""
from fractions import Fraction as F
from itertools import combinations

TS = (F(-1, 2), F(-1, 4), F(0), F(1, 4), F(1, 2))
C0S = (F(0), F(2), F(-1), F(-2))

RESULTS = []


def check(label, cond, detail=""):
    RESULTS.append((label, bool(cond)))
    print(("PASS  " if cond else "FAIL  ") + label +
          (f"  [{detail}]" if detail else ""))
    return bool(cond)


def tab(v0, v1, v2, v3, v4):
    return {TS[0]: v0, TS[1]: v1, TS[2]: v2, TS[3]: v3, TS[4]: v4}


# ---- registered comparison targets (transcribed literals) ----
AM_TAB = {F(0): tab(F(0), F(0), F(0), F(7, 52), F(3, 14)),
          F(2): tab(F(-1), F(-1, 2), F(0), F(15, 52), F(1, 2)),
          F(-1): tab(F(1, 7), F(1, 13), F(0), F(3, 52), F(1, 14)),
          F(-2): tab(F(2, 7), F(2, 13), F(0), F(-1, 20), F(-1, 6))}
BM_TAB = {F(0): tab(F(0), F(0), F(1), F(7, 36), F(3, 10)),
          F(2): tab(None, None, F(1), F(5, 12), F(1, 2)),
          F(-1): tab(F(1, 5), F(1, 9), F(1), F(1, 12), F(1, 10)),
          F(-2): tab(F(2, 5), F(2, 9), F(1), F(-1, 4), F(-1, 2))}
NFM_TAB = {F(0): tab(None, None, F(0), F(1, 48), F(1, 12)),
           F(2): tab(None, None, F(0), F(3, 16), F(5, 12)),
           F(-1): tab(None, None, F(0), F(-3, 16), F(-1, 4)),
           F(-2): tab(None, None, F(0), F(-7, 16), F(-3, 4))}
NGM_TAB = {F(0): tab(F(-5, 4), F(-9, 16), F(0), F(7, 48), F(1, 4)),
           F(2): tab(F(-9, 4), F(-17, 16), F(0), F(5, 16), F(7, 12)),
           F(-1): tab(F(-3, 4), F(-5, 16), F(0), F(1, 16), F(1, 12)),
           F(-2): tab(F(-1, 4), F(-1, 16), F(0), F(-1, 16), F(-1, 4))}
LFM_TAB = {F(0): tab(F(-1, 2), F(-1, 4), F(2), F(1, 32), F(1, 8)),
           F(2): tab(F(-1, 2), F(-1, 4), F(2), F(1, 4), F(1, 2)),
           F(-1): tab(F(-1, 2), F(-1, 4), F(2), F(-3, 32), F(-1, 8)),
           F(-2): tab(F(-1, 2), F(-1, 4), F(2), F(-7, 32), F(-3, 8))}
LGM_TAB = {F(0): tab(F(-5, 8), F(-9, 32), F(2), F(7, 32), F(3, 8)),
           F(2): tab(F(-9, 8), F(-17, 32), F(2), F(15, 32), F(7, 8)),
           F(-1): tab(F(-3, 8), F(-5, 32), F(2), F(3, 32), F(1, 8)),
           F(-2): tab(F(-1, 8), F(-1, 32), F(2), F(-1, 32), F(-1, 8))}

# ---- the family forms: value = a·x + c ----
AF = ((F(1), F(-1), F(0)), F(0))


def BF(c0, t):
    return ((F(-1), F(-1), t), F(-4) + 2 * t + c0 * t)


def FF(c0, t):
    return ((F(0), F(0), F(1)), F(2) - t)


def GF(c0, t):
    return ((F(0), F(0), F(-1)), -t)


SLACKS = []
for j in range(3):
    a = [F(0)] * 3
    a[j] = F(1)
    SLACKS.append((tuple(a), F(2)))          # x_j + 2
    a2 = [F(0)] * 3
    a2[j] = F(-1)
    SLACKS.append((tuple(a2), F(2)))          # 2 - x_j


def restrict(form, base, dirs):
    a, c = form
    k0 = sum(a[i] * base[i] for i in range(3)) + c
    g = tuple(sum(a[i] * dirs[m][i] for i in range(3))
              for m in range(len(dirs)))
    return g, k0


def fval(gk, w):
    g, k0 = gk
    return k0 + sum(gi * wi for gi, wi in zip(g, w))


def is_const(gk):
    return all(x == 0 for x in gk[0])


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


# ---- the walk nodes ----
def node_def(name, c0, t):
    """(k, base, dirs, pin_forms, entry_forms)"""
    if name == "branch_A":
        return (2, (F(0), F(0), F(0)),
                ((F(1), F(1), F(0)), (F(0), F(0), F(1))),
                [AF], [BF(c0, t), FF(c0, t), GF(c0, t)])
    if name == "branch_B":
        b = c0 * t / 2 - 2
        return (1, (b, b, F(-2)), ((t / 2, t / 2, F(1)),),
                [AF, BF(c0, t)], [FF(c0, t), GF(c0, t)])
    if name == "N_F":
        return (1, (F(-2), F(-2), t - 2), ((F(1), F(1), F(0)),),
                [AF, FF(c0, t)], [BF(c0, t), GF(c0, t)])
    if name == "N_G":
        return (1, (F(-2), F(-2), -t), ((F(1), F(1), F(0)),),
                [AF, GF(c0, t)], [BF(c0, t), FF(c0, t)])
    raise ValueError(name)


def frame_ok(c0, t, name):
    k, base, dirs, pins, ents = node_def(name, c0, t)
    for p in pins:
        a, c = p
        if sum(a[i] * base[i] for i in range(3)) + c != 0:
            return False
        for d in dirs:
            if sum(a[i] * d[i] for i in range(3)) != 0:
                return False
    return True


def cell_data(name, c0, t):
    """(k, walls_deduped, entries_live_deduped) as (g,k0) pairs."""
    k, base, dirs, pins, ents = node_def(name, c0, t)
    wl = {}
    for s in SLACKS:
        gk = restrict(s, base, dirs)
        wl.setdefault(gk, None)
    walls = list(wl.keys())
    seen = {}
    for e in list(ents) + list(SLACKS):
        gk = restrict(e, base, dirs)
        if is_const(gk) and gk[1] == 0:
            continue                      # per-t-slice vacuity drop
        seen.setdefault(gk, None)
    entries = list(seen.keys())
    return k, walls, entries


# ---- the LP (vertex enumeration; the E37 architecture, fresh) ----
def lp_margin(name, c0, t):
    k, walls, entries = cell_data(name, c0, t)
    if k == 0:
        return None  # handled by the leaf path
    for gk in walls:
        if is_const(gk) and gk[1] < 0:
            return None                    # constant-wall emptiness
    if not entries:
        return None
    rows = []                              # (coeffs over (w...,v), const)
    for (g, k0) in walls:
        rows.append((tuple(g) + (F(0),), k0))
    for (g, k0) in entries:
        rows.append((tuple(g) + (F(-1),), k0))
    best = None
    n = k + 1
    for S in combinations(range(len(rows)), n):
        M = [rows[i][0] for i in S]
        b = [-rows[i][1] for i in S]
        sol = solve_sq(M, b)
        if sol is None:
            continue
        feasible = all(sum(ci * xi for ci, xi in zip(rows[i][0], sol))
                       + rows[i][1] >= 0 for i in range(len(rows)))
        if feasible and (best is None or sol[k] > best):
            best = sol[k]
    return best


# ---- the μ2p-B generator ----
def gen_candidates(name, c0, t):
    k, walls, entries = cell_data(name, c0, t)
    cands = []
    for gk in walls:
        if is_const(gk) and gk[1] < 0:
            return None, None              # empty domain
    if k == 0:
        if not entries:
            return None, None
        w = ()
        vals = [fval(e, w) for e in entries]
        kept = [v for v in vals if v != 0]  # value-based drop at k=0
        if not kept:
            return None, None
        return [(w, min(kept), None, ())], entries
    # corners: k walls
    for W in combinations(range(len(walls)), k):
        M = [walls[i][0] for i in W]
        b = [-walls[i][1] for i in W]
        sol = solve_sq(M, b)
        if sol is None:
            continue
        if any(fval(gk, sol) < 0 for gk in walls):
            continue
        if not entries:
            continue
        val = min(fval(e, sol) for e in entries)
        cands.append((sol, val, None, W))
    # tie systems: r walls + s entries, r+s = k+1, s >= 1
    for r in range(0, k + 1):
        s = k + 1 - r
        if s < 1:
            continue
        for W in combinations(range(len(walls)), r):
            for E in combinations(range(len(entries)), s):
                rows = [walls[i][0] + (F(0),) for i in W] + \
                       [entries[j][0] + (F(-1),) for j in E]
                rhs = [-walls[i][1] for i in W] + \
                      [-entries[j][1] for j in E]
                sol = solve_sq(rows, rhs)
                if sol is None:
                    continue
                w = sol[:k]
                if any(fval(gk, w) < 0 for gk in walls):
                    continue
                v_c = sol[k]
                cap = min(fval(e, w) for e in entries)
                cands.append((w, min(v_c, cap), v_c, (W, E)))
    if not cands:
        return None, entries
    return cands, entries


def gen_margin(name, c0, t):
    cands, entries = gen_candidates(name, c0, t)
    if cands is None:
        return None
    return max(c[1] for c in cands)


# ---- the relative hull test ----
def t_basis(k, walls, w):
    tight_g = [gk[0] for gk in walls
               if fval(gk, w) == 0 and not is_const(gk)]
    if k == 1:
        if not tight_g:
            return [(F(1),)]
        return []                          # dim 0
    # k == 2
    if not tight_g:
        return [(F(1), F(0)), (F(0), F(1))]
    if len(tight_g) == 1:
        g = tight_g[0]
        return [(-g[1], g[0])]
    # two tight rows: independent? (if dependent, dim 1; else dim 0)
    g1, g2 = tight_g[0], tight_g[1]
    if g1[0] * g2[1] - g1[1] * g2[0] != 0:
        return []
    return [(-g1[1], g1[0])]


def zero_in_conv2(pts):
    """0 ∈ conv of 2-dim points (Carathéodory ≤ 3)."""
    for p in pts:
        if p == (F(0), F(0)):
            return True
    for i, j in combinations(range(len(pts)), 2):
        p, q = pts[i], pts[j]
        cr = p[0] * q[1] - p[1] * q[0]
        dt = p[0] * q[0] + p[1] * q[1]
        if cr == 0 and dt <= 0:
            return True
    for i, j, m in combinations(range(len(pts)), 3):
        p, q, r = pts[i], pts[j], pts[m]
        M = [[p[0], q[0], r[0]], [p[1], q[1], r[1]], [F(1), F(1), F(1)]]
        b = [F(0), F(0), F(1)]
        lam = solve_sq(M, b)
        if lam is not None and all(x >= 0 for x in lam):
            return True
    return False


def hull_passes(k, walls, entries, w, m):
    T = t_basis(k, walls, w)
    if not T:
        return True                        # dim-0 face: trivial pass
    act = [e for e in entries if fval(e, w) == m]
    if len(T) == 1:
        b = T[0]
        sc = [sum(gi * bi for gi, bi in zip(e[0], b)) for e in act]
        return min(sc) <= 0 <= max(sc)
    pts = [e[0] for e in act]
    return zero_in_conv2(pts)


# ---- the leaves (k = 0) ----
def leaf_point(pins, c0, t):
    M = [list(p[0]) for p in pins]
    b = [-p[1] for p in pins]
    return solve_sq(M, b)


def leaf_margin(name, c0, t):
    if name == "LEAF_F":
        pins = [AF, BF(c0, t), FF(c0, t)]
        ents = [GF(c0, t)] + SLACKS
    elif name == "LEAF_G":
        pins = [AF, BF(c0, t), GF(c0, t)]
        ents = [FF(c0, t)] + SLACKS
    else:
        raise ValueError(name)
    x = leaf_point(pins, c0, t)
    if x is None:
        return None
    vals = [sum(a[i] * x[i] for i in range(3)) + c for (a, c) in ents]
    kept = [v for v in vals if v != 0]
    if not kept:
        return None
    return min(kept)


# ---- the main audit ----
def main():
    print("E39 recompute — the (λ22)/probe 24 candidate-comparison laws")
    print("grid TS =", [str(t) for t in TS], " C0S =", [str(c) for c in C0S])
    names = ["branch_A", "branch_B", "N_F", "N_G"]
    tabs = {"branch_A": AM_TAB, "branch_B": BM_TAB,
            "N_F": NFM_TAB, "N_G": NGM_TAB}
    fails = 0
    for name in names:
        for c0 in C0S:
            for t in TS:
                # P24-0 frame
                check(f"P24-0 {name} c0={c0} t={t}: frame_ok (base on the "
                      f"pins, dirs in the kernels)",
                      frame_ok(c0, t, name))
                # P24-1..4 the three-way comparison
                mL = lp_margin(name, c0, t)
                mC = gen_margin(name, c0, t)
                want = tabs[name][c0][t]
                check(f"P24-1..4 {name} c0={c0} t={t}: m_LP == table "
                      f"({mL} vs {want})", mL == want)
                check(f"P24-1..4 {name} c0={c0} t={t}: m_cand == m_LP "
                      f"({mC} vs {mL})", mC == mL)
                # P24-6 attainment + relative hull (non-None k>=1)
                if mL is not None:
                    k, walls, entries = cell_data(name, c0, t)
                    cands, _ = gen_candidates(name, c0, t)
                    ok = False
                    if cands:
                        for (w, capped, v_c, tag) in cands:
                            if capped != mC or v_c is None:
                                continue   # must be a TIE candidate, cap inactive
                            if v_c != capped:
                                continue
                            if hull_passes(k, walls, entries, w, mC):
                                ok = True
                                break
                    check(f"P24-6 {name} c0={c0} t={t}: a nonsingular tie "
                          f"candidate attains m with cap inactive + "
                          f"relative hull PASS", ok)
    # P24-5 the leaves
    for c0 in C0S:
        for t in TS:
            mLF = leaf_margin("LEAF_F", c0, t)
            mLG = leaf_margin("LEAF_G", c0, t)
            check(f"P24-5 LEAF_F c0={c0} t={t}: k=0 generator == LFM_TAB "
                  f"({mLF})", mLF == LFM_TAB[c0][t])
            check(f"P24-5 LEAF_G c0={c0} t={t}: k=0 generator == LGM_TAB "
                  f"({mLG})", mLG == LGM_TAB[c0][t])
    # P24-6b the c0=-2 branch_A ridge witness (the (λ20) attainer)
    for t in (F(1, 4), F(1, 2)):
        cands, _ = gen_candidates("branch_A", F(-2), t)
        k, walls, entries = cell_data("branch_A", F(-2), t)
        mC = max(c[1] for c in cands)
        found = None
        for (w, capped, v_c, tag) in cands:
            if capped == mC and v_c == capped and isinstance(tag, tuple) \
                    and len(tag) == 2:
                W, E = tag
                if len(W) == 1 and len(E) == 2 and w[0] == F(-2) \
                        and v_c == -(t * t) / (1 + t):
                    found = (w, v_c)
        check(f"P24-6b branch_A c0=-2 t={t}: the attainer IS the (λ20) "
              f"ridge witness (wall u+2 + the (B,G) tie at u=-2, "
              f"v = −t²/(1+t) = {-(t*t)/(1+t)})",
              found is not None, f"found={found}")
    # P24-7 the saddle + winner specimens (c0=0, t>0)
    for t in (F(1, 4), F(1, 2)):
        k, walls, entries = cell_data("branch_A", F(0), t)
        # the bare (B, F, x1+2) crossing: the (0,3) tie system
        idx = {}
        for i, e in enumerate(entries):
            g = e[0]
            if g == (F(-2), t):
                idx.setdefault("B", i)
            if g == (F(0), F(1)):
                idx.setdefault("F", i)
            if g == (F(0), F(-1)):
                idx.setdefault("G", i)
            if g == (F(1), F(0)) and e[1] == 2:
                idx.setdefault("x1p", i)
        rows = [entries[idx["B"]][0] + (F(-1),),
                entries[idx["F"]][0] + (F(-1),),
                entries[idx["x1p"]][0] + (F(-1),)]
        rhs = [-entries[idx["B"]][1], -entries[idx["F"]][1],
               -entries[idx["x1p"]][1]]
        sol = solve_sq(rows, rhs)
        vc = sol[2]
        wantvc = t * t / (3 - t)
        check(f"P24-7 t={t}: the bare (B,F,x1+2) crossing value "
              f"t²/(3−t) = {wantvc}", vc == wantvc, f"solver v_c={vc}")
        # feasible (interior) point?
        w = sol[:2]
        feas = all(fval(gk, w) >= 0 for gk in walls)
        interior = all(fval(gk, w) > 0 for gk in walls
                       if not is_const(gk))
        check(f"P24-7 t={t}: the crossing point is interior "
              f"(the relative hull in the FULL space applies)", feas and interior)
        # hull FAIL on the active grads
        hull = zero_in_conv2([(F(-2), t), (F(0), F(1)), (F(1), F(0))])
        check(f"P24-7 t={t}: the hull test FAILS on {{g_B, g_F, g_x1p}} "
              f"(no barycentric 0)", not hull)
        # the ascent direction d = (1, 10)
        d = (F(1), F(10))
        gd = [(-2) * 1 + t * 10, F(1) * 10, F(1) * 1]
        check(f"P24-7 t={t}: the integer ascent d=(1,10): all three "
              f"directional derivatives > 0 (the saddle never attains)",
              all(x > 0 for x in gd), f"grads·d={gd}")
        # value below the margin
        mL = lp_margin("branch_A", F(0), t)
        check(f"P24-7 t={t}: the saddle value {vc} BELOW the margin {mL}",
              vc < mL)
        # the winner (B, G, x1+2): the hull weights (1, t, 2)/(3+t)
        M = [[F(-2), F(0), F(1)], [t, F(-1), F(0)], [F(1), F(1), F(1)]]
        b = [F(0), F(0), F(1)]
        lam = solve_sq(M, b)
        wlam = (F(1) / (3 + t), t / (3 + t), F(2) / (3 + t))
        check(f"P24-7 t={t}: the winner's hull weights == (1, t, 2)/(3+t)",
              lam is not None and lam == wlam, f"weights={lam}")
        check(f"P24-7 t={t}: the winner's tie value == J/(3+t) == the margin",
              (t * (2 - t)) / (3 + t) == mL)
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
    print(f"E39 VERDICT: ALL PASS {len(RESULTS)} checks")


if __name__ == "__main__":
    main()
