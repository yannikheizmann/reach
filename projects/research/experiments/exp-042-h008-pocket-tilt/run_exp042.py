#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""run_exp042.py — the H008 pocket-tilt census (REGISTERED
2026-11-20, pre-run).

BINDING SPEC: knowledge/frontiers/FH/PREREGISTRATION-H008-EXP042.md
(frozen before any run, commit history the record). This script
implements that spec verbatim and registers nothing new.

Launch condition (CPU policy, from the prereg): serial-queue TAIL
only, AFTER the frozen post-queue order has drained. NOT launched
at registration time.

What it does (see the prereg for the frozen conventions):
  1. Replays exp-024's trained population (36 nets: 4 tasks x 3
     archs x 3 seeds, census.py's registered seed rule) and random
     control (9 nets, seed rule 7000+10*ai+si), with the drift
     gate <= 1/16 and attrition recording — census.py as library,
     its conventions are the spec.
  2. Per net: the frozen wall-jump census (box (-2,2)^2, sliver
     rule 1/64, side offset 1/(512*(|a|+|b|)), one exact midpoint
     sample per open subsegment via the pattern table; wall
     classes DEAD / CK-const / SHEAF; nonzero-run merging).
  3. Strata per the prereg: collapsed (W=0); structural-in-pocket
     (W>0, all walls CK-const); mixed; out-of-pocket (>=1 SHEAF).
     HONEST CONSERVATIVE NOTE (prereg-faithful): a W>0 all-DEAD
     net (functional walls exist in the rep but none is functional
     ON THE BOX) enters bar denominators as non-collapsed and is
     NOT in-pocket — it can only deflate BAR-1, never inflate it.
  4. Evaluates BAR-1/2/3 exactly as frozen; prints the per-net
     table, the aggregates, the falsifier checks, and writes
     results/exp042-results.json.
"""
import importlib.util
import io
import contextlib
import json
import os
import sys
import time
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
E024 = os.path.join(ROOT, "experiments", "exp-024-trained-net-scale-probe")

LO, HI = F(-2), F(2)          # the exp-024 box (frozen)
SLIVER = F(1, 64)             # subsegment length below this = breaker
SIDE_DEN = 512                # side offset = 1/(512*(|a|+|b|))


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


_buf = io.StringIO()
with contextlib.redirect_stdout(_buf):
    cen = _load("cen", os.path.join(E024, "census.py"))
R = cen.R


# ---- the frozen wall-jump census -------------------------------------

def seg_pts(w):
    a, b, c = w
    pts = []
    if b != 0:
        for x in (LO, HI):
            y = (-c - a * x) / b
            if LO <= y <= HI:
                pts.append((F(x), y))
    if a != 0:
        for y in (LO, HI):
            x = (-c - b * y) / a
            if LO <= x <= HI:
                pts.append((x, F(y)))
    out = []
    for p in pts:
        if not any(p == q for q in out):
            out.append(p)
    return out


def grad_at(rep, x):
    pi = 0
    for (a1, a2, c) in rep["region"]["walls"]:
        v = a1 * x[0] + a2 * x[1] + c
        pi = (pi << 1) | (1 if v >= 0 else 0)
    tbl = rep["region"]["table"]
    if pi not in tbl:
        return None
    ((t0, t1), tb) = rep["region"]["terms"][tbl[pi]]
    return (t0, t1)


def wall_census(rep):
    """Frozen conventions. Returns (per_wall, n_subsegs, n_nz_segs,
    n_nz_runs): per_wall = list of dicts with class + data."""
    walls = rep["region"]["walls"]
    per_wall = []
    tot_segs = tot_nz = tot_runs = 0
    for w in walls:
        pts2 = seg_pts(w)
        rec = {"line": [str(c) for c in w], "class": None,
               "n_segs": 0, "n_sampled": 0, "n_nz": 0,
               "n_nz_runs": 0, "jump": None}
        if len(pts2) < 2:
            rec["class"] = "NO-SEG"
            per_wall.append(rec)
            continue
        (a, b, c) = w
        p, q = pts2[0], pts2[1]
        cuts = []
        for w2 in walls:
            if w2 == w:
                continue
            (a2, b2, c2) = w2
            det = a * b2 - a2 * b
            if det == 0:
                continue
            ix = (b * c2 - c * b2) / det
            iy = (c * a2 - a * c2) / det
            dx = q[0] - p[0]
            dy = q[1] - p[1]
            if dx != 0:
                t = (ix - p[0]) / dx
            elif dy != 0:
                t = (iy - p[1]) / dy
            else:
                continue
            if 0 < t < 1:
                cuts.append(t)
        cuts.sort()
        segs = []
        prev = F(0)
        for tc in cuts + [F(1)]:
            if tc > prev:
                segs.append((prev, tc))
            prev = tc
        rec["n_segs"] = len(segs)
        tot_segs += len(segs)
        s_abs = abs(a) + abs(b)
        s_off = F(1, SIDE_DEN * s_abs) if s_abs != 0 else F(1, SIDE_DEN)
        consts = []          # ordered per-subsegment samples; None=break
        for (ta, tb2) in segs:
            if tb2 - ta < SLIVER:
                consts.append(None)
                continue
            tm = (ta + tb2) / 2
            mx = p[0] + (q[0] - p[0]) * tm
            my = p[1] + (q[1] - p[1]) * tm
            x1 = (mx + s_off * a, my + s_off * b)
            x2 = (mx - s_off * a, my - s_off * b)
            if not (LO < x1[0] < HI and LO < x1[1] < HI
                    and LO < x2[0] < HI and LO < x2[1] < HI):
                consts.append(None)
                continue
            g1 = grad_at(rep, x1)
            g2 = grad_at(rep, x2)
            if g1 is None or g2 is None:
                consts.append(None)
                continue
            consts.append((g1[0] - g2[0], g1[1] - g2[1]))
        vals = [cv for cv in consts if cv is not None]
        rec["n_sampled"] = len(vals)
        nz_vals = [v for v in vals if v != (F(0), F(0))]
        rec["n_nz"] = len(nz_vals)
        tot_nz += len(nz_vals)
        # runs: merge consecutive equal constants across non-breaks
        runs_nz = 0
        prev_v = object()
        for cv in consts:
            if cv is None or cv != prev_v:
                if cv is not None and cv != (F(0), F(0)):
                    runs_nz += 1
                prev_v = cv
        rec["n_nz_runs"] = runs_nz
        tot_runs += runs_nz
        if len(vals) == 0:
            rec["class"] = "NO-SAMPLE"
        elif len(nz_vals) == 0:
            rec["class"] = "DEAD"
        elif all(v == vals[0] for v in vals):
            rec["class"] = "CK-const"
            rec["jump"] = [str(x) for x in vals[0]]
        else:
            rec["class"] = "SHEAF"
        per_wall.append(rec)
    return per_wall, tot_segs, tot_nz, tot_runs


def net_stratum(per_wall):
    classes = [r["class"] for r in per_wall]
    if any(c == "SHEAF" for c in classes):
        return "out-of-pocket"
    if all(c == "CK-const" for c in classes) and classes:
        return "structural-in-pocket"
    if all(c in ("DEAD", "NO-SEG", "NO-SAMPLE") for c in classes):
        return "functional-affine"     # W>0 but nothing fires on-box
    return "mixed"


# ---- population replay (census.py conventions verbatim) ---------------

def census_record(tag, net, extra):
    rep = R.build(net)
    cen.fix_output_bias(net, rep)
    per_wall, n_segs, n_nz, n_runs = wall_census(rep)
    W = len(per_wall)
    ck = sum(1 for r in per_wall if r["class"] == "CK-const")
    rec = dict(extra)
    rec.update({"W": W, "P": rep["region"]["pieces"],
                "ck_walls": ck,
                "ck_frac": (ck / W) if W else None,
                "n_subsegs": n_segs, "n_nz_segs": n_nz,
                "n_nz_runs": n_runs,
                "walls": per_wall,
                "stratum": "collapsed" if W == 0 else net_stratum(
                    per_wall)})
    return rec


def main():
    t_all = time.time()
    results = {"trained": {}, "random": {}, "attrition": [],
               "bars": {}, "meta": {}}

    # trained population
    for ti, task in enumerate(cen.TASKS):
        X, y = cen.make_task(task, 300, cen.TASK_SEED[task])
        for ai, sizes in enumerate(cen.ARCHS):
            for si in range(3):
                tag = "%s-a%d-s%d" % (task, ai, si)
                seed = 1000 + 100 * ti + 10 * ai + si
                Ws, bs = cen.train_mlp(sizes, X, y, seed)
                net = cen.rationalized_net(sizes, Ws, bs)
                drift = cen.max_drift(net, Ws, bs)
                if drift > 1.0 / 16.0:
                    results["attrition"].append({"tag": tag,
                                                 "drift": float(drift)})
                    print("ATTRIT %s drift=%.6f" % (tag, drift))
                    continue
                rec = census_record(tag, net, {
                    "task": task, "arch": "a%d" % ai, "seed": seed,
                    "final_mse": float(
                        ((cen.f_float(Ws, bs, X).ravel() - y) ** 2)
                         .mean()),
                    "drift_f": float(drift)})
                results["trained"][tag] = rec
                print("ok %-12s W=%2d P=%2d ck=%2d nzruns=%2d "
                      "stratum=%s mse=%.4g" %
                      (tag, rec["W"], rec["P"], rec["ck_walls"],
                       rec["n_nz_runs"], rec["stratum"],
                       rec["final_mse"]))

    # random control
    for ai, sizes in enumerate(cen.ARCHS):
        for si in range(3):
            tag = "rnd-a%d-s%d" % (ai, si)
            seed = 7000 + 10 * ai + si
            net = cen.random_net(sizes, seed)
            rec = census_record(tag, net, {
                "task": "rnd", "arch": "a%d" % ai, "seed": seed,
                "final_mse": None, "drift_f": 0.0})
            results["random"][tag] = rec
            print("ok %-12s W=%2d P=%2d ck=%2d nzruns=%2d "
                  "stratum=%s" %
                  (tag, rec["W"], rec["P"], rec["ck_walls"],
                   rec["n_nz_runs"], rec["stratum"]))

    # ---- BAR evaluation (frozen definitions) -----------------------
    def sip_fraction(pool):
        nc = [r for r in pool if r["W"] > 0]        # non-collapsed
        if not nc:
            return None
        return sum(1 for r in nc
                   if r["stratum"] == "structural-in-pocket") / len(nc)

    tr = list(results["trained"].values())
    rn = list(results["random"].values())
    t13_nc = [r for r in tr if r["task"] in ("pwl3", "fold")
              and r["W"] > 0]
    t13_sip = [r for r in t13_nc
               if r["stratum"] == "structural-in-pocket"]
    t4_nc = [r for r in tr if r["task"] == "bump" and r["W"] > 0]
    t4_sip = [r for r in t4_nc
              if r["stratum"] == "structural-in-pocket"]
    frac13 = (len(t13_sip) / len(t13_nc)) if t13_nc else None
    frac4 = (len(t4_sip) / len(t4_nc)) if t4_nc else None
    frac_ctl = sip_fraction(rn)
    ctl_walls = sum(r["W"] for r in rn)
    ctl_ck = sum(r["ck_walls"] for r in rn)
    ctl_ck_frac = (ctl_ck / ctl_walls) if ctl_walls else None

    bars = {
        "n_t13_noncollapsed": len(t13_nc),
        "n_t13_structural_in_pocket": len(t13_sip),
        "frac_t13_sip": frac13,
        "n_t4_noncollapsed": len(t4_nc),
        "frac_t4_sip": frac4,
        "frac_control_sip": frac_ctl,
        "control_ck_wall_fraction": ctl_ck_frac,
        "BAR1": None, "BAR2": None, "BAR3": None,
    }
    bars["BAR1"] = bool(
        frac13 is not None and frac13 >= F(2, 3)
        and frac_ctl is not None and frac13 > frac_ctl)
    bars["BAR2"] = bool(frac13 is not None and frac4 is not None
                        and frac13 > frac4)
    bars["BAR3"] = bool(ctl_ck_frac is not None and ctl_ck_frac < F(1, 2))
    bars["VERDICT_pocket_pull_confirmed"] = bool(
        bars["BAR1"] and bars["BAR2"] and bars["BAR3"])

    # falsifiers (reported; interpretation per the prereg)
    bars["falsifier_A_no_tilt"] = bool(
        frac13 is not None and frac_ctl is not None
        and frac13 <= frac_ctl)
    bars["falsifier_B_training_generic"] = bool(
        frac13 is not None and frac4 is not None and frac13 == frac4
        and frac4 is not None and frac4 > 0)
    bars["falsifier_C_universe_artifact"] = not bars["BAR3"]

    # secondaries
    bars["collapsed_counts"] = {
        t: sum(1 for r in tr if r["task"] == t and r["W"] == 0)
        for t in cen.TASKS}
    bars["learned_subset_t13"] = {
        "threshold_mse": 0.1,
        "n": sum(1 for r in t13_nc if r["final_mse"] < 0.1),
        "n_sip": sum(1 for r in t13_nc if r["final_mse"] < 0.1
                     and r["stratum"] == "structural-in-pocket")}
    bars["xor4_descriptive"] = {
        "n_noncollapsed": sum(1 for r in tr if r["task"] == "xor4"
                              and r["W"] > 0),
        "n_sip": sum(1 for r in tr if r["task"] == "xor4"
                      and r["W"] > 0
                      and r["stratum"] == "structural-in-pocket"),
        "n_sheaf": sum(1 for r in tr if r["task"] == "xor4"
                       and r["stratum"] == "out-of-pocket")}
    results["bars"] = bars

    print()
    print("=" * 64)
    print("BAR-1 (pocket-pull):  frac_T1uT3_sip=%s  ctl=%s  -> %s" %
          (frac13, frac_ctl, bars["BAR1"]))
    print("BAR-2 (differentiation): frac_T4_sip=%s  -> %s" %
          (frac4, bars["BAR2"]))
    print("BAR-3 (baseline):  ctl CK-wall frac=%s  -> %s" %
          (ctl_ck_frac, bars["BAR3"]))
    print("VERDICT pocket-pull confirmed: %s" %
          bars["VERDICT_pocket_pull_confirmed"])
    print("falsifiers: A=%s B=%s C=%s" %
          (bars["falsifier_A_no_tilt"],
           bars["falsifier_B_training_generic"],
           bars["falsifier_C_universe_artifact"]))

    results["meta"] = {"elapsed_sec": round(time.time() - t_all, 1),
                       "prereg": "knowledge/frontiers/FH/"
                                 "PREREGISTRATION-H008-EXP042.md",
                       "conventions": "frozen in the prereg; "
                                      "census.py as library"}
    outdir = os.path.join(HERE, "results")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "exp042-results.json"), "w") as f:
        json.dump(results, f, indent=1, default=str)
    print("wrote results/exp042-results.json  (%.1fs)" %
          results["meta"]["elapsed_sec"])


if __name__ == "__main__":
    main()
