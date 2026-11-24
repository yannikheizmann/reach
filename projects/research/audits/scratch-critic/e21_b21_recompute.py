#!/usr/bin/env python3
"""B21 INDEPENDENT RECOMPUTE for exp-021 (audit chunk B21's basis).

Fresh stdlib-only implementation: imports NOTHING from the repo
(no reps3/d3mach/rp/tropics). Re-derives, per net, from the net
specification alone:
  - M (the frozen formula, restated),
  - the function's affine terms / pieces via generic-point
    sampling (each sample's term computed from the net's own
    masked-form semantics in fresh code, cross-checked against a
    fresh forward evaluation),
  - the wall set via exact-one-bit-differing sample pairs,
  - routing consistency (pattern -> single term; term(x) == f(x)),
  - per-parent k_s (distinct nonzero live forms) and C_s (combo
    feasibility via sample witnesses + exact vertex-rank fallback),
  - the registered op/byte models (restated),
and compares everything against the committed run rows
(audits/scratch-critic/e21_results_ref.json = the committed
results/results.json snapshot) and the three canonical objects.

Exact Fractions; no randomness; deterministic.
Output: checks/fails counts + B21 verdict; report written to
audits/scratch-critic/e21_b21_report.txt.
"""
import json
import os
import sys
from fractions import Fraction as F
from itertools import combinations, product

HERE = os.path.dirname(os.path.abspath(__file__))
REF = os.path.join(HERE, "e21_results_ref.json")

# ---- frozen family builders (restated from the exp-013 spec) ----


def net_wnu3(w, delta, nu):
    w, delta, nu = F(w), F(delta), F(nu)
    return ([3, 2, 3, 1],
            [([w, 0, 0], delta), ([0, 1, 0], 0)],
            [([1, -nu], 0), ([1, -nu], 0), ([0, 1], 0)],
            ([1, -1, 1], 0))


def net_n3(w, delta, nu):
    w, delta, nu = F(w), F(delta), F(nu)
    return ([3, 2, 3, 1],
            [([w, 0, 0], delta), ([0, 1, 1], 0)],
            [([1, -nu], 0), ([1, -nu], 0), ([0, 1], 0)],
            ([1, -1, 1], 0))


def net_n3c(w, delta, nu):
    w, delta, nu = F(w), F(delta), F(nu)
    return ([3, 3, 3, 1],
            [([w, 0, 0], delta), ([0, 1, 0], 0), ([0, 0, 1], 0)],
            [([1, -nu, -nu], 0), ([1, -nu, -nu], 0), ([0, 1, 1], 0)],
            ([1, -1, 1], 0))


BUILDERS = {"A": net_wnu3, "B": net_n3, "C": net_n3c}

# ---- fresh forward evaluation ----


def forward(net, x):
    sizes, L1, L2, out = net
    h = []
    for (r, b) in L1:
        v = b + sum(r[i] * x[i] for i in range(sizes[0]))
        h.append(v if v > 0 else 0)
    z = []
    for (r, b) in L2:
        v = b + sum(r[i] * h[i] for i in range(sizes[1]))
        z.append(v if v > 0 else 0)
    orow, ob = out
    return ob + sum(orow[j] * z[j] for j in range(sizes[2]))


def M_formula(w, delta, nu):
    w, delta, nu = F(w), F(delta), F(nu)
    m2 = abs(delta / w)
    for a in (nu, 1 - nu, 1 + nu):
        if a != 0:
            m2 = max(m2, abs(delta / a))
    return F(2) + abs(delta / w) + m2


# ---- fresh masked-form machinery (independent of reps3) ----


def masked_forms(net, s):
    """forms[j] = (coeffs, const) of level-2 row j at parent s."""
    sizes, L1, L2, out = net
    d, n1, n2 = sizes[0], sizes[1], sizes[2]
    forms = []
    for j in range(n2):
        r2, b2 = L2[j]
        coeffs = [F(0)] * d
        c = b2
        for i in range(n1):
            if s[i]:
                r1, b1 = L1[i]
                for k in range(d):
                    coeffs[k] += r2[i] * r1[k]
                c += r2[i] * b1
        forms.append((tuple(coeffs), c))
    return forms


def live_rows(net):
    return [j for j in range(net[0][2]) if net[3][0][j] != 0]


def canonical_plane(a1, a2, a3, c):
    if a1 < 0 or (a1 == 0 and a2 < 0) or (a1 == 0 and a2 == 0
                                          and a3 < 0):
        return (-a1, -a2, -a3, -c)
    return (a1, a2, a3, c)


def distinct_forms(forms, rows):
    out = []
    seen = set()
    for j in rows:
        (r, bb) = forms[j]
        if all(v == 0 for v in r) and bb == 0:
            continue
        if (r, bb) not in seen:
            seen.add((r, bb))
            out.append((r, bb))
    return out


def term_at(net, x):
    """The affine term of f at generic x + the parent + form signs."""
    sizes, L1, L2, out = net
    d, n1, n2 = sizes[0], sizes[1], sizes[2]
    us = [L1[i][1] + sum(L1[i][0][k] * x[k] for k in range(d))
          for i in range(n1)]
    s = tuple(1 if u >= 0 else 0 for u in us)
    forms = masked_forms(net, s)
    coeffs = [F(0)] * d
    c = net[3][1]
    signs = {}
    for j in live_rows(net):
        (r, bb) = forms[j]
        v = bb + sum(r[k] * x[k] for k in range(d))
        b = 1 if v >= 0 else 0
        signs[j] = b
        if b:
            ow = net[3][0][j]
            for k in range(d):
                coeffs[k] += ow * r[k]
            c += ow * bb
    return (tuple(coeffs), c), s, signs


# ---- exact feasibility fallback (vertex-rank dimension) ----


def _solve3(rows3, rhs3):
    """Cramer; returns point or None if singular."""
    a = rows3
    det = (a[0][0] * (a[1][1] * a[2][2] - a[1][2] * a[2][1])
           - a[0][1] * (a[1][0] * a[2][2] - a[1][2] * a[2][0])
           + a[0][2] * (a[1][0] * a[2][1] - a[1][1] * a[2][0]))
    if det == 0:
        return None
    pts = []
    for col in range(3):
        m = [list(rr) for rr in rows3]
        for rr in range(3):
            m[rr][col] = rhs3[rr]
        d2 = (m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1])
              - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
              + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0]))
        pts.append(d2 / det)
    return tuple(pts)


def poly_dim3(cons):
    """dim of {r.x <= c} (bounded by a box upstream) via vertex
    affine rank (gaussian rank of feasible-vertex differences)."""
    pts = []
    n = len(cons)
    for (i, j, k) in combinations(range(n), 3):
        p = _solve3([cons[i][0], cons[j][0], cons[k][0]],
                    [cons[i][1], cons[j][1], cons[k][1]])
        if p is None:
            continue
        ok = all(sum(cons[t][0][m] * p[m] for m in range(3))
                 <= cons[t][1] for t in range(n))
        if ok:
            pts.append(p)
    if not pts:
        return -1
    p0 = pts[0]
    mat = [[p[m] - p0[m] for m in range(3)] for p in pts[1:]]
    rk = 0
    for col in range(3):
        piv = None
        for ri in range(rk, len(mat)):
            if mat[ri][col] != 0:
                piv = ri
                break
        if piv is None:
            continue
        mat[rk], mat[piv] = mat[piv], mat[rk]
        pv = mat[rk][col]
        for ri in range(len(mat)):
            if ri != rk and mat[ri][col] != 0:
                f = mat[ri][col] / pv
                for cc in range(3):
                    mat[ri][cc] -= f * mat[rk][cc]
        rk += 1
        if rk == 3:
            break
    return rk




def ops_net(net):
    n1, n2 = net[0][1], net[0][2]
    d = net[0][0]
    return n1 * (2 * d + 1) + n2 * (2 * n1 + 1) + 2 * n2


def bytes_net(net):
    n1, n2 = net[0][1], net[0][2]
    d = net[0][0]
    return 16 * (n1 * d + n1 + n2 * n1 + n2 + n2 + 1) + 16


N_CHECKS = [0]
N_FAILS = [0]
FAILS = []


def check(name, cond):
    N_CHECKS[0] += 1
    if not cond:
        N_FAILS[0] += 1
        if len(FAILS) < 40:
            FAILS.append(name)


def plane_key(a1, a2, a3, c):
    """Geometric plane identity: first-nonzero-positive canonical
    tuple scaled so the first nonzero coefficient is 1 (positive
    scaling identifies the same zero set)."""
    for v in (a1, a2, a3):
        if v != 0:
            f = v
            break
    return (a1 / f, a2 / f, a3 / f, c / f)


def analyze_net(net, M, exp_walls=None, exp_table=None,
                exp_terms_by_piece=None):
    """Returns dict with independent derivations. If exp_walls/
    exp_table are given, additionally verifies routing against the
    COMMITTED canonical object (pattern over committed walls ->
    committed table -> term identity, plus per-pattern term
    consistency)."""
    sizes, L1, L2, out = net
    d, n1, n2 = sizes[0], sizes[1], sizes[2]
    # candidate planes: every masked live form + every u-plane,
    # deduped by GEOMETRIC key (positive scaling)
    cands = {}
    for j in live_rows(net):
        for m in product((0, 1), repeat=n1):
            forms = masked_forms(net, m)
            (r, bb) = forms[j]
            if any(v != 0 for v in r):
                p = canonical_plane(r[0], r[1], r[2], bb)
                cands.setdefault(plane_key(*p), p)
    for i in range(n1):
        r, bb = L1[i]
        if any(v != 0 for v in r):
            p = canonical_plane(r[0], r[1], r[2], bb)
            cands.setdefault(plane_key(*p), p)
    cands = sorted(cands.values())
    # generic samples: 8 values/axis at odd multiples of M/9
    vals = [(2 * i + 1) * M / 9 for i in range(-4, 4)]
    samples = []
    for x0 in vals:
        for x1 in vals:
            for x2 in vals:
                    x = (x0, x1, x2)
                    on_plane = False
                    for (a1, a2, a3, c) in cands:
                        if a1 * x[0] + a2 * x[1] + a3 * x[2] + c == 0:
                            on_plane = True
                            break
                    if not on_plane:
                        samples.append(x)
    # per sample: term, parent, candidate bits
    info = []
    for x in samples:
        term, s, signs = term_at(net, x)
        info.append((x, term, s, signs))
        check("term==f", term[0][0] * x[0] + term[0][1] * x[1]
              + term[0][2] * x[2] + term[1] == forward(net, x))
    # pieces + terms
    terms = {t for (_, t, _, _) in info}
    # walls via one-bit-differing candidate patterns
    cand_bits = []
    for (x, t, s, signs) in info:
        cand_bits.append(tuple(
            1 if a1 * x[0] + a2 * x[1] + a3 * x[2] + c > 0 else 0
            for (a1, a2, a3, c) in cands))
    walls = set()
    for ci in range(len(cands)):
        buckets = {}
        for k, (x, t, s, signs) in enumerate(info):
            key = cand_bits[k][:ci] + cand_bits[k][ci + 1:]
            b = cand_bits[k][ci]
            prev = buckets.get(key)
            if prev is None:
                buckets[key] = (b, t)
            elif prev[0] != b and prev[1] != t:
                walls.add(cands[ci])
    walls = sorted(walls)
    # routing consistency over the DERIVED wall set
    table = {}
    route_ok = True
    for k, (x, t, s, signs) in enumerate(info):
        pi = tuple(1 if a1 * x[0] + a2 * x[1] + a3 * x[2] + c > 0
                   else 0 for (a1, a2, a3, c) in walls)
        if pi in table and table[pi] != t:
            route_ok = False
        table[pi] = t
    # routing verification against the COMMITTED canonical object
    committed_route_ok = None
    if exp_walls is not None:
        committed_route_ok = True
        seen = {}
        for (x, t, s, signs) in info:
            pi = tuple(1 if a1 * x[0] + a2 * x[1] + a3 * x[2] + c >= 0
                       else 0 for (a1, a2, a3, c) in exp_walls)
            idx = 0
            for b in pi:
                idx = (idx << 1) | b
            if idx not in exp_table:
                committed_route_ok = False
                break
            if exp_terms_by_piece[exp_table[idx]] != flat(t):
                committed_route_ok = False
                break
            if pi in seen and seen[pi] != t:
                committed_route_ok = False
                break
            seen[pi] = t
    committed_patterns_hit = len(seen) if exp_walls is not None else None
    # CELLS: per parent full-dim (interval test, disjointness
    # asserted), k_s, C_s (sample witnesses + solver fallback)
    per = {}
    box = [((-1, 0, 0), M), ((1, 0, 0), M), ((0, -1, 0), M),
           ((0, 1, 0), M), ((0, 0, -1), M), ((0, 0, 1), M)]
    for s in product((0, 1), repeat=n1):
        # interval full-dim test: rows must touch disjoint coords
        touched = []
        for i in range(n1):
            r = L1[i][0]
            touched.append({k for k in range(d) if r[k] != 0})
        allc = set().union(*touched)
        assert sum(len(t) for t in touched) == len(allc), \
            "coordinate-disjointness violated (fallback needed)"
        fulldim = True
        for i in range(n1):
            r, bb = L1[i]
            lo = bb + sum((r[k] * (-M) if r[k] > 0 else r[k] * M)
                          for k in range(d))
            hi = bb + sum((r[k] * M if r[k] > 0 else r[k] * (-M))
                          for k in range(d))
            if s[i] == 1 and hi <= 0:
                fulldim = False
            if s[i] == 0 and lo >= 0:
                fulldim = False
        if not fulldim:
            continue
        forms = masked_forms(net, s)
        dist = distinct_forms(forms, live_rows(net))
        k = len(dist)
        # per-distinct-form representative live row
        rep_row = []
        for (r, bb) in dist:
            for j in live_rows(net):
                if forms[j] == (r, bb):
                    rep_row.append(j)
                    break
        # sample witnesses: combos hit by generic samples
        hit = set()
        for (x, t, ss, signs) in info:
            if ss == s:
                hit.add(tuple(signs[j] for j in rep_row))
        Cs = 0
        for combo in product((0, 1), repeat=k):
            if combo in hit:
                Cs += 1
                continue
            # solver fallback: dim-3?
            # parent s: u_i >= 0 (s=1) -> (-r, bb); u_i <= 0 -> (r, -bb)
            cons = list(box) + [
                ((tuple(-v for v in L1[i][0]) if s[i]
                  else tuple(L1[i][0])),
                 L1[i][1] if s[i] else -L1[i][1])
                for i in range(n1)]
            for (di, (r, bb)) in enumerate(dist):
                if combo[di] == 1:
                    cons.append((tuple(-v for v in r), bb))
                else:
                    cons.append((tuple(r), -bb))
            if poly_dim3(cons) == 3:
                Cs += 1
        per[s] = (k, Cs)
    sum_k = sum(v[0] for v in per.values())
    sum_c = sum(v[1] for v in per.values())
    k_max = max(v[0] for v in per.values())
    bytesC = (16 * 4 * (n1 + sum_k + sum_c) + 2 ** n1
              + sum(2 ** v[0] for v in per.values()) + 8)
    opsC = 7 * n1 + 7 * k_max + 8
    return {
        "M": M, "pieces": len(terms), "terms": terms, "walls": walls,
        "route_ok": route_ok, "committed_route_ok": committed_route_ok,
        "committed_patterns_hit": committed_patterns_hit,
        "table": table, "per": per,
        "sum_k": sum_k, "sum_c": sum_c, "bytesC": bytesC,
        "opsC": opsC, "opsN": ops_net(net), "bytesN": bytes_net(net),
        "n_samples": len(samples),
    }


def flat(term):
    """(coeffs, const) -> 4-tuple of Fractions (JSON list shape)."""
    return tuple(F(v) for v in term[0]) + (F(term[1]),)


def region_bytes_terms(walls_n, pieces):
    return 16 * 4 * (pieces + len(walls_n)) + 2 ** len(walls_n) + 8


def main():
    ref = json.load(open(REF))
    WS = ["1", "-1", "2"]
    DS = ["-7", "-5", "-4", "-3", "-2", "-3/2", "-1", "-1/2", "0",
          "1/2", "1", "3/2", "2", "3", "4", "5", "7"]
    NUS = ["-2", "-1", "-1/2", "0", "1/2", "1", "3/2", "2"]
    grid_ab = [(w, d, nu) for w in WS for d in DS for nu in NUS]
    grid_c = [("1", d, nu) for d in DS for nu in NUS]
    universes = {"A": grid_ab, "B": grid_ab, "C": grid_c}
    objs_expected = {}
    for fam in "ABC":
        part = ref["parts"][f"part{fam}"]
        objs_expected[fam] = json.loads(
            part["distinct_region_objects"][0])
        rows = {(r["w"], r["d"], r["nu"]): r for r in part["rows"]}
        assert len(rows) == len(part["rows"]) == part["n"]
        exp_walls = [tuple(F(v) for v in wl) for wl in
                     objs_expected[fam]["walls"]]
        exp_table = {int(k): v for k, v in
                     objs_expected[fam]["table"].items()}
        exp_terms_by_piece = [tuple(F(v) for v in t) for t in
                              objs_expected[fam]["terms"]]
        exp_pkeys = sorted(plane_key(*w) for w in exp_walls)
        exp_terms = sorted(exp_terms_by_piece)
        for (w, d, nu) in universes[fam]:
            tag = f"{fam} ({w},{d},{nu})"
            row = rows[(w, d, nu)]
            net = BUILDERS[fam](F(w), F(d), F(nu))
            M = M_formula(F(w), F(d), F(nu))
            check(f"{tag} M", M == F(row["M"]))
            rep = analyze_net(net, M, exp_walls, exp_table,
                              exp_terms_by_piece)
            # REGION side
            check(f"{tag} pieces", rep["pieces"] == row["pieces"])
            check(f"{tag} W", len(rep["walls"]) == row["W"])
            check(f"{tag} route_ok", rep["route_ok"])
            check(f"{tag} committed_route_ok",
                  rep["committed_route_ok"] is True)
            # wall-set identity GEOMETRIC (up to positive scaling)
            got_pkeys = sorted(plane_key(*x) for x in rep["walls"])
            check(f"{tag} walls==canonical object (geometric)",
                  got_pkeys == exp_pkeys)
            got_terms = sorted(flat(t) for t in rep["terms"])
            check(f"{tag} terms==canonical object",
                  got_terms == exp_terms)
            oR = 7 * len(rep["walls"]) + 7
            bR = region_bytes_terms(rep["walls"], rep["pieces"])
            check(f"{tag} opsR", oR == row["opsR"])
            check(f"{tag} bytesR", bR == row["bytesR"])
            # committed table fully realized + semantically verified
            # per-sample (committed_route_ok); patterns-hit count:
            check(f"{tag} committed table fully hit",
                  rep["committed_patterns_hit"] == len(exp_table))
            check(f"{tag} derived table size == committed",
                  len(rep["table"]) == len(exp_table))
            # CELLS side
            check(f"{tag} sum_k", rep["sum_k"] == row["sum_k"])
            check(f"{tag} sum_c", rep["sum_c"] == row["sum_c"])
            check(f"{tag} bytesC", rep["bytesC"] == row["bytesC"])
            check(f"{tag} opsC", rep["opsC"] == row["opsC"])
            # NET side
            check(f"{tag} opsN", rep["opsN"] == row["opsN"])
            check(f"{tag} bytesN", rep["bytesN"] == row["bytesN"])
        print(f"family {fam}: done "
              f"({N_CHECKS[0]} checks so far, {N_FAILS[0]} fails)",
              flush=True)
    # nu-class distributions
    for fam in "ABC":
        rows = ref["parts"][f"part{fam}"]["rows"]
        from collections import Counter
        cnt = Counter(r["bytesC"] for r in rows)
        print(f"family {fam} bytesC distribution: {dict(cnt)}")
    print()
    print(f"B21 checks: {N_CHECKS[0]}  fails: {N_FAILS[0]}")
    for f in FAILS[:20]:
        print("  FAIL", f)
    verdict = "INDEPENDENT_RECOMPUTE_PASS" if N_FAILS[0] == 0 \
        else "FAIL"
    print(f"B21: {verdict}")
    with open(os.path.join(HERE, "e21_b21_report.txt"), "w") as f:
        f.write(f"checks {N_CHECKS[0]} fails {N_FAILS[0]}\n")
        f.write(verdict + "\n")
        for x in FAILS[:40]:
            f.write("FAIL " + x + "\n")


if __name__ == "__main__":
    main()
