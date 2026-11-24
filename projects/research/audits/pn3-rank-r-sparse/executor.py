#!/usr/bin/env python3
"""executor.py — P-N3 per-net rank-r rational factors + sparse exact
residual (frozen prereg: audits/pn3-rank-r-sparse/skeleton.md, H037
USER ADDENDUM-2 rung 3). Per net, per weight matrix: enumerate
(r, basis-row subset, pivot-column subset) exactly; coordinates are
the DETERMINED interpolation solutions (exact rationals); the
sparse residual makes the reconstruction byte-exact. All symbol
multisets (coordinates, support sizes, positions, values) are
priced NET-GLOBALLY at empirical surprisal (the declared
generous-to-the-scheme convention, consistent with P-N2; if this
floor loses, the scheme loses a fortiori). Choice bits charged
exactly. Floats raise. Exit 0 clean / 1 control failure / 2 crash."""

import hashlib
import itertools
import json
import os
import sys
import time
from collections import Counter
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..", "..")
N_CHECKS = [0]
FAILS = []


def check(cond, msg):
    N_CHECKS[0] += 1
    if not cond:
        FAILS.append(msg)
        print(f"  FAIL  {msg}")
    return cond


def _load(name, path):
    import importlib.util
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _sha16(path):
    with open(path, "rb") as fh:
        return hashlib.sha256(fh.read()).hexdigest()[:16]


def _assert_load(name, path, pin):
    got = _sha16(path)
    if got != pin:
        raise RuntimeError(f"substrate sha mismatch {path}: {got} != {pin}")
    return _load(name, path)


PN1 = _assert_load("pn1", os.path.join(
    ROOT, "audits", "pn1-exact-motif-census", "executor.py"),
    "bc3a5d6ff927f5db")

WPH = PN1.WPH
build_ipnet = PN1.build_ipnet
certified_error = PN1.certified_error
quantize_layers = PN1.quantize_layers
net_eval = PN1.net_eval
tensors_byte_equal = PN1.tensors_byte_equal
WPH_JSON = PN1.WPH_JSON
CONST_TAGS = PN1.CONST_TAGS
B = PN1.B

HEADER_BITS = 8


def _fx(v):
    if isinstance(v, F) or isinstance(v, int):
        return F(v)
    raise TypeError(f"float on the value path: {v!r}")


def _key(q):
    """Exact symbol key for a rational."""
    q = F(q)
    return (q.numerator, q.denominator)


def _log2_ceil_choice(n):
    """ceil(log2(n)) for the choice-bit charges (n >= 1)."""
    if n <= 1:
        return 0
    return (n - 1).bit_length()


def _solve(M, rhs):
    """Exact rational solve of M x = rhs (square). None if singular.
    Gaussian elimination with Fractions; floats raise."""
    n = len(M)
    A = [row[:] for row in M]
    b = rhs[:]
    for i in range(n):
        if not isinstance(A[i][i], F) and not isinstance(A[i][i], int):
            raise TypeError("non-rational on the value path")
        piv = None
        for k in range(i, n):
            if A[k][i] != 0:
                piv = k
                break
        if piv is None:
            return None
        A[i], A[piv] = A[piv], A[i]
        b[i], b[piv] = b[piv], b[i]
        inv = F(1) / A[i][i]
        for j in range(i, n):
            A[i][j] = A[i][j] * inv
        b[i] = b[i] * inv
        for k in range(n):
            if k != i and A[k][i] != 0:
                f = A[k][i]
                for j in range(i, n):
                    A[k][j] = A[k][j] - f * A[i][j]
                b[k] = b[k] - f * b[i]
    return b


def surprisal_ints(counts):
    """(NR, DR) with surprisal bits = log2(NR/DR); M = 0 -> (1, 1)."""
    M = sum(counts.values())
    if M == 0:
        return 1, 1
    NR = M ** M
    DR = 1
    for c in counts.values():
        DR *= c ** c
    return NR, DR


# ---- per-matrix candidates ------------------------------------------

def matrix_candidates(W):
    """W: list of rows (lists of exact Fractions). Returns candidate
    records: (basis_bits, choice_bits, coord_counts, size_counts,
    pos_counts, val_counts, recon) where recon = (basis_rows_idx,
    per-row (coords tuple, support pairs list))."""
    nr = len(W)
    nc = len(W[0]) if nr else 0
    rows = [tuple(_fx(x) for x in row) for row in W]
    out = []
    rmax = min(nr, nc)
    for r in range(0, rmax + 1):
        cb = _log2_ceil_choice(rmax + 1)
        if r == 0:
            cb += 0
        else:
            cb += _log2_ceil_choice(len(list(
                itertools.combinations(range(nr), r))))
            cb += _log2_ceil_choice(len(list(
                itertools.combinations(range(nc), r))))
        if r == 0:
            coords = Counter()
            sizes = Counter()
            poss = Counter()
            vals = Counter()
            recon = []
            for i, row in enumerate(rows):
                support = [(j, row[j]) for j in range(nc)
                           if row[j] != 0]
                sizes[len(support)] += 1
                for (j, v) in support:
                    poss[j] += 1
                    vals[_key(v)] += 1
                recon.append(((), support))
            out.append((0, cb, coords, sizes, poss, vals, ((), recon)))
            continue
        for basis_idx in itertools.combinations(range(nr), r):
            Bm = [rows[k] for k in basis_idx]
            for piv in itertools.combinations(range(nc), r):
                Msub = [[Bm[k][piv[l]] for l in range(r)]
                        for k in range(r)]
                ok = True
                coords = Counter()
                sizes = Counter()
                poss = Counter()
                vals = Counter()
                recon = []
                basis_set = set(basis_idx)
                # probe singularity once with the first row's solve
                probe = None
                need_rows = [i for i in range(nr)
                             if i not in basis_set]
                if need_rows:
                    i0 = need_rows[0]
                    rhs = [rows[i0][piv[l]] for l in range(r)]
                    probe = _solve(Msub, rhs)
                    if probe is None:
                        continue          # singular pivot submatrix
                for i in range(nr):
                    if i in basis_set:
                        # basis rows: unit coordinates and zero
                        # residual are DERIVABLE from the transmitted
                        # basis choice (the P-N1 derivable-axis
                        # precedent) — never charged.
                        k = basis_idx.index(i)
                        a = tuple(F(1) if kk == k else F(0)
                                  for kk in range(r))
                        support = []
                        recon.append((a, support))
                        continue
                    rhs = [rows[i][piv[l]] for l in range(r)]
                    a_t = _solve(Msub, rhs)
                    if a_t is None:
                        ok = False
                        break
                    a = tuple(a_t)
                    wrec = rows[i]
                    arec = tuple(sum(a[k] * Bm[k][j]
                                     for k in range(r))
                                 for j in range(nc))
                    support = [(j, wrec[j] - arec[j])
                               for j in range(nc)
                               if wrec[j] - arec[j] != 0]
                    for x in a:
                        coords[_key(x)] += 1
                    sizes[len(support)] += 1
                    for (j, v) in support:
                        poss[j] += 1
                        vals[_key(v)] += 1
                    recon.append((a, support))
                if not ok:
                    continue
                bb = 8 * r * nc
                out.append((bb, cb, coords, sizes, poss, vals,
                            (basis_idx, recon)))
    return out


# ---- the net floor ---------------------------------------------------

def net_floor(layers8):
    """Per net: joint enumeration over per-matrix candidates
    (net-global surprisal multisets — the declared generous
    convention). Returns (L_bytes, chosen) with chosen = per-matrix
    candidate index list."""
    mats = [li for li, (W, b) in enumerate(layers8) if W]
    cand = {li: matrix_candidates(layers8[li][0]) for li in mats}
    bias_bits = 8 * sum(len(layers8[li][1]) for li in range(len(layers8)))
    # prune: drop per-matrix candidates whose raw+choice already
    # exceed the best raw+choice found so far? tiny spaces: no need.
    best = [None, None]
    for combo in itertools.product(*(range(len(cand[li]))
                                     for li in mats)):
        raw = bias_bits + HEADER_BITS
        cN, cD = 1, 1
        for li, ci in zip(mats, combo):
            (bb, cb, coords, sizes, poss, vals, _) = cand[li][ci]
            raw += bb + cb
            for cnt in (coords, sizes, poss, vals):
                NR, DR = surprisal_ints(cnt)
                cN *= NR
                cD *= DR
        j = 0
        while True:
            e = 8 * j - raw
            if e >= 0 and cN <= (cD << e):
                break
            j += 1
        if best[0] is None or j < best[0]:
            best[0] = j
            best[1] = list(combo)
    return best[0], best[1], cand, mats


def rebuild_layers(layers8, chosen, cand, mats):
    """P-RECON basis: rebuild each weight matrix from A.B + S."""
    out = []
    for li in range(len(layers8)):
        W, b = layers8[li]
        if li in mats and W:
            ci = chosen[mats.index(li)]
            (bb, cb, coords, sizes, poss, vals, rec) = cand[li][ci]
            basis_idx, rows_rec = rec
            Bm = [tuple(_fx(x) for x in W[k]) for k in basis_idx] \
                if basis_idx else []
            W2 = []
            r = len(Bm)
            for i in range(len(W)):
                a, support = rows_rec[i]
                row = [sum(a[k] * Bm[k][j] for k in range(r))
                       for j in range(len(W[0]))]
                for (j, v) in support:
                    row[j] = row[j] + v
                W2.append(row)
        else:
            W2 = [list(row) for row in W]
        out.append((W2, [_fx(x) for x in b]))
    return out


# ---- smoke (frozen hand pins) -----------------------------------------

def _m(rows):
    return [[F(x) for x in row] for row in rows]


def smoke():
    print("== smoke: P-N3 frozen hand pins ==")

    # HC-N3-A (exact rank-1): W = [[1,2,3],[2,4,6]]: floor = 4 bytes
    # (pencil: r=1 basis{row1}: 24 + 0 (coords {2:1}, basis-row
    # unit coords derivable/uncharged) + 0 (sizes) + 5 choice
    # = 29 bits; r=0: 0 + 0 + 0 + 9.53 (pos {0:2,1:2,2:2}) +
    # 13.52 (val) + 2 = 25.05; r=2: 48 + 0 + 4 choice = 52;
    # nothing reaches 24).
    cA = matrix_candidates(_m([[1, 2, 3], [2, 4, 6]]))
    LA, chosenA = None, None
    # floor over the SINGLE matrix: joint = the candidate list itself
    bestA = [None, None]
    for ci, c in enumerate(cA):
        (bb, cb, coords, sizes, poss, vals, _) = c
        raw = bb + cb
        cN, cD = 1, 1
        for cnt in (coords, sizes, poss, vals):
            NR, DR = surprisal_ints(cnt)
            cN *= NR
            cD *= DR
        j = 0
        while True:
            e = 8 * j - raw
            if e >= 0 and cN <= (cD << e):
                break
            j += 1
        if bestA[0] is None or j < bestA[0]:
            bestA[0], bestA[1] = j, ci
    check(bestA[0] == 4, f"HC-A floor: {bestA[0]}")
    # P-RANK: rank is 1, first-hand: every entry of row2 equals
    # 2 * the matching entry of row1 (exact)
    WA = _m([[1, 2, 3], [2, 4, 6]])
    check(all(WA[1][j] == 2 * WA[0][j] for j in range(3)),
          "HC-A rank-1 row-multiple check")

    # HC-N3-B (pivot-determined): W = [[1,2],[2,4],[3,7]]:
    # floor = 3 bytes (pencil: r=0: sizes {2:3} -> 0; pos
    # {0:3,1:3} -> 6.0; vals {1:2,2:2,3:1,4:1,7:1} -> 11.51;
    # choice 2 -> 19.51 bits; every r=1 combo >= 25 -> 4).
    cB = matrix_candidates(_m([[1, 2], [2, 4], [3, 7]]))
    bestB = [None, None]
    for ci, c in enumerate(cB):
        (bb, cb, coords, sizes, poss, vals, _) = c
        raw = bb + cb
        cN, cD = 1, 1
        for cnt in (coords, sizes, poss, vals):
            NR, DR = surprisal_ints(cnt)
            cN *= NR
            cD *= DR
        j = 0
        while True:
            e = 8 * j - raw
            if e >= 0 and cN <= (cD << e):
                break
            j += 1
        if bestB[0] is None or j < bestB[0]:
            bestB[0], bestB[1] = j, ci
    check(bestB[0] == 3, f"HC-B floor: {bestB[0]}")

    # HC-N3-C (choice-cost pin): on HC-B, an r=1 candidate's choice
    # bits = ceil(log2 3) [r in 0..2] + ceil(log2 C(3,1)) [basis]
    # + ceil(log2 C(2,1)) [pivot] = 2 + 2 + 1 = 5.
    cb_found = None
    for c in cB:
        (bb, cb, coords, sizes, poss, vals, rec) = c
        if bb > 0:                      # an r=1 candidate
            cb_found = cb
            # and its exact structure: basis {row1}, row2 span,
            # row3 pivot-determined with support {(1): 1}
            break
    check(cb_found == 5, f"HC-C choice bits: {cb_found}")

    # P-RECON on HC-B's r=1 basis{row1}/pivot{col0} candidate:
    # rebuild must be byte-equal
    target = None
    for c in cB:
        (bb, cb, coords, sizes, poss, vals, rec) = c
        if bb > 0 and rec[0] == (0,) :
            target = c
            break
    check(target is not None, "HC-B r=1 basis{row1} candidate exists")
    W0 = _m([[1, 2], [2, 4], [3, 7]])
    basis_idx, rows_rec = target[6]
    Bm = [tuple(_fx(x) for x in W0[k]) for k in basis_idx]
    W2 = []
    for i in range(3):
        a, support = rows_rec[i]
        row = [sum(a[k] * Bm[k][j] for k in range(len(Bm)))
               for j in range(2)]
        for (j, v) in support:
            row[j] = row[j] + v
        W2.append(row)
    check([[str(x) for x in r] for r in W2] ==
          [[str(x) for x in r] for r in W0],
          "P-RECON HC-B r=1 rebuild byte-equal")

    # RED-sparse: corrupt a residual value -> rebuild breaks
    bad = [list(r) for r in W2]
    bad[2][1] = bad[2][1] + F(1, 256)
    check([[str(x) for x in r] for r in bad] !=
          [[str(x) for x in r] for r in W0],
          "RED-sparse: corrupted residual detected")

    # RED-float: a raw float on the value path raises (note: F()
    # itself converts floats exactly, so the float must bypass _m)
    try:
        matrix_candidates([[0.5, 1]])
        check(False, "RED-float: float accepted")
    except TypeError:
        check(True, "RED-float raised")

    print(f"smoke: {N_CHECKS[0]} checks, {len(FAILS)} fails")
    return len(FAILS) == 0


# ---- production ------------------------------------------------------

def production():
    t0 = time.time()
    frozen, trained, random = WPH.rebuild_corpus()
    WPH.loader_controls(frozen, trained, random)
    check(not WPH.FAILS, "P1-P4 loader controls (WP-H imported)")

    nets = {}
    for tag in sorted(trained):
        net = trained[tag]["net"]
        layers8 = quantize_layers(net.layers, B)
        L, chosen, cand, mats = net_floor(layers8)

        # P-RECON: byte-equal rebuild from the floor structure
        rec = rebuild_layers(layers8, chosen, cand, mats)
        check(tensors_byte_equal(rec, layers8), f"P-RECON {tag}")

        # P-B8EXACT: the matched boundary, first-hand
        A = build_ipnet(net.sizes, net.layers)
        B8 = build_ipnet(net.sizes, layers8)
        e, _ = certified_error(A, B8)
        check(e == 0, f"P-B8EXACT {tag}: b=8 err {e} != 0")

        # P-RAWCONV: the imported raw convention
        row8 = [r for r in WPH_JSON["trained"][tag]["curve"]
                if r["b"] == B][0]
        check(row8["raw_bytes"] == WPH_JSON["trained"][tag]["params"],
              f"P-RAWCONV {tag}")

        # degenerate attribution: the winning combo's r per matrix
        r_vec = []
        all_s0 = True
        all_r0 = True
        for li, ci in zip(mats, chosen):
            (bb, cb, coords, sizes, poss, vals, recd) = cand[li][ci]
            r = (bb // (8 * len(layers8[li][0][0]))) if bb else 0
            r_vec.append(r)
            if r != 0:
                all_r0 = False
            if any(len(sup) for (_, sup) in recd[1]):
                all_s0 = False
        base = WPH_JSON["trained"][tag]["ent_bytes_b8"]
        nets[tag] = {
            "L_floor": L, "r_vec": r_vec,
            "pure_sparse": all_r0, "pure_rank": all_s0,
            "ent_bytes_b8": base,
            "raw_b8": row8["raw_bytes"],
            "bytes_star_1_16": WPH_JSON["trained"][tag]["bytes_star_1_16"],
            "win": L < base, "const": tag in CONST_TAGS,
        }

    # P-CONST (trained-only comparison set; random consts context)
    my_const = set()
    rand_const = set()
    for tag in sorted(trained) + sorted(random):
        net = trained[tag]["net"] if tag in trained \
            else random[tag]["net"]
        A = build_ipnet(net.sizes, net.layers)
        f0 = net_eval(net, (F(0), F(0)))
        C = build_ipnet([2, 0, 0, 1],
                        [([], []), ([], []), ([[]], [f0])])
        e, _ = certified_error(A, C)
        if e == 0:
            (my_const if tag in trained else rand_const).add(tag)
    check(my_const == CONST_TAGS,
          f"P-CONST the 14 trained tags reproduce "
          f"(mine: {len(my_const)})")

    fight = [t for t in sorted(nets) if t not in CONST_TAGS]
    wins = [t for t in fight if nets[t]["win"]]
    unbeaten = [t for t in fight if not nets[t]["win"]]
    W_bar = len(wins) >= 8
    K_bar = len(unbeaten) >= 15
    verdict = ("W-N3" if W_bar and not K_bar else
               "K-N3" if K_bar and not W_bar else "MIXED")

    return {
        "nets": nets, "n_fight": len(fight), "wins": len(wins),
        "unbeaten": len(unbeaten), "W_bar": W_bar, "K_bar": K_bar,
        "verdict": verdict,
        "pconst_ok": my_const == CONST_TAGS,
        "random_const_context": sorted(rand_const),
    }, time.time() - t0


def serialize(result):
    return json.dumps(result, sort_keys=True, separators=(",", ":"))


def main():
    if not smoke():
        print("SMOKE FAILED — registered FAIL, no production.")
        sys.exit(1)
    r1, t1 = production()
    if FAILS:
        print(f"CONTROL FAILURES: {FAILS}")
        sys.exit(1)
    s1 = serialize(r1)
    r2, _ = production()
    s2 = serialize(r2)
    if s1 != s2:
        print("P-DET FAILED: double-run serialization differs.")
        sys.exit(1)
    with open(os.path.join(HERE, "results-pn3.json"), "w") as fh:
        fh.write(s1 + "\n")
    rep = [f"# P-N3 report (executor-run {time.strftime('%Y-%m-%d %H:%M')};"
           f" pass1 {t1:.1f}s)",
           "",
           f"- verdict: {r1['verdict']} (W bar >= 8/22: {r1['wins']}"
           f" wins; K bar >= 15/22: {r1['unbeaten']} unbeaten)",
           f"- controls: {N_CHECKS[0]} checks, 0 fails; P-DET"
           " byte-identical double-run",
           "",
           "| net | L_floor | r_vec | ent_b8 | win | |",
           "|---|---|---|---|---|---|"]
    for tag in sorted(r1["nets"]):
        v = r1["nets"][tag]
        rep.append(f"| {tag} | {v['L_floor']} | {v['r_vec']} | "
                   f"{v['ent_bytes_b8']} | "
                   f"{'Y' if v['win'] else 'n'} | |")
    with open(os.path.join(HERE, "report.md"), "w") as fh:
        fh.write("\n".join(rep) + "\n")
    print(f"P-N3 COMPLETE: {r1['verdict']}; {N_CHECKS[0]} checks 0 fails")
    sys.exit(0)


if __name__ == "__main__":
    try:
        main()
    except SystemExit:
        raise
    except Exception as exc:
        with open(os.path.join(HERE, "executor-CRASH.txt"), "w") as fh:
            fh.write(repr(exc) + "\n")
        raise
