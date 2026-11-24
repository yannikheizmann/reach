#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""executor.py — WP-P1 shared-template/mean predictor lane (frozen prereg:
audits/wp-p1-shared-template/skeleton.md, commits c4f2840 + the dated
pre-run correction 667c1b7, BEFORE this run). Implements the smoke
battery (hand cases HC-T1..T5, instrument re-verification, R-null
reproduction of row zero, R-corrupt, R-float, R-E0', R-rt, P-TB, P-TJ,
M-eq, C-const, loader controls, R-det) then the registered run (corpus
rebuild via the frozen imported census.py, P1-P4, the 5 template
families T0/TB/TM/TP/TJ, residual sweep + certified error via the
imported WP-H overlay-vertex instrument, byte accounting per the frozen
formulas, frozen bars BAR-1/BAR-2/BAR-J at eps <= 1/16 with 1/256
context). ONE process; the registered run proceeds only if the battery
passes. All certified-error value paths are exact integer/Fraction; a
float in a value path raises (declared guard). Exit 0 pass, 1
registered FAIL, 2 crash (preserved)."""

import json
import math
import os
import statistics
import subprocess
import sys
import time
import traceback
from fractions import Fraction
from math import ceil

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
WPH_DIR = os.path.join(ROOT, "audits", "wp-harness-protocol")
F = Fraction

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


# ---- the frozen WP-H harness, imported (never re-transcribed) ---------
# (its module code loads the frozen census.py the same way WP-H's own run
# did; every instrument function below is ITS function, unmodified)
sys.argv = [sys.argv[0]]
WPH = _load("wph_executor_module", os.path.join(WPH_DIR, "executor.py"))
CEN = WPH.CEN
rp = CEN.rp
R = CEN.R
build_ipnet = WPH.build_ipnet
certified_error = WPH.certified_error
q_b = WPH.q_b
entropy_accounting = WPH.entropy_accounting
rebuild_corpus = WPH.rebuild_corpus
net_params = WPH.net_params

ROW_ZERO = json.load(open(os.path.join(WPH_DIR, "results-wph.json")))

SWEEP_TR = list(range(0, 9))     # trained b = 0..8 (b=8 identity)
SWEEP_T0 = list(range(0, 11))    # T0 extra budgets (R-null control)
SWEEP_RND = list(range(0, 11))   # random controls (context only)
GATES = {"1_16": F(1, 16), "1_256": F(1, 256)}
TAG_ORDER = [f"{t}-a{a}-s{s}"
             for t in ("pwl3", "xor4", "fold", "bump")
             for a in range(3) for s in range(3)]
EXPECT_CONST = {"bump": 5, "pwl3": 4, "fold": 2, "xor4": 3}   # total 14


# ---- template constructors (exact Fraction arithmetic) ----------------

def q8(v):
    return q_b(v, 8)


def tb_template(net):
    """Per-layer pooled mean over weights+biases, q8 (skeleton §2 TB)."""
    tpl = []
    for (W, b) in net.layers:
        vals = [F(x) for row in W for x in row] + [F(x) for x in b]
        m = q8(sum(vals) / len(vals))
        tpl.append(([[m for _ in row] for row in W], [m for _ in b]))
    return tpl


def loo_template(cell_nets, k):
    """Per-ENTRY mean of the OTHER seeds, q8 (skeleton §2 TM/TJ)."""
    others = [n for i, n in enumerate(cell_nets) if i != k]
    tpl = []
    for li in range(len(cell_nets[k].layers)):
        Ws = [n.layers[li][0] for n in others]
        bs = [n.layers[li][1] for n in others]
        h_out, h_in = len(Ws[0]), len(Ws[0][0])
        tW = [[q8((F(Ws[0][j][i]) + F(Ws[1][j][i])) / 2)
               for i in range(h_in)] for j in range(h_out)]
        tb = [q8((F(bs[0][j]) + F(bs[1][j])) / 2)
              for j in range(len(bs[0]))]
        tpl.append((tW, tb))
    return tpl


def pooled_template(cell_nets):
    """Per-ENTRY mean over ALL seeds, q8 (skeleton §2 TP)."""
    tpl = []
    for li in range(len(cell_nets[0].layers)):
        Ws = [n.layers[li][0] for n in cell_nets]
        bs = [n.layers[li][1] for n in cell_nets]
        h_out, h_in = len(Ws[0]), len(Ws[0][0])
        tW = [[q8(sum(F(Ws[s][j][i]) for s in range(len(Ws))) / len(Ws))
               for i in range(h_in)] for j in range(h_out)]
        tb = [q8(sum(F(bs[s][j]) for s in range(len(bs))) / len(bs))
              for j in range(len(bs[0]))]
        tpl.append((tW, tb))
    return tpl


def tpl_params(tpl):
    """Flattened conveyed template parameters (per layer: W rows
    row-major, then b)."""
    out = []
    for (W, b) in tpl:
        for row in W:
            out.extend(F(x) for x in row)
        out.extend(F(x) for x in b)
    return out


def field_cost(params):
    """WP-T T3 idiom: signed two's-complement k = param*256 at ONE fixed
    width w, 5-bit header. Returns (C_bits, w, ks). BLOCKER on overflow."""
    ks = []
    for p in params:
        t = F(p) * 256
        assert t.denominator == 1, f"non-dyadic param {p}"
        ks.append(int(t))
    w = (max(abs(k) for k in ks) if ks else 0).bit_length() + 1
    assert all(abs(k) < (1 << (w - 1)) for k in ks), "width assert"
    assert 1 <= w <= 32, f"width {w} > 32"
    return 5 + len(ks) * w, w, ks


# ---- family curve (residual quantization + entropy + certified error) -

def resid_quant(net, tpl, b):
    ql = []
    for (W, bias), (tW, tb) in zip(net.layers, tpl):
        qW = [[q_b(F(w) - F(tw), b) for w, tw in zip(row, trow)]
              for row, trow in zip(W, tW)]
        qb = [q_b(F(w) - F(tw), b) for w, tw in zip(bias, tb)]
        ql.append((qW, qb))
    return ql


def candidate_layers(tpl, ql):
    cand = []
    for (tW, tb), (qW, qb) in zip(tpl, ql):
        cand.append(([[F(tw) + q for tw, q in zip(trow, qrow)]
                     for trow, qrow in zip(tW, qW)],
                     [F(tw) + q for tw, q in zip(tb, qb)]))
    return cand


def resid_radius(net, tpl):
    r = F(0)
    for (W, bias), (tW, tb) in zip(net.layers, tpl):
        for row, trow in zip(W, tW):
            for w, tw in zip(row, trow):
                r = max(r, abs(F(w) - F(tw)))
        for w, tw in zip(bias, tb):
            r = max(r, abs(F(w) - F(tw)))
    return r


def family_curve(net, tpl, sweep):
    """Per-b: quantized-residual entropy accounting + certified error of
    the candidate net (exact instrument)."""
    A = build_ipnet(net.sizes, net.layers)
    radius = resid_radius(net, tpl)
    curve = []
    for b in sweep:
        ql = resid_quant(net, tpl, b)
        ent_bits, per_layer, raw_bits = entropy_accounting(ql, b)
        cand = candidate_layers(tpl, ql)
        B = build_ipnet(net.sizes, cand)
        err, arg = certified_error(A, B)
        assert isinstance(err, Fraction)
        curve.append({
            "b": b,
            "ent_bits": round(ent_bits, 6),
            "ent_bytes": ceil(ent_bits / 8),
            "raw_bits": raw_bits,
            "per_layer": per_layer,
            "err": str(err),
            "err_f": float(err),
            "argmax": arg,
        })
    return curve, radius


def bytes_star(curve, key, gate):
    """min total/charge bytes over feasible b (err <= gate); None."""
    best = None
    for c in curve:
        if F(c["err"]) <= gate:
            v = c[key]
            if best is None or v < best:
                best = v
    return best


def resid_stream_symbols(net, tpl, b):
    """Per-layer integer symbol streams (the coded residual)."""
    ql = resid_quant(net, tpl, b)
    out = []
    for (qW, qb) in ql:
        syms = [int(x * (1 << b)) for row in qW for x in row]
        syms += [int(x * (1 << b)) for x in qb]
        out.append(syms)
    return out


def syms_flat(syms):
    for layer in syms:
        yield from layer


def net_flat(net):
    out = []
    for (W, b) in net.layers:
        for row in W:
            out.extend(F(x) for x in row)
        out.extend(F(x) for x in b)
    return out


def rt_check(net, tpl, b=8):
    """R-rt: parameter field + residual stream decode to w exactly."""
    _, _, ks = field_cost(tpl_params(tpl))
    syms = list(syms_flat(resid_stream_symbols(net, tpl, b)))
    dec = [F(k) / 256 + F(s) / (1 << b) for k, s in zip(ks, syms)]
    return dec == net_flat(net)


def _zero_tpl(net):
    return [([[F(0) for _ in row] for row in W], [F(0) for _ in b])
            for (W, b) in net.layers]


# ---- constancy (skeleton §4: certified, exact) -------------------------

def is_constant(net):
    ip = build_ipnet(net.sizes, net.layers)
    c = F(WPH.eval_int(ip, 2, 2, 1), ip["den_factor"])
    h1, h2 = net.sizes[1], net.sizes[2]
    Z = rp.Net(list(net.sizes), [
        ([[F(0)] * 2 for _ in range(h1)], [F(0)] * h1),
        ([[F(0)] * h1 for _ in range(h2)], [F(0)] * h2),
        ([[F(0)] * h2], [c]),
    ])
    e, _ = certified_error(ip, build_ipnet(Z.sizes, Z.layers))
    return e == 0


def classify_all(trained):
    per_task = {}
    consts = {}
    for tag in TAG_ORDER:
        ic = is_constant(trained[tag]["net"])
        consts[tag] = ic
        if ic:
            t = tag.split("-")[0]
            per_task[t] = per_task.get(t, 0) + 1
    return {"consts": consts, "n_const": sum(per_task.values()),
            "per_task": per_task}


def toy_bias_net(b3):
    """[2,1,1,1] zero net with output bias b3 (f = b3 on the box)."""
    return rp.Net([2, 1, 1, 1], [
        ([[F(0), F(0)]], [F(0)]),
        ([[F(0)]], [F(0)]),
        ([[F(0)]], [F(b3)]),
    ])


def cell_of(tag, trained):
    p = tag.split("-")
    return [trained[f"{p[0]}-a{int(p[1][1])}-s{k}"]["net"]
            for k in range(3)]


# ---- smoke battery (frozen skeleton §6–§7) -------------------------------

def smoke_battery(trained, random):
    res = {}

    # 2. instrument re-verification (WP-H hand cases)
    A1, B1, A2, B2, B3 = WPH.hc_nets()
    e1, _ = certified_error(build_ipnet(A1.sizes, A1.layers),
                            build_ipnet(B1.sizes, B1.layers))
    e2, _ = certified_error(build_ipnet(A2.sizes, A2.layers),
                            build_ipnet(B2.sizes, B2.layers))
    e3, _ = certified_error(build_ipnet(A2.sizes, A2.layers),
                            build_ipnet(B3.sizes, B3.layers))
    check(e1 == F(1), f"HC1 {e1} != 1")
    check(e2 == F(1, 4), f"HC2 {e2} != 1/4")
    check(e3 == F(0), f"HC3 {e3} != 0")
    res["instrument_HC"] = [str(e1), str(e2), str(e3)]

    # 3a. HC-T1: TB on HC2-A (relu(x1))
    tpl = tb_template(A2)
    check(tpl[0] == ([[F(85, 256), F(85, 256)]], [F(85, 256)])
          and tpl[1] == ([[F(1, 2)]], [F(1, 2)])
          and tpl[2] == ([[F(1, 2)]], [F(1, 2)]),
          f"HC-T1 template {tpl}")
    ql1 = resid_quant(A2, tpl, 1)
    check(ql1[0] == ([[F(1, 2), F(-1, 2)]], [F(-1, 2)]),
          f"HC-T1 q1 residuals {ql1[0]}")
    cand1 = candidate_layers(tpl, ql1)
    want = [([[F(213, 256), F(-43, 256)]], [F(-43, 256)]),
            ([[F(1)]], [F(0)]),
            ([[F(1)]], [F(0)])]
    check(cand1 == want, f"HC-T1 candidate {cand1}")
    eT1, aT1 = certified_error(build_ipnet(A2.sizes, A2.layers),
                               build_ipnet(A2.sizes, cand1))
    check(eT1 == F(215, 256), f"HC-T1 eps {eT1} != 215/256")
    check(aT1 == "x=2/1, y=2/1", f"HC-T1 argmax {aT1}")
    curveT1, _ = family_curve(A2, tpl, [1, 8])
    check(F(curveT1[0]["err"]) == F(215, 256), "HC-T1 b=1 via pipeline")
    check(F(curveT1[1]["err"]) == F(0), "HC-T1 b=8 identity eps 0")
    res["HC_T1"] = {"err_b1": curveT1[0]["err"],
                    "err_b8": curveT1[1]["err"], "argmax": aT1}

    # 3b. HC-T2: TM on the bias-only toy cell (s2 = 3/4)
    cellT = [toy_bias_net(F(1, 4)), toy_bias_net(F(1, 2)),
             toy_bias_net(F(3, 4))]
    tplT = loo_template(cellT, 2)
    C, w, _ = field_cost(tpl_params(tplT))
    check(C == 61 and w == 8, f"HC-T2 C(G)={C} w={w} (want 61 bits, 8)")
    curveT2, _ = family_curve(cellT[2], tplT, [2])
    c2 = curveT2[0]
    check(F(c2["err"]) == F(1, 8), f"HC-T2 eps {c2['err']} != 1/8")
    check(c2["ent_bytes"] == 1, f"HC-T2 ent_bytes {c2['ent_bytes']} != 1")
    check(ceil(C / 8) + c2["ent_bytes"] == 9, "HC-T2 total != 9 bytes")
    res["HC_T2"] = {"C_bits": C, "w": w, "err": c2["err"],
                    "total_bytes": ceil(C / 8) + c2["ent_bytes"]}

    # 3c. HC-T3: TP pooled on the same cell
    tplP = pooled_template(cellT)
    Cp, wp_, _ = field_cost(tpl_params(tplP))
    check(Cp == 68 and wp_ == 9, f"HC-T3 C_cell={Cp} w={wp_} (want 68, 9)")
    errs = []
    for net in cellT:
        cv, _ = family_curve(net, tplP, [1])
        errs.append(cv[0]["err"])
    check([F(e) for e in errs] == [F(1, 4), F(0), F(1, 4)],
          f"HC-T3 errs {errs} != 1/4, 0, 1/4")
    cv1, _ = family_curve(cellT[1], tplP, [1])
    charge = math.ceil((Cp / 3 + cv1[0]["ent_bits"]) / 8)
    check(charge == 3, f"HC-T3 s1 charge {charge} != 3 bytes")
    res["HC_T3"] = {"C_cell_bits": Cp, "w": wp_, "errs": errs,
                    "s1_charge_bytes": charge}

    # 3d. HC-T4: TJ on the same cell (template from conveyed anchors)
    tplJ = loo_template(cellT, 2)
    check(tplJ == tplT, "HC-T4: TJ template != TM template")
    cvJ, _ = family_curve(cellT[2], tplJ, [2])
    check(cvJ[0]["ent_bytes"] == 1 and F(cvJ[0]["err"]) == F(1, 8),
          "HC-T4 charge/eps != 1 byte / 1/8")
    res["HC_T4"] = {"charge_bytes": cvJ[0]["ent_bytes"],
                    "err": cvJ[0]["err"]}

    # 3e. HC-T5: TB shift-invariance on a duplicate-weight layer
    dup = rp.Net([2, 1, 1, 1], [
        ([[F(1, 4), F(1, 4)]], [F(1, 4)]),
        ([[F(1)]], [F(0)]),
        ([[F(1)]], [F(0)]),
    ])
    _, pl_rz, _ = entropy_accounting(WPH.quantize_layers(dup.layers, 8), 8)
    _, pl_tb, _ = entropy_accounting(resid_quant(dup, tb_template(dup), 8),
                                     8)
    check([p["bits"] for p in pl_rz] == [p["bits"] for p in pl_tb],
          f"HC-T5 per-layer bits {pl_rz} != {pl_tb}")
    check(pl_rz[0]["bits"] == 0 and pl_tb[0]["bits"] == 0,
          f"HC-T5 duplicate layer not collision-free: "
          f"{pl_rz[0]} {pl_tb[0]}")
    res["HC_T5"] = [p["bits"] for p in pl_rz]

    # 1. R-null: T0 reproduces row zero EXACTLY (45 nets x b 0..10)
    mism = []
    for pop, nets in (("trained", trained), ("random", random)):
        for tag, rec in nets.items():
            rz = ROW_ZERO[pop][tag]
            curve0, _ = family_curve(rec["net"], _zero_tpl(rec["net"]),
                                     SWEEP_T0)
            for c in curve0:
                rzc = rz["curve"][c["b"]]
                if c["ent_bytes"] != rzc["ent_bytes"] or \
                        c["err"] != rzc["err"]:
                    mism.append((tag, c["b"]))
    check(not mism, f"R-null: {len(mism)} mismatches vs row zero "
                    f"(first: {mism[:3]})")
    res["r_null_mismatches"] = len(mism)

    # 4. R-corrupt: corrupted TM template MUST change results
    tag = "pwl3-a0-s0"
    net = trained[tag]["net"]
    tpl_honest = loo_template(cell_of(tag, trained), 0)
    tpl_bad = [[list(map(list, tW)), list(tb)] for (tW, tb) in tpl_honest]
    tpl_bad[0][0][0][0] += F(1, 32)            # declared entry W1[0][0]
    check(resid_stream_symbols(net, tpl_honest, 8) !=
          resid_stream_symbols(net, tpl_bad, 8),
          "R-corrupt: residual stream unchanged")
    cv_h, _ = family_curve(net, tpl_honest, SWEEP_TR)
    cv_b, _ = family_curve(net, tpl_bad, SWEEP_TR)
    check(any(a["err"] != b["err"] for a, b in zip(cv_h, cv_b)),
          "R-corrupt: certified-error curve unchanged")
    res["R_corrupt_fired"] = True

    # 5. R-float: floats MUST raise
    try:
        q_b(0.5 - F(0), 8)
        check(False, "R-float: float residual did not raise")
    except TypeError:
        check(True, "")
    try:
        build_ipnet([2, 1, 1, 1],
                    [([[0.5, F(0)]], [F(0)]), ([[F(1)]], [F(0)]),
                     ([[F(1)]], [F(0)])])
        check(False, "R-float: float weight did not raise")
    except TypeError:
        check(True, "")
    res["R_float"] = "raised"

    # 6. R-E0': identity eps 0 on trained x {TB, TM(own), TP} (+TJ on s2)
    n_e0 = 0
    for tag in TAG_ORDER:
        net = trained[tag]["net"]
        si = int(tag.split("-")[2][1])
        celln = cell_of(tag, trained)
        tpls = [tb_template(net), loo_template(celln, si),
                pooled_template(celln)]
        if si == 2:
            tpls.append(loo_template(celln, 2))
        for tpl_ in tpls:
            ql8 = resid_quant(net, tpl_, 8)
            cand = candidate_layers(tpl_, ql8)
            e, _ = certified_error(build_ipnet(net.sizes, net.layers),
                                   build_ipnet(net.sizes, cand))
            n_e0 += (e == 0)
            if e != 0:
                print(f"    R-E0' nonzero at {tag}: {e}")
    check(n_e0 == 36 * 3 + 12,
          f"R-E0': {n_e0}/{36 * 3 + 12} identity errors nonzero")
    for tag in ("pwl3-a0-s0", "xor4-a2-s1"):
        ip = build_ipnet(trained[tag]["net"].sizes,
                         trained[tag]["net"].layers)
        e, _ = certified_error(ip, ip)
        check(e == 0, f"R-E0' self-error {tag} {e} != 0")
    res["R_E0p"] = n_e0

    # 7. R-rt: round-trip decode at b=8 (2 nets x all applicable families)
    for tag in ("pwl3-a0-s0", "xor4-a2-s1"):
        net = trained[tag]["net"]
        si = int(tag.split("-")[2][1])
        celln = cell_of(tag, trained)
        fams = [("TB", tb_template(net)), ("TM", loo_template(celln, si)),
                ("TP", pooled_template(celln))]
        if si == 2:
            fams.append(("TJ", loo_template(celln, 2)))
        for name, tpl_ in fams:
            check(rt_check(net, tpl_), f"R-rt: {tag} {name} decode mismatch")
    res["R_rt"] = "ok"

    # 8. P-TB: TB ent_bytes(8) == rowzero ent_bytes(8) on 36/36
    n_tb = 0
    for tag in TAG_ORDER:
        ql8 = resid_quant(trained[tag]["net"],
                          tb_template(trained[tag]["net"]), 8)
        _, pl, _ = entropy_accounting(ql8, 8)
        rz8 = ROW_ZERO["trained"][tag]["curve"][8]["per_layer"]
        n_tb += ([p["distinct"] for p in pl] ==
                 [p["distinct"] for p in rz8])
    check(n_tb == 36, f"P-TB: {36 - n_tb}/36 shift-invariance violations")
    res["P_TB"] = n_tb

    # 9. P-TJ: TJ == TM on the predicted seed (12/12 trained cells)
    n_tj = 0
    for t in ("pwl3", "xor4", "fold", "bump"):
        for ai in range(3):
            celln = cell_of(f"{t}-a{ai}-s2", trained)
            tTJ = loo_template(celln, 2)
            tTM = loo_template(celln, 2)
            cvJ, _ = family_curve(celln[2], tTJ, SWEEP_TR)
            cvM, _ = family_curve(celln[2], tTM, SWEEP_TR)
            n_tj += (tTJ == tTM and
                     all(a["err"] == b["err"] and
                         a["ent_bytes"] == b["ent_bytes"]
                         for a, b in zip(cvJ, cvM)))
    check(n_tj == 12, f"P-TJ: {n_tj}/12 cells TJ != TM")
    res["P_TJ"] = n_tj

    # 10. M-eq: machinery equality on pwl3-a0-s0 x full grid
    net = trained["pwl3-a0-s0"]["net"]
    ip = build_ipnet(net.sizes, net.layers)
    mism_eq = 0
    for a in CEN.GRID:
        for b_ in CEN.GRID:
            got = F(WPH.eval_int(ip, WPH.grid_point_num(a),
                                 WPH.grid_point_num(b_), 63),
                    63 * ip["den_factor"])
            if got != R.net_eval(net, (a, b_)):
                mism_eq += 1
    check(mism_eq == 0, f"M-eq: {mism_eq} mismatches")
    res["M_eq_mismatches"] = mism_eq

    # 11. C-const: certified classification vs frozen expectation
    cls = classify_all(trained)
    check(cls["n_const"] == 14 and cls["per_task"] == EXPECT_CONST,
          f"C-const: {cls['per_task']} (n={cls['n_const']}) != frozen "
          f"expectation {EXPECT_CONST} (14)")
    res["C_const"] = {"n_const": cls["n_const"],
                      "per_task": cls["per_task"],
                      "wph_prose": {"bump": 5, "pwl3": 4, "fold": 3,
                                    "xor4": 3},
                      "note": "WP-H report prose says 15/21; the frozen "
                              "expectation (pre-freeze verified, governs) "
                              "is 14/22 — recorded surprise"}
    return res


# ---- the registered run --------------------------------------------------

def get_cells(pop):
    cells = {}
    if pop == "trained":
        for t in ("pwl3", "xor4", "fold", "bump"):
            for ai in range(3):
                cells[f"{t}-a{ai}"] = [f"{t}-a{ai}-s{si}"
                                       for si in range(3)]
    else:
        for ai in range(3):
            cells[f"rnd-a{ai}"] = [f"rnd-a{ai}-s{si}" for si in range(3)]
    return cells


def _with_total(cv, template_bytes):
    out = []
    for c in cv:
        c2 = dict(c)
        c2["total_bytes"] = template_bytes + c["ent_bytes"]
        out.append(c2)
    return out


def compute_family_records(nets, cells, is_trained):
    sweep = SWEEP_TR if is_trained else SWEEP_RND
    rec = {}
    for cname, tags in cells.items():
        celln = [nets[t]["net"] for t in tags]
        tpl_pool = pooled_template(celln)
        Cp, wp_, _ = field_cost(tpl_params(tpl_pool))
        for si, tag in enumerate(tags):
            net = nets[tag]["net"]
            entry = {"cell": cname, "seed_idx": si,
                     "sizes": list(net.sizes),
                     "params": net_params(net.sizes)}
            # T0 — zero template (the null; full sweep for R-null + bars)
            cv0, rad0 = family_curve(net, _zero_tpl(net), SWEEP_T0)
            entry["T0"] = {"curve": _with_total(cv0, 0), "CG_bits": 0,
                           "w": None, "K": None, "radius": str(rad0)}
            # TB — per-layer mean, K=1
            tpl = tb_template(net)
            C, w, _ = field_cost(tpl_params(tpl))
            cv, rad = family_curve(net, tpl, sweep)
            entry["TB"] = {"curve": _with_total(cv, ceil(C / 8)),
                           "CG_bits": C, "w": w, "K": 1,
                           "radius": str(rad)}
            # TM — LOO mean for THIS seed, K=1
            tpl = loo_template(celln, si)
            C, w, _ = field_cost(tpl_params(tpl))
            cv, rad = family_curve(net, tpl, sweep)
            entry["TM"] = {"curve": _with_total(cv, ceil(C / 8)),
                           "CG_bits": C, "w": w, "K": 1,
                           "radius": str(rad)}
            # TP — pooled mean, K=3 amortized
            cv, rad = family_curve(net, tpl_pool, sweep)
            ch = []
            for c in cv:
                c2 = dict(c)
                c2["charge_bytes"] = math.ceil((Cp / 3 + c["ent_bits"]) / 8)
                ch.append(c2)
            entry["TP"] = {"curve": ch, "CG_bits": Cp, "w": wp_, "K": 3,
                           "radius": str(rad),
                           "cell_share_bits": str(F(Cp, 3))}
            # TJ — joint-cell sibling anchor, predicted seed s2 (frozen)
            if si == 2:
                cvJ, radJ = family_curve(net, loo_template(celln, 2), sweep)
                chJ = []
                for c in cvJ:
                    c2 = dict(c)
                    c2["charge_bytes"] = c["ent_bytes"]
                    chJ.append(c2)
                entry["TJ"] = {"curve": chJ, "CG_bits": 0, "w": None,
                               "K": None, "radius": str(radJ),
                               "anchors": tags[:2]}
            rec[tag] = entry
    return rec


def compute_production():
    frozen, trained, random = rebuild_corpus()
    n0 = len(WPH.FAILS)
    WPH.loader_controls(frozen, trained, random)
    check(len(WPH.FAILS) == n0, "P1-P4 loader controls (imported)")
    check(len(trained) == 36 and len(random) == 9, "corpus sizes")

    cls = classify_all(trained)
    check(cls["n_const"] == 14 and cls["per_task"] == EXPECT_CONST,
          f"C-const production: {cls['per_task']} n={cls['n_const']}")
    nonconst = [t for t in TAG_ORDER if not cls["consts"][t]]

    rec_tr = compute_family_records(trained, get_cells("trained"), True)
    rec_rn = compute_family_records(random, get_cells("random"), False)

    # ---- bars (frozen skeleton §5) ----
    N_nc = len(nonconst)
    thr1 = ceil(N_nc / 2)
    pred_tags = [f"{t}-a{a}-s2" for t in ("pwl3", "xor4", "fold", "bump")
                 for a in range(3)]
    pred_nc = [t for t in pred_tags if t in nonconst]
    thrJ = ceil(len(pred_nc) / 2)

    bars = {"N_nc": N_nc, "threshold_bar1": thr1,
            "nonconstant": nonconst,
            "n_pred_nc": len(pred_nc), "predicted_nc": pred_nc,
            "threshold_barJ": thrJ}
    for fam in ("T0", "TB", "TM", "TP", "TJ"):
        key = "total_bytes" if fam in ("T0", "TB", "TM") \
            else "charge_bytes"
        pop = nonconst if fam != "TJ" else pred_nc
        for gname, gate in GATES.items():
            hits25, strict, ratios, nones = 0, 0, [], 0
            for tag in pop:
                rz = ROW_ZERO["trained"][tag][f"bytes_star_{gname}"]
                pb = bytes_star(rec_tr[tag][fam]["curve"], key, gate)
                if pb is None or rz is None:
                    nones += 1
                    continue
                if 4 * pb <= 3 * rz:
                    hits25 += 1
                if pb < rz:
                    strict += 1
                ratios.append(pb / rz)
            bars[f"{fam}_{gname}"] = {
                "hits25": hits25, "strict_under": strict,
                "n_evaluated": len(pop) - nones, "n_none": nones,
                "median_ratio": (statistics.median(ratios)
                                 if ratios else None),
                "BAR1": ("REGISTERS" if hits25 >= thr1
                         else "DOES NOT REGISTER"),
                "BAR2": ("REGISTERS" if strict >= 1
                         else "DOES NOT REGISTER"),
            }
    # T0 null identity: T0 floor == rowzero floor per net per gate
    t0_ok = 0
    for tag in TAG_ORDER:
        for gname, gate in GATES.items():
            rz = ROW_ZERO["trained"][tag][f"bytes_star_{gname}"]
            pb = bytes_star(rec_tr[tag]["T0"]["curve"], "total_bytes",
                            gate)
            t0_ok += (pb == rz)
    check(t0_ok == 72, f"T0 floor == rowzero floor: {t0_ok}/72")
    bars["T0_floor_identity"] = f"{t0_ok}/72"

    # context: collision ledger at b=8 (created/destroyed vs row zero)
    coll = {"created": 0, "destroyed": 0, "per_net": {}}
    for tag in TAG_ORDER:
        net = trained[tag]["net"]
        si = int(tag.split("-")[2][1])
        celln = cell_of(tag, trained)
        rz8 = ROW_ZERO["trained"][tag]["curve"][8]["per_layer"]
        zd = sum(p["distinct"] for p in rz8)
        for fam, tpl in (("TM", loo_template(celln, si)),
                         ("TP", pooled_template(celln))):
            rd = sum(len(set(s)) for s in
                     resid_stream_symbols(net, tpl, 8))
            if rd < zd:
                coll["created"] += 1
                coll["per_net"][f"{tag}:{fam}"] = f"created {rd}<{zd}"
            elif rd > zd:
                coll["destroyed"] += 1
                coll["per_net"][f"{tag}:{fam}"] = f"destroyed {rd}>{zd}"
    bars["collision_ledger_b8"] = coll

    # context: structural-kill share (template bytes alone >= rowzero)
    struct_kill = {}
    for fam in ("TB", "TM", "TP"):
        k = 0
        for tag in nonconst:
            rz = ROW_ZERO["trained"][tag]["bytes_star_1_16"]
            fr = rec_tr[tag][fam]
            tmpl_bytes = ceil(fr["CG_bits"] / 8) if fam != "TP" \
                else math.ceil(F(fr["CG_bits"], 3) / 8)
            if tmpl_bytes >= rz:
                k += 1
        struct_kill[fam] = k
    bars["structural_kill"] = struct_kill

    # context: L3 instantiation for TP (K* per cell)
    l3 = []
    for cname, tags in get_cells("trained").items():
        celln = [trained[t]["net"] for t in tags]
        tpl_pool = pooled_template(celln)
        Cp, wp_, _ = field_cost(tpl_params(tpl_pool))
        gains = []
        for si, tag in enumerate(tags):
            if tag not in nonconst:
                continue
            rz = ROW_ZERO["trained"][tag]["bytes_star_1_16"]
            cv, _ = family_curve(celln[si], tpl_pool, SWEEP_TR)
            best = bytes_star(cv, "ent_bytes", F(1, 16))
            if best is not None and rz is not None:
                gains.append(8 * (rz - best))
        g = (sum(gains) / len(gains)) if gains else 0.0
        l3.append({"cell": cname, "C_cell_bits": Cp, "w": wp_,
                   "mean_gain_bits_at_gate": round(g, 2),
                   "K_star": (round(Cp / g, 1) if g > 0 else None)})
    bars["L3_TP"] = l3

    return {"trained": rec_tr, "random": rec_rn,
            "classification": {"n_const": cls["n_const"],
                               "per_task": cls["per_task"],
                               "const_tags": [t for t in TAG_ORDER
                                              if cls["consts"][t]],
                               "cancellation_const": "bump-a0-s2",
                               "nonconst_prose_note":
                                   "fold-a1-s0 is nonconstant (the WP-H "
                                   "report prose counted 3 fold "
                                   "constants; the frozen fold curves "
                                   "show 2)"},
            "bars": bars}


def writer(rec, meta):
    """K3-style writer assert: every curve err is a Fraction string."""
    for pop in ("trained", "random"):
        for tag, r in rec[pop].items():
            for fam in ("T0", "TB", "TM", "TP", "TJ"):
                if fam not in r:
                    continue
                for c in r[fam]["curve"]:
                    e = F(c["err"])
                    assert c["err"] == str(e), (tag, fam, c["b"])
    out = {"meta": meta}
    out.update(rec)
    return json.dumps(out, indent=1, sort_keys=True)


def main():
    t0 = time.time()
    date0 = subprocess.run(["date"], capture_output=True,
                           text=True).stdout.strip()
    print(f"WP-P1 executor — start {date0}")
    print(f"python {sys.version.split()[0]}")

    print("corpus rebuild (smoke) ...")
    frozen, tr, rn = rebuild_corpus()
    n0 = len(WPH.FAILS)
    WPH.loader_controls(frozen, tr, rn)
    check(len(WPH.FAILS) == n0, "P1-P4 loader controls (smoke corpus)")

    print("SMOKE BATTERY (pass 1)")
    s1 = smoke_battery(tr, rn)
    print(f"smoke pass 1: {N_CHECKS[0]} checks, {len(FAILS)} fails")
    print("SMOKE BATTERY (pass 2 — determinism)")
    s2 = smoke_battery(tr, rn)
    check(json.dumps(s1, sort_keys=True) == json.dumps(s2, sort_keys=True),
          "R-det: smoke battery not byte-identical")
    print(f"smoke pass 2 done: {N_CHECKS[0]} checks total, "
          f"{len(FAILS)} fails")
    if FAILS:
        print("SMOKE FAILED — registered run NOT performed")
        sys.exit(1)

    print("REGISTERED RUN (pass A)")
    recA = compute_production()
    serA = writer(recA, {})
    print("REGISTERED RUN (pass B — determinism P7)")
    recB = compute_production()
    serB = writer(recB, {})
    check(serA == serB, "P7: production not byte-identical")

    date1 = subprocess.run(["date"], capture_output=True,
                           text=True).stdout.strip()
    meta = {
        "start_date": date0, "end_date": date1,
        "wall_sec": round(time.time() - t0, 1),
        "checks": N_CHECKS[0], "fails": len(FAILS),
        "skeleton_commits": ["c4f2840",
                             "667c1b7 (dated pre-run HC-T3 correction)"],
        "gates": ["1/16", "1/256"],
        "box": "[-2,2]^2",
        "row_zero": "audits/wp-harness-protocol/results-wph.json "
                    "(imported, frozen)",
        "instrument": "WP-H overlay-vertex scan (imported)",
        "smoke": s1,
    }
    final = writer(recA, meta)
    path = os.path.join(HERE, "results-wpp1.json")
    with open(path, "w") as fh:
        fh.write(final)
    check(json.load(open(path)) == json.loads(final),
          "production write round-trip")

    print()
    print("=" * 64)
    b = recA["bars"]
    print(f"population: {b['N_nc']} nonconstant (BAR-1 threshold "
          f"{b['threshold_bar1']}); TJ predicted-seed nonconstant "
          f"{b['n_pred_nc']} (BAR-J threshold {b['threshold_barJ']})")
    for fam in ("TB", "TM", "TP", "TJ"):
        r = b[f"{fam}_1_16"]
        print(f"{fam} @1/16: BAR-1 {r['BAR1']} "
              f"(25%-hits {r['hits25']}/{r['n_evaluated']}), "
              f"BAR-2 {r['BAR2']} (strict {r['strict_under']}), "
              f"median ratio {r['median_ratio']}")
    print(f"T0 null: floor identity {b['T0_floor_identity']}")
    print(f"collisions b=8: created "
          f"{b['collision_ledger_b8']['created']}, destroyed "
          f"{b['collision_ledger_b8']['destroyed']}")
    print(f"structural kill (template bytes alone >= rowzero floor): "
          f"{b['structural_kill']}")
    print(f"TOTAL checks {N_CHECKS[0]}, FAILS {len(FAILS)}")
    print(f"end {date1}  wall {time.time() - t0:.1f}s")
    if FAILS:
        sys.exit(1)
    print("ALL PASS")


if __name__ == "__main__":
    try:
        main()
    except SystemExit:
        raise
    except Exception:
        crash = traceback.format_exc()
        print(crash)
        with open(os.path.join(HERE, "executor-CRASH.txt"), "w") as fh:
            fh.write(crash)
        sys.exit(2)
