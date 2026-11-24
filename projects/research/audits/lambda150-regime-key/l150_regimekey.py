#!/usr/bin/env python3
"""λ150 (unit 166) — C-6 REGIME-KEY: the representation-selection decision
key — κ_regime(N, Q) as an exact decision object.

PREREGISTRATION: report.md in this directory (frozen at commit 02b4e52,
BEFORE any implementation or run; bars transcribed VERBATIM from the
λ143 register §C-6 l.114).

MACHINERY PROVENANCE (dated 2026-11-22, late night):
  - LOADED DIRECTLY via importlib with a sha256 pin at load time (the
    13a6f9b amendment idiom):
      audits/lambda134-wallkey-kv/kv_probe.py  (the frozen κ_v machinery)
      experiments/exp-028-hinge-expansions/run_fc1.py (main-guard
        verified l.694/l.595 respectively; the frozen loaders → reps.py)
  - NOTHING that executes at module level is imported otherwise; frozen
    JSONs are read-only; probe_l92.py / l78-*.py NEVER imported.

EXACTNESS (F3/F1-float): exact Fractions everywhere in value/decision
paths; floats appear ONLY as display cross-checks against stored float
strings (never decision inputs) and in timing records.

STAGES (the decomposed mandate; each stage re-derives the whole
results-l150.json deterministically from the frozen sources — seconds):
  f1    — the F1 column-agreement battery (§6 F1a–F1e) + the L1
          cost-model assembly (the per-regime per-net exact totals).
  keys  — the key columns (supp / n_functional / c_geo + secondaries)
          + the G1–G4 provenance battery.
  l1    — the L1 regime map + the key-structure test.
  l2    — the L2 map (+ LAZY-S; both readings) + the key test re-read.
  bars  — the two-way bar read + the descriptive Q-crossover surface.
"""
import hashlib
import importlib.util
import json
import os
import sys
import time
from fractions import Fraction as F

sys.dont_write_bytecode = True

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))

L126 = os.path.join(ROOT, "audits", "lambda126-canon-eval")
L115 = os.path.join(ROOT, "audits", "lambda115-point-location")
L135 = os.path.join(ROOT, "audits", "lambda135-s-form")
L145 = os.path.join(ROOT, "audits", "lambda145-lazy-s")
L134 = os.path.join(ROOT, "audits", "lambda134-wallkey-kv")
L105 = os.path.join(ROOT, "audits", "lambda105-census-base-rate")
L127 = os.path.join(ROOT, "audits", "lambda127-cell-census")
E028 = os.path.join(ROOT, "experiments", "exp-028-hinge-expansions")

# The 28 LCG primaries, exp-038 order (pinned from λ135 l135_sform.py
# l.60-61, read first-hand this lane).
PRIMARY = [2, 3, 5, 6, 15, 22, 23, 27, 30, 7, 8, 9, 10, 11, 12, 14,
           16, 17, 18, 19, 20, 21, 24, 26, 29, 1, 4, 25]

QGRID = [64, 256, 1024, 4096]          # λ145's frozen grid (skeleton §1.3)
MIXES = ["U", "H", "1"]                # λ145's declared mixture family
# The register's own regime listing order (skeleton §4.1 tie-break):
REGIME_ORDER = ["form-eval", "compiled-S'", "D", "L", "R", "LAZY-S"]
REGIMES_L1_PRIMARY = ["form-eval", "compiled-S'", "D", "L", "R"]
REGIMES_L1_SECONDARY = ["form-eval", "compiled-S'", "D"]
REGIMES_L2_PRIMARY = REGIMES_L1_PRIMARY + ["LAZY-S"]
REGIMES_L2_SECONDARY = REGIMES_L1_SECONDARY + ["LAZY-S"]
D_OPS = F(24)                          # 7w+10, w = sizes[2] = 2 (§1.4)

SPOT_N = 200                           # the declared G1/G2 spot sample

# sha256 pins at load time (the 13a6f9b amendment idiom):
PIN_KV_PROBE = ("7f0024026478a7f50be159439f39bdab2c01b887df66eeedab"
                 "17f0827221a320")
PIN_RUN_FC1 = ("a1e7fffbc4d15c6336070dca001c7d9f9bb11b7c2661938ee23"
               "bcd204c8152be")
PIN_REPS = ("25b56075435dc402a3c11448dcf3c4c090c8a1c63671a17737c39f"
            "90cb0ff15a")
PIN_CELLCENSUS = ("18f7c247da783ab36d2b6585f7333d8b724bd5a114314e5e8"
                  "4c8ea20a5973e91")


def sha256_pin(path, pins):
    h = hashlib.sha256(open(path, "rb").read()).hexdigest()
    if h not in pins:
        raise SystemExit("SHA256 PIN MISMATCH for %s: %s" % (path, h))
    return h


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(mod)
    except SystemExit:
        pass
    return mod


def netname(k):
    return "rand%02d" % k


def fstr(x):
    """Exact Fraction → canonical string for JSON."""
    return str(F(x))


def mean_exact(perq_list):
    """λ115/λ135 exact mean from per-query (mul, add, cmp) triples."""
    tot = sum(F(m + a + c) for (m, a, c) in perq_list)
    return tot / F(len(perq_list))


# -----------------------------------------------------------------------


def load_columns():
    """The frozen columns (read-only; pinned to file+field per §2/§3)."""
    with open(os.path.join(L126, "results-l126.json")) as fh:
        l126 = json.load(fh)["legs"]["lcg"]
    with open(os.path.join(L115, "results-pointloc.json")) as fh:
        l115 = json.load(fh)
    with open(os.path.join(L135, "results-l135.json")) as fh:
        l135 = json.load(fh)["results"]
    with open(os.path.join(L145, "results-l145.json")) as fh:
        l145 = json.load(fh)["results"]
    cols = {}
    for k in PRIMARY:
        n = netname(k)
        cols[n] = {
            "ops_sc1": F(l126[n]["ops_sc1"]),
            "supp": l126[n]["supp"],
            "n_walls_l126": l126[n]["n_walls"],
            "ops_sc1_split_ok": (l126[n]["ops_sc1"] ==
                                 l126[n]["ops_sc1_mul"] +
                                 l126[n]["ops_sc1_add"] +
                                 l126[n]["ops_sc1_cmp"]),
            "ops_d_l126": F(l126[n]["ops_d"]),
            "mean_L": mean_exact(l115[n]["perq_ops"]["L"]),
            "mean_R": mean_exact(l115[n]["perq_ops"]["R"]),
            "mean_D": mean_exact(l115[n]["perq_ops"]["D"]),
            "mean_S_l115": mean_exact(l115[n]["perq_ops"]["S"]),
            "mean_L_display": l115[n]["mean_L"],
            "mean_R_display": l115[n]["mean_R"],
            "mean_D_display": l115[n]["mean_D"],
            "n_cells_l115": l115[n]["n_cells"],
            "derive_ops_total": F(l135[n]["derive_ops_total"]),
            "mean_S_derived": F(l135[n]["mean_S_derived"]),
            "Qstar_derived": F(l135[n]["Qstar_derived"]),
            "derived_cells": l135[n]["derived_cells"],
            "perq_ops_S_l135": l135[n]["perq_ops_S"],
            "derive_phases_total": F(l135[n]["derive_ops"]["total"]),
            "derive_phase_sums": l135[n]["derive_ops"]["phases_total"],
            "global_once": F(l145[n]["global_once_ops"]["total"]),
            "slab_costs": [F(s["total_ops"]) for s in l145[n]["slab_costs"]],
            "sum_slab_compiles": F(l145[n]["sum_slab_compiles"]),
            "lazy_all_slabs_total": F(l145[n]["lazy_all_slabs_total"]),
            "qstar_lazy": {m: F(l145[n]["qstar_lazy"][m]) for m in MIXES},
            "ops_sc1_frozen_l145": F(l145[n]["ops_sc1_frozen"]),
            "qstar_p_frozen_l145": F(l145[n]["qstar_p_frozen"]),
            "mean_ops_p_frozen_l145": F(l145[n]["mean_ops_p_frozen"]),
            "L0_anchors": {"S": l145[n].get("L0_mean_S_exact"),
                           "R": l145[n].get("L0_mean_R_exact"),
                           "D": l145[n].get("L0_mean_D_exact")},
            "surface": {m: {str(Q): l145[n]["surface"][m][str(Q)]
                            for Q in QGRID} for m in MIXES},
            "c_geo_walls_l127": None,   # filled in the keys stage
        }
    return cols


def stage_f1(cols):
    """§6 F1a–F1e: every consumed column verified against its source."""
    f1 = {"F1a_lambda126": [], "F1b_lambda115": [], "F1c_lambda135": [],
          "F1d_lambda145": [], "F1e_crossjoins": []}
    anchor_nets = [netname(k) for k in (2, 3, 5, 6, 15)]  # λ145's L0 five
    for k in PRIMARY:
        n = netname(k)
        c = cols[n]
        # F1a: λ126 internal
        ok = (c["ops_sc1_split_ok"] and
              c["ops_d_l126"] == D_OPS and
              c["ops_d_l126"] == F(7 * 2 + 10))       # w = sizes[2] = 2
        f1["F1a_lambda126"].append(ok)
        # F1b: λ115 exact means (D == 24 exact; display cross-checks)
        ok = (c["mean_D"] == D_OPS and
              float(c["mean_L"]) == float(c["mean_L_display"]) and
              float(c["mean_R"]) == float(c["mean_R_display"]) and
              float(c["mean_D"]) == float(c["mean_D_display"]) and
              float(c["mean_S_l115"]) ==
              float(json.load(open(os.path.join(
                  L115, "results-pointloc.json")))[n]["mean_S"]))
        f1["F1b_lambda115"].append(ok)
        # F1c: λ135 internal (mean recomputed from perq_ops_S; Q*′ model;
        # phase sums)
        m_re = mean_exact(c["perq_ops_S_l135"])
        q_re = c["derive_ops_total"] / (D_OPS - c["mean_S_derived"])
        ph = c["derive_phase_sums"]
        ph_tot = (F(ph["mul"]) + F(ph["add"]) + F(ph["cmp"]) + F(ph["div"]))
        ok = (m_re == c["mean_S_derived"] and
              q_re == c["Qstar_derived"] and
              c["derive_ops_total"] == c["derive_phases_total"] and
              c["derive_phases_total"] == ph_tot)
        f1["F1c_lambda135"].append(ok)
        # F1d: λ145 internal (surface accounting + slab sums)
        ok = (c["sum_slab_compiles"] == sum(c["slab_costs"]) and
              c["lazy_all_slabs_total"] ==
              c["sum_slab_compiles"] + c["global_once"])
        surf_ok = True
        for m in MIXES:
            for Q in QGRID:
                s = c["surface"][m][str(Q)]
                comp = F(s["compile_ops"])
                qer = F(s["query_ops"])
                tot = F(s["total_ops"])
                pq = F(s["per_query"])
                vis = sum(F(c["slab_costs"][i]) for i in s["visited_slabs"])
                if not (comp + qer == tot and
                        comp == c["global_once"] + vis and
                        pq == tot / F(Q)):
                    surf_ok = False
        f1["F1d_lambda145"].append(ok and surf_ok)
        # F1e: cross-joins (λ145's frozen quotes vs λ126/λ135; L0 anchors)
        ok = (c["ops_sc1_frozen_l145"] == c["ops_sc1"] and
              c["qstar_p_frozen_l145"] == c["Qstar_derived"] and
              c["mean_ops_p_frozen_l145"] == c["mean_S_derived"])
        if n in anchor_nets:
            ok = ok and (F(c["L0_anchors"]["S"]) == c["mean_S_l115"] and
                         F(c["L0_anchors"]["R"]) == c["mean_R"] and
                         F(c["L0_anchors"]["D"]) == c["mean_D"])
        f1["F1e_crossjoins"].append(ok)
    f1_counts = {kk: (sum(vv), len(vv)) for kk, vv in f1.items()}
    f1_pass = all(c == t for (c, t) in f1_counts.values())
    return {"checks": f1, "counts": f1_counts, "pass": f1_pass}


def stage_costmodel(cols):
    """§3: the L1 closed-form per-regime totals per (net, Q), exact."""
    model = {}
    for k in PRIMARY:
        n = netname(k)
        c = cols[n]
        model[n] = {
            "form-eval": {"compile": F(0),
                          "per_query": c["ops_sc1"]},
            "compiled-S'": {"compile": c["derive_ops_total"],
                            "per_query": c["mean_S_derived"]},
            "D": {"compile": F(0), "per_query": D_OPS},
            "L": {"compile": F(0), "per_query": c["mean_L"]},
            "R": {"compile": F(0), "per_query": c["mean_R"]},
        }
    totals = {}
    for k in PRIMARY:
        n = netname(k)
        totals[n] = {r: {str(Q):
                         model[n][r]["compile"] + F(Q) * model[n][r]["per_query"]
                         for Q in QGRID}
                     for r in REGIMES_L1_PRIMARY}
    return {"model": model, "totals_L1": totals}


# -----------------------------------------------------------------------


def load_machinery():
    """The frozen κ_v machinery + the frozen loaders + λ127's frozen
    Engine-1 c_geo counter, all sha-pinned, loaded importlib-direct
    (the 13a6f9b amendment idiom — no reimplementation of any frozen
    counting semantics; λ127's own count_incremental/canon_lines/
    box_cons are THE c_geo definition, l.345/l.511/l.259)."""
    sha256_pin(os.path.join(L134, "kv_probe.py"), {PIN_KV_PROBE})
    sha256_pin(os.path.join(E028, "run_fc1.py"), {PIN_RUN_FC1})
    sha256_pin(os.path.join(ROOT, "experiments", "exp-018-exact-rep-efficiency",
                           "reps.py"), {PIN_REPS})
    sha256_pin(os.path.join(L127, "cellcensus.py"), {PIN_CELLCENSUS})
    kv = _load("kv_l134", os.path.join(L134, "kv_probe.py"))
    fc1 = _load("fc1_l150", os.path.join(E028, "run_fc1.py"))
    cc = _load("cc_l127", os.path.join(L127, "cellcensus.py"))
    return kv, fc1, cc


def params_of_net(net):
    """params_n (the census/κ_v parameter format [W1,b1,W2,b2,outw])
    from the loaded Net object (strings; kv_census coerces F() itself)."""
    W1, b1 = net.layers[0]
    W2, b2 = net.layers[1]
    out, _ = net.layers[2]
    return [[[str(x) for x in row] for row in W1],
            [str(x) for x in b1],
            [[str(x) for x in row] for row in W2],
            [str(x) for x in b2],
            [str(x) for x in out[0]]]


def c_geo_of_lines(raw_lines, cc):
    """c_geo by λ127's OWN frozen Engine 1 (count_incremental over
    canon_lines at box_cons(F(4))) — the pinned definition, verbatim."""
    lines, _skip = cc.canon_lines(raw_lines)
    return cc.count_incremental(lines, cc.box_cons(F(4)))


def stage_keys(cols):
    """The key columns (§4.2) + the G1–G4 provenance battery (§6)."""
    kv, fc1, cc = load_machinery()
    reps = fc1.reps

    # --- G1/G2: the 200-record census spot re-validation ----------------
    cells_cgeo = {}
    with open(os.path.join(L127, "census-records-cells.jsonl")) as fh:
        for l in fh:
            r = json.loads(l)
            cells_cgeo[r["par_key"]] = r["c_geo"]
    g1_ok = g1_na = 0
    g2_ok = g2_na = 0
    g1_bad = []
    g2_bad = []
    lines_scanned = 0
    with open(os.path.join(L105, "census-records.jsonl")) as fh:
        for l in fh:
            lines_scanned += 1
            rec = json.loads(l)
            # λ134's own clean-denominator filter (load_clean: status ok
            # ∧ ¬flagged — the 8,821); non-clean lines are recorded as
            # skipped, NEVER as passes (deviation from the skeleton's
            # "first 200 lines" pin: 4 of the first 200 lines are outside
            # the clean denominator; recorded here, never silent).
            if rec["status"] != "ok" or rec["stratum"]["flagged"]:
                continue
            if "census" not in rec:
                continue
            if g1_ok + len(g1_bad) + g1_na >= SPOT_N:
                break
            P = kv.parse_params(rec["params"])
            kvr = kv.kv_census(P)
            ref_nf = rec["census"]["n_functional"]
            if kvr["n_functional"] == ref_nf:
                g1_ok += 1
            else:
                g1_bad.append((rec["net"], kvr["n_functional"], ref_nf))
            ref_cg = cells_cgeo.get(rec["par_key"])
            if ref_cg is None:
                g2_na += 1
                continue
            walls = [w["line"] for w in rec["census"]["walls"]
                     if w["on_box"]]
            mine = c_geo_of_lines([(F(a), F(b), F(cc_)) for (a, b, cc_)
                                   in walls], cc)
            if mine == ref_cg:
                g2_ok += 1
            else:
                g2_bad.append((rec["net"], str(mine), ref_cg))

    # --- the primary key columns + G3/G4 ---------------------------------
    keys = {}
    g3_bad = []
    for kk in PRIMARY:
        n = netname(kk)
        net, _pars = fc1.random_net(kk)
        Pn = params_of_net(net)
        kvr = kv.kv_census(Pn)
        cg = c_geo_of_lines(list(kvr["walls"]), cc)
        # G3: the params handed to κ_v ARE the frozen-column nets
        W1 = [[F(x) for x in row] for row in Pn[0]]
        b1 = [F(x) for x in Pn[1]]
        W2 = [[F(x) for x in row] for row in Pn[2]]
        b2 = [F(x) for x in Pn[3]]
        outw = [F(x) for x in Pn[4]]
        P = (W1, b1, W2, b2, outw)
        for pt in ((F(4), F(4)), (F(4), F(-4)), (F(-4), F(4)),
                   (F(-4), F(-4)), (F(0), F(0))):
            if kv.f_eval(P, pt) != reps.net_eval(net, pt):
                g3_bad.append((n, str(pt)))
        assert kvr["n_functional"] <= kvr["n_walls_onbox"]
        assert cg >= 1
        keys[n] = {
            "supp": cols[n]["supp"],
            "n_functional": kvr["n_functional"],
            "c_geo": int(cg),
            "n_walls_onbox_kv": kvr["n_walls_onbox"],
            # secondary descriptive columns (never bar-eligible):
            "sec_n_cells_l115": cols[n]["n_cells_l115"],
            "sec_derived_cells_l135": cols[n]["derived_cells"],
            "sec_n_walls_l126": cols[n]["n_walls_l126"],
        }
    # the λ127 calibration c_geo_walls secondary (frozen file):
    with open(os.path.join(L127, "calibration.json")) as fh:
        cal = {r["net"]: r["c_geo_walls"] for r in json.load(fh)}
    for kk in PRIMARY:
        keys[netname(kk)]["sec_c_geo_walls_l127"] = cal[netname(kk)]

    battery = {
        "G1_kv_n_functional_spot": {
            "ok": g1_ok, "bad": g1_bad, "skipped_non_clean": lines_scanned,
            "required": "200/200 of the clean denominator"},
        "G2_cgeo_counter_spot": {"ok": g2_ok, "bad": g2_bad,
                                 "na": g2_na,
                                 "required": "all joinable rows exact"},
        "G3_primary_loading_fcheck": {"mismatches": g3_bad,
                                       "required": "0 (28 nets x 5 pts)"},
        "G4_sanity": True,
        "pass": (g1_ok >= SPOT_N and not g2_bad and not g3_bad),
    }
    return keys, battery


# -----------------------------------------------------------------------

def argmin_regimes(totals):
    """The exact argmin SET + the declared-order representative (§4.1)."""
    best = min(totals.values())
    winners = {r for r, t in totals.items() if t == best}
    rep = min(winners, key=REGIME_ORDER.index)
    return winners, rep


def key_structure_test(cells, keys, keydefs, slice_of):
    """§4.3: the oracle level-set rule per load slice, per candidate key.

    cells: list of dicts {id, net, slice, totals: {regime: Fraction}}
    keys: {net: {keyname: value}}
    keydefs: list of key names (singles + declared pairs as tuples)
    slice_of: cell -> the load-slice id (Q at L1 / (mix,Q) at L2-P / Q at
    L2-S); the rule may depend only on the slice + the key value.
    """
    results = {}
    for kd in keydefs:
        kname = "+".join(kd) if isinstance(kd, tuple) else kd

        def kval(net):
            if isinstance(kd, tuple):
                return tuple(keys[net][x] for x in kd)
            return keys[net][kd]

        matched = 0
        matched_strict = 0
        ties = 0
        impure_slices = []
        rules = {}
        # build the per-slice plurality rule over the measured winners
        for sl in sorted({slice_of(c) for c in cells}):
            groups = {}
            for c in (x for x in cells if slice_of(x) == sl):
                groups.setdefault(kval(c["net"]), []).append(c)
            rule = {}
            for lev, gcs in sorted(groups.items(), key=str):
                counts = {}
                for c in gcs:
                    counts[c["rep"]] = counts.get(c["rep"], 0) + 1
                top = max(counts.values())
                # plurality ties -> the declared regime order (§4.3)
                pick = min((r for r, v in counts.items() if v == top),
                           key=REGIME_ORDER.index)
                rule[lev] = pick
                pure = len(counts) == 1
                if not pure:
                    impure_slices.append(
                        {"slice": str(sl), "level": str(lev),
                         "counts": {r: v for r, v in
                                    sorted(counts.items(),
                                           key=lambda kv:
                                           REGIME_ORDER.index(kv[0]))},
                         "n_cells": len(gcs)})
            rules[str(sl)] = {str(lev): pick
                              for lev, pick in sorted(rule.items(),
                                                      key=str)}
        # apply the rule
        mismatched_cells = []
        for c in cells:
            pred = rules[str(slice_of(c))][str(kval(c["net"]))]
            if pred in c["winners"]:
                matched += 1
                if pred == c["rep"]:
                    matched_strict += 1
            else:
                mismatched_cells.append(
                    {"cell": c["id"], "predicted": pred,
                     "measured": sorted(c["winners"],
                                        key=REGIME_ORDER.index)})
            if len(c["winners"]) > 1:
                ties += 1
        n = len(cells)
        results[kname] = {
            "fraction_lenient": fstr(F(matched, n)),
            "fraction_strict": fstr(F(matched_strict, n)),
            "matched_lenient": matched,
            "matched_strict": matched_strict,
            "cells": n,
            "tie_cells": ties,
            "impure_level_sets": impure_slices,
            "realized_rule": rules,
            "mismatches": mismatched_cells,
        }
    return results


def stage_l1(cols, keys):
    """The L1 regime map (5-regime PRIMARY / 3-regime SECONDARY readings)
    + the key-structure test."""
    cm = stage_costmodel(cols)
    cells_p, cells_s = [], []
    for k in PRIMARY:
        n = netname(k)
        for Q in QGRID:
            tp = {r: cm["totals_L1"][n][r][str(Q)]
                  for r in REGIMES_L1_PRIMARY}
            w, rep = argmin_regimes(tp)
            cells_p.append({"id": "%s@Q=%d" % (n, Q), "net": n,
                            "slice": Q, "totals": tp,
                            "winners": w, "rep": rep})
            ts = {r: tp[r] for r in REGIMES_L1_SECONDARY}
            w2, rep2 = argmin_regimes(ts)
            cells_s.append({"id": "%s@Q=%d" % (n, Q), "net": n,
                            "slice": Q, "totals": ts,
                            "winners": w2, "rep": rep2})
    keydefs = ["supp", "n_functional", "c_geo",
               ("supp", "n_functional"), ("supp", "c_geo"),
               ("n_functional", "c_geo")]
    secdefs = ["sec_n_cells_l115", "sec_derived_cells_l135",
               "sec_c_geo_walls_l127", "sec_n_walls_l126"]
    test_p = key_structure_test(cells_p, keys, keydefs, lambda c: c["slice"])
    test_s = key_structure_test(cells_s, keys, keydefs, lambda c: c["slice"])
    test_sec = key_structure_test(cells_p, keys, secdefs,
                                  lambda c: c["slice"])
    return {
        "map_primary": {c["id"]: {"winners": sorted(c["winners"]),
                                  "rep": c["rep"],
                                  "totals": {r: fstr(v)
                                             for r, v in
                                             c["totals"].items()}}
                        for c in cells_p},
        "map_secondary": {c["id"]: {"winners": sorted(c["winners"]),
                                     "rep": c["rep"]}
                           for c in cells_s},
        "key_test_primary": test_p,
        "key_test_secondary_regimeset": test_s,
        "key_test_secondary_columns_descriptive": test_sec,
    }


def stage_l2(cols, keys):
    """L2: the map + LAZY-S (both readings per skeleton §1.1/§1.2)."""
    cm = stage_costmodel(cols)
    # PRIMARY: 6 regimes, cells (net, mixture, Q) — 336; LAZY total =
    # the frozen λ145 measured column (surface[mix][Q].total_ops).
    cells_p = []
    for k in PRIMARY:
        n = netname(k)
        for m in MIXES:
            for Q in QGRID:
                tot = {r: cm["totals_L1"][n][r][str(Q)]
                       for r in REGIMES_L1_PRIMARY}
                tot["LAZY-S"] = F(cols[n]["surface"][m][str(Q)]["total_ops"])
                w, rep = argmin_regimes(tot)
                cells_p.append({"id": "%s@%s@Q=%d" % (n, m, Q), "net": n,
                                "slice": (m, Q), "totals": tot,
                                "winners": w, "rep": rep})
    # SECONDARY: 4 regimes {form-eval, compiled-S', D, LAZY-S}, cells
    # (net, Q) — 112; LAZY read per cell as the mixture-MINIMUM total
    # (λ145's own ∃mixture WIN semantics; the measured envelope).
    cells_s = []
    for k in PRIMARY:
        n = netname(k)
        for Q in QGRID:
            lazy_min = min(F(cols[n]["surface"][m][str(Q)]["total_ops"])
                           for m in MIXES)
            argmin_mix = [m for m in MIXES
                          if F(cols[n]["surface"][m][str(Q)]["total_ops"])
                          == lazy_min]
            tot = {"form-eval": cm["totals_L1"][n]["form-eval"][str(Q)],
                   "compiled-S'": cm["totals_L1"][n]["compiled-S'"][str(Q)],
                   "D": cm["totals_L1"][n]["D"][str(Q)],
                   "LAZY-S": lazy_min}
            w, rep = argmin_regimes(tot)
            cells_s.append({"id": "%s@Q=%d" % (n, Q), "net": n,
                            "slice": Q, "totals": tot,
                            "winners": w, "rep": rep,
                            "lazy_argmin_mixtures": argmin_mix})
    keydefs = ["supp", "n_functional", "c_geo",
               ("supp", "n_functional"), ("supp", "c_geo"),
               ("n_functional", "c_geo")]
    test_p = key_structure_test(cells_p, keys, keydefs,
                                 lambda c: c["slice"])
    test_s = key_structure_test(cells_s, keys, keydefs,
                                lambda c: c["slice"])
    secdefs = ["sec_n_cells_l115", "sec_derived_cells_l135",
               "sec_c_geo_walls_l127", "sec_n_walls_l126"]
    test_sec = key_structure_test(cells_p, keys, secdefs,
                                  lambda c: c["slice"])
    return {
        "map_primary_6regime": {c["id"]: {"winners": sorted(c["winners"]),
                                          "rep": c["rep"]}
                                for c in cells_p},
        "map_secondary_4regime": {c["id"]: {"winners": sorted(c["winners"]),
                                             "rep": c["rep"],
                                             "lazy_argmin_mixtures":
                                                 c["lazy_argmin_mixtures"]}
                                   for c in cells_s},
        "key_test_primary_6regime": test_p,
        "key_test_secondary_4regime": test_s,
        "key_test_secondary_columns_descriptive": test_sec,
    }


def stage_bars(cols, keys, l1, l2):
    """§4.4: the two-way bar read against the VERBATIM bars + §5.2 the
    descriptive Q-crossover surface."""
    readings = {
        "L1_primary_5regime_112cells": l1["key_test_primary"],
        "L1_secondary_3regime_112cells": l1["key_test_secondary_regimeset"],
        "L2_primary_6regime_336cells": l2["key_test_primary_6regime"],
        "L2_secondary_4regime_112cells": l2["key_test_secondary_4regime"],
    }
    bar = {}
    for rd, test in readings.items():
        fracs = {k: F(v["fraction_lenient"]) for k, v in test.items()
                 if not k.startswith("sec_")}
        best = max(fracs.values())
        best_keys = sorted([k for k, v in fracs.items() if v == best])
        bar[rd] = {
            "fractions": {k: fstr(v) for k, v in fracs.items()},
            "best_fraction": fstr(best),
            "best_keys": best_keys,
            "BAR_KEY_DECIDES": best >= F(95, 100),
            "BAR_KEY_SCATTER": best < F(95, 100),
        }
    # The Q-crossover surface (§5.2, descriptive, no bar):
    surface = {}
    for k in PRIMARY:
        n = netname(k)
        c = cols[n]
        zc = {"form-eval": c["ops_sc1"], "D": D_OPS,
              "L": c["mean_L"], "R": c["mean_R"]}
        zmin = min(zc.values())
        zwin = sorted([r for r, v in zc.items() if v == zmin],
                      key=REGIME_ORDER.index)
        sp_vs_form = (c["derive_ops_total"] /
                      (c["ops_sc1"] - c["mean_S_derived"])
                      if c["ops_sc1"] > c["mean_S_derived"] else None)
        surface[n] = {
            "zero_compile_per_query": {r: fstr(v) for r, v in zc.items()},
            "zero_compile_argmin": zwin,
            "Qstar_derived_Sp_vs_D": fstr(c["Qstar_derived"]),
            "Qstar_derived_grid_pos":
                ("above_grid_top" if c["Qstar_derived"] > F(4096)
                 else "INSIDE_GRID"),
            "Qstar_Sp_vs_formeval": (fstr(sp_vs_form) if sp_vs_form
                                     is not None else "undefined"),
            "qstar_lazy_vs_mincomparator": {
                m: {"value": fstr(c["qstar_lazy"][m]),
                    "grid_pos": ("above_grid_top"
                                 if c["qstar_lazy"][m] > F(4096)
                                 else "INSIDE_GRID")}
                for m in MIXES},
        }
    return {"bar_read": bar, "q_crossover_surface": surface}


def main():
    t0 = time.process_time()
    t0 = time.process_time()
    stage = sys.argv[1] if len(sys.argv) > 1 else "f1"
    cols = load_columns()
    out = {"lane": "lambda150", "unit": 166, "stage": stage,
           "date": "2026-11-22 (late night)"}

    if stage == "f1":
        out["f1"] = stage_f1(cols)
        cm = stage_costmodel(cols)
        out["l1_model"] = {netname(k): {
            r: {"compile": fstr(v["compile"]),
                "per_query": fstr(v["per_query"])}
            for r, v in cm["model"][netname(k)].items()} for k in PRIMARY}
    elif stage == "keys":
        out["f1"] = stage_f1(cols)
        keys, battery = stage_keys(cols)
        out["keys"] = keys
        out["g_battery"] = battery
    elif stage == "l1":
        out["f1"] = stage_f1(cols)
        keys, battery = stage_keys(cols)
        out["keys"] = keys
        out["g_battery"] = battery
        out["l1"] = stage_l1(cols, keys)
    elif stage == "l2":
        out["f1"] = stage_f1(cols)
        keys, battery = stage_keys(cols)
        out["keys"] = keys
        out["g_battery"] = battery
        out["l1"] = stage_l1(cols, keys)
        out["l2"] = stage_l2(cols, keys)
    elif stage == "bars":
        out["f1"] = stage_f1(cols)
        keys, battery = stage_keys(cols)
        out["keys"] = keys
        out["g_battery"] = battery
        out["l1"] = stage_l1(cols, keys)
        out["l2"] = stage_l2(cols, keys)
        out["bars"] = stage_bars(cols, keys, out["l1"], out["l2"])
    else:
        raise SystemExit("stage not implemented yet: %s" % stage)

    out["cpu_seconds"] = time.process_time() - t0
    with open(os.path.join(HERE, "results-l150.json"), "w") as fh:
        json.dump(out, fh, indent=1, default=str)
    print(json.dumps({k: v for k, v in out.items()
                      if k != "l1_model"}, indent=1, default=str))


if __name__ == "__main__":
    main()
