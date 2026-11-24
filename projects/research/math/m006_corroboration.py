#!/usr/bin/env python3
"""M006 §5 corroboration: the Theorem-1 / Prop-2 inequalities on the
full exp-021 universe (952 nets, exact Fractions).

For each net:
  (a) W(f) from the reps3 region representation (walls of build3);
  (b) |hyperplanes(Q(N))| — the net's own masked-form query set
      (unit planes + all masked-form planes over all activation
      masks), counted up to positive scaling (geometric identity);
      Corollary 3:  |Q(N)|_H >= W;
  (c) |hyperplanes(CELLS queries)| — parent unit planes + the
      per-parent distinct live form planes; Theorem 1: >= W;
  (d) distinct terms of f == pieces == REGION table size
      (Prop 2a/2b attainment; terms computed freshly per net by
      sampling generic points and collecting exact affine terms).

Corroboration of a PROVED theorem, not evidence for it.
"""
import sys
from collections import Counter
from fractions import Fraction as F
from itertools import product

sys.path.insert(0, "experiments/exp-021-region-at-d3")
import reps3 as R

WS = [F(1), F(-1), F(2)]
DS = [F(x) for x in
      ("-7", "-5", "-4", "-3", "-2", "-3/2", "-1", "-1/2", "0",
       "1/2", "1", "3/2", "2", "3", "4", "5", "7")]
NUS = [F(x) for x in ("-2", "-1", "-1/2", "0", "1/2", "1", "3/2", "2")]

BUILDERS = {"A": R.net_wnu3, "B": R.net_n3, "C": R.net_n3c}


def pkey(a, c):
    """Geometric hyperplane identity: canonical tuple scaled so the
    first nonzero coefficient is 1 (positive scaling = same zero set,
    orientation removed)."""
    t = list(a) + [c]
    for v in t[:3]:
        if v != 0:
            f = v
            break
    return tuple(x / f for x in t)


def masked_form(net, s, j):
    n1 = net.sizes[1]
    W1, b1s = net.layers[0]
    W2, b2s = net.layers[1]
    r2, b2 = W2[j], b2s[j]
    coeffs = [F(0)] * 3
    c = b2
    for i in range(n1):
        if s[i]:
            r1, b1 = W1[i], b1s[i]
            for k in range(3):
                coeffs[k] += r2[i] * r1[k]
            c += r2[i] * b1
    return tuple(coeffs), c


def qnet_hyperplanes(net):
    """Unit planes + every masked-form plane, geometric identity."""
    n1, n2 = net.sizes[1], net.sizes[2]
    W1, b1 = net.layers[0]
    H = set()
    for i in range(n1):
        r, b = W1[i], b1[i]
        if any(v != 0 for v in r):
            H.add(pkey(r, b))
    for j in range(n2):
        for m in product((0, 1), repeat=n1):
            r, c = masked_form(net, m, j)
            if any(v != 0 for v in r):
                H.add(pkey(r, c))
    return len(H)


def cells_query_hyperplanes(net, rep):
    """Parent unit planes + per-parent distinct live form planes."""
    n1, n2 = net.sizes[1], net.sizes[2]
    W1, b1 = net.layers[0]
    live = [j for j in range(n2)
            if net.layers[2][0][0][j] != 0]
    H = set()
    for i in range(n1):
        r, b = W1[i], b1[i]
        if any(v != 0 for v in r):
            H.add(pkey(r, b))
    # full-dim parents: reuse the machinery's certified parents via
    # the cells_rep per_parent keys
    for s in rep["cells_rep"]["per_parent"]:
        forms = [masked_form(net, s, j) for j in range(n2)]
        dist = R.distinct_live_forms(forms, live)
        for (r, bb) in dist:
            H.add(pkey(r, bb))
    return len(H)


def distinct_terms_by_sampling(net, M, W_walls):
    """Fresh: collect the exact affine terms of f at generic sample
    points (off all unit + masked-form hyperplanes); count distinct."""
    n1, n2 = net.sizes[1], net.sizes[2]
    W1, b1 = net.layers[0]
    orow, ob = net.layers[2][0][0], net.layers[2][1][0]
    cand = set()
    for i in range(n1):
        r, b = W1[i], b1[i]
        cand.add((tuple(r), b))
    for j in range(n2):
        for m in product((0, 1), repeat=n1):
            r, c = masked_form(net, m, j)
            if any(v != 0 for v in r):
                cand.add((r, c))
    vals = [(2 * i + 1) * M / 9 for i in range(-4, 4)]
    terms = set()
    for x0 in vals:
        for x1 in vals:
            for x2 in vals:
                x = (x0, x1, x2)
                if any(sum(r[k] * x[k] for k in range(3)) + b == 0
                       for (r, b) in cand):
                    continue
                # parent + live form signs
                us = [b1[i] + sum(W1[i][k] * x[k] for k in range(3))
                      for i in range(n1)]
                s = tuple(1 if u >= 0 else 0 for u in us)
                coeffs = [F(0)] * 3
                c = ob
                for j in range(n2):
                    if orow[j] == 0:
                        continue
                    r, bb = masked_form(net, s, j)
                    v = bb + sum(r[k] * x[k] for k in range(3))
                    if v >= 0:
                        for k in range(3):
                            coeffs[k] += orow[j] * r[k]
                        c += orow[j] * bb
                terms.add((tuple(coeffs), c))
    return len(terms)


def main():
    n_checks = n_fails = 0
    qnet_counts = Counter()
    for fam in "ABC":
        builder = BUILDERS[fam]
        grid = ([(w, d, nu) for w in WS for d in DS for nu in NUS]
                if fam in "AB" else
                [(F(1), d, nu) for d in DS for nu in NUS])
        for (w, d, nu) in grid:
            net = builder(w, d, nu)
            rep = R.build3(net)
            reg = rep["region"]
            walls = reg["walls"]
            W = len(walls)
            pieces = reg["pieces"]
            table_size = len(reg["table"])
            qn = qnet_hyperplanes(net)
            qc = cells_query_hyperplanes(net, rep)
            M = rep["M"]
            nt = distinct_terms_by_sampling(net, M, W)
            tag = f"{fam} ({w},{d},{nu})"
            ok = True
            ok &= qn >= W            # Corollary 3
            ok &= qc >= W            # Theorem 1 (CELLS in the model)
            ok &= nt == pieces       # Prop 2a input
            ok &= table_size == pieces  # REGION leaf-attainment
            n_checks += 4
            if not ok:
                n_fails += 1
                print(f"FAIL {tag}: W={W} pieces={pieces} table={table_size}"
                      f" |Q_net|={qn} |Q_cells|={qc} terms={nt}")
            qnet_counts[(fam, qn)] += 1
        print(f"family {fam}: done ({n_checks} checks, {n_fails} fails)",
              flush=True)
    print("|Q_net|_H distributions:", dict(qnet_counts))
    print(f"M006 corroboration: {n_checks} checks, {n_fails} fails -> "
          + ("CORROBORATED" if n_fails == 0 else "MISMATCH"))


if __name__ == "__main__":
    main()
