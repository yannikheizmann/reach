#!/usr/bin/env python3
"""M007 §6.7 probe 24 (2026-11-19, session 25, seventeenth
unit): the μ2p/μ4p machine corroboration — THE CANDIDATE
COMPARISON on the machine family D4(ν; c₀). Exact Fractions;
imports ONLY registered modules (probe 22: the tables, the
D4 forms' helpers; probe 8 via it); the generator, the
solver, and the hull tests are FRESH code. Pre-registered
BEFORE run-1; failures preserved.

MOTIVATION: μ2p-B (PROVED, §6.7(μ2p/μ4p)) states: at a
k-node of the one-parameter class,
    m(t) = max over FEASIBLE candidates of the CAPPED
    values,
the generator = all SQUARE (r walls + s entries, r+s = k+1,
s ≥ 1) tie systems (nonsingular; value = the common tie
value v_c = N_c/D_c) + the corner evaluations (k walls,
value = the entry min at the vertex), the cap = min over
ALL live entries at the candidate point; the max is
ATTAINED at a nonsingular tie candidate with the cap
INACTIVE (v_c = m) — by the rank argument (a consistent
system with a unique solution has full column rank; a
square subsystem with a unique solution is nonsingular) +
the ridge-following (the tied value flat by the maximality
contradiction; each exit event AT the common value).
μ2p-A (the hull test): 0 ∈ conv{signed restricted grads of
the active entries} at a relative-interior local max
(the relative version: project onto the minimal face's
tangent space); conversely a hull-FAILING interior
candidate has a feasible ascent direction (the saddle).

THE NODES (the registered D4 walk, probe 22's frames and
entry lists; the box BOTH as domain (k ≥ 1) and as the
six σ-signed slack ENTRIES — the registered double role):
  branch_A (k=2): pins A; entries B, F, G + BOX3;
    x0A = (0,0,0), ZA = ((1,1,0),(0,0,1)).
  branch_B (k=1): pins A, B; entries F, G + BOX3;
    x0B = (c₀t/2−2, c₀t/2−2, −2), ZB = ((t/2,t/2,1)).
  N_F (k=1): pins A, F; entries B, G + BOX3;
    x0NF = (−2,−2,−2+t), ZNF = ((1,1,0)).
  N_G (k=1): pins A, G; entries B, F + BOX3;
    x0NG = (−2,−2,−t), ZNG = ((1,1,0)).
  LEAF_F, LEAF_G (k=0): the pinned-point evaluations (the
    part-D convention: slacks as entries, no domain).

PRE-REGISTERED LAWS:

P24-0 (the frames): frame_ok at every cell of every node
  (probe 22's own check, re-verified).
P24-1..P24-4 (THE COMPARISON, the load-bearing law): at
  every (c₀, t) of branch_A/branch_B/N_F/N_G:
  m_cand (the fresh finite-generator max of capped values)
  == m_LP (node_margin_box, recomputed) == the registered
  table value (AM_TAB/BM_TAB/NFM_TAB/NGM_TAB) — including
  None == None == None on the dead cells.
P24-5 (the leaves): the k=0 generator (min over live
  entries at the point, vacuous zero-values dropped) ==
  node_margin_box == LFM_TAB/LGM_TAB at every cell.
P24-6 (THE ATTAINMENT + HULL law): at every non-None k ≥ 1
  cell: SOME nonsingular tie candidate attains with the cap
  INACTIVE (v_c == m_cand) — the μ2p-B rank/ridge
  conclusion — AND the relative hull test PASSES at it
  (0 ∈ conv of the ACTIVE entries' signed restricted grads
  projected to the minimal face's tangent space; dim-0
  faces pass trivially).
P24-7 (the saddle/hull specimens, c₀ = 0, t > 0): the
  BARE (B, F, x₁+2) crossing has value t²/(3−t), the hull
  test FAILS on {g_B, g_F, g_x1p}, an integer ascent
  direction exists (the (⟹) direction of μ2p-A), and the
  value is BELOW the margin (the saddle never attains);
  the WINNING (B, G, x₁+2) tie passes the hull test with
  the barycentric weights EXACTLY (1, t, 2)/(3+t) — the
  registered (λ20) cancellation hull witnesses α, β, γ.

Honest design record: the generator is FRESH (no probe
imports for it): wall functions from the frame (the
constant walls: dropped, marking the domain empty when
violated — the N_F down cells), duplicate walls deduped
(x₁/x₂ coincide on the A-slices), vacuous entries dropped
per the registered convention (the E36/E37 lesson), the
cap over ALL live entries. Hand-derived specimen values
(first pass): the bare crossing 1/44 at t = 1/4 with the
ascent d = (1, 10); the winner 7/52; the hull weights
(1, t, 2)/(3+t); the leaf evaluations (−1/2 at (c₀=0,
t=−1/2) via the negative x₃+2 slack); the t = 0 branch_B
(F, G) tent at w = 1 with value 1. The machine run is the
second pass. Run-1 failures, if any, preserved per
discipline.

Output preserved in m007_sidefree_probe24-output.txt.
"""
import os
import sys
from fractions import Fraction as F
from itertools import combinations
import importlib.util


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


HERE = os.path.dirname(os.path.abspath(__file__))
P22 = _load("m007p22", os.path.join(HERE,
                                    "m007_sidefree_probe22.py"))

check = P22.check
frame_ok = P22.frame_ok
node_margin_box = P22.node_margin_box
restrict = P22.restrict
BOX3 = P22.BOX3
TS = P22.TS
C0S = P22.C0S
AM_TAB, BM_TAB = P22.AM_TAB, P22.BM_TAB
NFM_TAB, NGM_TAB = P22.NFM_TAB, P22.NGM_TAB
LFM_TAB, LGM_TAB = P22.LFM_TAB, P22.LGM_TAB
X1P, X3P = P22.X1P, P22.X3P


# ---- fresh exact machinery ---------------------------------------------

def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def solve_sq(rows, rhs):
    """Exact square solve; None if singular (or inconsistent:
    a zero row with nonzero rhs is caught by the pivot fail)."""
    n = len(rhs)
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
        for r in range(n):
            if r != col and M[r][col] != 0:
                f = M[r][col] / pv
                for c2 in range(col, n + 1):
                    M[r][c2] -= f * M[col][c2]
    return tuple(M[i][n] / M[i][i] for i in range(n))


def wall_funcs(x0, Z):
    """The distinct restricted box walls as (grad, const) of
    >= 0 functions. Constant walls: violated -> EMPTY marker;
    satisfied -> dropped (never tight)."""
    d = len(x0)
    k = len(Z)
    ws = []
    empty = False
    for j in range(d):
        base = tuple(Z[i][j] for i in range(k))
        xj0 = x0[j]
        for (g, c) in ((base, xj0 + 2),
                       (tuple(-v for v in base), 2 - xj0)):
            if all(v == 0 for v in g):
                if c < 0:
                    empty = True
                continue
            if (g, c) not in ws:
                ws.append((g, c))
    return ws, empty


def cand_gen(entries, x0, Z):
    """The μ2p-B generator. Returns (m_cand, att, live, walls):
    m_cand = the max of capped values over feasible candidates
    (None if none); att = an attaining TIE candidate dict with
    v_c == m_cand (None if none exists — a P24-6 failure)."""
    k = len(Z)
    live = []
    for (fid, form, sg) in entries:
        g, c = restrict(form, x0, Z)
        if any(v != 0 for v in g) or c != 0:
            live.append((tuple(sg * v for v in g), sg * c))
    if k == 0:
        if not live:
            return (None, None, live, [])
        m = min(c for (g, c) in live)
        return (m, {'kind': 'eval', 'w': (), 'v': m,
                    'capped': m}, live, [])
    walls, empty = wall_funcs(x0, Z)
    if empty or not live:
        return (None, None, live, walls)

    def feas(w):
        return all(dot(g, w) + c >= 0 for (g, c) in walls)

    def val_at(w):
        return min(dot(g, w) + c for (g, c) in live)

    cands = []   # (capped, kind, w, v_c)
    # corners: k walls tight
    if walls:
        for W in combinations(range(len(walls)), k):
            rows = [walls[i][0] for i in W]
            rhs = [-walls[i][1] for i in W]
            wv = solve_sq(rows, rhs)
            if wv is None or not feas(wv):
                continue
            v = val_at(wv)
            if v is not None:
                cands.append((v, 'corner', wv, None))
    # ties: r walls + s entries, r + s = k + 1, s >= 1
    nE = len(live)
    for r in range(0, k + 1):
        s = k + 1 - r
        if s < 1:
            continue
        for W in (combinations(range(len(walls)), r)
                  if r > 0 else [()]):
            wrows = [(walls[i][0], -walls[i][1]) for i in W]
            for I in combinations(range(nE), s):
                rows = ([list(wg) + [0] for (wg, wc) in wrows]
                        + [list(live[i][0]) + [-1] for i in I])
                rhs = ([wc for (wg, wc) in wrows]
                       + [-live[i][1] for i in I])
                sol = solve_sq(rows, rhs)
                if sol is None:
                    continue
                w_c = sol[:k]
                if not feas(w_c):
                    continue
                v_c = sol[k]
                capped = val_at(w_c)
                cands.append((capped, 'tie', w_c, v_c))
    if not cands:
        return (None, None, live, walls)
    m = max(c[0] for c in cands)
    att = None
    for (capped, kind, w_c, v_c) in cands:
        if (capped == m and kind == 'tie' and v_c == m
                and att is None):
            att = {'kind': 'tie', 'w': w_c, 'v': v_c,
                   'capped': capped}
    if att is None and all(c[1] == 'corner' for c in cands
                           if c[0] == m):
        att = {'kind': 'corner', 'w': next(c[2] for c in cands
                                          if c[0] == m),
               'v': m, 'capped': m}
    return (m, att, live, walls)


def rank_of(rows):
    """Rank of exact rows."""
    M = [list(r) for r in rows]
    rank = 0
    col = 0
    n = len(M[0]) if M else 0
    while col < n and rank < len(M):
        piv = None
        for r in range(rank, len(M)):
            if M[r][col] != 0:
                piv = r
                break
        if piv is None:
            col += 1
            continue
        M[rank], M[piv] = M[piv], M[rank]
        pv = M[rank][col]
        for r in range(len(M)):
            if r != rank and M[r][col] != 0:
                f = M[r][col] / pv
                M[r] = [a - f * b for a, b in zip(M[r],
                                                  M[rank])]
        rank += 1
        col += 1
    return rank


def tangent_basis(twall_grads, k):
    """A basis of the tangent space {d : g.d = 0 for all tight
    wall grads}. k <= 2 in this probe."""
    if not twall_grads:
        if k == 1:
            return [(F(1),)]
        return [(F(1), F(0)), (F(0), F(1))]
    if k == 1:
        return []          # one tight wall in R^1: dim 0
    # k == 2
    if rank_of([list(g) for g in twall_grads]) >= 2:
        return []
    g = twall_grads[0]
    if g[0] == 0 and g[1] == 0:
        return [(F(1), F(0)), (F(0), F(1))]
    return [(-g[1], g[0])]


def in_conv2(pts):
    """0 in conv of a finite point list in R^2 (subset method:
    singles, pairs, triples)."""
    for p in pts:
        if p == (F(0), F(0)):
            return True
    for (a, b) in combinations(pts, 2):
        cr = a[0] * b[1] - a[1] * b[0]
        if cr == 0 and dot(a, b) <= 0:
            return True
    for (a, b, c) in combinations(pts, 3):
        sol = solve_sq([[a[0], b[0], c[0]],
                        [a[1], b[1], c[1]],
                        [F(1), F(1), F(1)]],
                       [F(0), F(0), F(1)])
        if sol is not None and all(v >= 0 for v in sol):
            return True
    return False


def hull_ok(live, walls, w, m, k):
    """The relative hull test at the candidate point (μ2p-A,
    necessary condition): 0 in conv of the ACTIVE entries'
    signed restricted grads projected to the minimal face's
    tangent space."""
    active = [g for (g, c) in live if dot(g, w) + c == m]
    twalls = [g for (g, c) in walls if dot(g, w) + c == 0]
    basis = tangent_basis(twalls, k)
    if not basis:
        return True               # dim-0 face
    pg = [tuple(dot(g, b) for b in basis) for g in active]
    if len(basis) == 1:
        vals = [p[0] for p in pg]
        return min(vals) <= 0 <= max(vals)
    return in_conv2(pg)


# ---- the family ---------------------------------------------------------

def d4_forms(c0, t):
    Af = (F(1), F(-1), F(0), F(0))
    Bf = (F(-1), F(-1), t, (2 + c0) * t - F(4))
    Ff = (F(0), F(0), F(1), 2 - t)
    Gf = (F(0), F(0), F(-1), -t)
    return Af, Bf, Ff, Gf


def main():
    print("M007 §6.7 probe 24: the mu2p/mu4p candidate-"
          "comparison corroboration on D4(nu; c0) "
          "(pre-registered)")
    fails = []
    for c0 in C0S:
        print(f"--- c0 = {c0} ---")
        for t in TS:
            Af, Bf, Ff, Gf = d4_forms(c0, t)
            # ---- the node list: (name, pins, entries, x0, Z,
            #      table, k)
            nodes = [
                ("branch_A", [Af],
                 [("B", Bf, F(1)), ("F", Ff, F(1)),
                  ("G", Gf, F(1))] + BOX3,
                 (F(0), F(0), F(0)),
                 ((F(1), F(1), F(0)), (F(0), F(0), F(1))),
                 AM_TAB[c0][t], 2, "P24-1"),
                ("branch_B", [Af, Bf],
                 [("F", Ff, F(1)), ("G", Gf, F(1))] + BOX3,
                 (c0 * t / 2 - F(2), c0 * t / 2 - F(2), F(-2)),
                 ((t / 2, t / 2, F(1)),),
                 BM_TAB[c0][t], 1, "P24-2"),
                ("N_F", [Af, Ff],
                 [("B", Bf, F(1)), ("G", Gf, F(1))] + BOX3,
                 (F(-2), F(-2), F(-2) + t),
                 ((F(1), F(1), F(0)),),
                 NFM_TAB[c0][t], 1, "P24-3"),
                ("N_G", [Af, Gf],
                 [("B", Bf, F(1)), ("F", Ff, F(1))] + BOX3,
                 (F(-2), F(-2), -t),
                 ((F(1), F(1), F(0)),),
                 NGM_TAB[c0][t], 1, "P24-4"),
                ("LEAF_F", [Af, Ff, Bf],
                 [("G", Gf, F(1))] + BOX3,
                 (t * (t + c0) / 2 - F(2),
                  t * (t + c0) / 2 - F(2), t - F(2)),
                 (), LFM_TAB[c0][t], 0, "P24-5"),
                ("LEAF_G", [Af, Gf, Bf],
                 [("F", Ff, F(1))] + BOX3,
                 (t * (2 + c0 - t) / 2 - F(2),
                  t * (2 + c0 - t) / 2 - F(2), -t),
                 (), LGM_TAB[c0][t], 0, "P24-5"),
            ]
            for (name, pins, entries, x0, Z, tab, k,
                 lawid) in nodes:
                lab = f"{lawid} c0={c0} t={t} {name}"
                # P24-0 the frame
                if k >= 1:
                    fails = check(f"P24-0 {lab}: frame",
                                  frame_ok(pins, x0, Z), fails)
                # the comparison
                m_LP = node_margin_box(entries, x0, Z)
                fails = check(f"{lab}: m_LP == table "
                              f"({m_LP} vs {tab})",
                              m_LP == tab, fails)
                m_c, att, live, walls = cand_gen(entries, x0, Z)
                fails = check(f"{lab}: m_cand {m_c} == m_LP "
                              f"({m_LP}) [== table {tab}]",
                              m_c == m_LP == tab, fails)
                if m_c is not None:
                    # P24-6: attainment + hull
                    if k == 0:
                        fails = check(
                            f"P24-6 {lab}: k=0 evaluation "
                            "attains",
                            att is not None
                            and att['v'] == m_c, fails)
                    else:
                        fails = check(
                            f"P24-6 {lab}: a TIE candidate "
                            f"attains cap-inactive (att={att})",
                            att is not None
                            and att['kind'] == 'tie'
                            and att['v'] == m_c, fails)
                        if att is not None:
                            hok = hull_ok(live, walls, att['w'],
                                          m_c, k)
                            fails = check(
                                f"P24-6 {lab}: relative hull "
                                "PASSES at the attaining "
                                "candidate",
                                hok, fails)
            # ---- P24-7: the saddle/hull specimens (c0 = 0)
            if c0 == 0 and t > 0:
                # the bare (B, F, x1p) crossing on branch_A
                sol = solve_sq(
                    [[F(-2), t, F(-1)],
                     [F(0), F(1), F(-1)],
                     [F(1), F(0), F(-1)]],
                    [F(4) - 2 * t, t - F(2), F(-2)])
                v_bare = t * t / (3 - t)
                fails = check(
                    f"P24-7 c0=0 t={t}: the bare (B,F,x1p) "
                    f"crossing value {sol} = t²/(3−t) = "
                    f"{v_bare} (interior: u, x3 in (−2,2))",
                    sol is not None
                    and sol[2] == v_bare
                    and F(-2) < sol[0] < F(2)
                    and F(-2) < sol[1] < F(2), fails)
                grads = [(F(-2), t), (F(0), F(1)), (F(1), F(0))]
                fails = check(
                    f"P24-7 c0=0 t={t}: hull FAILS at the bare "
                    "crossing (the saddle)",
                    not in_conv2(grads), fails)
                asc = None
                for a in range(-12, 13):
                    for b in range(-12, 13):
                        if all(dot(g, (F(a), F(b))) > 0
                               for g in grads):
                            asc = (F(a), F(b))
                            break
                    if asc:
                        break
                fails = check(
                    f"P24-7 c0=0 t={t}: an integer ascent "
                    f"direction exists (d = {asc})",
                    asc is not None, fails)
                fails = check(
                    f"P24-7 c0=0 t={t}: the bare value "
                    f"{v_bare} < the margin {AM_TAB[c0][t]} "
                    "(the saddle never attains)",
                    v_bare < AM_TAB[c0][t], fails)
                # the winning (B, G, x1p) tie + hull weights
                wts = solve_sq(
                    [[F(-2), F(0), F(1)],
                     [t, F(-1), F(0)],
                     [F(1), F(1), F(1)]],
                    [F(0), F(0), F(1)])
                want = (F(1) / (3 + t), t / (3 + t),
                        F(2) / (3 + t))
                fails = check(
                    f"P24-7 c0=0 t={t}: the winner's hull "
                    f"weights {wts} == (1, t, 2)/(3+t) "
                    "(the (lambda 20) witnesses)",
                    wts == want, fails)
                sol2 = solve_sq(
                    [[F(-2), t, F(-1)],
                     [F(0), F(-1), F(-1)],
                     [F(1), F(0), F(-1)]],
                    [F(4) - 2 * t, t, F(-2)])
                fails = check(
                    f"P24-7 c0=0 t={t}: the (B,G,x1p) tie "
                    f"value {sol2} = J/(3+t) = "
                    f"{t * (2 - t) / (3 + t)} (the margin)",
                    sol2 is not None
                    and sol2[2] == t * (2 - t) / (3 + t)
                    and sol2[2] == AM_TAB[c0][t], fails)
    if fails:
        print(f"FAIL ({len(fails)}):")
        for f in fails:
            print("  " + f)
        sys.exit(1)
    print("ALL PASS")


if __name__ == "__main__":
    main()
