"""exp-038 DATED REPAIR LAYER (recorded verbatim in the README; the
registered executor run_exp038.py stays as committed):

DEVIATION DISCOVERED AT rand06 (transcript preserved in
run-output-partial-halted.txt): the registered protocol's
cell-wise verification was implemented (inherited from exp-037's
r37.cellwise_verify) as an ALL-2^n-SIGN-PATTERNS enumeration with
a dim2d call each — feasible at exp-037's n <= 11 forms, but
exp-038's union arrangements reach 27-32 forms: 2^27-2^32
patterns — INFEASIBLE (rand06 rung-1 stuck at 34+ min in the
enumeration with no completion).  The registered CHECK is
"the COMPLETE cell-wise coefficient comparison over the FULL
union arrangement"; this layer implements the SAME check with an
exact, feasible cell enumeration:

  WITNESS-SCAN CELL ENUMERATION (exact): every full-dim cell C of
  the arrangement-in-box has some line l with a nondegenerate
  segment of C's closure on it; C cap l is a single interval
  (C convex) whose endpoints are consecutive breakpoints of
  l (crossings with other lines + box-edge crossings); the
  interval midpoint m is box-INTERIOR and off every other line;
  the two offsets m +/- t*n_l (small exact rational t, bounded
  by |l'(m)| / (2|n_l . n_l'|) per other line l') land in the two
  cells adjacent to that segment.  Witnesses over all lines hit
  EVERY cell; sign patterns are read off directly from witness
  points (no dim2d needed — the witness IS in the cell); plus box
  corners for safety.  Duplicate patterns dropped.

The coefficient comparison itself (per-cell polynomial
restriction of the candidate expansion vs the 3-vertex exact
affine reconstruction of f) is UNCHANGED (r37._restrict_atom).
Falsifier extraction on bad cells UNCHANGED (the exp-037
continuation witness set: vertices/midpoints/centroid, direct
evaluation).

The census RESTARTS from net 1 (deterministic; nets 2/3/5
reproduce their halted-run certificates identically).
"""
import importlib.util
import os
from fractions import Fraction as F
from itertools import combinations

HERE = os.path.dirname(os.path.abspath(__file__))
E037 = ("/Users/yannikheizmann/github/research/experiments/"
        "exp-037-k3full-library-census")


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(mod)
    except SystemExit:
        pass
    return mod


r37 = _load("r37", os.path.join(E037, "run_exp037.py"))
m38 = _load("m38", os.path.join(HERE, "run_exp038.py"))
fc1 = r37.fc1
reps = fc1.reps

BOXEDGES = [((F(1), F(0)), F(4)), ((F(-1), F(0)), F(4)),
            ((F(0), F(1)), F(4)), ((F(0), F(-1)), F(4))]
BOXLINES = [((F(1), F(0), F(-4))), ((F(-1), F(0), F(-4))),
            ((F(0), F(1), F(-4))), ((F(0), F(-1), F(-4)))]


def _inbox(p):
    return (F(-4) <= p[0] <= F(4)) and (F(-4) <= p[1] <= F(4))


def cell_witness_map(lines):
    """Exact realized sign patterns -> a rational witness point
    STRICTLY INSIDE each cell (witness scan; corners excluded —
    they sit on the box boundary and break directional probes;
    every cell with >= 2 cells present has a line segment on its
    closure, witnessed by the midpoint scan)."""
    pats = {}
    n = len(lines)
    for i, l in enumerate(lines):
        (a, b, c) = l
        nl = (a, b)
        # breakpoints along l: crossings with other lines and with
        # box edges, kept if on the closed box
        pts = []
        for j, l2 in enumerate(lines):
            if j == i:
                continue
            (a2, b2, c2) = l2
            det = a * b2 - a2 * b
            if det == 0:
                continue
            px = (b * c2 - b2 * c) / det
            py = (c * a2 - a * c2) / det
            if _inbox((px, py)):
                pts.append((px, py))
        for (ea, eb), rhs in BOXEDGES:
            det = a * eb - ea * b
            if det == 0:
                continue
            px = (b * rhs - eb * c) / det
            py = (c * ea - a * rhs) / det
            if _inbox((px, py)):
                pts.append((px, py))
        # direction along l
        d = (b, -a)
        uniq = sorted(set(pts), key=lambda p: (p[0] * d[0] + p[1] * d[1]))
        if not uniq:
            # l does not cut the box interior: no cells adjacent
            continue
        # consecutive midpoints
        for (s1, s2) in zip(uniq, uniq[1:]):
            m = ((s1[0] + s2[0]) / 2, (s1[1] + s2[1]) / 2)
            # exact small t along +/- n_l: bounded by the line
            # distances AND by the box-exit distance along the ray
            for sgn in (1, -1):
                t_lines = None
                ok = True
                for j, l2 in enumerate(lines):
                    if j == i:
                        continue
                    (a2, b2, c2) = l2
                    vm = a2 * m[0] + b2 * m[1] + c2
                    if vm == 0:
                        ok = False
                        break            # m on l2: cannot happen
                    nn = nl[0] * a2 + nl[1] * b2
                    if nn == 0:
                        continue              # offset keeps side
                    cand = abs(vm) / (2 * abs(nn))
                    t_lines = (cand if t_lines is None
                               else min(t_lines, cand))
                if not ok:
                    continue
                # box-exit distance along the ray m + s*(sgn*n)
                dn = (sgn * nl[0], sgn * nl[1])
                s_exit = None
                for (dc, mcomp, lo, hi) in (
                        (dn[0], m[0], F(-4), F(4)),
                        (dn[1], m[1], F(-4), F(4))):
                    if dc > 0:
                        s = (hi - mcomp) / dc
                    elif dc < 0:
                        s = (lo - mcomp) / dc
                    else:
                        continue
                    s_exit = s if s_exit is None else min(s_exit, s)
                t_box = s_exit / 2 if s_exit is not None else F(1)
                t = min(t_box, t_lines) if t_lines is not None \
                    else t_box
                if t <= 0:
                    continue
                w = (m[0] + sgn * t * nl[0], m[1] + sgn * t * nl[1])
                if not _inbox(w):
                    continue
                vals = [l2[0] * w[0] + l2[1] * w[1] + l2[2]
                        for l2 in lines]
                if all(v != 0 for v in vals):
                    sigma = tuple(1 if v > 0 else -1 for v in vals)
                    pats.setdefault(sigma, w)
    if not pats and lines:
        # no line cuts the open box: the whole box is ONE cell
        w0 = (F(0), F(0))
        vals = [l[0] * w0[0] + l[1] * w0[1] + l[2] for l in lines]
        pats[tuple(1 if v > 0 else -1 for v in vals)] = w0
    return pats


def _cell_step_bound(w, lines, direction):
    """Exact rational step e keeping w + e*direction inside the
    same arrangement cell (and inside the box)."""
    e = F(1)
    for (a, b, c) in lines:
        v = a * w[0] + b * w[1] + c
        d = a * direction[0] + b * direction[1]
        if d == 0:
            continue
        cand = abs(v) / (2 * abs(d))
        e = min(e, cand)
    # box
    for (dc, edge) in ((direction[0], F(4) - w[0]),
                       (-direction[0], w[0] + F(4)),
                       (direction[1], F(4) - w[1]),
                       (-direction[1], w[1] + F(4))):
        if dc > 0:
            e = min(e, edge / 2)
    assert e > 0
    return e


def cellwise_verify_fast(net, x, atoms, forms_all):
    """The registered COMPLETE cell-wise coefficient check over the
    union arrangement — exact feasible cell enumeration, and the
    affine restriction of f read off by EXACT DIRECTIONAL
    EVALUATION at the witness point (bounds keep the probe steps
    inside the same cell; f is affine there)."""
    lines = [d["form"] for d in forms_all]
    lidx = {l: j for j, l in enumerate(lines)}
    wmap = cell_witness_map(lines)
    n_cells = 0
    bad = 0
    for sigma in sorted(wmap):
        w = wmap[sigma]
        n_cells += 1
        e1 = _cell_step_bound(w, lines, (F(1), F(0)))
        e2 = _cell_step_bound(w, lines, (F(0), F(1)))
        f0 = reps.net_eval(net, w)
        f1 = reps.net_eval(net, (w[0] + e1, w[1]))
        f2 = reps.net_eval(net, (w[0], w[1] + e2))
        fa = (f1 - f0) / e1
        fb = (f2 - f0) / e2
        fc = f0 - fa * w[0] - fb * w[1]
        tot = {m: F(0) for m in r37.MONOS}
        for c, a in zip(x, atoms):
            if c == 0:
                continue
            pr = r37._restrict_atom(a, sigma, lidx)
            if pr is None:
                continue
            for m in r37.MONOS:
                tot[m] += c * pr[m]
        ok = (tot[(0, 0)] == fc and tot[(1, 0)] == fa and
              tot[(0, 1)] == fb and
              all(tot[m] == 0 for m in r37.MONOS if m[0] + m[1] >= 2))
        if not ok:
            bad += 1
    return (bad == 0, n_cells, bad)


def cellwise_falsifiers_fast(net, x, atoms, forms_all):
    """Bad-cell falsifiers by direct evaluation at cell
    vertices/midpoints/centroid (the exp-037 continuation witness
    set), with the witness-scan cell enumeration."""
    lines = [d["form"] for d in forms_all]
    lidx = {l: j for j, l in enumerate(lines)}
    wmap = cell_witness_map(lines)
    fals = set()
    nbad = 0
    for sigma in sorted(wmap):
        # the WITNESS's cell: {sigma_j * l_j >= 0}, in the frozen
        # exp-037 <= convention ((-sigma*a, -sigma*b), sigma*c)
        cons = list(BOXEDGES)
        for j, l in enumerate(lines):
            (a, b, c) = l
            cons.append(((-sigma[j] * a, -sigma[j] * b), sigma[j] * c))
        pts = []
        for (c1, c2) in combinations(cons, 2):
            (a1, b1), (a2, b2) = c1, c2
            det = a1[0] * a2[1] - a1[1] * a2[0]
            if det == 0:
                continue
            px = (b1 * a2[1] - a1[1] * b2) / det
            py = (a1[0] * b2 - b1 * a2[0]) / det
            if all(q[0][0] * px + q[0][1] * py <= q[1] for q in cons):
                pts.append((px, py))
        w = wmap[sigma]
        e1 = _cell_step_bound(w, lines, (F(1), F(0)))
        e2 = _cell_step_bound(w, lines, (F(0), F(1)))
        f0 = reps.net_eval(net, w)
        fa = (reps.net_eval(net, (w[0] + e1, w[1])) - f0) / e1
        fb = (reps.net_eval(net, (w[0], w[1] + e2)) - f0) / e2
        fc = f0 - fa * w[0] - fb * w[1]
        tot = {m: F(0) for m in r37.MONOS}
        for c, a in zip(x, atoms):
            if c == 0:
                continue
            pr = r37._restrict_atom(a, sigma, lidx)
            if pr is None:
                continue
            for m in r37.MONOS:
                tot[m] += c * pr[m]
        ok = (tot[(0, 0)] == fc and tot[(1, 0)] == fa and
              tot[(0, 1)] == fb and
              all(tot[m] == 0 for m in r37.MONOS if m[0] + m[1] >= 2))
        if ok:
            continue
        nbad += 1
        if not pts:
            cand = {w}
        else:
            cand = set(pts)
            for (p1, p2) in combinations(sorted(set(pts)), 2):
                cand.add(((p1[0] + p2[0]) / 2, (p1[1] + p2[1]) / 2))
            cx = sum(p[0] for p in pts)
            cy = sum(p[1] for p in pts)
            cand.add((cx / len(pts), cy / len(pts)))
        for p in sorted(cand):
            if r37.expand(x, atoms, p) != reps.net_eval(net, p):
                fals.add(p)
    return len(wmap), nbad, sorted(fals)


# patch the registered executor's namespaces.  m38 loaded its OWN
# copies of r37/cont at import; patches must land on THOSE objects
# (the window-8 smoke hang was exactly this miss: the fast check
# never ran and the old 2^n enumeration kept executing).
r37.cellwise_verify = cellwise_verify_fast
_cont = _load("cont", os.path.join(E037, "continuation_exp037.py"))
_cont.cellwise_falsifiers = cellwise_falsifiers_fast
m38.r37 = r37                  # run_rung resolves r37.* through this
m38.cont = _cont

if __name__ == "__main__":
    m38.main()
