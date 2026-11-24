"""λ82 — the exp-048 prereg soundness probe (runnable counterexample).

Demonstrates, ON THE FROZEN MACHINERY (exp-047's imports: fc1, r37, m38b),
on the actual cohort net rand02, with the PREREG §2 fit design verbatim
(every cell's vertices + centroid as the exact sample set):

  1. the K=3 exact solve is CONSISTENT over the 59 per-cell samples
     (1565 atoms vs 59 samples — the fit is an underdetermined
     INTERPOLANT of its samples);
  2. the registered §2 certificate ("sup taken at cell vertices")
     returns residual EXACTLY 0 — every cell vertex is a fit sample;
  3. the true |f − ĝ| at the cell-interior witness point
     (−2, 3/2) is ≈ 3.0966 — i.e. the vertex certificate
     under-reports the certified residual by the full amount.

Run:  python audits/scratch-l82/l82_vertex_cert_vacuity_probe.py
(working dir must allow the exp-047 absolute-path imports; run from
experiments/exp-047-fcp4-k4-census/ or let the hardcoded paths resolve).
Output preserved: l82_probe_output.txt
"""
from fractions import Fraction as F
from itertools import combinations
import importlib.util
import os

HERE = os.path.dirname(os.path.abspath(__file__))
E047 = ("/Users/yannikheizmann/github/research/experiments/"
        "exp-047-fcp4-k4-census")


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(mod)
    except SystemExit:
        pass
    return mod


r47 = _load("r47", os.path.join(E047, "run_exp047.py"))
fc1 = r47.fc1
r37 = r47.r37
m38b = r47.m38b
atom_value4 = r47.atom_value4


def cell_polygon(lines, sigma):
    """Exact vertex enumeration of the witness cell
    {sigma_j * l_j >= 0} ∩ box (m38b's closed-cell convention)."""
    cons = [((F(1), F(0)), F(4)), ((F(-1), F(0)), F(4)),
            ((F(0), F(1)), F(4)), ((F(0), F(-1)), F(4))]
    for j, (a, b, c) in enumerate(lines):
        cons.append(((-sigma[j] * a, -sigma[j] * b), sigma[j] * c))
    pts = []
    for (n1, r1), (n2, r2) in combinations(cons, 2):
        det = n1[0] * n2[1] - n1[1] * n2[0]
        if det == 0:
            continue
        px = (r1 * n2[1] - n1[1] * r2) / det
        py = (n1[0] * r2 - r1 * n2[0]) / det
        if all(n[0] * px + n[1] * py <= r for n, r in cons):
            pts.append((px, py))
    return sorted(set(pts))


def main():
    net, _ = fc1.random_net(2)
    forms = fc1.dedup_forms(fc1.library_forms(net))
    lines = [d["form"] for d in forms]
    wmap = m38b.cell_witness_map(lines)

    # the PREREG §2 fit design: every cell contributes its vertices
    # (prereg says "4 vertices"; actual cells have 3+) + the centroid
    samples = []
    for sigma, w in sorted(wmap.items()):
        pts = cell_polygon(lines, sigma)
        if len(pts) >= 3:
            samples += pts
            cx = sum(p[0] for p in pts)
            cy = sum(p[1] for p in pts)
            samples.append((cx / len(pts), cy / len(pts)))
        else:
            samples.append(w)
    samples = sorted(set(samples))
    print("rand02: %d cells, %d distinct per-cell samples"
          % (len(wmap), len(samples)))

    for K, atoms in (("K2", fc1.build_atoms(forms)),
                     ("K3", r37.build_atoms3(forms))):
        ys = [fc1.reps.net_eval(net, p) for p in samples]
        M = [[atom_value4(a, p) for a in atoms] for p in samples]
        x, piv = fc1.rref_solve(M, ys)
        print("  %s: %d atoms, rref_solve %s"
              % (K, len(atoms),
                 "CONSISTENT (interpolates all samples)" if x is not None
                 else "INCONSISTENT (no fit defined on this machinery)"))
        if x is None:
            continue

        def g(p):
            return sum(c * atom_value4(a, p)
                       for c, a in zip(x, atoms) if c != 0)

        # the registered §2 certificate: sup of |f - g| at cell vertices
        vmax = F(0)
        for sigma, w in sorted(wmap.items()):
            for p in cell_polygon(lines, sigma):
                vmax = max(vmax, abs(g(p) - fc1.reps.net_eval(net, p)))
        # interior probe at each cell's witness point
        worst = F(0)
        wp = None
        for sigma, w in sorted(wmap.items()):
            r = abs(g(w) - fc1.reps.net_eval(net, w))
            if r > worst:
                worst, wp = r, w
        print("    registered vertex-certificate residual = %s" % vmax)
        print("    interior witness-point residual = %s  at %s"
              % (worst, wp))
        print("    (decimal %s)" % float(worst))


if __name__ == "__main__":
    main()
