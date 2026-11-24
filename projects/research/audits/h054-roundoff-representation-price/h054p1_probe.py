#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""h054p1_probe.py — H054-P1: the certified roundoff price of
representation — dense net vs canonical region form at matched
fixed-point precision, over the frozen 9-net H044 universe.

Frozen prereg: audits/h054-roundoff-representation-price/
skeleton.md (commit 4c2bd84) + §9 AMENDMENT-1 (pre-instrument,
GOVERNING — the R_p literal corrections). Bars W/K/X frozen
there. Record:
hypotheses/H054-certified-roundoff-representation-price.md.

Micro-protocols (skeleton §3, FROZEN): constants exact; every
arithmetic operation's RESULT rounds to p fractional bits
(half-ulp ties toward +infinity, deterministic R_p); comparisons
exact on p-bit values; both arms receive the same entry-
quantized query R_p(x); ground truth f_true(R_p(x)) exact.

Machinery reused verbatim: H052-P1's probe module (f_eval,
Artifact: locate/fC/walls; the H49 loader chain beneath it).

All arithmetic EXACT (Fractions) — the fp arms SIMULATE
fixed-point by deterministic rounding; no float anywhere.
Exit 0 clean / 1 X-H54 / 2 crash. P-DET: the deterministic
core computed twice in-process, byte-identical (timing keys
excluded).

Modes: --smoke = the §7 battery on the pinned subset; no args =
the full registered fire (9 nets x 4 rungs x 65^2 grid).
"""

import importlib.util
import json
import os
import sys
import time
from fractions import Fraction as F

ROOT = "/Users/yannikheizmann/github/research"
HERE = os.path.dirname(os.path.abspath(__file__))
T0 = time.time()
SMOKE = "--smoke" in sys.argv   # WPH clears sys.argv at import


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(mod)
    except SystemExit:
        pass
    return mod


P2 = _load("h052p1_probe", os.path.join(
    ROOT, "audits", "h052-equivalence-testing-cost",
    "h052p1_probe.py"))
f_eval = P2.f_eval
Artifact = P2.Artifact
net_cells = P2.net_cells
cell_terms = P2.cell_terms
poly_area2 = P2.poly_area2
BOX = P2.BOX
load_universe = P2.load_universe

LADDER = [4, 8, 12, 16]
GRID_N = 64          # 65 x 65 exact rational points
HONEST_ORDER = ["nu-1|-7|-2", "nu-1|-7|-1", "nu-1|-7|-1/2",
                "nu-1|-7|0", "tr-bump-a0-s0", "tr-bump-a1-s0",
                "tr-bump-a2-s1", "pencil", "pencil2"]
TRAINED = ["tr-bump-a0-s0", "tr-bump-a1-s0", "tr-bump-a2-s1"]
DYADIC_SIX = [t for t in HONEST_ORDER if t not in TRAINED]


# ---------------- deterministic fixed-point rounding --------------------
def R(p, q):
    """Round the rational q to the nearest multiple of 2^-p;
    half-ulp ties round toward +infinity (skeleton §3.2)."""
    n = q * (F(2) ** p)
    fl = n.numerator // n.denominator      # floor (negatives OK)
    if n - fl >= F(1, 2):
        fl += 1
    return F(fl, 2 ** p)


# ---------------- the dense arm (per-op rounded forward chain) ------------
def dense_fp(layers, x0, x1, p):
    (W1, b1), (W2, b2), (W3, b3) = layers
    h = [x0, x1]
    for (W, b) in ((W1, b1), (W2, b2)):
        out = []
        for i in range(len(W)):
            acc = None
            for j in range(len(h)):
                m = R(p, W[i][j] * h[j])
                acc = m if acc is None else R(p, acc + m)
            v = R(p, acc + b[i])
            out.append(v if v > 0 else F(0))
        h = out
    acc = None
    for i in range(len(h)):
        m = R(p, W3[0][i] * h[i])
        acc = m if acc is None else R(p, acc + m)
    return R(p, acc + b3[0])


# ---------------- the region arm (fp location + one affine term) ---------
def region_fp_locate(art, x0, x1, p):
    """First-match location under per-op-rounded form tests.
    NO bbox prefilter (skeleton §3: the fp arm sees the raw
    stored data; a far fp-acceptance is a census flip). Returns
    the cell index or None (no match)."""
    for i in range(len(art.cells)):
        ok = True
        for (a, b, c, kp) in art.cells[i]:
            m1 = R(p, a * x0)
            m2 = R(p, b * x1)
            s = R(p, m1 + m2)
            v = R(p, s + c)
            if kp:
                if v < 0:
                    ok = False
                    break
            else:
                if v > 0:
                    ok = False
                    break
        if ok:
            return i
    return None


def region_fp_eval(art, ci, x0, x1, p):
    t0, t1, t2 = art.terms[ci]
    m1 = R(p, t0 * x0)
    m2 = R(p, t1 * x1)
    s = R(p, m1 + m2)
    return R(p, s + t2)


def wall_dist(art, x0, x1):
    """Min over stored walls of |g|/(|a|+|b|) (the frozen
    rational near-wall distance proxy, skeleton §3 census).
    Degenerate constant forms (0,0,c) — dead units — have no
    wall line and are skipped."""
    best = None
    for (a, b, c, kp) in art.walls:
        ab = abs(a) + abs(b)
        if ab == 0:
            continue
        g = abs(a * x0 + b * x1 + c)
        d = g / ab
        if best is None or d < best:
            best = d
    return best


# ---------------- the per-(net, p) run -------------------------------------
def run_net(tag, art, layers, p):
    row = {"net": tag, "p": p}
    e_dense_max = F(0)
    e_reg_max = F(0)
    e_reg_int_max = F(0)
    e_dense_sum = F(0)
    e_reg_sum = F(0)
    flips = 0
    jumps = 0
    no_match = 0
    max_jump = F(0)
    min_flip_dist = None
    npts = 0
    for i in range(GRID_N + 1):
        x = F(-2) + F(4, GRID_N) * i
        for j in range(GRID_N + 1):
            y = F(-2) + F(4, GRID_N) * j
            xq = R(p, x)
            yq = R(p, y)
            f_true = f_eval(layers, xq, yq)
            exact_cell = art.locate(xq, yq)
            fp_cell = region_fp_locate(art, xq, yq, p)
            if fp_cell is None:
                no_match += 1
                fp_cell = exact_cell       # conceded fallback, counted
            rv = region_fp_eval(art, fp_cell, xq, yq, p)
            dv = dense_fp(layers, xq, yq, p)
            ed = abs(dv - f_true)
            er = abs(rv - f_true)
            e_dense_max = max(e_dense_max, ed)
            e_reg_max = max(e_reg_max, er)
            e_dense_sum += ed
            e_reg_sum += er
            if fp_cell == exact_cell:
                e_reg_int_max = max(e_reg_int_max, er)
            else:
                flips += 1
                if er > 0:
                    jumps += 1
                    max_jump = max(max_jump, er)
                d = wall_dist(art, xq, yq)
                if min_flip_dist is None or d < min_flip_dist:
                    min_flip_dist = d
            npts += 1
    two_p = F(2) ** p
    row.update(E_dense_max=str(e_dense_max),
               E_region_max=str(e_reg_max),
               E_region_interior_max=str(e_reg_int_max),
               E_dense_mean=str(e_dense_sum / npts),
               E_region_mean=str(e_reg_sum / npts),
               C_dense=str(e_dense_max * two_p),
               C_region_int=str(e_reg_int_max * two_p),
               T_max=str(max(abs(t[0]) * 2 + abs(t[1]) * 2
                             + abs(t[2]) for t in art.terms)),
               flips=flips, jumps=jumps, no_match=no_match,
               max_jump=str(max_jump),
               min_flip_dist=(str(min_flip_dist)
                              if min_flip_dist is not None else None),
               points=npts)
    return row


# ---------------- universe -------------------------------------------------
def build_universe():
    nets, loader_ok = load_universe()
    assert loader_ok, "loader controls failed"
    arts = {}
    for tag in HONEST_ORDER:
        layers = nets[tag].layers
        cells = net_cells(layers, BOX)
        terms = cell_terms(layers, cells)
        arts[tag] = Artifact(tag, [c["forms"] for c in cells],
                             terms, layers)
    return nets, arts


# ---------------- battery (§5 legs + §9 AMENDMENT-1 pins) ------------------
def battery(nets, arts, table_rows, red_out=None):
    """table_rows: {(tag, p): row} for whatever subset ran — the
    legs scan exactly that subset."""
    fails = []
    det = []

    def check(name, cond, note=""):
        det.append("%s %s %s" % ("PASS" if cond else "FAIL",
                                 name, note))
        if not cond:
            fails.append(name)

    # LEG 1: S0 exact-consistency gate
    for tag in HONEST_ORDER:
        art = arts[tag]
        check("S0-area/%s" % tag, art.area_sum() == F(32))
        for i, poly in enumerate(art.polys):
            if abs(poly_area2(poly)) == 0:
                continue
            cx = sum(v[0] for v in poly) / len(poly)
            cy = sum(v[1] for v in poly) / len(poly)
            t = art.terms[i]
            check("S0-term/%s/%d" % (tag, i),
                  t[0] * cx + t[1] * cy + t[2]
                  == f_eval(art.layers, cx, cy))

    # LEG 2: R_p literals (AMENDMENT-1 pin set, hand-re-verified)
    check("R-lit/4/1-32", R(4, F(1, 32)) == F(1, 16),
          str(R(4, F(1, 32))))
    check("R-lit/4/-1-32", R(4, F(-1, 32)) == F(0),
          str(R(4, F(-1, 32))))
    check("R-lit/4/1-64", R(4, F(1, 64)) == F(0),
          str(R(4, F(1, 64))))
    check("R-lit/4/3-64", R(4, F(3, 64)) == F(1, 16),
          str(R(4, F(3, 64))))
    check("R-lit/4/-3-64", R(4, F(-3, 64)) == F(-1, 16),
          str(R(4, F(-3, 64))))
    check("R-lit/8/257-512", R(8, F(257, 512)) == F(129, 256),
          str(R(8, F(257, 512))))

    # LEG 5: ground-truth float-freedom recompute (5 pinned points)
    for tag in HONEST_ORDER:
        art = arts[tag]
        for (px, py) in [(F(-1, 3), F(1, 7)), (F(1, 5), F(3, 4)),
                         (F(-3, 2), F(-5, 8)), (F(11, 8), F(2, 9)),
                         (F(0), F(1, 6))]:
            check("GT/%s/%s,%s" % (tag, px, py),
                  art.fC(px, py) == f_eval(art.layers, px, py))

    # LEG 4: immunity assert (only over the subset that ran)
    for (tag, p), row in sorted(table_rows.items()):
        if tag in DYADIC_SIX:
            check("IMMUNE/%s/%d" % (tag, p), row["flips"] == 0,
                  "flips=%d" % row["flips"])

    # LEG 6: completeness (rows present for every (tag, p) run)
    for (tag, p), row in sorted(table_rows.items()):
        check("ROW/%s/%d" % (tag, p),
              row["points"] == (GRID_N + 1) ** 2
              and row["no_match"] >= 0
              and (row["min_flip_dist"] is not None
                   or row["flips"] == 0))

    # LEG 3: RED branch control (only over trained nets that ran
    # at p=4; AMENDMENT-1 A2': the FULL 129^2 search records the
    # existence datum (>= 1 flip) and the MAX-JUMP instance; the
    # jump-vs-interior separation is the measured bimodality
    # DATUM (adjudicated against the frozen W-bar at landing),
    # NOT a battery assert — assuming it would assume the result)
    for (tag, p), row in sorted(table_rows.items()):
        if tag not in TRAINED or p != 4:
            continue
        art = arts[tag]
        best = None
        n_flips_search = 0
        for i in range(129):
            x = F(-2) + F(4, 128) * i
            for j in range(129):
                y = F(-2) + F(4, 128) * j
                xq = R(p, x)
                yq = R(p, y)
                ex = art.locate(xq, yq)
                fp = region_fp_locate(art, xq, yq, p)
                if fp is None:
                    fp = ex
                if fp != ex:
                    n_flips_search += 1
                    f_true = f_eval(art.layers, xq, yq)
                    jump = abs(region_fp_eval(art, fp, xq,
                                              yq, p) - f_true)
                    if best is None or jump > best[2]:
                        best = (xq, yq, jump, ex, fp)
        check("RED-found/%s" % tag,
              n_flips_search >= 1,
              "search_flips=%d" % n_flips_search)
        if best is not None:
            xq, yq, jump, ex, fp = best
            f_true = f_eval(art.layers, xq, yq)
            dense_err = abs(dense_fp(art.layers, xq, yq, p)
                            - f_true)
            check("RED-dense/%s" % tag,
                  dense_err <= 2 * F(row["E_dense_max"]),
                  "%s vs 2*%s" % (str(dense_err),
                                  row["E_dense_max"]))
            if red_out is not None:
                red_out[tag] = {
                    "point": [str(xq), str(yq)],
                    "true_cell": ex, "fp_cell": fp,
                    "jump": str(jump),
                    "jump_gt_interior":
                        bool(jump >
                             F(row["E_region_interior_max"])),
                    "dense_err": str(dense_err),
                    "search_flips": n_flips_search,
                    "census_flips_main_p4": row["flips"]}
    return (len(fails) == 0), det


# ---------------- smoke mode ------------------------------------------------
def smoke():
    nets, arts = build_universe()
    table = {}
    for tag in ("pencil", "tr-bump-a0-s0"):
        for p in (4, 8):
            table[(tag, p)] = run_net(tag, arts[tag],
                                      nets[tag].layers, p)
            print("done %s p=%d" % (tag, p), flush=True)
    red = {}
    ok, det = battery(nets, arts, table, red_out=red)
    for (tag, p) in sorted(table):
        r = table[(tag, p)]
        print("ROW %s p=%d: E_dense_max=%s E_reg_int_max=%s "
              "E_reg_max=%s flips=%d jumps=%d no_match=%d "
              "max_jump=%s" % (
                  tag, p, r["E_dense_max"],
                  r["E_region_interior_max"], r["E_region_max"],
                  r["flips"], r["jumps"], r["no_match"],
                  r["max_jump"]))
    for k in sorted(red):
        print("RED %s: %s" % (k, red[k]))
    for line in det:
        print(line)
    if ok:
        print("SMOKE: ALL GREEN (%d checks)" % len(det))
        return 0
    bad = [l for l in det if l.startswith("FAIL")]
    print("SMOKE FAILURES: %d of %d" % (len(bad), len(det)))
    for l in bad:
        print(l)
    return 1


# ---------------- full registered fire -------------------------------------
def core():
    nets, arts = build_universe()
    table = {}
    for tag in HONEST_ORDER:
        for p in LADDER:
            table[(tag, p)] = run_net(tag, arts[tag],
                                      nets[tag].layers, p)
            print("done %s p=%d" % (tag, p), flush=True)
    rows = [table[(t, p)] for (t, p) in sorted(table)]
    red = {}
    legs_ok, det = battery(nets, arts, table, red_out=red)
    return {"meta": {"probe": "h054p1",
                    "ladder": LADDER, "grid": GRID_N + 1,
                    "prereg": "skeleton 4c2bd84 + AMENDMENT-1"},
            "table": rows,
            "red_instances": {k: red[k] for k in sorted(red)},
            "legs": {"ok": legs_ok, "details": det}}


def strip_timing(res):
    return {k: v for k, v in res.items()
            if k not in ("cpu_s", "wall_s")}


def main():
    if SMOKE:
        sys.exit(smoke())
    res1 = core()
    res2 = core()
    j1 = json.dumps(strip_timing(res1), sort_keys=True)
    j2 = json.dumps(strip_timing(res2), sort_keys=True)
    pdet = (j1 == j2)
    res1["p_det"] = pdet
    res1["cpu_s"] = time.process_time()
    res1["wall_s"] = time.time() - T0
    path = os.path.join(HERE, "results-h054p1.json")
    tmp = path + ".tmp"
    with open(tmp, "w") as f:
        json.dump(res1, f, sort_keys=True, indent=1)
    os.rename(tmp, path)
    print("P-DET:", "IDENTICAL" if pdet else "DIVERGENT")
    print("legs:", "GREEN" if res1["legs"]["ok"] else "RED")
    sys.exit(0 if (pdet and res1["legs"]["ok"]) else 1)


if __name__ == "__main__":
    try:
        main()
    except AssertionError as e:
        print("ASSERT-FAIL:", e)
        sys.exit(2)
    except Exception:
        import traceback
        traceback.print_exc()
        sys.exit(2)
