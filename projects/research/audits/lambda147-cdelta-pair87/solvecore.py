#!/usr/bin/env python3
"""λ147-C (unit 163, second successor) — C-3 C-Δ probe: the Δ-SOLVE
decision procedure (skeleton §4.4, frozen VERBATIM semantics), used by
step 5 (D3) and step 6 (the candidate inventory).

The Δ-SOLVE decision procedure (exact; frozen): cells := the 2D cells of
(kink_lines(p) ∪ {z₀′ = 0, z₁′ = 0}) ∩ B (convex polygons, the loaded
λ136 _clip_halfplane machinery); per cell, T_C := f_p's affine piece (fit
from 3 non-collinear vertices, residual machine-checked = 0 at all
vertices) and the new-L1 state s := (sign z₀′, sign z₁′) at the centroid,
so the new reader's pre-activation is P_s(x) := c·[s₀]z₀′(x) + d·[s₁]z₁′(x)
+ β — affine in x, LINEAR in (c,d,β).  Per cell the constraint
ω·σ(P_s) = T_C is the λ128 Lemma-L-M disjunction: (K) [P_s = T_C/ω on C
∧ P_s ≥ 0 on C] ∨ (S) [P_s ≤ 0 on C ∧ T_C ≡ 0].  Procedure: accumulate
the (K)-forced equality rows from all T_C ≢ 0 cells (3 affine-equality
rows each); RREF over (c,d,β) — a contradictory row = the exact
infeasibility certificate; else particular solution (free vars := 0) and
check every cell ((K)-cells: affine equality + vertex signs; T_C ≡ 0
cells: P ≤ 0 at vertices, with the declared fallback of pinning P ≡ 0 on
failing cells and re-solving); a feasible witness is re-checked by the
INDEPENDENT full admission check (E3 + two-engine) — a disagreement
raises F1.  SOUND-BUT-NOT-COMPLETE (declared honestly): a witness found
is verified (correct admission); no witness found does NOT prove
infeasibility (the fallback enumeration is declared: free-variable grid
{−2,−1,−1/2,0,1/2,1,2} per free var, ≤ 49 tries) — a SOLVE candidate
declared dead is dead-within-the-procedure, recorded as such.

Scaling convention (recorded): the (K)-forced rows and all cell checks
use the RESCALED target T̃_C := T_C/ω (ω ∈ {1, 2}, division exact), so
the solved (c,d,β) satisfies P_s ≡ T_C/ω directly and the candidate is
built with outw[j] := ω.

Soundness extension (recorded): on a (K)-cell the affine identity
P_s ≡ T_C/ω is forced for EVERY solution of the accumulated rows, so a
vertex with T_C/ω < 0 on a (K)-cell is an EXACT sign-infeasibility
certificate (the disjunction is exhaustive per cell and (S) needs
T_C ≡ 0).  All arithmetic EXACT (fractions.Fraction).
"""

import os
import sys
from fractions import Fraction as F
from itertools import product

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import machinery as MW                                    # noqa: E402
import cdelta as CD                                        # noqa: E402

mod = CD.mod
_clip_halfplane = mod._clip_halfplane
_poly_area = mod._poly_area

GRID = [F(x) for x in (-2, -1, F(-1, 2), 0, F(1, 2), 1, 2)]


def _box_poly(Mt):
    M = F(Mt)
    return [(M, M), (M, -M), (-M, -M), (-M, M)]


def dedup_lines(lines):
    seen, out = set(), []
    for ln in lines:
        if (ln[0], ln[1]) == (0, 0):
            continue
        if ln in seen:
            continue
        seen.add(ln)
        out.append(ln)
    return out


def solve_cells(p, W1p, b1p, Mt):
    """The 2D cells of (kink_lines(p) ∪ {z₀′=0, z₁′=0}) ∩ [−Mt,Mt]² as
    convex polygons with (s₀,s₁) signs at the centroid.  f_p is affine
    on every cell (the cells refine the kink_lines(p) arrangement)."""
    lines = dedup_lines(list(mod.kink_lines(p)))
    for k in range(2):
        if (W1p[k][0], W1p[k][1]) != (0, 0):
            lines = dedup_lines(
                lines + [(W1p[k][0], W1p[k][1], b1p[k])])
    polys = [_box_poly(Mt)]
    for ln in lines:
        nxt = []
        for poly in polys:
            nxt.append(_clip_halfplane(poly, ln))
            nxt.append(_clip_halfplane(poly, (-ln[0], -ln[1], -ln[2])))
        polys = [q for q in nxt if len(q) >= 3 and _poly_area(q) != 0]
    cells = []
    for poly in polys:
        n = len(poly)
        cx = sum(v[0] for v in poly) / n
        cy = sum(v[1] for v in poly) / n
        signs = []
        for k in range(2):
            if (W1p[k][0], W1p[k][1]) == (0, 0):
                signs.append(1 if b1p[k] > 0 else 0)
            else:
                z = W1p[k][0] * cx + W1p[k][1] * cy + b1p[k]
                signs.append(1 if z > 0 else 0)
        cells.append((poly, tuple(signs)))
    return cells


def _three_noncollinear(pts):
    n = len(pts)
    for i in range(n):
        for j in range(i + 1, n):
            for k in range(j + 1, n):
                det = ((pts[j][0] - pts[i][0]) * (pts[k][1] - pts[i][1])
                       - (pts[k][0] - pts[i][0]) * (pts[j][1] - pts[i][1]))
                if det != 0:
                    return (i, j, k)
    raise RuntimeError("no 3 non-collinear vertices in a 2D cell")


def _fit_affine(poly, vals):
    """Fit a·x + b·y + c to the vertex values (exact); loud on residual
    (f must be affine on the cell — an arrangement cell of its own kink
    lines).  Returns (a, b, c)."""
    pts = list(poly)
    i, j, k = _three_noncollinear(pts)
    (x1, y1), (x2, y2), (x3, y3) = pts[i], pts[j], pts[k]
    v1, v2, v3 = vals[i], vals[j], vals[k]
    det = ((x2 - x1) * (y3 - y1) - (x3 - x1) * (y2 - y1))
    a = ((v2 - v1) * (y3 - y1) - (v3 - v1) * (y2 - y1)) / det
    b = ((v3 - v1) * (x2 - x1) - (v2 - v1) * (x3 - x1)) / det
    c = v1 - a * x1 - b * y1
    for (x, y), v in zip(pts, vals):
        if a * x + b * y + c != v:
            raise RuntimeError(
                f"NON-AFFINE residual on a solve cell: f_p is not affine "
                f"on an arrangement cell of its own kink lines — "
                f"machinery inconsistency (F3-class) at {(x, y)}")
    return a, b, c


def _rref(rows):
    """Exact RREF over rows [c, d, b | rhs] (3 unknowns).  Returns
    (rref_rows, pivots, contradictory)."""
    m = [list(r) for r in rows]
    pivots = []
    r = 0
    for col in range(3):
        piv = None
        for i in range(r, len(m)):
            if m[i][col] != 0:
                piv = i
                break
        if piv is None:
            continue
        m[r], m[piv] = m[piv], m[r]
        pv = m[r][col]
        m[r] = [x / pv for x in m[r]]
        for i in range(len(m)):
            if i != r and m[i][col] != 0:
                fac = m[i][col]
                m[i] = [x - fac * y for x, y in zip(m[i], m[r])]
        pivots.append(col)
        r += 1
        if r == len(m):
            break
    contradictory = any(
        all(x == 0 for x in row[:3]) and row[3] != 0 for row in m)
    return m, pivots, contradictory


def _particular(rref_rows, pivots):
    """Particular solution (free vars := 0) + the free columns."""
    free = [c for c in range(3) if c not in pivots]
    sol = [F(0), F(0), F(0)]
    for i, col in enumerate(pivots):
        sol[col] = rref_rows[i][3]
    return sol, free


class _Pos:
    """Module-scoped current position for the row/check builders."""
    W1p = None
    b1p = None


def _rows_for(cells, tinfo, indices):
    """3 affine-equality rows per listed cell: P_s(x_v) = T̃_C(x_v) at 3
    non-collinear vertices (tinfo holds the ω-rescaled target; pinned
    S-cells carry T̃ ≡ 0)."""
    W1p, b1p = _Pos.W1p, _Pos.b1p
    rows = []
    for idx in indices:
        poly, signs = cells[idx]
        kind, T = tinfo[idx]
        s0, s1 = signs
        i, j, k = _three_noncollinear(list(poly))
        for vi in (i, j, k):
            x, y = poly[vi]
            rhs = T[0] * x + T[1] * y + T[2]
            rows.append([s0 * (W1p[0][0] * x + W1p[0][1] * y + b1p[0]),
                         s1 * (W1p[1][0] * x + W1p[1][1] * y + b1p[1]),
                         F(1), rhs])
    return rows


def _cell_check(cells, tinfo, sol):
    """Check every cell for (c,d,β) = sol against the rescaled targets.
    Returns (ok, failK, failS) with failing cell indices (exact)."""
    c_, d_, b_ = sol
    W1p, b1p = _Pos.W1p, _Pos.b1p
    failK, failS = [], []
    for idx, (poly, signs) in enumerate(cells):
        kind, T = tinfo[idx]
        s0, s1 = signs
        aP = (c_ * s0) * W1p[0][0] + (d_ * s1) * W1p[1][0]
        bP = (c_ * s0) * W1p[0][1] + (d_ * s1) * W1p[1][1]
        cP = (c_ * s0) * b1p[0] + (d_ * s1) * b1p[1] + b_
        for (x, y) in poly:
            P = aP * x + bP * y + cP
            if kind == 'K':
                if P != T[0] * x + T[1] * y + T[2]:
                    failK.append(idx)      # forced-equality re-check
                    break
                if P < 0:
                    failK.append(idx)      # (K) vertex-sign failure
                    break
            else:
                if P > 0:
                    failS.append(idx)      # (S) vertex-sign failure
                    break
    return (not failK and not failS), failK, failS


def solve_position(p, W1p, b1p, j, omega, Mt, pin_bound=40):
    """Run the frozen Δ-SOLVE decision procedure at one position
    ((W1p, b1p) = the post-position L1), consolidated slot j, content
    scale ω, box [−Mt,Mt]².  Returns a record with status ∈
    {'WITNESS', 'EXACT-INFEASIBLE-SIGN', 'EXACT-INFEASIBLE-ROWS',
    'DEAD-WITHIN-PROCEDURE'} and, when a witness is found, its (c,d,β)
    and the built candidate net q (outw[j] := ω; slot 1−j := the
    declared dead-completion)."""
    _Pos.W1p, _Pos.b1p = W1p, b1p
    cells = solve_cells(p, W1p, b1p, Mt)
    tinfo = []
    for poly, signs in cells:
        vals = [mod.f_eval(p, v) for v in poly]
        a, b, c = _fit_affine(poly, vals)
        if (a, b, c) == (F(0), F(0), F(0)):
            tinfo.append(('S', (F(0), F(0), F(0))))
        else:
            tinfo.append(('K', (a / F(omega), b / F(omega), c / F(omega))))
    kidx = [i for i, t in enumerate(tinfo) if t[0] == 'K']
    sidx = [i for i, t in enumerate(tinfo) if t[0] == 'S']
    rec = {"n_cells": len(cells), "n_K_cells": len(kidx),
           "n_S_cells": len(sidx), "omega": str(omega), "slot_j": j,
           "M": str(Mt)}

    # (1) exact sign-infeasibility pre-check: T̃_C < 0 at a vertex of a
    # (K)-cell (the identity P_s ≡ T̃_C is forced there; (S) needs T ≡ 0)
    for i in kidx:
        a, b, c = tinfo[i][1]
        for (x, y) in cells[i][0]:
            if a * x + b * y + c < 0:
                rec["status"] = "EXACT-INFEASIBLE-SIGN"
                rec["certificate"] = {
                    "cell": i, "vertex": [str(x), str(y)],
                    "T_C_at_vertex": str((a * x + b * y + c) * F(omega)),
                    "reason": "T_C/ω < 0 at a vertex of a T≢0 cell: the "
                              "(K) identity P_s ≡ T_C/ω is forced there "
                              "and (S) needs T_C ≡ 0 — the disjunction is "
                              "exhaustive, no solution exists"}
                return rec

    # (2) the (K)-forced rows + RREF (contradictory row = exact
    # infeasibility certificate)
    rows = _rows_for(cells, tinfo, kidx)
    rr, piv, contra = _rref(rows)
    if contra:
        rec["status"] = "EXACT-INFEASIBLE-ROWS"
        rec["certificate"] = {"contradictory_rref_row": [
            str(x) for x in next(
                row for row in rr
                if all(x == 0 for x in row[:3]) and row[3] != 0)]}
        return rec

    # (3) particular solution + cell checks, with the declared
    # pin-and-re-solve fallback on failing (S)-cells (bounded, loud)
    pinned = set()
    grid_needed = False
    for _ in range(pin_bound + 1):
        sol, free = _particular(rr, piv)
        ok, failK, failS = _cell_check(cells, tinfo, sol)
        if ok:
            return _witness_rec(rec, sol, free, p, W1p, b1p, j, omega, Mt)
        if failK:
            grid_needed = True          # free vars may repair the signs
            break
        new_pins = [i for i in failS if i not in pinned]
        if not new_pins:
            grid_needed = True
            break
        for i in new_pins:
            pinned.add(i)
        rows.extend(_rows_for(cells, tinfo, sorted(new_pins)))
        rr, piv, contra = _rref(rows)
        if contra:
            grid_needed = True          # pinning choice dead: grid may
            break                        # still satisfy (S) elsewhere

    # (4) the declared fallback enumeration: free-var grid, ≤ 49 tries
    if grid_needed:
        sol0, free = _particular(rr, piv)
        tries = 0
        truncated = False
        if free:
            for assign in product(GRID, repeat=len(free)):
                if tries >= 49:
                    truncated = True
                    break
                tries += 1
                sol = list(sol0)
                for col, val in zip(free, assign):
                    sol[col] = val
                ok, failK, failS = _cell_check(cells, tinfo, sol)
                if ok:
                    rec["grid_tries"] = tries
                    return _witness_rec(rec, sol, free, p, W1p, b1p, j,
                                        omega, Mt, grid_assignment=assign)
        rec["grid_tries"] = tries
        rec["grid_truncated"] = truncated
    rec["status"] = "DEAD-WITHIN-PROCEDURE"
    rec["note"] = ("sound-but-not-complete (declared): no witness found "
                   "does NOT prove infeasibility; recorded as such")
    return rec


def _witness_rec(rec, sol, free, p, W1p, b1p, j, omega, Mt,
                 grid_assignment=None):
    rec["status"] = "WITNESS"
    rec["witness"] = {"c": str(sol[0]), "d": str(sol[1]), "b": str(sol[2]),
                      "free_vars": len(free)}
    if grid_assignment is not None:
        rec["witness"]["grid_assignment"] = [str(v) for v in grid_assignment]
    rec["q"] = build_solve_q(p, W1p, b1p, j, omega, sol, Mt)
    return rec


def build_solve_q(p, W1p, b1p, j, omega, sol, Mt):
    """The Δ-SOLVE candidate net: position L1; slot j := (c, d, β, ω);
    slot 1−j := the declared dead-completion ((−1,−1), −(Mt+1), outw
    unchanged)."""
    q = mod.pc(p)
    q[0] = [[F(x) for x in r] for r in W1p]
    q[1] = [F(x) for x in b1p]
    q[2][j] = [F(sol[0]), F(sol[1])]
    q[3][j] = F(sol[2])
    q[4][j] = F(omega)
    q[2][1 - j] = [F(-1), F(-1)]
    q[3][1 - j] = F(-(F(Mt) + 1))
    # outw[1−j] unchanged (declared)
    return q
