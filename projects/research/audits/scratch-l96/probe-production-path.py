#!/usr/bin/env python3
"""λ96 probe: production-path cost + known answers on real witness nets
(mirrors the planned analyze_net_054 D-A flow; seconds-scale)."""
import io, contextlib, importlib.util, time, json
from fractions import Fraction as F

def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    with contextlib.redirect_stdout(io.StringIO()):
        spec.loader.exec_module(mod)
    return mod

cen = load("cen", "experiments/exp-024-trained-net-scale-probe/census.py")
e49 = load("e49", "experiments/exp-049-h016-separability-census/run_exp049.py")
R = cen.R
d24 = json.load(open("experiments/exp-024-trained-net-scale-probe/results/results-run3.json"))

def build_one(tag):
    if tag.startswith("rnd-"):
        ai = int(tag.split("-a")[1][0]); si = int(tag.split("-s")[1])
        sizes = cen.ARCHS[ai]
        return cen.random_net(sizes, 7000 + 10 * ai + si), sizes, None, None
    task = tag.split("-")[0]; ai = int(tag.split("-a")[1][0]); si = int(tag.split("-s")[1])
    ti = cen.TASKS.index(task); sizes = cen.ARCHS[ai]
    X, y = cen.make_task(task, 300, cen.TASK_SEED[task])
    Ws, bs = cen.train_mlp(sizes, X, y, 1000 + 100 * ti + 10 * ai + si)
    return cen.rationalized_net(sizes, Ws, bs), sizes, Ws, bs

def analyze_054_probe(name, net, frozen):
    t0 = time.time()
    cells, M = e49.net_cells(net)
    assert M == F(frozen["M_box"]), "M join"
    assert len(cells) == frozen["n_cells"], "n_cells join"
    t1 = time.time()
    arr_walls = e49.arrangement_walls(cells)
    U = e49.strip_cuts(arr_walls, M, 0)
    V = e49.strip_cuts(arr_walls, M, 1)
    fev = e49.FevalCache(net)
    f00 = fev(F(0), F(0))
    e49.corroboration_slices(U, V, fev)
    ref = e49.refine_certificate(cells, U, V, M, fev, f00)
    assert ref["area_total"] == (2 * M) ** 2, "coverage"
    t2 = time.time()
    separable = ref["witness"] is None
    lb_h = ref["hsup"] / 4
    lb_h_w = ref["hsup_w"] / 4
    nu_H = lb_h_w / 8
    beta_H = lb_h / (2 * M)
    kink_escape = not any(e49.wall_hits_open_W(w) for w in arr_walls)
    if kink_escape:
        assert lb_h_w == 0 and nu_H == 0
    out = {"separable": separable, "M": str(M), "nu_H": str(nu_H),
           "beta_H": str(beta_H), "kink_escape": kink_escape,
           "n_arr_walls": len(arr_walls),
           "hsup_B": str(ref["hsup"]), "hsup_W": str(ref["hsup_w"]),
           "t_cells": t1 - t0, "t_cert": t2 - t1}
    if separable:
        bpu, slu, icu = e49.build_factor(U, lambda x: fev(x, F(0)))
        bpv, slv, icv = e49.build_factor(V, lambda y: fev(F(0), y))
        out["u_bps"] = [str(b) for b in bpu]
        out["u_slopes"] = [str(s) for s in slu]
        out["v_bps"] = [str(b) for b in bpv]
        out["v_slopes"] = [str(s) for s in slv]
        out["u_interior_bps"] = len(bpu) - 2
        out["v_interior_bps"] = len(bpv) - 2
    else:
        out["witness"] = [str(x) for x in ref["witness"][0]], str(ref["witness"][1])
    # lazy build for separable (production D-A): bytes + LB_rect|W + W join
    if separable:
        t3 = time.time()
        rep = R.build(net)
        cen.fix_output_bias(net, rep)
        t4 = time.time()
        Wreg = len(rep["region"]["walls"])
        out["lazy_build_s"] = t4 - t3
        out["W_join"] = (Wreg == frozen["W"])
        out["bytes_region"] = rep["region"]["bytes"]
        # LB_rect|W via exp-049 path, must be 0
        px, py = e49.rect_family(list(rep["region"]["walls"]), M, U, V)
        lbrw, _ = e49.rect_lb(px, py, fev, in_w=True)
        out["LB_rect_W"] = str(lbrw)
        # probe-grid routing fidelity check (frozen 64x64, step 4/63)
        fails = R.grid_check(net, rep, F(-2), F(2), F(4, 63))
        out["grid_check_fails"] = len(fails)
    return out

for tag in ["bump-a0-s0", "fold-a1-s1", "pwl3-a0-s0", "rnd-a0-s0"]:
    net, sizes, Ws, bs = build_one(tag)
    t0 = time.time()
    rec = analyze_054_probe(tag, net, d24["trained"][tag] if tag in d24["trained"] else d24["random"][tag])
    print(tag, json.dumps(rec, indent=1)[:600], "total %.2fs" % (time.time() - t0))
    print("---")
