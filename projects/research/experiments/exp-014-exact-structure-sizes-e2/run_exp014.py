#!/usr/bin/env python3
"""Exp-014: E2 — exact structure sizes vs exponential maxima (the
Hanin–Rolnick consistency probe, the path/region law, and the
function-vs-computation decoupling). Predictions pre-registered in
README.md (incl. the pre-run erratum retiring the raw-t gluing
criterion in favor of the exact geometric-cell construction).

Cohorts: FIBER (exp-012's 187 w-family + exp-013's 408 nu-family
nets, all computing sigma(x2)), R7 (150 random nets, entries k/7),
R1 (150 random nets, entries in {-2..2}).

Per net: the Law (paths_s == cells_s * 2^{z_s} per full-dim parent),
the arrangement bound (cells_s <= 1 + k_lin + C(k_lin,2)), the
EXACT f-region count via geometric-cell gluing, naive vs FD counts.
Exact Fractions throughout, CPU-only."""

import importlib.util
import json
import os
import random
import time
from collections import Counter
from fractions import Fraction
from itertools import product

HERE = os.path.dirname(os.path.abspath(__file__))
EXP7 = os.path.normpath(os.path.join(HERE, "..", "exp-007-deep-frontier"))
EXP12 = os.path.normpath(os.path.join(HERE, "..", "exp-012-qdadd-phase-diagram"))
EXP13 = os.path.normpath(os.path.join(HERE, "..", "exp-013-nu-family-phase-diagram"))


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


e7 = _load("run_exp007", os.path.join(EXP7, "run_exp007.py"))
e12 = _load("run_exp012", os.path.join(EXP12, "run_exp012.py"))
e13 = _load("run_exp013", os.path.join(EXP13, "run_exp013.py"))

rp = e7.e4.rp
e2b = e7.e4.e2b
e4 = e7.e4
F = Fraction
deep_path_data = e7.deep_path_data


# ------------------------------------------------------ per-net analysis --

def analyze(net):
    """Exact per-net structure sizes + the Law + f_regions."""
    pd = deep_path_data(net)
    levels = pd["levels"]
    key1 = pd["key1"]
    n1, n2 = net.sizes[1], net.sizes[2]
    bcons = rp.box_constraints(net.sizes[0])
    W0, b0 = net.layers[0]
    sigma1 = ([list(r) for r in W0], list(b0))

    naive_states = [len(levels[i]["states"]) for i in range(3)]
    fd_patterns = sorted(s for s, dd in pd["dims1"].items() if dd == 2)
    fd = {k for k, v in pd["paths"].items()
          if v["dim"] == 2 and pd["dims1"][k[0]] == 2}

    per_parent = {}
    cells = []          # geometric cells: (s, combo, cons, term)
    anomalies = []
    for s in fd_patterns:
        k2 = levels[0]["trans"][(key1, s)]
        sig2 = levels[1]["sigmas"][k2]
        cons1 = e2b.unit_cons_from_state(sigma1, s) + bcons
        forms = [(tuple(r), bb) for r, bb in zip(sig2[0], sig2[1])]
        form_index = {}  # nonzero form -> distinct index
        distinct = []   # distinct nonzero forms, in first-appearance order
        row_distinct = []  # row i -> distinct index, or None for zero form
        for (r, bb) in forms:
            if r == (0, 0) and bb == 0:
                row_distinct.append(None)
                continue
            if (r, bb) not in form_index:
                form_index[(r, bb)] = len(distinct)
                distinct.append((r, bb))
            row_distinct.append(form_index[(r, bb)])
        k = len(distinct)
        k_lin = sum(1 for (r, bb) in distinct if r != (0, 0))
        z = sum(1 for x in row_distinct if x is None)
        red_sigma = ([list(r) for (r, bb) in distinct],
                     [bb for (r, bb) in distinct])
        n_cells = 0
        for combo in product((0, 1), repeat=k):
            cons = cons1 + e2b.unit_cons_from_state(red_sigma, combo)
            if e4.dim2d(cons) != 2:
                continue
            n_cells += 1
            # realizing FD path: combo sign per row, zero rows bit 0
            t_vec = tuple(0 if row_distinct[i] is None
                          else combo[row_distinct[i]] for i in range(n2))
            if (s, t_vec) not in fd:
                anomalies.append({"s": str(s), "combo": str(combo),
                                  "t": str(t_vec)})
                continue
            cells.append({"s": s, "combo": combo, "cons": cons,
                          "term": pd["paths"][(s, t_vec)]["term"]})
        bound = 1 + k_lin + (k_lin * (k_lin - 1)) // 2
        paths_s = sum(1 for (ss, t) in fd if ss == s)
        per_parent[s] = {
            "k": k, "k_lin": k_lin, "z": z, "cells": n_cells,
            "paths": paths_s, "bound": bound,
            "law_ok": paths_s == n_cells * (2 ** z),
            "bound_ok": n_cells <= bound,
        }

    # ---- exact f-region count: gluing over geometric cells ----
    n_cells_total = len(cells)
    uf = list(range(n_cells_total))

    def find(a):
        while uf[a] != a:
            uf[a] = uf[uf[a]]
            a = uf[a]
        return a

    n_edges = 0
    edge_dims = Counter()
    for a in range(n_cells_total):
        ca = cells[a]
        for b in range(a + 1, n_cells_total):
            cb = cells[b]
            if ca["term"] != cb["term"]:
                continue
            dd = e4.dim2d(ca["cons"] + cb["cons"])
            # dim==1: shared full-dim-1 boundary piece; dim==2: the
            # u_j==0 double-cover (coinciding cells, equal maps) —
            # both glue; dim 0/None: no edge.
            if dd == 1 or dd == 2:
                ra, rb = find(a), find(b)
                if ra != rb:
                    uf[ra] = rb
                n_edges += 1
                edge_dims[dd] += 1
    f_regions = len({find(a) for a in range(n_cells_total)})

    return {
        "naive_states": naive_states,
        "naive_paths": len(pd["paths"]),
        "fd_patterns": len(fd_patterns),
        "fd_paths": len(fd),
        "parents": {str(s): per_parent[s] for s in fd_patterns},
        "total_cells": n_cells_total,
        "glue_edges": n_edges,
        "glue_edge_dims": {str(k): v for k, v in sorted(edge_dims.items())},
        "f_regions": f_regions,
        "law_all_ok": all(pp["law_ok"] for pp in per_parent.values()),
        "bound_all_ok": all(pp["bound_ok"] for pp in per_parent.values()),
        "sandwich_ok": f_regions <= n_cells_total <= len(fd),
        "anomalies": anomalies,
    }


# ----------------------------------------------------------- summaries --

def summarize(recs):
    law_bad = [[i, s, pp] for i, r in enumerate(recs)
               for s, pp in r["parents"].items() if not pp["law_ok"]]
    bound_bad = [[i, s, pp] for i, r in enumerate(recs)
                 for s, pp in r["parents"].items() if not pp["bound_ok"]]
    parents_total = sum(len(r["parents"]) for r in recs)
    paths_counts = [r["fd_paths"] for r in recs]
    return {
        "nets": len(recs),
        "parents_total": parents_total,
        "law_violations": law_bad,
        "bound_violations": bound_bad,
        "sandwich_all_ok": all(r["sandwich_ok"] for r in recs),
        "anomaly_nets": sum(1 for r in recs if r["anomalies"]),
        "zpos_parents": sum(1 for r in recs
                             for pp in r["parents"].values() if pp["z"] > 0),
        "fd_patterns_hist": {str(k): v for k, v in sorted(
            Counter(r["fd_patterns"] for r in recs).items())},
        "fd_paths_hist": {str(k): v for k, v in sorted(
            Counter(paths_counts).items())},
        "f_regions_hist": {str(k): v for k, v in sorted(
            Counter(r["f_regions"] for r in recs).items())},
        "cells_per_parent_hist": {str(k): v for k, v in sorted(
            Counter(pp["cells"] for r in recs
                    for pp in r["parents"].values()).items())},
        "z_per_parent_hist": {str(k): v for k, v in sorted(
            Counter(pp["z"] for r in recs
                    for pp in r["parents"].values()).items())},
        "fd_paths_min_max": [min(paths_counts), max(paths_counts)],
        "f_regions_min_max": [min(r["f_regions"] for r in recs),
                              max(r["f_regions"] for r in recs)],
        "fd_paths_mean": float(Fraction(sum(paths_counts), len(paths_counts))),
        "fd_paths_over_32_mean": float(
            Fraction(sum(paths_counts), 32 * len(paths_counts))),
        "fd_paths_over_32_max": float(Fraction(max(paths_counts), 32)),
        "naive_paths_mean": float(Fraction(
            sum(r["naive_paths"] for r in recs), len(recs))),
        "naive_states_mean": [float(Fraction(
            sum(r["naive_states"][i] for r in recs), len(recs)))
            for i in range(3)],
        "naive_paths_ge_fd_all": all(r["naive_paths"] >= r["fd_paths"]
                                     for r in recs),
    }


# ------------------------------------------------------------- cohorts --

def fiber_cohort():
    nets, labels = [], []
    for w in e12.WS:
        for d in e12.DS:
            nets.append(e12.net_wdelta(w, d))
            labels.append(e12.cell_of(w, d))
    for w in e13.WS:
        for d in e13.DS:
            for nu in e13.NUS:
                nets.append(e13.net_wnu(w, d, nu))
                labels.append(e13.cell_of(w, d, nu))
    return nets, labels


def random_cohort(values, n, seed):
    rng = random.Random(seed)
    nets = []
    for _ in range(n):
        def draw():
            return values[rng.randrange(len(values))]
        nets.append(rp.Net([2, 2, 3, 1], [
            ([[draw(), draw()], [draw(), draw()]], [draw(), draw()]),
            ([[draw(), draw()], [draw(), draw()], [draw(), draw()]],
             [draw(), draw(), draw()]),
            ([[draw(), draw(), draw()]], [draw()]),
        ]))
    return nets


def main():
    t0 = time.time()
    results = {}

    # ---- FIBER (P-3 validation + decoupling) ----
    print("FIBER cohort (595 nets)...", flush=True)
    tf = time.time()
    nets_f, labels_f = fiber_cohort()
    recs_f = [analyze(net) for net in nets_f]
    by_class = {}
    for lab, r in zip(labels_f, recs_f):
        decomp = tuple(sorted(
            (s, pp["cells"], pp["z"], pp["paths"])
            for s, pp in r["parents"].items()))
        by_class.setdefault(lab, Counter())[decomp] += 1
    not2 = [{"i": i, "label": labels_f[i], "f_regions": recs_f[i]["f_regions"],
             "fd_paths": recs_f[i]["fd_paths"]}
            for i in range(len(recs_f)) if recs_f[i]["f_regions"] != 2]
    results["fiber"] = {
        "summary": summarize(recs_f),
        "seconds": round(time.time() - tf, 1),
        "f_regions_equal_2": sum(1 for r in recs_f if r["f_regions"] == 2),
        "f_regions_not_2": not2,
        "paths_span": [min(r["fd_paths"] for r in recs_f),
                       max(r["fd_paths"] for r in recs_f)],
        "class_decompositions": {
            lab: {str(list(k)): v for k, v in cnt.items()}
            for lab, cnt in sorted(by_class.items())},
        "class_decomp_uniform": {lab: len(cnt) == 1
                                 for lab, cnt in sorted(by_class.items())},
    }
    print("  f_regions==2: %d/595; paths span %s; %.1fs"
          % (results["fiber"]["f_regions_equal_2"],
             results["fiber"]["paths_span"], results["fiber"]["seconds"]),
          flush=True)

    # ---- R7 (generic-ish) ----
    print("R7 cohort (150 nets, entries k/7)...", flush=True)
    t7 = time.time()
    v7 = [F(k, 7) for k in range(-7, 8)]
    recs7 = [analyze(net) for net in random_cohort(v7, 150, 1407)]
    results["R7"] = {"summary": summarize(recs7),
                     "seconds": round(time.time() - t7, 1)}
    print("  done %.1fs" % results["R7"]["seconds"], flush=True)

    # ---- R1 (degenerate-prone) ----
    print("R1 cohort (150 nets, entries {-2..2})...", flush=True)
    t1 = time.time()
    v1 = [F(v) for v in (-2, -1, 0, 1, 2)]
    recs1 = [analyze(net) for net in random_cohort(v1, 150, 1401)]
    results["R1"] = {"summary": summarize(recs1),
                     "seconds": round(time.time() - t1, 1)}
    print("  done %.1fs" % results["R1"]["seconds"], flush=True)

    # ---- compact per-net records (exact ints) ----
    results["records"] = {
        "fiber": [{"label": labels_f[i], **{
            k: r[k] for k in ("fd_paths", "total_cells", "f_regions")}}
            for i, r in enumerate(recs_f)],
        "R7": recs7,
        "R1": recs1,
    }

    # ---- digest ----
    digest = {}
    for name in ("fiber", "R7", "R1"):
        s = results[name]["summary"]
        digest[name] = {
            "law_bad": len(s["law_violations"]),
            "bound_bad": len(s["bound_violations"]),
            "sandwich_all_ok": s["sandwich_all_ok"],
            "anomaly_nets": s["anomaly_nets"],
            "zpos_parents": s["zpos_parents"],
            "parents_total": s["parents_total"],
            "fd_paths_hist": s["fd_paths_hist"],
            "f_regions_hist": s["f_regions_hist"],
        }
    results["digest"] = digest

    outdir = os.path.join(HERE, "results")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "results.json"), "w") as f:
        json.dump({"env": {"arithmetic": "fractions.Fraction (exact)",
                           "cpu_only": True,
                           "total_seconds": round(time.time() - t0, 1)},
                   "results": results}, f, indent=1, default=str)
    print("\nDIGEST\n" + json.dumps(digest, indent=1, default=str))
    print("total %.1fs" % (time.time() - t0))


if __name__ == "__main__":
    main()
