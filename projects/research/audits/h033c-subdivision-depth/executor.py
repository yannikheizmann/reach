#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""executor.py — H033c subdivision-depth probe (frozen prereg:
audits/h033c-subdivision-depth/skeleton.md, commit 33d4689, BEFORE this
run). Adaptive quadtree subdivision of B = [-2,2]^2; per subbox the
parent's plain-IBP difference-network machinery (H033 skeleton §2,
commit 778ff03, verbatim propagation with input = the subbox); split
iff bound > gate, children in lex order, DFS worklist, leaf cap 8192.
Per net: leaf count to certify eps <= 1/16, minimized over the three
smallest-imported-eps_IBP budgets (pre-registered scoping, tie by b);
identity datum = leaf count at gate 0, b = 8, all 36 nets. Exact
epsilons are IMPORTED (results-wph.json), never recomputed; plain-IBP
epsilons are imported (results-h033.json) and re-derived ONLY as the
machinery-equality check P-R-396. Soundness P-S-396 + per-run P-S /
P-S2. ONE process; smoke battery first; a float in a value path
raises. Exit 0 pass, 1 registered FAIL, 2 crash."""

import json
import os
import statistics
import subprocess
import sys
import time
import traceback
from fractions import Fraction as F, Fraction

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
WPH = os.path.join(ROOT, "audits", "wp-harness-protocol",
                   "results-wph.json")
WPP1 = os.path.join(ROOT, "audits", "wp-p1-shared-template",
                    "results-wpp1.json")
H033 = os.path.join(ROOT, "audits", "h033-ibp-looseness",
                    "results-h033.json")
SKELETON_COMMIT = "33d4689"
SWEEP = list(range(0, 11))            # b = 0..10 (frozen)
GATE = F(1, 16)                       # the frozen gate
GATE_ID = F(0)                        # identity datum gate
CAP = 8192                            # frozen leaf budget
BOX = 2                               # B = [-2,2]^2 (frozen, binding)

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


# ---- the frozen registration artifact, imported (never re-transcribed)
sys.argv = [sys.argv[0]]              # census reads argv at module level
CEN = _load("census", os.path.join(
    ROOT, "experiments", "exp-024-trained-net-scale-probe",
    "census.py"))
rp = CEN.rp


# ---- value-path guards (verbatim H033) ------------------------------------

def _F(x):
    """Exact coercion; a float in a value path raises (RED-verified)."""
    if isinstance(x, float):
        raise TypeError(f"float in value path: {x!r}")
    if isinstance(x, Fraction):
        return x
    if isinstance(x, int):
        return F(x)
    raise TypeError(f"non-exact value: {x!r}")


# ---- quantization (the frozen census tie rule; HC4-pinned) ---------------

def q_b(v, b):
    x = _F(v) * (1 << b) + F(1, 2)
    k = x // 1
    assert k.denominator == 1
    return F(int(k), 1 << b)


def quantize_layers(frac_layers, b):
    return [([[q_b(x, b) for x in row] for row in W],
             [q_b(x, b) for x in bias]) for (W, bias) in frac_layers]


# ---- the instrument: per-subbox plain IBP (H033 §2 verbatim, input=box) ---

def _lin_form_interval(row, bias, ivs):
    lo = hi = _F(bias)
    for w, (a, b_) in zip(row, ivs):
        w = _F(w)
        t1, t2 = w * _F(a), w * _F(b_)
        lo += min(t1, t2)
        hi += max(t1, t2)
    return (lo, hi)


def _relu_enc(iv, eager=False):
    lo, hi = iv
    if eager:
        v = max(hi, F(0))
        return (v, v)
    return (max(lo, F(0)), max(hi, F(0)))


def ibp_eps_box(layers_ref, layers_cand, box, eager=False):
    """Plain IBP bound on the difference network over the SUBBOX box
    (list of (lo,hi) per input dim). Exact rationals; root call on the
    full box == the parent's plain IBP (pinned by P-R-396)."""

    def branch_hidden(layers):
        iv = list(box)
        for (W, b) in layers[:-1]:
            iv = [_relu_enc(_lin_form_interval(W[j], b[j], iv),
                            eager=eager) for j in range(len(W))]
        return iv

    h_ref = branch_hidden(layers_ref)
    h_cand = branch_hidden(layers_cand)
    W3r, b3r = layers_ref[-1]
    W3c, b3c = layers_cand[-1]
    assert len(W3r) == 1 and len(W3c) == 1, "output layer must be 1 unit"
    lo = hi = _F(b3c[0]) - _F(b3r[0])
    for w, (a, b_) in zip(W3c[0], h_cand):
        w = _F(w)
        t1, t2 = w * _F(a), w * _F(b_)
        lo += min(t1, t2)
        hi += max(t1, t2)
    for w, (a, b_) in zip(W3r[0], h_ref):
        w = -_F(w)
        t1, t2 = w * _F(a), w * _F(b_)
        lo += min(t1, t2)
        hi += max(t1, t2)
    eps = max(abs(lo), abs(hi))
    assert isinstance(eps, Fraction)
    return eps


ROOT_BOX = [(F(-BOX), F(BOX)), (F(-BOX), F(BOX))]


def subdivide(layers_ref, layers_cand, gate, cap, eager=False,
              child_order="lex"):
    """Adaptive quadtree (skeleton §2): split iff bound > gate; bisect
    x0-then-x1; children in lex order; DFS LIFO worklist (children
    pushed reversed so they pop in lex order). A split happens only if
    partition_size + 3 <= cap. Returns dict: status ('certified' or
    'infeasible_cap'), partition (size at stop), max_leaf (max bound
    over certified leaves, None if none), n_evals, root (bound string).
    The terminal leaf set is canonical (order-independent); RED-order
    pins this."""
    stack = [list(ROOT_BOX)]
    leaves = 0
    max_leaf = None
    n_evals = 0
    root_bnd = None
    while stack:
        box = stack.pop()
        bnd = ibp_eps_box(layers_ref, layers_cand, box, eager=eager)
        n_evals += 1
        if root_bnd is None:
            root_bnd = bnd
        if bnd <= gate:
            leaves += 1
            if max_leaf is None or bnd > max_leaf:
                max_leaf = bnd
            continue
        # current partition includes the popped box (leaves + pending + 1)
        if leaves + len(stack) + 1 + 3 > cap:
            return {"status": "infeasible_cap",
                    "partition": leaves + len(stack) + 1,
                    "max_leaf": None if max_leaf is None else str(max_leaf),
                    "n_evals": n_evals, "root": str(root_bnd)}
        (x0a, x0b), (x1a, x1b) = box
        m0 = (x0a + x0b) / 2
        m1 = (x1a + x1b) / 2
        kids = [([(x0a, m0), (x1a, m1)]), ([(x0a, m0), (m1, x1b)]),
                ([(m0, x0b), (x1a, m1)]), ([(m0, x0b), (m1, x1b)])]
        if child_order == "lex":
            stack.extend(reversed(kids))
        else:
            stack.extend(kids)
    return {"status": "certified", "partition": leaves,
            "max_leaf": None if max_leaf is None else str(max_leaf),
            "n_evals": n_evals, "root": str(root_bnd)}


# ---- hand cases (the H033 HC nets, reused verbatim) -----------------------

def hc_nets():
    A1 = rp.Net([2, 3, 1, 1], [
        ([[F(1), F(0)], [F(1), F(0)], [F(1), F(0)]],
         [F(0), F(-1), F(-2)]),
        ([[F(1), F(-2), F(1)]], [F(0)]),
        ([[F(1)]], [F(0)]),
    ])                                   # HC1-A: tent on x1
    B1 = rp.Net([2, 1, 1, 1], [
        ([[F(0), F(0)]], [F(0)]),
        ([[F(0)]], [F(0)]),
        ([[F(0)]], [F(0)]),
    ])                                   # HC1-B: zero net
    A2 = rp.Net([2, 1, 1, 1], [
        ([[F(1), F(0)]], [F(0)]),
        ([[F(1)]], [F(0)]),
        ([[F(1)]], [F(0)]),
    ])                                   # HC2-A / HC3-A: relu(x1)
    B2 = rp.Net([2, 1, 1, 1], [
        ([[F(1), F(0)]], [F(0)]),
        ([[F(1)]], [F(0)]),
        ([[F(1)]], [F(1, 4)]),
    ])                                   # HC2-B: relu(x1) + 1/4
    B3 = rp.Net([2, 1, 1, 1], [
        ([[F(2), F(0)]], [F(0)]),
        ([[F(1, 2)]], [F(0)]),
        ([[F(1)]], [F(0)]),
    ])                                   # HC3-B: relu(relu(2x1)/2)
    return A1, B1, A2, B2, B3


HC_EXACT = {"HC1": F(1), "HC2": F(1, 4), "HC3": F(0)}


def smoke_battery():
    results = {}
    A1, B1, A2, B2, B3 = hc_nets()
    pairs = {"HC1": (A1, B1), "HC2": (A2, B2), "HC3": (A2, B3)}
    # root-equality: this lane's evaluator on the full box == the
    # parent's hand-frozen plain-IBP values
    for name, (A, B) in pairs.items():
        e = ibp_eps_box(A.layers, B.layers, ROOT_BOX)
        check(e == {"HC1": F(2), "HC2": F(9, 4), "HC3": F(2)}[name],
              f"{name}: root bound {e} != parent hand value")
        check(e >= HC_EXACT[name], f"{name}: root soundness {e} < exact")
    # HC-S1 (HC2, gate 1/2): 2 depth-1 negative leaves + 128 depth-4
    # leaves at width 1/4 (bound = 1/2 = gate => certified) = 130
    r = subdivide(A2.layers, B2.layers, F(1, 2), CAP)
    check(r["status"] == "certified" and r["partition"] == 130,
          f"HC-S1: {r['status']} partition {r['partition']} != 130")
    results["HC_S1"] = [r["status"], r["partition"]]
    # HC-S2 (HC2, gate 9/4): root 9/4 <= gate => 1 leaf
    r = subdivide(A2.layers, B2.layers, F(9, 4), CAP)
    check(r["status"] == "certified" and r["partition"] == 1,
          f"HC-S2: {r}")
    results["HC_S2"] = [r["status"], r["partition"]]
    # HC-S3 (HC2, gate 1/4 = exact, smoke cap 64): the a1 >= 0 side has
    # bound strictly > 1/4 at any width => infeasible at cap
    r = subdivide(A2.layers, B2.layers, F(1, 4), 64)
    check(r["status"] == "infeasible_cap",
          f"HC-S3: expected infeasible at cap 64, got {r}")
    results["HC_S3"] = [r["status"], r["partition"]]
    # HC-S4 (HC3 identity witness, gate 0, smoke cap 16): x1 <= 0
    # subboxes certify [0,0]; any subbox touching x1 > 0 has bound =
    # width > 0 => infeasible at cap, with certified leaves at bound 0
    r = subdivide(A2.layers, B3.layers, F(0), 16)
    check(r["status"] == "infeasible_cap" and r["max_leaf"] == "0",
          f"HC-S4: expected infeasible with zero-certified leaves, {r}")
    results["HC_S4"] = [r["status"], r["partition"]]
    # HC-S5 (HC1 tent, gate 2): root 2 <= 2 => 1 leaf
    r = subdivide(A1.layers, B1.layers, F(2), CAP)
    check(r["status"] == "certified" and r["partition"] == 1,
          f"HC-S5: {r}")
    results["HC_S5"] = [r["status"], r["partition"]]
    # HC4: the frozen quantization tie rule (verbatim)
    check(q_b(F(1, 256), 0) == 0, "HC4a")
    check(q_b(F(1, 2), 0) == 1, "HC4b (tie -> +inf)")
    check(q_b(F(-1, 2), 0) == 0, "HC4c (tie -> +inf)")
    check(q_b(F(3, 4), 1) == 1, "HC4d")
    check(q_b(F(1, 3), 1) == F(1, 2), "HC4e")
    results["HC4"] = [str(q_b(F(1, 256), 0)), str(q_b(F(1, 2), 0)),
                      str(q_b(F(-1, 2), 0)), str(q_b(F(3, 4), 1)),
                      str(q_b(F(1, 3), 1))]
    # RED-order: corrupted child order MUST NOT change the leaf count
    r = subdivide(A2.layers, B2.layers, F(1, 2), CAP, child_order="rev")
    check(r["status"] == "certified" and r["partition"] == 130,
          f"RED-order: canonical count changed under corrupted order: {r}")
    results["RED_order"] = [r["status"], r["partition"]]
    # RED-unsound (eager ReLU, HC1, gate 1/8): certifies 1 leaf at bound
    # 0 < exact 1 => the certificate-validity check MUST fire
    r = subdivide(A1.layers, B1.layers, F(1, 8), 64, eager=True)
    viol = (r["status"] == "certified"
            and r["partition"] == 1 and HC_EXACT["HC1"] > F(1, 8))
    check(viol, f"RED-unsound: eager rule did not produce a certificate "
                f"violating validity (r={r})")
    results["RED_unsound"] = [r["status"], r["partition"]]
    # RED-float: a float weight in a difference-net value path raises
    try:
        subdivide([([[0.5, F(0)]], [F(0)]), ([[F(1)]], [F(0)]),
                   ([[F(1)]], [F(0)])], B2.layers, F(1, 2), 64)
        check(False, "RED-float: float weight did not raise")
    except TypeError:
        check(True, "")
    results["RED_float"] = "raised"
    return results


# ---- corpus rebuild + loader controls (WP-H §1.1 / H033 verbatim) --------

def rebuild_corpus():
    frozen = json.load(open(os.path.join(
        ROOT, "experiments", "exp-024-trained-net-scale-probe",
        "results", "results-run3.json")))
    trained = {}
    for ti, task in enumerate(CEN.TASKS):
        X, y = CEN.make_task(task, 300, CEN.TASK_SEED[task])
        for ai, sizes in enumerate(CEN.ARCHS):
            for si in range(3):
                tag = f"{task}-a{ai}-s{si}"
                seed = 1000 + 100 * ti + 10 * ai + si
                Ws, bs = CEN.train_mlp(sizes, X, y, seed)
                net = CEN.rationalized_net(sizes, Ws, bs)
                drift = CEN.max_drift(net, Ws, bs)
                mse = float(((CEN.f_float(Ws, bs, X).ravel() - y) ** 2)
                            .mean())
                trained[tag] = {"sizes": list(sizes), "net": net,
                                "drift": drift, "mse": mse}
    random = {}
    for ai, sizes in enumerate(CEN.ARCHS):
        for si in range(3):
            tag = f"rnd-a{ai}-s{si}"
            seed = 7000 + 10 * ai + si
            net = CEN.random_net(sizes, seed)
            drift = CEN.max_drift(net, [np.array(
                [[float(x) for x in row] for row in W])
                for (W, b) in net.layers], [np.array(
                [float(x) for x in b]) for (W, b) in net.layers])
            random[tag] = {"sizes": list(sizes), "net": net,
                           "drift": drift, "mse": None}
    return frozen, trained, random


def loader_controls(frozen, trained, random):
    ft, fr = frozen["trained"], frozen["random"]
    check(set(trained.keys()) == set(ft.keys()),
          f"P1a: trained key set != frozen ({len(trained)} vs {len(ft)})")
    check(set(random.keys()) == set(fr.keys()),
          f"P1b: random key set != frozen ({len(random)} vs {len(fr)})")
    for tag, rec in trained.items():
        check(rec["sizes"] == ft[tag]["sizes"], f"P2: {tag} sizes")
        check(rec["drift"] == ft[tag]["drift_f"],
              f"P3: {tag} drift {rec['drift']!r} != frozen "
              f"{ft[tag]['drift_f']!r}")
        check(rec["drift"] <= 1.0 / 16.0, f"P3b: {tag} drift > 1/16")
        check(rec["mse"] == ft[tag]["final_mse"],
              f"P4: {tag} mse {rec['mse']!r} != frozen "
              f"{ft[tag]['final_mse']!r}")
    for tag, rec in random.items():
        check(rec["sizes"] == fr[tag]["sizes"], f"P2: {tag} sizes")
        check(rec["drift"] == fr[tag]["drift_f"],
              f"P3: {tag} drift {rec['drift']!r} != frozen "
              f"{fr[tag]['drift_f']!r}")
        check(rec["drift"] <= 1.0 / 16.0, f"P3b: {tag} drift > 1/16")


# ---- frozen-data import bars (P-import / P-class / P-import-H033) --------

def import_controls():
    wph = json.load(open(WPH))
    wpp1 = json.load(open(WPP1))
    h033 = json.load(open(H033))
    tr = wph["trained"]
    check(len(tr) == 36, f"P-import: {len(tr)} trained keys != 36")
    for tag, r in tr.items():
        check(len(r["curve"]) == 11, f"P-import: {tag} curve len")
        for i, c in enumerate(r["curve"]):
            check(c["b"] == i, f"P-import: {tag} curve[{i}] b={c['b']}")
            e = F(c["err"])
            assert isinstance(e, Fraction)
        for g, key in ((F(1, 16), "bytes_star_1_16"),
                       (F(1, 256), "bytes_star_1_256")):
            best = None
            for c in r["curve"]:
                if F(c["err"]) <= g:
                    if best is None or c["ent_bytes"] < best:
                        best = c["ent_bytes"]
            check(best == r[key],
                  f"P-import: {tag} {key} {r[key]} != derived {best}")
    const = set(wpp1["classification"]["const_tags"])
    check(len(const) == 14, f"P-class: {len(const)} const tags != 14")
    nonconst = sorted(set(tr.keys()) - const)
    check(len(nonconst) == 22, f"P-class: {len(nonconst)} nonconst != 22")
    check(len(const) + len(nonconst) == 36 and not (const & set(nonconst)),
          "P-class: 14 + 22 partition broken")
    # P-import-H033: the imported plain-IBP results integrity + the
    # two imports of every frozen quantity must agree exactly
    ht = h033["trained"]
    check(set(ht.keys()) == set(tr.keys()),
          "P-import-H033: h033 trained keys != wph trained keys")
    n_sflag = 0
    for tag, r in ht.items():
        check(len(r["per_b"]) == 11, f"P-import-H033: {tag} per_b len")
        for i, c in enumerate(r["per_b"]):
            check(c["b"] == i, f"P-import-H033: {tag} per_b[{i}] b")
            e = F(c["eps_ibp"])
            assert isinstance(e, Fraction)
            x = F(c["eps_exact"])
            assert isinstance(x, Fraction)
            check(c["sound"], f"P-import-H033: {tag} b={i} sound flag")
            n_sflag += 1
            check(c["eps_exact"] == tr[tag]["curve"][i]["err"],
                  f"P-import-H033: {tag} b={i} eps_exact disagrees "
                  f"between imports")
            check(c["ent_bytes"] == tr[tag]["curve"][i]["ent_bytes"],
                  f"P-import-H033: {tag} b={i} ent_bytes disagrees")
        e0 = [r["per_b"][b]["eps_ibp"] for b in (8, 9, 10)]
        check(e0[0] == e0[1] == e0[2],
              f"P-import-H033: {tag} eps_ibp not constant across b=8,9,10")
    check(h033["bars"]["nonconstant_tags"] == nonconst,
          "P-import-H033: h033 nonconst tags != wpp1-derived")
    check(sorted(h033["bars"]["constant_tags"]) == sorted(const),
          "P-import-H033: h033 const tags != wpp1-derived")
    return wph, h033, sorted(const), nonconst, n_sflag


# ---- the registered run ---------------------------------------------------

def lay_key(layers):
    return json.dumps([[[str(w) for w in row] for row in W]
                       for (W, b) in layers], sort_keys=True)


def compute_production():
    wph, h033, const_tags, nonconst, n_sflag = import_controls()
    frozen, trained, random = rebuild_corpus()
    loader_controls(frozen, trained, random)

    memo = {}
    ps_run_viol = []      # per-run soundness (P-S-run)
    ps2_run_viol = []     # certified => exact <= gate (P-S2-run)
    pr_run_viol = []      # per-run root == imported eps_IBP (P-R-run)
    n_runs = [0]
    n_evals_tot = [0]

    def run_sub(net_layers, cand_layers, gate, cap):
        key = (lay_key(net_layers), lay_key(cand_layers), str(gate), cap)
        if key not in memo:
            memo[key] = subdivide(net_layers, cand_layers, gate, cap)
            n_runs[0] += 1
            n_evals_tot[0] += memo[key]["n_evals"]
        return memo[key]

    # P-R-396 / P-S-396: root-box recompute on all 396 points (the
    # CHALLENGER quantity only; exact eps is never recomputed)
    pr396 = 0
    for tag in sorted(trained.keys()):
        net = trained[tag]["net"]
        for b in SWEEP:
            ql = quantize_layers(net.layers, b)
            root = ibp_eps_box(net.layers, ql, ROOT_BOX)
            imp_ibp = h033["trained"][tag]["per_b"][b]["eps_ibp"]
            imp_exact = F(wph["trained"][tag]["curve"][b]["err"])
            check(str(root) == imp_ibp,
                  f"P-R-396: {tag} b={b} root {root} != imported {imp_ibp}")
            check(root >= imp_exact, f"P-S-396: {tag} b={b} root < exact")
            pr396 += 1

    def scoped_budgets(tag):
        per_b = h033["trained"][tag]["per_b"]
        return sorted(SWEEP,
                      key=lambda b: (F(per_b[b]["eps_ibp"]), b))[:3]

    def gate_run(tag, b, net_layers, gate, cap):
        """One scoped subdivision point; returns the JSON row."""
        imp_ibp = h033["trained"][tag]["per_b"][b]["eps_ibp"]
        imp_exact_s = wph["trained"][tag]["curve"][b]["err"]
        ent = wph["trained"][tag]["curve"][b]["ent_bytes"]
        imp_exact = F(imp_exact_s)
        if imp_exact > gate:      # soundness-derived precondition
            return ["precondition", None, imp_ibp, imp_exact_s, ent]
        ql = quantize_layers(net_layers, b)
        r = run_sub(net_layers, ql, gate, cap)
        # per-run bars
        if F(r["root"]) != F(imp_ibp):
            pr_run_viol.append((tag, b, r["root"], imp_ibp))
        if F(r["root"]) < imp_exact:
            ps_run_viol.append((tag, b, "root", r["root"], imp_exact_s))
        if r["status"] == "certified":
            if imp_exact > gate:
                ps2_run_viol.append((tag, b, imp_exact_s))
            if r["max_leaf"] is not None and F(r["max_leaf"]) < imp_exact:
                ps_run_viol.append((tag, b, "leaf", r["max_leaf"],
                                     imp_exact_s))
            return ["certified", r["partition"], imp_ibp, imp_exact_s,
                    ent]
        return ["cap", r["partition"], imp_ibp, imp_exact_s, ent]

    rec = {"trained": {}}
    feas_minima = {}
    for tag in sorted(trained.keys()):
        net = trained[tag]["net"]
        scoped = scoped_budgets(tag)
        rows = []
        n_pre = n_cap = n_cert = 0
        min_leaves = None
        for b in scoped:
            row = gate_run(tag, b, net.layers, GATE, CAP)
            row = [b] + row
            rows.append(row)
            st = row[1]
            if st == "precondition":
                n_pre += 1
            elif st == "cap":
                n_cap += 1
            else:
                n_cert += 1
                if min_leaves is None or row[2] < min_leaves:
                    min_leaves = row[2]
        # exact-feasible budgets anywhere in the sweep (imported context)
        feas_anywhere = [b for b in SWEEP
                         if F(wph["trained"][tag]["curve"][b]["err"])
                         <= GATE]
        # identity datum: gate 0 at b = 8 (exact is EXACTLY 0 there)
        imp_e0 = h033["trained"][tag]["per_b"][8]["eps_ibp"]
        id_row = gate_run(tag, 8, net.layers, GATE_ID, CAP)
        rec["trained"][tag] = {
            "scoped_1_16": rows,
            "min_leaves_1_16": min_leaves,
            "n_precond_cap_cert": [n_pre, n_cap, n_cert],
            "exact_feasible_budgets": feas_anywhere,
            "identity_b8_gate0": id_row[0:2],
            "certified_constant": tag in set(const_tags),
        }
        if tag in nonconst:
            feas_minima[tag] = min_leaves

    # frozen bars (skeleton §7)
    n_infeas = sum(1 for t in nonconst if feas_minima[t] is None)
    minima = [feas_minima[t] for t in nonconst
              if feas_minima[t] is not None]
    median = statistics.median(minima) if minima else None
    n_pre_only = sum(
        1 for t in nonconst
        if feas_minima[t] is None
        and rec["trained"][t]["n_precond_cap_cert"][1] == 0)
    n_cap_inf = n_infeas - n_pre_only
    if n_infeas >= 1 or (len(minima) == 22 and median >= 4096):
        verdict = "DEEP"
    elif len(minima) == 22 and median <= 64:
        verdict = "CHEAP"
    else:
        verdict = "MIXED"
    id_rec = [rec["trained"][t]["identity_b8_gate0"] for t in
              sorted(rec["trained"].keys())]
    id_one = sum(1 for st, v in id_rec if st == "certified" and v == 1)
    id_cert_gt1 = sum(1 for st, v in id_rec if st == "certified" and v > 1)
    id_inf = sum(1 for st, v in id_rec if st != "certified")
    id_max = max((v for st, v in id_rec if st == "certified"), default=0)

    check(not ps_run_viol, f"P-S-run SOUNDNESS VIOLATED: {ps_run_viol[:5]}")
    check(not ps2_run_viol,
          f"P-S2-run CERTIFICATE INVALID: {ps2_run_viol[:5]}")
    check(not pr_run_viol,
          f"P-R-run ROOT != IMPORTED eps_IBP: {pr_run_viol[:5]}")

    rec["bars"] = {
        "gate": "1/16", "cap": CAP,
        "verdict_1_16": verdict,
        "n_infeasible_22": n_infeas,
        "n_feasible_22": 22 - n_infeas,
        "median_leaves_feasible": median,
        "feasible_minima": [feas_minima[t] for t in nonconst],
        "n_precondition_only_nets": n_pre_only,
        "n_cap_infeasible_nets": n_cap_inf,
        "identity": {"n_one_leaf": id_one, "n_certified_gt1": id_cert_gt1,
                      "n_infeasible": id_inf, "max_certified_leaves": id_max},
        "per_run": {"n_subdivision_runs": n_runs[0],
                    "total_evals": n_evals_tot[0],
                    "n_memo_hits_distinct_runs": len(memo)},
        "P_S_396": {"points": pr396},
        "P_R_396": {"points": pr396, "mismatches": len(pr_run_viol)},
        "P_import_H033_sound_flags": n_sflag,
        "nonconstant_tags": nonconst,
        "constant_tags": const_tags,
    }
    return rec


def writer(rec, meta):
    """Compact serialization: one line per top-level key, one line per
    trained net (line budget: results JSON + report <= 150 lines).
    Type asserts: every eps string parses as an exact Fraction."""
    for tag, r in rec["trained"].items():
        for row in r["scoped_1_16"]:
            e = F(row[3])
            assert isinstance(e, Fraction)
            x = F(row[4])
            assert isinstance(x, Fraction)
        st, v = r["identity_b8_gate0"]
        assert st in ("certified", "cap", "precondition")
    top = {"bars": rec["bars"], "meta": meta, "trained": rec["trained"]}
    lines = ["{"]
    for k in ("bars", "meta"):
        lines.append(f'  "{k}": '
                     + json.dumps(top[k], sort_keys=True,
                                  separators=(",", ":")) + ",")
    lines.append('  "trained": {')
    tags = sorted(top["trained"].keys())
    for i, tag in enumerate(tags):
        comma = "," if i < len(tags) - 1 else ""
        lines.append(f'    "{tag}": '
                     + json.dumps(top["trained"][tag], sort_keys=True,
                                  separators=(",", ":")) + comma)
    lines.append("  }")
    lines.append("}")
    text = "\n".join(lines) + "\n"
    assert json.loads(text) == top, "writer round-trip mismatch"
    return text


def main():
    t0 = time.time()
    date0 = subprocess.run(["date"], capture_output=True,
                           text=True).stdout.strip()
    print(f"H033c subdivision-depth executor — start {date0}")
    print(f"python {sys.version.split()[0]}, numpy {np.__version__}")
    print(f"skeleton commit {SKELETON_COMMIT}; gate 1/16; cap {CAP}")

    print("SMOKE BATTERY")
    s1 = smoke_battery()
    s2 = smoke_battery()
    check(json.dumps(s1, sort_keys=True) == json.dumps(s2, sort_keys=True),
          "smoke determinism: battery not byte-identical")
    print(f"smoke done: {N_CHECKS[0]} checks, {len(FAILS)} fails")
    print(f"smoke results: {json.dumps(s1, sort_keys=True)}")
    if FAILS:
        print("SMOKE FAILED — registered run NOT performed")
        sys.exit(1)

    print("REGISTERED RUN")
    rec1 = compute_production()
    ser1 = writer(rec1, {})
    print("determinism pass 2 ...")
    rec2 = compute_production()
    ser2 = writer(rec2, {})
    check(ser1 == ser2, "P7: production not byte-identical")

    date1 = subprocess.run(["date"], capture_output=True,
                           text=True).stdout.strip()
    meta = {
        "start_date": date0, "end_date": date1,
        "wall_sec": round(time.time() - t0, 1),
        "checks": N_CHECKS[0], "fails": len(FAILS),
        "skeleton_commit": SKELETON_COMMIT,
        "box": "[-2,2]^2", "gates": ["1/16", "0@b8"],
        "sweep": SWEEP, "cap": CAP,
        "estimate_basis": "207 us/eval measured 2026-11-22; "
                          "budget <= 30 CPU-min",
        "smoke": s1,
    }
    final = writer(rec1, meta)
    path = os.path.join(HERE, "results-h033c.json")
    with open(path, "w") as fh:
        fh.write(final)
    reparsed = json.load(open(path))
    check(reparsed == json.loads(final), "production write round-trip")

    print()
    print("=" * 64)
    b = rec1["bars"]
    print(f"VERDICT @1/16: {b['verdict_1_16']}")
    print(f"feasible {b['n_feasible_22']}/22; infeasible "
          f"{b['n_infeasible_22']} (precondition-only "
          f"{b['n_precondition_only_nets']}, cap "
          f"{b['n_cap_infeasible_nets']})")
    print(f"median leaf count over feasible minima: "
          f"{b['median_leaves_feasible']}")
    print(f"feasible minima: {b['feasible_minima']}")
    print(f"identity datum @b=8 gate 0: one-leaf {b['identity']['n_one_leaf']}"
          f", certified>1 {b['identity']['n_certified_gt1']}"
          f", infeasible {b['identity']['n_infeasible']}"
          f", max certified leaves {b['identity']['max_certified_leaves']}")
    print(f"subdivision runs {b['per_run']['n_subdivision_runs']}, "
          f"evals {b['per_run']['total_evals']}")
    print(f"P-R-396 {b['P_R_396']['points']} points, "
          f"{b['P_R_396']['mismatches']} mismatches; "
          f"P-S-run/P-S2-run/P-R-run violations 0/0/0 required")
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
