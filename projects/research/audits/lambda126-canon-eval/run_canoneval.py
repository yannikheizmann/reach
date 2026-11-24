#!/usr/bin/env python3
"""λ126 (unit 142) — CANON-EVAL, Phase C: the runner.

Modes (the frozen skeleton §4/§5 verification plan, executed):
  l1          the LCG leg: the 28 frozen exp-038 primaries —
              fc1.random_net(k) (fresh per-call LCG; the SINGLE-CALL
              rule is structurally moot for this builder, per the
              frozen skeleton §2), reps.build(net) verbatim, the
              copied λ112 SC1 builder (V2a runs: n_walls <= 7), the
              frozen λ112-coeffs string-exact regression gate 28/28,
              Q(net) per the copied λ115 convention, ops_SC1 (E1 +
              E2 dual counters), ops_D (copied eval_D + E2 dual; ==
              the frozen λ115 D column and == 7w+10), G1 + F2 per net;
              the declared red/green subsample (first 3 cohort-order
              nets with >= 1 zero hinge) runs in-pass.
  l2          the trained leg: the 36 frozen exp-024 trained nets
              (the bars' denominator) — rebuild via the copied
              census.py pipeline (TRAIN-SEED rule 1000+100ti+10ai+si),
              the drift gate (exact Fraction match vs the frozen
              run-3 column), walls via the copied pre-table path
              (REGRESSION: W and P == the frozen run-3 columns
              36/36), the SC1 build (V2a conditional n_walls <= 10,
              per-net V2A-SKIPPED record above), queries/op-counts/G1
              as in l1; ops_D regression vs the frozen ops_net column
              (31/33/42); dead_units reported from the frozen column
              as mechanism context; the 300 CPU-s per-net soft cap
              (TIME-CAPPED-EXCLUDED honest attrition); F1 solve
              failures recorded per net (scope shrinks, reported);
              the declared red/green subsample (first 3 cohort-order
              nets with >= 1 zero hinge) runs in-pass.
  random9      the context-only exp-024 random-9 leg (NOT
              bar-gating; skeleton §5: run ONLY if the running CPU
              total stays under budget after the 36 — the caller
              decides; --skip marks all 9 BUDGET-EXCLUDED honestly).
  determinism  re-run the declared bounded subsample (first 5 LCG +
              first 5 trained nets, cohort order) in THIS fresh
              process; write det-results.json.
  detcompare  byte-match the per-net records (all fields; t_* timing
              fields excepted) between results-l126.json and
              det-results.json.
  all         l1 + l2 in one process (results + redgreen land in one
              results-l126.json).

Kill discipline (frozen): ANY G1 value mismatch (F3) or dual-counter
disagreement (F2) kills the run — results are written with the kill
flag and NO bar verdict lands. Machinery-regression failures
(frozen-column checks) are recorded and suppress the verdict (no bar
lands). F1 solve failures shrink the trained scope per net, reported.

CPU accounting: time.process_time() per leg + total, reported
honestly. All writes stay inside this directory. probe_l92.py and
l78-fg-p1-verify2.py are never imported; no import path reaches
them.
"""

import argparse
import json
import os
import statistics
import sys
import time
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
FROZEN_L112 = os.path.join(
    ROOT, "audits", "lambda112-bytes-sc1-census", "results-l112.json")
FROZEN_L115 = os.path.join(
    ROOT, "audits", "lambda115-point-location", "results-pointloc.json")
FROZEN_E024 = os.path.join(
    ROOT, "experiments", "exp-024-trained-net-scale-probe", "results",
    "results-run3.json")

import sc1_machinery as sm
import ops_model as om
import walls_path as wp
import trained_pipeline as tp
import engine1
import engine2

net_eval = sm.reps.net_eval

CAP_CPU_S = 300            # the per-net soft cap (skeleton §5)
N_RG_PER_LEG = 3           # the declared red/green subsample size
DET_LCG = 5                # determinism subsample (declared)
DET_TR = 5

ZERO = F(0)


# ------------------------------------------------------------------ helpers

def trained_tags():
    """The exp-024 trained cohort in the census.py canonical order
    (tasks outer, archs, seeds — the run-3 trained-record order)."""
    tags = []
    for ti, task in enumerate(tp.TASKS):
        for ai, sizes in enumerate(tp.ARCHS):
            for si in range(3):
                tags.append((f"{task}-a{ai}-s{si}", ti, task, ai, si))
    return tags


def random9_tags():
    tags = []
    for ai, sizes in enumerate(tp.ARCHS):
        for si in range(3):
            tags.append((f"rnd-a{ai}-s{si}", ai, si))
    return tags


def ops_D_pass(net, Q, ops_d_expected):
    """ops_D per net: the copied λ115 site-counter eval_D as primary,
    E2's independently-written e2_eval_D as dual. Per query: counts
    must agree exactly (F2), values must agree, values must equal the
    machinery forward pass, and the per-query total must be constant
    and equal ops_d_expected (7w+10 / the frozen ops_net column).
    Returns (ops_d, n_f2, n_value_mismatch, n_expected_mismatch)."""
    n_f2 = 0
    n_vm = 0
    n_em = 0
    tots = set()
    for (x1, x2) in Q:
        om.ops_reset()
        dv = om.eval_D(net.layers, x1, x2, ZERO)
        s = om.ops_snap()
        engine2.RF.reset()
        ev = engine2.e2_eval_D(net.layers, x1, x2)
        c = engine2.RF.snap()
        if s != (c["mul"], c["add"], c["cmp"]) or c["div"] != 0 \
                or dv != ev:
            n_f2 += 1
        if dv != net_eval(net, (x1, x2)):
            n_vm += 1
        tots.add(sum(s))
        if sum(s) != ops_d_expected:
            n_em += 1
    if len(tots) != 1:
        n_f2 += 1
    return tots.pop() if len(tots) == 1 else None, n_f2, n_vm, n_em


def classify(ops_sc1, ops_d):
    if ops_sc1 > ops_d:
        return ">"
    if ops_sc1 < ops_d:
        return "<"
    return "=="


def measure_net(nid, net, rep, rec_build):
    """Common post-build measurement: queries, E1/E2 op counts, G1
    kill-bar, F2, ops_D dual, classification. Returns the per-net
    record (JSON-safe) plus (form, Q) for the red/green in-pass step."""
    t0 = time.time()
    form = rec_build["form"]
    M = form["M"]
    e1 = engine1.count_ops_sc1(form)
    sens = engine1.sensitivity_column(form, e1)
    return {
        "net": nid,
        "n_walls": rec_build["n_walls"],
        "pieces": rec_build["pieces"],
        "M": rec_build["M"],
        "n_flats": rec_build["n_flats"],
        "delta": rec_build["delta"],
        "v2a": rec_build["v2a"],
        "kge4_any": rec_build["kge4_any"],
        "rescaled_any": rec_build["rescaled_any"],
        "strict_any_false": rec_build["strict_any_false"],
        "coeffs": rec_build["coeffs"],
        "flats_meta": rec_build["flats"],
        "supp_hinges": e1["supp_hinges"],
        "supp": e1["supp_hinges"] + rec_build["n_flats"],
        "live_gens": e1["live_gens"],
        "used_lines": e1["used_lines"],
        "zero_hinge_walls": [i for i, h in enumerate(form["hinges"])
                             if h == 0],
        "ops_sc1_mul": e1["mul"], "ops_sc1_add": e1["add"],
        "ops_sc1_cmp": e1["cmp"], "ops_sc1": e1["total"],
        "ops_sc1_sens": sens,
        "status": "ok",
        "g1_mismatches": None, "f2_sc1": None, "f2_d": None,
        "ops_d": None, "cmp_sc1_vs_d": None, "n_query": None,
        "q_counts": None,
    }


def finish_measurements(record, form, net, Q, qmeta, ops_d_expected,
                        w=None):
    """G1 (kill-bar) + F2 + ops_D on the full query set; fills the
    record in place. Returns (n_g1, n_f2_total) for the caller's kill
    logic."""
    e1 = {"mul": record["ops_sc1_mul"], "add": record["ops_sc1_add"],
          "cmp": record["ops_sc1_cmp"], "total": record["ops_sc1"]}
    n_g1, n_f2_sc1 = engine2.g1_sc1(form, net, Q, net_eval, e1)
    ops_d, n_f2_d, n_vm_d, n_em_d = ops_D_pass(net, Q, ops_d_expected)
    record["g1_mismatches"] = n_g1
    record["f2_sc1"] = n_f2_sc1
    record["f2_d"] = n_f2_d + n_vm_d + n_em_d
    record["ops_d"] = ops_d
    record["ops_d_expected"] = ops_d_expected
    record["cmp_sc1_vs_d"] = (classify(record["ops_sc1"], ops_d)
                             if ops_d is not None else None)
    record["n_query"] = len(Q)
    record["q_counts"] = qmeta
    return n_g1, n_f2_sc1 + n_f2_d + n_vm_d + n_em_d


# ------------------------------------------------------------------ legs

def run_l1(state, rg_state):
    """The LCG leg (skeleton §5 L1)."""
    frozen112 = {r["net"]: r
                 for r in json.load(open(FROZEN_L112))["records"]}
    frozen115 = json.load(open(FROZEN_L115))
    leg = {}
    reg_fail = []
    kill = None
    cpu0 = time.process_time()
    for k in sm.NETS:
        nid = "rand%02d" % k
        t0 = time.time()
        net, _ = sm.fc1.random_net(k)
        rep = sm.reps.build(net)
        rec_build, walls = sm.build_sc1_form(net, nid, rep)
        f = frozen112[nid]
        reg_coeffs = rec_build["coeffs"] == f["coeffs"]
        reg_meta = (rec_build["n_walls"] == f["n_walls"]
                    and rec_build["n_flats"] == f["n_flats"]
                    and rec_build["delta"] == f["delta"]
                    and rec_build["pieces"] == f["pieces"])
        if not reg_coeffs:
            reg_fail.append(f"{nid}:l112-coeffs")
        if not reg_meta:
            reg_fail.append(f"{nid}:l112-meta")
        cells, M = om.rederive_cells(net)
        assert len(cells) == rep["n_cells"], \
            f"{nid}: BG1 cell count mismatch"
        Q, qmeta = om.make_queries(cells, M)
        rec = measure_net(nid, net, rep, rec_build)
        ops_d_expected = 7 * net.sizes[2] + 10
        frozen_mean_d = F(frozen115[nid]["mean_D"])
        if frozen_mean_d != ops_d_expected:
            reg_fail.append(f"{nid}:frozen-l115-D-column")
        n_g1, n_f2 = finish_measurements(
            rec, rec_build["form"], net, Q, qmeta, ops_d_expected)
        rec["reg_l112_coeffs"] = reg_coeffs
        rec["reg_l112_meta"] = reg_meta
        rec["reg_ops_d_7w10"] = rec["ops_d"] == ops_d_expected
        rec["reg_ops_d_frozen"] = F(frozen115[nid]["mean_D"]) == rec["ops_d"]
        rec["dead_units"] = None
        rec["t_total_s"] = round(time.time() - t0, 3)
        leg[nid] = rec
        print(f"  {nid}: W={rec['n_walls']} flats={rec['n_flats']} "
              f"supp={rec['supp']} ops_SC1={rec['ops_sc1']} "
              f"ops_D={rec['ops_d']} {rec['cmp_sc1_vs_d']} "
              f"G1={n_g1} F2={n_f2} "
              f"reg={'ok' if (reg_coeffs and reg_meta and rec['reg_ops_d_7w10'] and rec['reg_ops_d_frozen']) else 'FAIL'}"
              f" [{rec['t_total_s']}s]", flush=True)
        if n_g1 > 0:
            kill = f"F3: {nid} G1 mismatch {n_g1}/{len(Q)}"
            break
        if n_f2 > 0:
            kill = f"F2: {nid} dual-counter disagreement {n_f2}"
            break
        if rg_state["lcg"] < N_RG_PER_LEG and rec["zero_hinge_walls"]:
            rg = engine2.redgreen_sc1(
                rec_build["form"], net, Q, net_eval,
                {"mul": rec["ops_sc1_mul"], "add": rec["ops_sc1_add"],
                 "cmp": rec["ops_sc1_cmp"], "total": rec["ops_sc1"]})
            rg["net"] = nid
            rg["leg"] = "lcg"
            rg_state["records"].append(rg)
            rg_state["lcg"] += 1
            print(f"    red/green {nid}: {rg['status']} "
                  f"(ops {rg['e1_total_orig']}->{rg['e1_total_pert']}, "
                  f"G1 mism {rg['g1_mismatches']})", flush=True)
    state["legs"]["lcg"] = leg
    state["reg_fail"].extend(reg_fail)
    state["cpu"]["l1_cpu_s"] = round(time.process_time() - cpu0, 1)
    if kill:
        state["kill"] = kill


def build_trained_net(ti, task, ai, si):
    """Rebuild one frozen exp-024 trained net via the copied
    registered pipeline (the TRAIN-SEED rule)."""
    sizes = tp.ARCHS[ai]
    X, y = tp.make_task(task, 300, tp.TASK_SEED[task])
    Ws, bs = tp.train_mlp(sizes, X, y, tp.train_seed(ti, ai, si))
    net = tp.rationalized_net(sizes, Ws, bs)
    return net, Ws, bs


def run_l2(state, rg_state, tags=None):
    """The trained leg (skeleton §5 L2): the 36 frozen exp-024 nets."""
    frozen024 = json.load(open(FROZEN_E024))
    ftr = frozen024["trained"]
    leg = {}
    reg_fail = []
    kill = None
    cpu0 = time.process_time()
    if tags is None:
        tags = trained_tags()
    for (tag, ti, task, ai, si) in tags:
        fr = ftr[tag]
        t0 = time.time()
        cpu0_net = time.process_time()
        net, Ws, bs = build_trained_net(ti, task, ai, si)
        drift = tp.max_drift(net, Ws, bs)
        drift_match = (F(drift) == F(fr["drift"]))
        if not drift_match:
            reg_fail.append(f"{tag}:drift")
        t_drift = time.process_time() - cpu0_net
        # the walls path + the SC1 build under the 300 CPU-s soft cap
        cpu1_net = time.process_time()
        try:
            wpd = wp.build_walls_path(net)
            W = len(wpd["walls"])
            P = wpd["pieces"]
            rep = {"M": wpd["M"],
                   "region": {"walls": wpd["walls"],
                               "pieces": wpd["pieces"]}}
            rec_build, walls = sm.build_sc1_form(net, tag, rep)
        except AssertionError as e:
            # F1: an SC1 solve failure on a trained net — scope
            # shrinks to solvable nets, reported honestly
            leg[tag] = {"net": tag, "status": f"F1-SOLVE-FAILURE: {e}",
                        "drift": str(F(drift)),
                        "drift_match": drift_match,
                        "W_frozen": fr["W"], "P_frozen": fr["P"],
                        "t_total_s": round(time.time() - t0, 3)}
            print(f"  {tag}: F1 SOLVE FAILURE: {e}", flush=True)
            continue
        cpu_build = time.process_time() - cpu1_net
        if (cpu_build + t_drift) > CAP_CPU_S:
            leg[tag] = {"net": tag,
                        "status": "TIME-CAPPED-EXCLUDED",
                        "drift": str(F(drift)),
                        "drift_match": drift_match,
                        "W_frozen": fr["W"], "P_frozen": fr["P"],
                        "W_measured": W, "P_measured": P,
                        "cpu_build_s": round(cpu_build, 1),
                        "t_total_s": round(time.time() - t0, 3)}
            print(f"  {tag}: TIME-CAPPED-EXCLUDED "
                  f"({cpu_build:.0f} CPU-s > {CAP_CPU_S})", flush=True)
            continue
        reg_wp = (W == fr["W"] and P == fr["P"])
        if not reg_wp:
            reg_fail.append(f"{tag}:W/P-frozen-columns")
        n_cells_ok = wpd["n_cells"] == fr["n_cells"]
        if not n_cells_ok:
            reg_fail.append(f"{tag}:n_cells")
        Q, qmeta = om.make_queries(wpd["cells"], wpd["M"])
        rec = measure_net(tag, net, rep, rec_build)
        rec["sizes"] = list(net.sizes)
        ops_d_expected = fr["ops_net"]
        n_g1, n_f2 = finish_measurements(
            rec, rec_build["form"], net, Q, qmeta, ops_d_expected)
        rec["reg_wp_frozen"] = reg_wp
        rec["reg_n_cells"] = n_cells_ok
        rec["reg_ops_d_frozen"] = rec["ops_d"] == ops_d_expected
        rec["drift"] = str(F(drift))
        rec["drift_frozen"] = fr["drift"]
        rec["drift_match"] = drift_match
        rec["W_frozen"] = fr["W"]
        rec["P_frozen"] = fr["P"]
        rec["dead_units"] = fr["dead_units"]
        rec["n_dead_units"] = len(fr["dead_units"])
        rec["train_seed"] = tp.train_seed(ti, ai, si)
        rec["cpu_build_s"] = round(cpu_build, 1)
        rec["t_total_s"] = round(time.time() - t0, 3)
        leg[tag] = rec
        print(f"  {tag}: W={W} P={P} flats={rec['n_flats']} "
              f"supp={rec['supp']} dead={rec['n_dead_units']} "
              f"ops_SC1={rec['ops_sc1']} ops_D={rec['ops_d']} "
              f"{rec['cmp_sc1_vs_d']} G1={n_g1} F2={n_f2} "
              f"reg={'ok' if (reg_wp and drift_match and rec['reg_ops_d_frozen'] and n_cells_ok) else 'FAIL'}"
              f" [{rec['t_total_s']}s]", flush=True)
        if n_g1 > 0:
            kill = f"F3: {tag} G1 mismatch {n_g1}/{len(Q)}"
            break
        if n_f2 > 0:
            kill = f"F2: {tag} dual-counter disagreement {n_f2}"
            break
        if rg_state["trained"] < N_RG_PER_LEG and rec["zero_hinge_walls"]:
            rg = engine2.redgreen_sc1(
                rec_build["form"], net, Q, net_eval,
                {"mul": rec["ops_sc1_mul"], "add": rec["ops_sc1_add"],
                 "cmp": rec["ops_sc1_cmp"], "total": rec["ops_sc1"]})
            rg["net"] = tag
            rg["leg"] = "trained"
            rg_state["records"].append(rg)
            rg_state["trained"] += 1
            print(f"    red/green {tag}: {rg['status']} "
                  f"(ops {rg['e1_total_orig']}->{rg['e1_total_pert']}, "
                  f"G1 mism {rg['g1_mismatches']})", flush=True)
    state["legs"]["trained"] = leg
    state["reg_fail"].extend(reg_fail)
    state["cpu"]["l2_cpu_s"] = round(time.process_time() - cpu0, 1)
    if kill:
        state["kill"] = kill


def run_random9(state, skip=False):
    """The context-only random-9 leg (NOT bar-gating; skeleton §5)."""
    frozen024 = json.load(open(FROZEN_E024))
    frn = frozen024["random"]
    leg = {}
    cpu0 = time.process_time()
    for (tag, ai, si) in random9_tags():
        if skip:
            leg[tag] = {"net": tag, "status": "BUDGET-EXCLUDED",
                        "W_frozen": frn[tag]["W"],
                        "P_frozen": frn[tag]["P"]}
            continue
        fr = frn[tag]
        t0 = time.time()
        cpu1_net = time.process_time()
        net = tp.random_net(tp.ARCHS[ai], 7000 + 10 * ai + si)
        try:
            wpd = wp.build_walls_path(net)
            W = len(wpd["walls"])
            rep = {"M": wpd["M"],
                   "region": {"walls": wpd["walls"],
                              "pieces": wpd["pieces"]}}
            rec_build, walls = sm.build_sc1_form(net, tag, rep)
        except AssertionError as e:
            leg[tag] = {"net": tag, "status": f"F1-SOLVE-FAILURE: {e}",
                        "W_frozen": fr["W"], "P_frozen": fr["P"]}
            print(f"  {tag}: F1 SOLVE FAILURE: {e}", flush=True)
            continue
        cpu_build = time.process_time() - cpu1_net
        if cpu_build > CAP_CPU_S:
            leg[tag] = {"net": tag, "status": "TIME-CAPPED-EXCLUDED",
                        "W_frozen": fr["W"], "P_frozen": fr["P"],
                        "W_measured": W,
                        "cpu_build_s": round(cpu_build, 1)}
            print(f"  {tag}: TIME-CAPPED-EXCLUDED "
                  f"({cpu_build:.0f} CPU-s > {CAP_CPU_S})", flush=True)
            continue
        Q, qmeta = om.make_queries(wpd["cells"], wpd["M"])
        rec = measure_net(tag, net, rep, rec_build)
        ops_d_expected = fr["ops_net"]
        n_g1, n_f2 = finish_measurements(
            rec, rec_build["form"], net, Q, qmeta, ops_d_expected)
        rec["sizes"] = list(net.sizes)
        rec["status"] = "ok" if (n_g1 == 0 and n_f2 == 0) else "KILL"
        rec["reg_wp_frozen"] = (W == fr["W"]
                                and wpd["pieces"] == fr["P"])
        rec["reg_ops_d_frozen"] = rec["ops_d"] == ops_d_expected
        rec["W_frozen"] = fr["W"]
        rec["P_frozen"] = fr["P"]
        rec["dead_units"] = fr["dead_units"]
        rec["n_dead_units"] = len(fr["dead_units"])
        rec["cpu_build_s"] = round(cpu_build, 1)
        rec["t_total_s"] = round(time.time() - t0, 3)
        leg[tag] = rec
        print(f"  {tag}: W={W} supp={rec['supp']} "
              f"ops_SC1={rec['ops_sc1']} ops_D={rec['ops_d']} "
              f"{rec['cmp_sc1_vs_d']} G1={n_g1} F2={n_f2} "
              f"[{rec['t_total_s']}s]", flush=True)
        if n_g1 > 0 or n_f2 > 0:
            state["kill"] = f"F3/F2 (random leg): {tag} " \
                            f"G1={n_g1} F2={n_f2}"
            break
    state["legs"]["random9"] = leg
    state["cpu"]["random9_cpu_s"] = round(time.process_time() - cpu0, 1)


# ------------------------------------------------------- determinism -----

def strip_timing(rec):
    return {k: v for k, v in rec.items()
            if not (k.startswith("t_") or k == "cpu_build_s")}


def run_determinism(state):
    """Re-run the declared bounded subsample (first 5 LCG + first 5
    trained nets, cohort order) in THIS fresh process; write
    det-results.json (records only)."""
    det = {"lcg": {}, "trained": {}}
    sub_state = {"legs": {}, "reg_fail": [], "cpu": {}, "kill": None}
    l1_tags = sm.NETS[:DET_LCG]
    run_l1_subset(sub_state, l1_tags)
    det["lcg"] = sub_state["legs"]["lcg"]
    run_l2_subset(sub_state, [t for t in trained_tags()[:DET_TR]])
    det["trained"] = sub_state["legs"]["trained"]
    out = {"subsample": {"lcg": ["rand%02d" % k for k in l1_tags],
                         "trained": [t[0] for t in trained_tags()[:DET_TR]]},
           "records": det,
           "kill": sub_state["kill"],
           "reg_fail": sub_state["reg_fail"]}
    with open(os.path.join(HERE, "det-results.json"), "w") as fh:
        json.dump(out, fh, indent=1, default=str)
    print(f"determinism subsample -> det-results.json "
          f"(kill={sub_state['kill']}, reg_fail={sub_state['reg_fail']})",
          flush=True)


def run_l1_subset(state, tags):
    """run_l1 restricted to a tag subset (the determinism subsample);
    same code path, no red/green, gates recorded."""
    frozen112 = {r["net"]: r
                 for r in json.load(open(FROZEN_L112))["records"]}
    frozen115 = json.load(open(FROZEN_L115))
    leg = {}
    reg_fail = []
    kill = None
    for k in tags:
        nid = "rand%02d" % k
        net, _ = sm.fc1.random_net(k)
        rep = sm.reps.build(net)
        rec_build, walls = sm.build_sc1_form(net, nid, rep)
        f = frozen112[nid]
        reg_coeffs = rec_build["coeffs"] == f["coeffs"]
        cells, M = om.rederive_cells(net)
        assert len(cells) == rep["n_cells"]
        Q, qmeta = om.make_queries(cells, M)
        rec = measure_net(nid, net, rep, rec_build)
        ops_d_expected = 7 * net.sizes[2] + 10
        n_g1, n_f2 = finish_measurements(
            rec, rec_build["form"], net, Q, qmeta, ops_d_expected)
        rec["reg_l112_coeffs"] = reg_coeffs
        rec["reg_l112_meta"] = (rec_build["n_walls"] == f["n_walls"]
                                and rec_build["n_flats"] == f["n_flats"]
                                and rec_build["delta"] == f["delta"]
                                and rec_build["pieces"] == f["pieces"])
        rec["reg_ops_d_7w10"] = rec["ops_d"] == ops_d_expected
        rec["reg_ops_d_frozen"] = F(frozen115[nid]["mean_D"]) == rec["ops_d"]
        rec["dead_units"] = None
        rec["t_total_s"] = 0.0
        leg[nid] = rec
        if not reg_coeffs:
            reg_fail.append(f"{nid}:l112-coeffs")
        if n_g1 > 0:
            kill = f"F3: {nid} G1 mismatch {n_g1}/{len(Q)}"
        elif n_f2 > 0:
            kill = f"F2: {nid} dual-counter disagreement {n_f2}"
        if kill:
            break
    state["legs"]["lcg"] = leg
    state["reg_fail"].extend(reg_fail)
    state["kill"] = state["kill"] or kill


def run_l2_subset(state, tags):
    """run_l2 restricted to a tag subset (the determinism subsample);
    same code path, no red/green, gates recorded."""
    frozen024 = json.load(open(FROZEN_E024))["trained"]
    leg = {}
    reg_fail = []
    kill = None
    for (tag, ti, task, ai, si) in tags:
        fr = frozen024[tag]
        net, Ws, bs = build_trained_net(ti, task, ai, si)
        drift = tp.max_drift(net, Ws, bs)
        wpd = wp.build_walls_path(net)
        rep = {"M": wpd["M"],
               "region": {"walls": wpd["walls"],
                          "pieces": wpd["pieces"]}}
        rec_build, walls = sm.build_sc1_form(net, tag, rep)
        Q, qmeta = om.make_queries(wpd["cells"], wpd["M"])
        rec = measure_net(tag, net, rep, rec_build)
        rec["sizes"] = list(net.sizes)
        ops_d_expected = fr["ops_net"]
        n_g1, n_f2 = finish_measurements(
            rec, rec_build["form"], net, Q, qmeta, ops_d_expected)
        rec["reg_wp_frozen"] = (len(wpd["walls"]) == fr["W"]
                                and wpd["pieces"] == fr["P"])
        rec["reg_n_cells"] = wpd["n_cells"] == fr["n_cells"]
        rec["reg_ops_d_frozen"] = rec["ops_d"] == ops_d_expected
        rec["drift"] = str(F(drift))
        rec["drift_frozen"] = fr["drift"]
        rec["drift_match"] = F(drift) == F(fr["drift"])
        rec["W_frozen"] = fr["W"]
        rec["P_frozen"] = fr["P"]
        rec["dead_units"] = fr["dead_units"]
        rec["n_dead_units"] = len(fr["dead_units"])
        rec["train_seed"] = tp.train_seed(ti, ai, si)
        rec["t_total_s"] = 0.0
        leg[tag] = rec
        if not rec["reg_wp_frozen"]:
            reg_fail.append(f"{tag}:W/P-frozen-columns")
        if not rec["drift_match"]:
            reg_fail.append(f"{tag}:drift")
        if n_g1 > 0:
            kill = f"F3: {tag} G1 mismatch {n_g1}/{len(Q)}"
        elif n_f2 > 0:
            kill = f"F2: {tag} dual-counter disagreement {n_f2}"
        if kill:
            break
    state["legs"]["trained"] = leg
    state["reg_fail"].extend(reg_fail)
    state["kill"] = state["kill"] or kill


def run_detcompare(state):
    """Byte-match the per-net records (t_* / cpu_build_s timing
    fields excepted) between results-l126.json and det-results.json."""
    main = json.load(open(os.path.join(HERE, "results-l126.json")))
    det = json.load(open(os.path.join(HERE, "det-results.json")))
    n_ok = 0
    fails = []
    for legname, nets in (("lcg", det["records"]["lcg"]),
                          ("trained", det["records"]["trained"])):
        for nid in nets:
            mrec = strip_timing(main["legs"][legname][nid])
            drec = strip_timing(det["records"][legname][nid])
            if json.dumps(mrec, sort_keys=True, default=str) == \
                    json.dumps(drec, sort_keys=True, default=str):
                n_ok += 1
            else:
                fails.append(nid)
                print(f"  DET MISMATCH {legname}:{nid}")
    state["determinism"] = {"n_match": n_ok,
                            "n_compared": sum(len(v) for v in
                                              (det["records"]["lcg"],
                                               det["records"]["trained"])),
                            "mismatches": fails}
    print(f"determinism byte-match: {n_ok}/"
          f"{state['determinism']['n_compared']} PASS "
          f"(mismatches: {fails})", flush=True)


# ------------------------------------------------------------- bars ------

def compute_bars(state):
    """The mechanical bar counts (frozen readings; the verdict layer
    is the report's, Phase E). Ties: strict bars (<) get no side;
    the >= bars get the LOSE side (the frozen wording applied
    literally)."""
    lcg = [r for r in state["legs"].get("lcg", {}).values()
           if r.get("status") == "ok"]
    tr = [r for r in state["legs"].get("trained", {}).values()
          if r.get("status") == "ok"]
    prim_lose = sum(1 for r in lcg if r["ops_sc1"] > r["ops_d"])
    prim_upset = sum(1 for r in lcg if r["ops_sc1"] < r["ops_d"])
    prim_tie = sum(1 for r in lcg if r["ops_sc1"] == r["ops_d"])
    dead_win = sum(1 for r in tr if r["ops_sc1"] < r["ops_d"])
    dead_lose = sum(1 for r in tr if r["ops_sc1"] >= r["ops_d"])
    bars = {
        "lcg_n": len(lcg), "prim_lose": prim_lose, "prim_upset": prim_upset,
        "prim_tie": prim_tie,
        "trained_n": len(tr), "dead_win": dead_win,
        "dead_lose": dead_lose,
        "supp_median_lcg": (str(statistics.median(
            [r["supp"] for r in lcg])) if lcg else None),
        "ops_sc1_median_lcg": (statistics.median(
            [r["ops_sc1"] for r in lcg]) if lcg else None),
        "ops_sc1_median_trained": (statistics.median(
            [r["ops_sc1"] for r in tr]) if tr else None),
        "ops_d_median_trained": (statistics.median(
            [r["ops_d"] for r in tr]) if tr else None),
        "sens_lt_d_lcg": sum(1 for r in lcg
                             if r["ops_sc1_sens"] < r["ops_d"]),
        "sens_lt_d_trained": sum(1 for r in tr
                                 if r["ops_sc1_sens"] < r["ops_d"]),
    }
    state["bars"] = bars


# ------------------------------------------------------------- main -------

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("mode",
                    choices=["l1", "l2", "random9", "determinism",
                             "detcompare", "all"])
    ap.add_argument("--skip-random9", action="store_true",
                    help="mark all 9 random nets BUDGET-EXCLUDED "
                         "(the preregistered order of sacrifice)")
    args = ap.parse_args()

    t0 = time.time()
    state = {"legs": {}, "reg_fail": [], "cpu": {}, "kill": None,
             "bars": None, "determinism": None}
    rg_state = {"lcg": 0, "trained": 0, "records": []}

    print(f"λ126 canon-eval runner — mode {args.mode}", flush=True)
    print(f"frozen substrates: l112={os.path.basename(FROZEN_L112)} "
          f"l115=results-pointloc.json "
          f"e024=results-run3.json", flush=True)

    if args.mode == "l1":
        run_l1(state, rg_state)
    elif args.mode == "l2":
        run_l2(state, rg_state)
    elif args.mode == "random9":
        run_random9(state, skip=args.skip_random9)
    elif args.mode == "all":
        run_l1(state, rg_state)
        if not state["kill"]:
            run_l2(state, rg_state)
    elif args.mode == "determinism":
        run_determinism(state)
        sys.exit(0 if not state.get("kill") else 2)
    elif args.mode == "detcompare":
        run_detcompare(state)

    if args.mode in ("l1", "l2", "all"):
        compute_bars(state)
        state["redgreen"] = rg_state
        state["wallclock_s"] = round(time.time() - t0, 1)
        state["cpu"]["total_cpu_s"] = round(time.process_time(), 1)
        with open(os.path.join(HERE, "results-l126.json"), "w") as fh:
            json.dump(state, fh, indent=1, default=str)
        print(f"\nresults -> results-l126.json "
              f"(wall {state['wallclock_s']}s, "
              f"cpu {state['cpu']['total_cpu_s']}s)", flush=True)
    elif args.mode == "random9":
        state["wallclock_s"] = round(time.time() - t0, 1)
        with open(os.path.join(HERE, "random9-results.json"), "w") as fh:
            json.dump(state, fh, indent=1, default=str)
        print(f"results -> random9-results.json", flush=True)

    if state["kill"]:
        print(f"\nRUN KILLED: {state['kill']}", flush=True)
        print("NO bar verdict lands (F2/F3 discipline).", flush=True)
        sys.exit(2)
    if state["reg_fail"]:
        print(f"\nMACHINERY-REGRESSION FAILURES: {state['reg_fail']}",
              flush=True)
        print("Recorded; no bar verdict lands (the frozen gate).",
              flush=True)
        sys.exit(3)
    print("\nLEGS COMPLETE — no kill, all regression gates PASS.",
          flush=True)


if __name__ == "__main__":
    main()
