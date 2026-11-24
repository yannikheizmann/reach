#!/usr/bin/env python3
"""UNIT NINETY-NINE (lambda74) item (iii) — ADVERSARIAL dual reading.

The FC-P3 registered readings of the "dual" of a wall-normal pair:
rung 1 = n_i+n_j, rung 2 = also n_i-n_j (lines through in-box
wall-pair crossings). The classical-prescription scan ([C-29..C-31],
NOVELTY-SCAN-LOG) found NO classical line-completion prescription;
the nearest classical objects are the power-ideal SUBSET-PRODUCT
bases (Ardila-Postnikov Thm 4.18: internal inverse systems spanned
by l_S = products of subsets of the arrangement's own forms).

This probe tests, on real census probe nets (rand10, rand19, rand23 —
all cheap; no heavy net touched):
 (A) PERPENDICULAR-SWAP reading: "dual" misread as DIRECTION, i.e.
     lines through the crossings with normals perpendicular to
     n_i +/- n_j (equivalently normal = rotate90(n_i +/- n_j)).
     Registered ladder both rungs.  Rescue would be a genuine split
     finding.
 (B) CLASSICAL l_S reading: the degree<=2 subset-product family
     {1} u {l_i} u {l_i l_j} over the net's own WALL lines is
     linearly CONTAINED in the frozen K<=2 hinge-product span over
     the same lines (identity l_i l_j = sum of 4 sign-variant pair
     hinge atoms, since l = sigma(l) - sigma(-l)).  Verified
     mechanically by an exact rank containment check on the 1/2
     grid.  Consequence: any census certificate annihilating the
     K<=2 atoms annihilates the classical family a fortiori — the
     classical prescription cannot rescue what the census falsified.
Exact Fractions; seconds-scale.
"""
import importlib.util, os, time
from fractions import Fraction as F
from itertools import combinations

HERE = ("/Users/yannikheizmann/github/research/experiments/"
        "exp-038-dualpair-forms-census")
E028 = ("/Users/yannikheizmann/github/research/experiments/"
        "exp-028-hinge-expansions")


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(mod)
    except SystemExit:
        pass
    return mod


b2 = _load("b2", os.path.join(HERE, "run_exp038b.py"))
m38 = b2.m38
r37 = b2.r37
fc1 = b2.fc1
reps = fc1.reps

NETS_ORDER = m38.NETS


def dual_raw_swap(walls, with_diff):
    """Perpendicular-swap reading: through each in-box wall-pair
    crossing, lines with normal ROTATED by 90 degrees from the
    registered reading (n_i+n_j [+ n_i-n_j]) — i.e. the registered
    'dual' vector used as the line's DIRECTION instead of its
    normal."""
    out = []
    for (i, j) in combinations(range(len(walls)), 2):
        (a1, b1, c1), (a2, b2, c2) = walls[i], walls[j]
        det = a1 * b2 - a2 * b1
        if det == 0:
            continue
        px = (b1 * c2 - c1 * b2) / det
        py = (c1 * a2 - a1 * c2) / det
        if not (F(-4) <= px <= F(4) and F(-4) <= py <= F(4)):
            continue
        combos = [(-b1 - b2, a1 + a2, "SWAP+:%d:%d" % (i, j))]
        if with_diff:
            combos.append((-b1 + b2, a1 - a2,
                           "SWAP-:%d:%d" % (i, j)))
        for (na, nb, tag) in combos:
            if na == 0 and nb == 0:
                continue
            out.append((na, nb, -na * px - nb * py, tag))
    return out


def rank_containment(netk):
    """(B): l_S deg<=2 over WALL lines inside the frozen K<=2 span
    over the same lines. Exact rank check on the 1/2 grid."""
    net, _ = fc1.random_net(netk)
    rep = reps.build(net)
    walls = [tuple(w) for w in rep["region"]["walls"]]
    # hinge-product atoms over the wall lines only
    forms = [{"form": w, "cl": str(w), "tag": str(w)} for w in walls]
    atoms = fc1.build_atoms(forms)
    pts = fc1.grid_points(F(-4), F(4), F(1, 2))
    A = [[r37.atom_value3(a, p) for a in atoms] for p in pts]
    # classical family
    fam = []
    fam.append(lambda p: F(1))
    for w in walls:
        fam.append((lambda w: (lambda p: w[0] * p[0]
                               + w[1] * p[1] + w[2]))(w))
    for (wi, wj) in combinations(range(len(walls)), 2):
        fam.append((lambda u, v: (lambda p: (u[0] * p[0] + u[1] * p[1]
                                             + u[2])
                                 * (v[0] * p[0] + v[1] * p[1]
                                    + v[2])))(walls[wi], walls[wj]))
    B = [[g(p) for g in fam] for p in pts]
    rk = lambda M: _rank(M)
    ra, rb = rk(A), rk([row + brow for row, brow in zip(A, B)])
    # rank([A|B]) == rank(A)  <=>  span(B) subset span(A columns)
    return len(walls), len(atoms), ra, rb, rb == ra


def _rank(M):
    M = [row[:] for row in M]
    rows, cols = len(M), len(M[0])
    r = 0
    for c in range(cols):
        piv = None
        for i in range(r, rows):
            if M[i][c] != 0:
                piv = i
                break
        if piv is None:
            continue
        M[r], M[piv] = M[piv], M[r]
        pv = M[r][c]
        M[r] = [v / pv for v in M[r]]
        for i in range(rows):
            if i != r and M[i][c] != 0:
                f = M[i][c]
                M[i] = [a - f * b for a, b in zip(M[i], M[r])]
        r += 1
        if r == rows:
            break
    return r


print("== (B) classical l_S deg<=2 subset-product containment ==")
for netk in (10, 19, 23, 6):
    w, na, ra, rab, contained = rank_containment(netk)
    print("rand%02d: walls=%d hinge-atoms=%d rank(atoms)=%d "
          "rank(atoms|l_S)=%d -> l_S CONTAINED in hinge span: %s"
          % (netk, w, na, ra, rab, contained))

print("")
print("== (A) perpendicular-swap reading, registered ladder ==")
for netk in (10, 19, 23):
    net, _ = fc1.random_net(netk)
    rep = reps.build(net)
    walls = [tuple(w) for w in rep["region"]["walls"]]
    triples = m38.wall_triple_points(walls)
    print("NET rand%02d (%d walls, %d triples)"
          % (netk, len(walls), len(triples)))
    for rung in (1, 2):
        t0 = time.time()
        # monkeypatch dual_raw? No: inline replication of run_rung with
        # the swapped duals.  Copy of run_rung's logic, same ladder:
        raw = list(fc1.library_forms(net)) + dual_raw_swap(walls,
                                                           rung == 2)
        forms_all = fc1.dedup_forms(raw)
        atoms = list(fc1.build_atoms(forms_all))
        cons_pts = fc1.grid_points(F(-4), F(4), F(1, 2))
        ladders = [fc1.grid_points(F(-4), F(4), F(1, 4)),
                   fc1.grid_points(F(-4), F(4), F(1, 8)),
                   fc1.grid_points(F(-4), F(4), F(1, 16))]
        verdict = None
        for it in range(1, 25):
            if len(cons_pts) > 3000:
                break
            ys = [reps.net_eval(net, p) for p in cons_pts]
            M = [[r37.atom_value3(a, p) for a in atoms]
                 for p in cons_pts]
            x, piv = fc1.rref_solve(M, ys)
            if x is None:
                print("  swap-rung %d: INCONSISTENT over %d pts "
                      "(rank %d) at iter %d (%.1fs) — NO RESCUE"
                      % (rung, len(cons_pts), len(piv), it,
                         time.time() - t0), flush=True)
                # extract + verify the certificate exactly
                A = [[M[r_][c] for r_ in range(len(cons_pts))]
                     for c in range(len(atoms))]
                A.append(list(ys))
                bvec = [F(0)] * len(atoms) + [F(1)]
                lam, _ = fc1.rref_solve(A, bvec)
                if lam is None:
                    print("    duality breach!", flush=True)
                    verdict = "BREACH"
                    break
                bad = sum(1 for c in range(len(atoms))
                          if sum(w * M[i][c] for i, w in
                                 enumerate(lam) if w != 0) != 0)
                fy = sum(w * ys[i] for i, w in enumerate(lam)
                         if w != 0)
                print("    certificate: %d weights, %d/%d atoms, "
                      "integral f = %s, verified=%s"
                      % (sum(1 for w in lam if w != 0),
                         len(atoms) - bad, len(atoms), fy,
                         bad == 0 and fy == 1), flush=True)
                verdict = "INCONSISTENT"
                break
            fails = []
            for held in ladders:
                fails = [p for p in held
                         if r37.expand(x, atoms, p)
                         != reps.net_eval(net, p)]
                if fails:
                    break
            if not fails:
                ok, nc, nb = r37.cellwise_verify(net, x, atoms,
                                                 forms_all)
                print("  swap-rung %d: ladder-clean; cell-wise %s "
                      "over %d cells (%d bad) at iter %d (%.1fs)"
                      % (rung, ok, nc, nb, it, time.time() - t0),
                      flush=True)
                if ok:
                    verdict = "RESCUED-CELLWISE-PROVEN"
                    break
                _, nb2, fals = b2.cellwise_falsifiers_fast(
                    net, x, atoms, forms_all)
                if not fals:
                    verdict = "UNRESOLVED-NORATIONALFALSIFIER"
                    break
                cons_pts = cons_pts + fals
                continue
            cons_pts = cons_pts + fails
        if verdict is None:
            verdict = "UNRESOLVED-CAP"
        print("  swap-rung %d verdict: %s" % (rung, verdict),
              flush=True)
print("")
print("probe done.")
