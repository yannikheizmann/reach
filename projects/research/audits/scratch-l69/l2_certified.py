"""λ69 — remit item (2): adversarial check of the L2 certified-box
containment argument, computed from the frozen machinery.
Constraint convention (verified against e2b.unit_cons_from_state and
dim2d): a tuple (a, b) means a.x <= b.

(L2a) certified_box's M satisfies M >= 2 + |delta/w| (the doc's
      |w|M >= 2W + |delta| argument) hence M > |delta/w| strictly;
(L2b) BOTH parents {u1<=0}, {u1>=0} are full-dim on the certified
      box (machinery dim2d == 2) at every tested point;
(L2c) the closed wedge {0 <= u1 <= nu*x2, x2 >= 0} is full-dim on
      the certified box iff nu > 0 (machinery dim2d);
(L2d) the level-1 kink line (w, 0, -delta) is among certified_box's
      collected lines and M2 >= |delta/w| holds from that list
      (recomputed with certified_box's own verbatim logic).

Exact Fractions; no type_key / cache involvement.
"""
import importlib.util
import sys
from fractions import Fraction as F
from itertools import product, combinations

E026 = "/Users/yannikheizmann/github/research/experiments/exp-026-wall-corner-locus-equality"
sys.path.insert(0, E026)


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(m)
    except SystemExit:
        pass
    return m


fb = _load("fb1b", E026 + "/run_fb1b.py")
T = fb.T
e13 = fb.e13
e2b, e4 = T.e2b, T.e4

Wvals = [F(1), F(-1), F(2), F(1, 2), F(-3), F(-1, 3)]
Dvals = [F(0), F(7), F(-7), F(100), F(-100), F(1), F(-1),
         F(2, 3), F(-2, 3), F(35)]
NUvals = [F(0), F(1), F(-1), F(1, 3), F(-2, 3), F(5), F(-5), F(1, 100)]


def my_certified_lines(net):
    """certified_box's line-collection logic, verbatim."""
    forms_all = T.masked_forms_direct(net)
    n2 = net.sizes[2]
    outw = T.net_outw(net)
    Jp = [j for j in range(n2) if outw[j] > 0]
    Jm = [j for j in range(n2) if outw[j] < 0]
    live = sorted(set(Jp) | set(Jm))
    W0, b0 = net.layers[0]
    lines = []
    for i in range(net.sizes[1]):
        lines.append((F(W0[i][0]), F(W0[i][1]), F(-b0[i])))
    for s, forms in forms_all.items():
        for j in live:
            (r, bb) = forms[j]
            if r != (0, 0):
                lines.append((r[0], r[1], -bb))
        for rows, wts in ((Jp, {j: outw[j] for j in Jp}),
                          (Jm, {j: -outw[j] for j in Jm})):
            ms = T._monomials(forms, rows, wts)
            for (ra, ba), (rb, bb) in combinations(ms, 2):
                d0 = ra[0] - rb[0]; d1 = ra[1] - rb[1]
                if (d0, d1) != (0, 0):
                    lines.append((d0, d1, bb - ba))
    return list(dict.fromkeys(lines))


n_checked = 0
fails = []
for w, d, nu in product(Wvals, Dvals, NUvals):
    net = e13.net_wnu(w, d, nu)
    big_cons, M = T.certified_box(net)
    # (L2a)
    if not (M >= 2 + abs(d / w)):
        fails.append(("L2a", str(w), str(d), str(nu), str(M)))
    # (L2d)
    lines = my_certified_lines(net)
    if (w, F(0), -d) not in lines:
        fails.append(("L2d-line-missing", str(w), str(d), str(nu)))
    M2 = F(0)
    for (a1, a2, c) in lines:
        if a1 != 0:
            M2 = max(M2, abs(c / a1))
        if a2 != 0:
            M2 = max(M2, abs(c / a2))
    if not (M2 >= abs(d / w)):
        fails.append(("L2d-M2", str(w), str(d), str(nu), str(M2)))
    # (L2b): both parents full-dim on the big box
    sigma1 = T.net_sigma1(net)
    for s in [(0, 1), (1, 0)]:
        cons = e2b.unit_cons_from_state(sigma1, s) + big_cons
        if e4.dim2d(cons) != 2:
            fails.append(("L2b", str(w), str(d), str(nu), s))
    # (L2c): closed wedge full-dim on the big box iff nu > 0
    wedge = list(big_cons) + [
        ((-w, F(0)), d),        # u1 >= 0
        ((w, -nu), -d),         # u1 <= nu*x2
        ((F(0), F(-1)), F(0)),  # x2 >= 0
    ]
    dim = e4.dim2d(wedge)
    if (dim == 2) != (nu > 0):
        fails.append(("L2c", str(w), str(d), str(nu), str(dim)))
    n_checked += 1

print(f"L2 checks: {n_checked} (w,d,nu) points, all exact")
print(f"failures: {len(fails)}")
for f in fails[:10]:
    print("  FAIL:", f)
print("VERDICT:", "L2 certified-box argument VERIFIED"
      if not fails else "L2 FAILURES — see above")
