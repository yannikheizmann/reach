#!/usr/bin/env python3
"""E40 recompute — the (λ23)/probe 25 μ7 type-table laws.

MAIN-AGENT FRESH-IMPLEMENTATION fallback (one subagent launch
per the standing discipline; separate e40_sub_* files). Fresh
stdlib-only exact recomputation: NO imports of any
m007_sidefree_probe* module or repo code. The auditor
re-derives the D4 branch_A slice data from the family forms;
AM_TAB below is a COMPARISON TARGET ONLY.

The re-derived setup: D4(ν; c₀) branch_A slice x = (u, u, x₃)
with A = x₁−x₂ pinned; the auditor frame (q, s) with
  q = u + 2 = x₁ + 2 ∈ [0,4],  s = x₃ + 2 ∈ [0,4]   (box rows).
CORNER IDENTITY (re-derived from B = −x₁−x₂−4+t(x₃+2)+c₀t):
  B|slice = c₀t + t·s − 2·q.
Live entries as functions of (q, s):
  B = c₀t + t·s − 2·q,  F = s − t,  G = 2 − t − s,
  bx1p = q,  bx1n = 4−q,  bx3p = s,  bx3n = 4−s
  (the six σ-signed slacks dedup to four on the A-slice).
Walls = the same four ≥ 0. J = t(2+c₀−t).

THE FOUR HAND FAMILIES (each solved exactly, fully capped):
  up-tie (B, G, q) = v      ⟹ v = J/(3+t),  (q,s) = (v, 2−t−v)
  release-tie (B, q, s) = v ⟹ v = c₀t/(3−t), (q,s) = (v, v)
  wall-tie q = 0 ∧ (B, G) = v ⟹ v = J/(1+t), (q,s) = (0, 2−t−v)
  corner (q,s) = (0,0)     ⟹ value = live-entry min there.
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


# registered comparison target (transcribed literal)
AM_TAB = {F(0): tab(F(0), F(0), F(0), F(7, 52), F(3, 14)),
          F(2): tab(F(-1), F(-1, 2), F(0), F(15, 52), F(1, 2)),
          F(-1): tab(F(1, 7), F(1, 13), F(0), F(3, 52), F(1, 14)),
          F(-2): tab(F(2, 7), F(2, 13), F(0), F(-1, 20), F(-1, 6))}


def Jf(c0, t):
    return t * (2 + c0 - t)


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


# ---- the auditor's exact restriction of the ORIGINAL 3-var forms ----
def restrict_check(c0, t):
    """Restrict B = ((−1,−1,t), −4+2t+c₀t) to x = (q−2, q−2, s−2):
    grad (−2, t), const c₀t — the corner identity B = c₀t+ts−2q."""
    a3 = (F(-1), F(-1), t)
    c3 = F(-4) + 2 * t + c0 * t
    base = (F(-2), F(-2), F(-2))          # (q,s) = (0,0)
    dq = (F(1), F(1), F(0))               # x per unit q
    ds = (F(0), F(0), F(1))               # x per unit s
    k0 = sum(a3[i] * base[i] for i in range(3)) + c3
    g = (sum(a3[i] * dq[i] for i in range(3)),
         sum(a3[i] * ds[i] for i in range(3)))
    return g, k0


def entries(c0, t):
    """[(name, grad (2,), const)] — the seven live entries."""
    return [
        ("B", (F(-2), t), c0 * t),
        ("F", (F(0), F(1)), -t),
        ("G", (F(0), F(-1)), 2 - t),
        ("bx1p", (F(1), F(0)), F(0)),
        ("bx1n", (F(-1), F(0)), F(4)),
        ("bx3p", (F(0), F(1)), F(0)),
        ("bx3n", (F(0), F(-1)), F(4)),
    ]


WALLS = [("wq+", (F(1), F(0)), F(0)), ("wq-", (F(-1), F(0)), F(4)),
         ("ws+", (F(0), F(1)), F(0)), ("ws-", (F(0), F(-1)), F(4))]


def fval(gk, w):
    g, k0 = gk[1], gk[2]
    return k0 + g[0] * w[0] + g[1] * w[1]


def wval(wl, w):
    g, k0 = wl[1], wl[2]
    return k0 + g[0] * w[0] + g[1] * w[1]


# ---- the LP (vertex enumeration, fresh) ----
def lp_margin(c0, t):
    ents = entries(c0, t)
    rows = []                                   # (coeffs (q,s,v), const)
    for wl in WALLS:
        rows.append((wl[1] + (F(0),), wl[2]))
    for e in ents:
        rows.append((e[1] + (F(-1),), e[2]))
    best = None
    for S in combinations(range(len(rows)), 3):
        M = [rows[i][0] for i in S]
        b = [-rows[i][1] for i in S]
        sol = solve_sq(M, b)
        if sol is None:
            continue
        if all(sum(ci * xi for ci, xi in zip(rows[i][0], sol))
               + rows[i][1] >= 0 for i in range(len(rows))):
            if best is None or sol[2] > best:
                best = sol[2]
    return best


# ---- the four hand families ----
def fams(c0, t):
    """dict family -> (point (q,s), v_c or None, feasible, capped)."""
    out = {}
    ents = entries(c0, t)
    # up-tie: B = v, G = v, q = v
    sol = solve_sq([(F(-2), t, F(-1)), (F(0), F(-1), F(-1)),
                    (F(1), F(0), F(-1))],
                   [-(c0 * t), -(2 - t), F(0)])
    out["up"] = _mk(ents, sol[:2], sol[2])
    # release-tie: B = v, q = v, s = v
    sol = solve_sq([(F(-2), t, F(-1)), (F(1), F(0), F(-1)),
                    (F(0), F(1), F(-1))],
                   [-(c0 * t), F(0), F(0)])
    out["release"] = _mk(ents, sol[:2], sol[2])
    # wall-tie: q = 0, B = v, G = v
    sol = solve_sq([(F(1), F(0), F(0)), (F(-2), t, F(-1)),
                    (F(0), F(-1), F(-1))],
                   [F(0), -(c0 * t), -(2 - t)])
    out["wall"] = _mk(ents, sol[:2], sol[2])
    # corner: (q,s) = (0,0)
    pt = (F(0), F(0))
    vals = [fval(e, pt) for e in ents]
    out["corner"] = (pt, None, True, min(vals))
    return out


def _mk(ents, w, v_c):
    feas = all(wval(wl, w) >= 0 for wl in WALLS)
    capped = min(fval(e, w) for e in ents)
    return (w, v_c, feas, capped)


def fam_max(fam):
    caps = [f[3] for f in fam.values() if f[2]]
    return max(caps) if caps else None


def r_of(w):
    return sum(1 for wl in WALLS if wval(wl, w) == 0)


def active_at(c0, t, w, m):
    return {e[0] for e in entries(c0, t) if fval(e, w) == m}


def pred_regime(c0, t):
    if t == 0:
        return "corner", 2
    if t > 0:
        return ("up", 0) if c0 > F(-2) else ("wall", 1)
    # t < 0
    if c0 < 0:
        return "release", 0
    return "corner", 2


def main():
    print("E40 recompute — the (λ23)/probe 25 μ7 type-table laws")
    print("grid TS =", [str(t) for t in TS],
          " C0S =", [str(c) for c in C0S])
    for c0 in C0S:
        for t in TS:
            cell = f"c0={c0} t={t}"
            # (1) the corner identity
            g, k0 = restrict_check(c0, t)
            check(f"I {cell}: B|slice == c0t + t·s − 2q (grad (−2,t), "
                  f"const c0t)", g == (F(-2), t) and k0 == c0 * t,
                  f"got grad {g} const {k0}")
            fam = fams(c0, t)
            jv = Jf(c0, t)
            # (2) the three closed forms
            check(f"CF {cell}: up-tie v == J/(3+t)",
                  fam["up"][1] == jv / (3 + t),
                  f"{fam['up'][1]} vs {jv / (3 + t)}")
            check(f"CF {cell}: release-tie v == c0t/(3−t)",
                  fam["release"][1] == c0 * t / (3 - t),
                  f"{fam['release'][1]} vs {c0 * t / (3 - t)}")
            check(f"CF {cell}: wall-tie v == J/(1+t)",
                  fam["wall"][1] == jv / (1 + t),
                  f"{fam['wall'][1]} vs {jv / (1 + t)}")
            # (3) the four-family hand table == AM_TAB == LP
            fm = fam_max(fam)
            lm = lp_margin(c0, t)
            want = AM_TAB[c0][t]
            check(f"P25-7 {cell}: family max == AM_TAB ({fm} vs {want})",
                  fm == want)
            check(f"P25-7 {cell}: LP margin == AM_TAB ({lm} vs {want})",
                  lm == want)
            # (4) the gates
            for nm in ("up", "release"):
                w, v_c, feas, _ = fam[nm]
                check(f"GATE {cell}: the {nm}-tie box-feasible iff v ≥ 0 "
                      f"(v={v_c}, feasible={feas})",
                      feas == (v_c >= 0))
            # (5)+(6) the census + per-regime laws at the predicted regime
            rname, rr = pred_regime(c0, t)
            w, v_c, feas, capped = fam[rname]
            act = active_at(c0, t, w, fm)
            check(f"P25-8 {cell}: the {rname} family attains the max "
                  f"with r == {rr}", feas and capped == fm
                  and r_of(w) == rr,
                  f"capped={capped} fammax={fm} r={r_of(w)}")
            if t == 0:
                check(f"P25-1 {cell}: corner attains, active ⊇ "
                      f"{{B, bx1p, bx3p}} (all 0)",
                      {"B", "bx1p", "bx3p"} <= act)
                check(f"P25-1 {cell}: F = 0 at the corner too",
                      fval(("F", (F(0), F(1)), -t), w) == 0)
            elif t > 0 and c0 > F(-2):
                check(f"P25-2 {cell}: up-tie active ⊇ {{B, G, bx1p}}, "
                      f"v = J/(3+t)",
                      {"B", "G", "bx1p"} <= act and v_c == jv / (3 + t))
                _, wv, wf, wcap = fam["wall"]
                check(f"P25-2 {cell}: the wall family capped {wcap} "
                      f"strictly below the margin {fm}",
                      not (wf and wcap == fm) and (not wf or wcap < fm))
                check(f"LAW4 {cell}: wall never attains "
                      f"(v_wall={wv} > 0 ⟹ capped < max)",
                      not (wv > 0 and wf and wcap == fm))
            elif t > 0 and c0 == F(-2):
                check(f"P25-3 {cell}: r=1, the single tight wall is the "
                      f"q-wall (grad (1,0))",
                      r_of(w) == 1 and wval(WALLS[0], w) == 0
                      and WALLS[0][1] == (F(1), F(0)))
                check(f"P25-3 {cell}: active == {{B, G}} exactly, "
                      f"v = J/(1+t) < 0, cap inactive (bx1p=0 > v)",
                      act == {"B", "G"} and v_c == jv / (1 + t)
                      and v_c < 0 and capped == v_c
                      and fval(("bx1p", (F(1), F(0)), F(0)), w) > v_c)
            elif t < 0 and c0 == 0:
                check(f"P25-4 {cell}: m = 0, corner r = 2, BOTH closed "
                      f"forms vanish",
                      fm == 0 and r_of(w) == 2
                      and fam["release"][1] == 0 and c0 * t == 0)
            elif t < 0 and c0 == F(2):
                check(f"P25-5 {cell}: corner active == {{B}} exactly, "
                      f"m == c0t", act == {"B"} and fm == c0 * t)
                _, rv, rf, _ = fam["release"]
                check(f"P25-5 {cell}: release v = {rv} < 0 and its point "
                      f"box-infeasible (q = v < −2's slack q < 0)",
                      rv < 0 and not rf)
            elif t < 0 and c0 < 0:
                check(f"P25-6 {cell}: release active ⊇ {{B, bx1p, bx3p}}, "
                      f"v = c0t/(3−t) > 0",
                      {"B", "bx1p", "bx3p"} <= act
                      and v_c == c0 * t / (3 - t) and v_c > 0)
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
    print(f"E40 VERDICT: ALL PASS {len(RESULTS)} checks")


if __name__ == "__main__":
    main()
