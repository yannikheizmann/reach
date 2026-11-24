#!/usr/bin/env python3
"""λ153 (unit 169) — REGIME-UNIVERSE, PRE-SKELETON BRING-UP SMOKE ONLY.

λ150-precedent bring-up smoke (recorded in the skeleton §dated-log):
verifies the corpus build route RUNS and times it, BEFORE the skeleton
is committed. NO bar-relevant measurement lands here: every value this
smoke prints is re-measured by the registered run; nothing gates.

Route under test (the corpus K-C form):
  - walls: the census record's own on-box term-change lines (λ105
    frozen column, [−4,4]² box);
  - box: the CENSUS BOX M = 4 (M_BOX = F(4), the κ_v/c_geo/nf box);
  - f: kv_probe.f_eval over the census record's params (λ134 frozen);
  - builder: λ126 sc1_machinery.build_sc1_form body, ADAPTED (marked
    at site in the lane's registered implementation): fnet from the
    census params instead of reps.net_eval; V2a skipped in the smoke
    (its corpus disposition is declared in the skeleton).
"""

import importlib.util
import json
import os
import sys
import time
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
L126 = os.path.normpath(os.path.join(HERE, "..", "lambda126-canon-eval"))
L134 = os.path.normpath(os.path.join(HERE, "..", "lambda134-wallkey-kv"))
CENSUS = os.path.normpath(os.path.join(
    HERE, "..", "lambda105-census-base-rate", "census-records.jsonl"))


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


kv = _load("kv_probe_l153smoke", os.path.join(L134, "kv_probe.py"))
sm = _load("sc1_machinery_l153smoke", os.path.join(L126, "sc1_machinery.py"))
e1mod = _load("engine1_l153smoke", os.path.join(L126, "engine1.py"))
e2mod = _load("engine2_l153smoke", os.path.join(L126, "engine2.py"))


def load_clean():
    out = []
    with open(CENSUS) as f:
        for line in f:
            r = json.loads(line)
            if r["status"] != "ok" or r["stratum"]["flagged"]:
                continue
            out.append(r)
    out.sort(key=lambda r: r["net"])
    return out


def build_form_corpus(rec, run_v2a=False):
    """build_sc1_form's body, ADAPTED for the corpus leg (marked):
    fnet := kv.f_eval over the census record's params; walls := the
    census record's on-box lines; M := 4 (the census box)."""
    P = kv.parse_params(rec["params"])
    M = F(4)
    walls = []
    for w in rec["census"]["walls"]:
        if w["on_box"]:
            walls.append(tuple(F(x) for x in w["line"]))
    n = len(walls)

    # V7b (verbatim)
    import itertools
    for i, j in itertools.combinations(range(n), 2):
        (a1, b1, c1), (a2, b2, c2) = walls[i], walls[j]
        cr = a1 * b2 - a2 * b1
        if cr == 0:
            same = (a1 * c2 == a2 * c1) and (b1 * c2 == b2 * c1)
            assert not same, f"net {rec['net']}: dup walls"
    # flats (verbatim)
    cand = {}
    for i, j in itertools.combinations(range(n), 2):
        (a1, b1, c1), (a2, b2, c2) = walls[i], walls[j]
        det = a1 * b2 - a2 * b1
        if det == 0:
            continue
        x = ((-c1) * b2 - b1 * (-c2)) / det
        y = (a1 * (-c2) - (-c1) * a2) / det
        if abs(x) <= M and abs(y) <= M:
            cand.setdefault((x, y), set()).update([i, j])
    flats = []
    for (pt, ks0) in cand.items():
        full = {i for i in range(n)
                if walls[i][0] * pt[0] + walls[i][1] * pt[1]
                + walls[i][2] == 0}
        if len(full) >= 3:
            flats.append((pt, sorted(full)))
    flats.sort(key=lambda t: (t[0][0], t[0][1], t[1]))
    flat_data, gens, flat_meta = [], [], []
    for (pt, ks) in flats:
        sub_lines = [walls[i] for i in ks]
        det_ok = sm.verify_rule_determinism(sub_lines, pt)
        assert det_ok
        gl, flags, _ = sm.sc1_gens_for_flat(sub_lines, pt)
        flat_data.append((pt, ks, gl))
        gens.extend(gl)
        flat_meta.append({"pt": [str(pt[0]), str(pt[1])],
                          "lines": ks, "flags": flags})
    delta = len(gens)
    dimb = 3 + n + delta
    v2a_status = "SMOKE-SKIPPED"
    dim_meas = None
    if run_v2a:
        dim_meas, ncell, nedge = sm.dim_S(walls, sm.box_cons(M))
        assert dim_meas == dimb, f"dim S {dim_meas} != {dimb}"
        v2a_status = "RUN"
    # V2b (verbatim, except fnet — ADAPTED, marked)
    pts = sm.cell_constraint_pts(walls, sm.box_cons(M))
    basis = sm.hinge_fns(walls) + [g["fn"] for g in gens]
    fnet = (lambda x, y, P=P: kv.f_eval(P, (x, y)))        # ADAPTED
    cons, rk, coeffs, neq = sm.solve_exact(basis, fnet, pts)
    assert cons and rk == dimb and all(c is not None for c in coeffs), \
        f"net {rec['net']}: solve failed cons={cons} rk={rk}/{dimb}"
    aff = coeffs[0:3]
    gam = coeffs[3:3 + n]
    bet = coeffs[3 + n:]
    # V2c (verbatim)
    mism = 0
    for i in range(9):
        for j in range(9):
            px = M * F(i - 4, 4)
            py = M * F(j - 4, 4)
            rhs = sum(c * bf(px, py) for c, bf in zip(coeffs, basis))
            if fnet(px, py) != rhs:
                mism += 1
    assert mism == 0, f"net {rec['net']}: {mism} V2c mismatches"
    ser_gens = []
    gi = 0
    for (pt, ks, gl) in flat_data:
        for g in gl:
            sg = sm.serialize_gen(g, ks, walls, bet[gi])
            sg["flat_pt"] = [str(pt[0]), str(pt[1])]
            ser_gens.append(sg)
            gi += 1
    form = {"M": M, "walls": walls, "affine": tuple(aff),
            "hinges": list(gam), "gens": ser_gens}
    return form, {"n_walls": n, "n_flats": len(flats), "delta": delta,
                  "v2a": v2a_status, "dim_S": dim_meas, "n_solve_pts": neq}


def e2_grid_check(form, P):
    """E1 vs E2 dual counter + value check on the V2c 9x9 grid."""
    e1 = e1mod.count_ops_sc1(form)
    M = form["M"]
    n_f2 = 0
    n_val = 0
    for i in range(9):
        for j in range(9):
            px, py = M * F(i - 4, 4), M * F(j - 4, 4)
            e2mod.RF.reset()
            val = e2mod.e2_eval_sc1(form, px, py)
            c = e2mod.RF.snap()
            if (c["mul"] != e1["mul"] or c["add"] != e1["add"]
                    or c["cmp"] != e1["cmp"] or c["div"] != 0):
                n_f2 += 1
            if val != kv.f_eval(P, (px, py)):
                n_val += 1
    return e1, n_f2, n_val


def main():
    recs = load_clean()
    by_nw = {}
    for r in recs:
        by_nw.setdefault(r["census"]["n_walls"], []).append(r)
    picks = []
    for nw in (0, 2, 4, 6, 7, 8):
        if nw in by_nw:
            picks.append(by_nw[nw][len(by_nw[nw]) // 2])
    print("smoke nets:", [r["net"] for r in picks])
    for rec in picks:
        P = kv.parse_params(rec["params"])
        t0 = time.perf_counter()
        kvc = kv.kv_census(P)
        t_kv = time.perf_counter() - t0
        t0 = time.perf_counter()
        form, meta = build_form_corpus(rec)
        t_build = time.perf_counter() - t0
        t0 = time.perf_counter()
        e1, n_f2, n_val = e2_grid_check(form, P)
        t_e2 = time.perf_counter() - t0
        print(json.dumps({
            "net": rec["net"], "census_nw": rec["census"]["n_walls"],
            "census_nf": rec["census"]["n_functional"],
            "kv_nf": kvc["n_functional"],
            "form_nw": meta["n_walls"], "n_flats": meta["n_flats"],
            "delta": meta["delta"], "solve_pts": meta["n_solve_pts"],
            "ops_sc1": e1["total"],
            "supp_hinges": e1["supp_hinges"],
            "supp": e1["supp_hinges"] + meta["n_flats"],
            "e2_f2_disagree": n_f2, "e2_val_mismatch": n_val,
            "t_kv_s": round(t_kv, 4), "t_build_s": round(t_build, 4),
            "t_e2grid_s": round(t_e2, 4),
        }))


if __name__ == "__main__":
    main()
