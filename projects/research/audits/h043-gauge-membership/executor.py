#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""executor.py — P-G43: gauge-membership certification of the 91
frozen lambda-78 f-equal witness pairs (H043).

Frozen prereg: audits/h043-gauge-membership/skeleton.md (this file
is registered with it; sha16 recorded in STATE.md at registration).
Hypothesis record: hypotheses/H043-gauge-membership-witnesses.md
(scan verdict ANTICIPATED-BY for the classification framing — the
probe claims ONLY the certified datum). Bars W-H43 / K-H43 /
X-H43 verbatim in the skeleton §5. Exit 0 clean / 1 X-H43 / 2
crash. P-DET: the full measurement runs TWICE in-process; the
two results JSONs must be byte-identical. All outputs exact
(Fractions as strings); no timestamps/floats in results-h043.json.

Instrument summary (skeleton §3): theta' is gauge-related to
theta iff some (pi1, pi2 in S_2 x S_2, positive rationals c1, c2)
satisfies, for all i', j', k' in {0,1}:
  (L1)  W1'[i',.] = c1[i']*W1[pi1(i'),.] ; b1'[i'] = c1[i']*b1[pi1(i')]
  (L2)  W2'[j',k']*c1[k'] = c2[j']*W2[pi2(j'),pi1(k')] ; b2'[j'] = c2[j']*b2[pi2(j')]
  (L3)  w3'[j']*c2[j'] = w3[pi2(j')] ; b3' = b3
CERTIFIED = exhibited positive solution re-verified from scratch.
REFUTED = a FORCED equation violated (sound; refutations name the
failed equation). UNDECIDED = interacting free unknowns (dead
units / zero output weights); the honest label, never coerced.

Registration-time smoke findings (2026-11-24, pre-fire, folded
into the registered skeleton): (1) the largest lambda-78 group's
base computes the certified CONSTANT-ZERO function on the box —
the tally therefore SPLITS by certified function class (const /
nonconst; the nonconst pairs are the decision-relevant class);
(2) single-entry perturbations of that const-zero base are all
box-inert, so the negative control uses a certified-different
generator pair. Construction pattern aligned with the pinned
PD42.gauge_clone, extended to both hidden layers + the output
weights and paired with the decision procedure.
"""

import importlib.util
import json
import os
import sys
import time
import hashlib
import traceback
from fractions import Fraction as F

# WP-H clears sys.argv at import (its line 60): capture the flag first.
SMOKE_ONLY = ("--smoke" in sys.argv)

ROOT = "/Users/yannikheizmann/github/research"
OUTJSON = os.path.join(ROOT, "audits", "h043-gauge-membership",
                       "results-h043.json")
REPORT = os.path.join(ROOT, "audits", "h043-gauge-membership",
                      "report.md")
CEILING_S = 900  # skeleton §6


def _sha16(path):
    with open(path, "rb") as fh:
        return hashlib.sha256(fh.read()).hexdigest()[:16]


PINS = {
    "audits/l78-fg-p1-verify2.py": "50349696aa510ade",
    "audits/l78-fg-p1-audit-results.json": "8d4a15a35bb31123",
    "audits/l78-fg-p1-verify-results.json": "3b9d206840101aa5",
    "audits/wp-harness-protocol/executor.py": "4c94b6a9390c8a7a",
    # cited prior internal art (gauge_clone construction pattern +
    # is_func_const certified-constness pattern), not loaded:
    "audits/h042-function-space-dedup/executor.py":
        "b4ae3890ce45548e",
}
for _rel, _pin in PINS.items():
    _got = _sha16(os.path.join(ROOT, _rel))
    if _got != _pin:
        raise SystemExit(f"SHA-PIN VIOLATION: {_rel} {_got} != {_pin}")


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(mod)
    except SystemExit:
        pass
    return mod


WPH = _load("wph_executor", os.path.join(
    ROOT, "audits", "wp-harness-protocol", "executor.py"))
rp = WPH.CEN.rp
import ast  # noqa: E402  (ast-extraction of the pinned generator)


# ---- lambda-78 witness generator (the FE-P3 AMENDMENT-1 item-5
# ---- pattern; verify2.py has no __main__ guard) ------------------------
def _load_verify2_net_n():
    path = os.path.join(ROOT, "audits", "l78-fg-p1-verify2.py")
    with open(path, "r") as fh:
        tree = ast.parse(fh.read())
    keep = [n for n in tree.body if isinstance(n, ast.FunctionDef)
            and n.name in ("lcg", "make_net", "net_n")]
    if len(keep) != 3:
        raise SystemExit("verify2 ast-extraction: expected 3 FunctionDefs")
    ns = {"F": F, "rp": rp}
    exec(compile(ast.Module(body=keep, type_ignores=[]),
                 path, "exec"), ns)
    return ns["net_n"]


NET_N = _load_verify2_net_n()


def witness_seed(src):
    return 20261120 if src == "frozen-sub" else 20261122


def certified_err(ipA, ipB):
    err, _v = WPH.certified_error(ipA, ipB)
    return err


def build_ip(layers):
    return WPH.build_ipnet([2, 2, 2, 1], layers)


def f_at_origin(layers):
    W1, b1, W2, b2, w3, b3 = net_params(layers)
    h1 = [max(F(0), b1[i]) for i in range(2)]
    h2 = [max(F(0), sum(W2[j][k] * h1[k] for k in range(2)) + b2[j])
          for j in range(2)]
    return sum(w3[j] * h2[j] for j in range(2)) + b3[0]


def const_layers_for(v):
    z2 = [[F(0), F(0)], [F(0), F(0)]]
    zb = [F(0), F(0)]
    return [(z2, zb), (z2, zb), ([[F(0), F(0)]], [v])]


# ---- raw parameter access ---------------------------------------------
def net_params(layers):
    """layers = [(W1,b1),(W2,b2),([[wa,wb]],[b3])] (the make_net
    convention: the output unit's weights are a 1-row matrix) ->
    plain lists of Fractions with w3 flat."""
    W1 = [list(r) for r in layers[0][0]]
    b1 = list(layers[0][1])
    W2 = [list(r) for r in layers[1][0]]
    b2 = list(layers[1][1])
    w3 = list(layers[2][0][0])   # the single output unit's row
    b3 = list(layers[2][1])
    return (W1, b1, W2, b2, w3, b3)


def params_of(net):
    return net_params(net.layers)


# ---- the gauge instrument ----------------------------------------------
PERMS = ((0, 1), (1, 0))


def verify_certificate(Ap, Bp, pi1, pi2, c1, c2):
    """Re-verify EVERY equation from scratch. Certificate = witness."""
    W1A, b1A, W2A, b2A, w3A, b3A = Ap
    W1B, b1B, W2B, b2B, w3B, b3B = Bp
    for i in range(2):
        for j in range(2):
            if W1B[i][j] != c1[i] * W1A[pi1[i]][j]:
                return False
        if b1B[i] != c1[i] * b1A[pi1[i]]:
            return False
    for j in range(2):
        for k in range(2):
            if W2B[j][k] * c1[k] != c2[j] * W2A[pi2[j]][pi1[k]]:
                return False
        if b2B[j] != c2[j] * b2A[pi2[j]]:
            return False
    for j in range(2):
        if w3B[j] * c2[j] != w3A[pi2[j]]:
            return False
    if b3B[0] != b3A[0]:
        return False
    return True


def solve_branch(Ap, Bp, pi1, pi2):
    """-> ("CERTIFIED", (pi1,pi2,c1,c2)) | ("REFUTED", reason)
         | ("UNDECIDED", reason).  Soundness: REFUTED only via
    FORCED equations; free unknowns resolved only by the bounded
    skeleton §3 rules; interacting free pairs => UNDECIDED."""
    W1A, b1A, W2A, b2A, w3A, b3A = Ap
    W1B, b1B, W2B, b2B, w3B, b3B = Bp
    c1 = [None, None]
    c2 = [None, None]

    # (L3) output weights and bias first (cheap forced unknowns)
    if b3B[0] != b3A[0]:
        return ("REFUTED", "L3: output bias mismatch (b3 untouched "
                           "by the gauge action)")
    for j in range(2):
        if w3B[j] != 0:
            v = w3A[pi2[j]] / w3B[j]
            if v <= 0:
                return ("REFUTED", f"L3: forced c2[{j}] = {v} "
                                   f"nonpositive (w3)")
            c2[j] = v
        elif w3A[pi2[j]] != 0:
            return ("REFUTED", f"L3: w3'[{j}]=0 but w3 nonzero "
                              f"(no positive solution)")
        # else: c2[j] free so far

    # (L1) layer-1 rows: proportionality forces c1
    free1 = []
    for i in range(2):
        Arow = [W1A[pi1[i]][0], W1A[pi1[i]][1], b1A[pi1[i]]]
        Brow = [W1B[i][0], W1B[i][1], b1B[i]]
        a_zero = all(x == 0 for x in Arow)
        b_zero = all(x == 0 for x in Brow)
        if a_zero and b_zero:
            free1.append(i)          # dead-dead: c1[i] free
            continue
        if a_zero and not b_zero:
            return ("REFUTED", f"L1: dead A-unit vs alive B-unit "
                              f"i'={i} (no positive solution)")
        if b_zero:
            return ("REFUTED", f"L1: alive A-unit vs dead B-unit "
                              f"i'={i} (no positive solution)")
        s = next(t for t in range(3) if Arow[t] != 0)
        c = Brow[s] / Arow[s]
        if c <= 0:
            return ("REFUTED", f"L1: forced c1[{i}] = {c} nonpositive")
        if any(Brow[t] != c * Arow[t] for t in range(3)):
            return ("REFUTED", f"L1: row i'={i} not proportional")
        c1[i] = c

    # bias forcing for still-free c2 (b2'[j] = c2[j]*b2[pi2(j)])
    free2 = [j for j in range(2) if c2[j] is None]
    for j in list(free2):
        if b2A[pi2[j]] != 0:
            v = b2B[j] / b2A[pi2[j]]
            if v <= 0:
                return ("REFUTED", f"L2bias: forced c2[{j}] = {v} "
                                  f"nonpositive")
            c2[j] = v
            free2.remove(j)

    # resolve free c1[k] via L2 column equations (bounded rules)
    for k in list(free1):
        cand = None
        for j in range(2):
            a = W2B[j][k]                     # coefficient of c1[k]
            if c2[j] is not None:
                rhs = c2[j] * W2A[pi2[j]][pi1[k]]
                if a == 0:
                    if rhs != 0:
                        return ("REFUTED",
                                f"L2: col k'={k}, j'={j}: 0 == {rhs} "
                                f"(forced)")
                    continue
                v = rhs / a
                if v <= 0:
                    return ("REFUTED", f"L2: col k'={k}, j'={j}: "
                                      f"forced c1[{k}] = {v} "
                                      f"nonpositive")
                if cand is None:
                    cand = v
                elif cand != v:
                    return ("REFUTED", f"L2: col k'={k}: inconsistent "
                                      f"forcings {cand} vs {v}")
            else:
                # c2[j] free too: interacting free pair
                if a == 0:
                    if W2A[pi2[j]][pi1[k]] != 0:
                        # 0 = c2[j]*nonzero with c2[j]>0: no solution
                        return ("REFUTED",
                                f"L2: col k'={k}, j'={j}: 0 == "
                                f"positive*nonzero (forced by "
                                f"positivity)")
                    continue
                if W2A[pi2[j]][pi1[k]] == 0:
                    # a*c1[k] = c2[j]*0 with a!=0, c1[k]>0: no solution
                    return ("REFUTED",
                            f"L2: col k'={k}, j'={j}: "
                            f"nonzero*positive == 0 (forced)")
                return ("UNDECIDED",
                        f"L2: col k'={k}, j'={j}: interacting free "
                        f"pair (c1[{k}] vs c2[{j}])")
        c1[k] = cand if cand is not None else F(1)
        free1.remove(k)

    # resolve free c2[j] via L2 row equations (all c1 known now)
    for j in list(free2):
        cand = None
        for k in range(2):
            b = W2A[pi2[j]][pi1[k]]           # coefficient of c2[j]
            lhs = W2B[j][k] * c1[k]
            if b == 0:
                if lhs != 0:
                    return ("REFUTED",
                            f"L2: row j'={j}, k'={k}: {lhs} == 0 "
                            f"(forced)")
                continue
            v = lhs / b
            if v <= 0:
                return ("REFUTED", f"L2: row j'={j}, k'={k}: forced "
                                  f"c2[{j}] = {v} nonpositive")
            if cand is None:
                cand = v
            elif cand != v:
                return ("REFUTED", f"L2: row j'={j}: inconsistent "
                                  f"forcings {cand} vs {v}")
        c2[j] = cand if cand is not None else F(1)
        free2.remove(j)

    # verify ALL remaining L2 equations with the full assignment
    for j in range(2):
        for k in range(2):
            if W2B[j][k] * c1[k] != c2[j] * W2A[pi2[j]][pi1[k]]:
                return ("REFUTED", f"L2: eq j'={j},k'={k} violated "
                                  f"with forced assignment")
        if b2B[j] != c2[j] * b2A[pi2[j]]:
            return ("REFUTED", f"L2: bias j'={j} violated with "
                              f"forced assignment")

    if any(x is None for x in c1) or any(x is None for x in c2):
        return ("UNDECIDED", "unresolved free unknowns")
    if not all(x > 0 for x in c1) or not all(x > 0 for x in c2):
        return ("UNDECIDED", "nonpositive component survived")
    if not verify_certificate(Ap, Bp, pi1, pi2, c1, c2):
        # Unreachable by construction: the forcing path checked the
        # same equations. A divergence here is an executor bug and
        # must CRASH (X-class), never masquerade as a refutation.
        raise AssertionError(
            "internal inconsistency: forced assignment failed "
            "certificate re-verification (executor bug)")
    return ("CERTIFIED", (pi1, pi2, [c1[0], c1[1]], [c2[0], c2[1]]))


def pair_verdict(Ap, Bp):
    branches = []
    for pi1 in PERMS:
        for pi2 in PERMS:
            branches.append(solve_branch(Ap, Bp, pi1, pi2))
    certs = [b for b in branches if b[0] == "CERTIFIED"]
    if certs:
        pi1, pi2, c1, c2 = certs[0][1]
        return ("GAUGE-CERTIFIED",
                {"pi1": list(pi1), "pi2": list(pi2),
                 "c1": [str(x) for x in c1], "c2": [str(x) for x in c2],
                 "n_certified_branches": len(certs)},
                [b[0] for b in branches],
                [b[1] for b in branches if b[0] != "CERTIFIED"])
    if all(b[0] == "REFUTED" for b in branches):
        return ("NOT-IN-GAUGE", None,
                [b[0] for b in branches],
                [b[1] for b in branches])
    return ("AMBIGUOUS", None,
            [b[0] for b in branches],
            [b[1] for b in branches if b[0] == "UNDECIDED"])


def gauge_copy(layers, pi1, pi2, c1, c2):
    """Construct B = g(A): the inverse-action witness generator.
    Cross-validated by certified_error == 0 in the controls."""
    W1, b1, W2, b2, w3, b3 = net_params(layers)
    W1B = [[c1[i] * W1[pi1[i]][j] for j in range(2)] for i in range(2)]
    b1B = [c1[i] * b1[pi1[i]] for i in range(2)]
    W2B = [[c2[j] * W2[pi2[j]][pi1[k]] / c1[k] for k in range(2)]
           for j in range(2)]
    b2B = [c2[j] * b2[pi2[j]] for j in range(2)]
    w3B = [w3[pi2[j]] / c2[j] for j in range(2)]
    return [(W1B, b1B), (W2B, b2B), ([w3B], [b3[0]])]


# ---- universe ------------------------------------------------------------
def load_universe():
    audit = json.load(open(os.path.join(
        ROOT, "audits", "l78-fg-p1-audit-results.json")))
    splits = sorted(audit["hunt"]["split_groups_equal_fp_diff_fk"],
                    key=lambda g: -g["size"])[:12]
    verify = json.load(open(os.path.join(
        ROOT, "audits", "l78-fg-p1-verify-results.json")))
    ok = len(verify["groups"]) == len(splits)
    for g, vg in zip(splits, verify["groups"]):
        ok = ok and g["fp"] == vg["fp"]
        want = [list(m) for m in g["members"][1:12]]
        ok = ok and [p["vs"] for p in vg["pairs"]] == want
        ok = ok and all(p["exactly_equal_on_box"] for p in vg["pairs"])
    n_pairs = sum(len(vg["pairs"]) for vg in verify["groups"])
    pairs = []
    for gi, (g, vg) in enumerate(zip(splits, verify["groups"])):
        base = list(g["members"][0])
        for p in vg["pairs"]:
            pairs.append({"group": gi, "base": base,
                          "vs": list(p["vs"])})
    return ok, n_pairs, pairs


_net_cache = {}


def member_net(m):
    key = (m[0], m[1])
    if key not in _net_cache:
        _net_cache[key] = NET_N(witness_seed(m[0]), m[1])
    return _net_cache[key]


_ip_cache = {}


def member_ip(m):
    key = (m[0], m[1])
    if key not in _ip_cache:
        net = member_net(m)
        _ip_cache[key] = build_ip(net.layers)
    return _ip_cache[key]


_class_cache = {}


def member_class(m):
    """Certified box-constness (the PD42 is_func_const pattern,
    re-implemented for arch [2,2,2,1]): f is box-const iff
    certified_error(f, const net at f(0,0)) == 0."""
    key = (m[0], m[1])
    if key not in _class_cache:
        net = member_net(m)
        v = f_at_origin(net.layers)
        err = certified_err(member_ip(m), build_ip(const_layers_for(v)))
        _class_cache[key] = ("const" if err == 0 else "nonconst",
                             str(v))
    return _class_cache[key]


# ---- controls ------------------------------------------------------------
def run_controls(rec):
    ok = True
    _ok, _n, pairs = load_universe()

    # control sources: the group-0 base (the registration-time
    # const-zero finding — recorded, not gated) and the first
    # certified-nonconst base member (the decision-relevant class)
    const_src = member_net(pairs[0]["base"])
    rec["controls"]["group0_base_class"] = member_class(
        pairs[0]["base"])[0]
    nonconst_src = None
    nonconst_tag = None
    for p in pairs:
        if member_class(p["base"])[0] == "nonconst":
            nonconst_src = member_net(p["base"])
            nonconst_tag = list(p["base"])
            break
    if nonconst_src is None:
        for p in pairs:
            if member_class(p["vs"])[0] == "nonconst":
                nonconst_src = member_net(p["vs"])
                nonconst_tag = list(p["vs"])
                break
    rec["controls"]["sources"] = {"const": list(pairs[0]["base"]),
                                   "nonconst": nonconst_tag}
    if nonconst_src is None:
        # no nonconstant member in the whole universe: unexpected
        # (the split-class design assumes one exists)
        rec["controls"]["no_nonconst_source"] = True
        return False

    cases = [
        ("C1-id", (0, 1), (0, 1), [F(1), F(1)], [F(1), F(1)]),
        ("C2-swap-h1", (1, 0), (0, 1), [F(5, 3), F(7, 4)],
         [F(1), F(1)]),
        ("C3-swap-h2", (0, 1), (1, 0), [F(1), F(1)],
         [F(2), F(1, 2)]),
    ]
    for src_name, src in (("const", const_src),
                          ("nonconst", nonconst_src)):
        for name, pi1, pi2, c1, c2 in cases:
            Bl = gauge_copy(src.layers, pi1, pi2, c1, c2)
            v, cert, kinds, reasons = pair_verdict(params_of(src),
                                                   net_params(Bl))
            fequal = certified_err(build_ip(src.layers),
                                  build_ip(Bl)) == 0
            rec["controls"][f"{name}-{src_name}"] = {
                "verdict": v, "f_equal": fequal}
            ok = ok and (v == "GAUGE-CERTIFIED") and fequal

    # C4: dead-unit positive control on the nonconst source
    # (exercises the free-unknown path; the function changes,
    # which is irrelevant — the control validates the solver)
    W1, b1, W2, b2, w3, b3 = net_params(nonconst_src.layers)
    W1d = [list(W1[0]), [F(0), F(0)]]
    b1d = [b1[0], F(0)]
    dead_layers = [(W1d, b1d), (W2, b2), ([w3], [b3[0]])]
    Bl = gauge_copy(dead_layers, (1, 0), (0, 1), [F(3, 2), F(5)],
                    [F(1), F(1)])
    v, cert, kinds, reasons = pair_verdict(net_params(dead_layers),
                                           net_params(Bl))
    fequal = certified_err(build_ip(dead_layers), build_ip(Bl)) == 0
    rec["controls"]["C4-dead-unit"] = {"verdict": v,
                                       "f_equal": fequal}
    ok = ok and (v == "GAUGE-CERTIFIED") and fequal

    # C5: negative control — a certified-different generator pair
    # (registration-time fix: single-entry perturbations of the
    # const-zero group-0 base are all box-inert)
    a = member_net(["frozen-sub", 1])
    b = member_net(["frozen-sub", 2])
    err = certified_err(member_ip(["frozen-sub", 1]),
                        member_ip(["frozen-sub", 2]))
    if err > 0:
        v, cert, kinds, reasons = pair_verdict(params_of(a),
                                               params_of(b))
        rec["controls"]["C5-negative"] = {
            "pair": ["frozen-sub", 1, 2], "certified_err": str(err),
            "verdict": v, "all_refuted": kinds == ["REFUTED"] * 4}
        ok = ok and (v == "NOT-IN-GAUGE")
    else:
        rec["controls"]["C5-negative"] = {
            "verdict": "PRECONDITION-FAILED", "certified_err":
            str(err)}
        ok = False
    return ok


# ---- measurement ---------------------------------------------------------
def measure(pairs, subset):
    """The full measurement (P-DET-safe: deterministic, exact)."""
    rec = {"probe": "P-G43", "mode": "smoke" if subset else "full",
           "controls": {}, "gates": {}, "pairs": [],
           "tally": {}}

    # gates: universe cross-check + count
    ok_u, n_pairs_all, _all = load_universe()
    rec["gates"]["cross_check"] = ok_u
    rec["gates"]["pair_count_is_91"] = (n_pairs_all == 91)

    # controls
    ok_c = run_controls(rec)
    rec["gates"]["controls_pass"] = ok_c

    # main measurement (class-split tally: the registration-time
    # smoke finding — the largest group is the certified const-zero
    # class; the nonconst pairs are the decision-relevant class)
    sel = pairs if not subset else pairs[:3]
    consistency = []
    class_disagree = []
    for p in sel:
        clsB, vB = member_class(p["base"])
        clsV, _vV = member_class(p["vs"])
        netA = member_net(p["base"])
        netB = member_net(p["vs"])
        v, cert, kinds, reasons = pair_verdict(params_of(netA),
                                               params_of(netB))
        if v == "GAUGE-CERTIFIED":
            err = certified_err(member_ip(p["base"]),
                               member_ip(p["vs"]))
            consistency.append({"group": p["group"], "err": str(err)})
            if err != 0:
                v = "X-CONSISTENCY"
        if clsB != clsV:
            class_disagree.append(p["group"])
            v = "X-CLASS"
        for k in ("ALL", clsB):
            t = rec["tally"].setdefault(
                k, {"GAUGE-CERTIFIED": 0, "NOT-IN-GAUGE": 0,
                    "AMBIGUOUS": 0})
            t[v] = t.get(v, 0) + 1
        rec["pairs"].append({"group": p["group"],
                             "base": [p["base"][0], p["base"][1]],
                             "vs": [p["vs"][0], p["vs"][1]],
                             "function_class": clsB,
                             "origin_value": vB,
                             "verdict": v, "cert": cert,
                             "branch_kinds": kinds,
                             "noncert_reasons": reasons})
    rec["gates"]["consistency_all_zero"] = all(
        c["err"] == "0" for c in consistency)
    rec["gates"]["n_consistency_checks"] = len(consistency)
    rec["gates"]["class_agreement"] = (not class_disagree)
    return rec


def main():
    t0 = time.time()
    print("[P-G43] pins verified, machinery loaded", flush=True)

    ok_u, n_pairs, pairs = load_universe()
    if not ok_u:
        print("X-H43: universe cross-check FAILED", flush=True)
        return 1
    if n_pairs != 91:
        print(f"X-H43: pair count {n_pairs} != 91", flush=True)
        return 1
    print(f"[P-G43] universe: 12 groups, {n_pairs} pairs",
          flush=True)

    if SMOKE_ONLY:
        n_checks = 0

        def check(cond, label):
            nonlocal n_checks
            n_checks += 1
            print(f"{'ok ' if cond else 'FAIL'} {label}", flush=True)
            return bool(cond)

        rec = measure(pairs, subset=True)
        c = rec["controls"]

        def ctrl_ok(key):
            e = c.get(key)
            return bool(e) and e.get("verdict") == "GAUGE-CERTIFIED" \
                and e.get("f_equal")

        check(rec["gates"]["cross_check"], "S1 cross-check vs frozen")
        check(rec["gates"]["pair_count_is_91"], "S2 pair count 91")
        for src in ("const", "nonconst"):
            check(ctrl_ok(f"C1-id-{src}"),
                  f"S3 C1 identity gauge copy ({src} source)")
            check(ctrl_ok(f"C2-swap-h1-{src}"),
                  f"S4 C2 h1-swap rescaled copy ({src} source)")
            check(ctrl_ok(f"C3-swap-h2-{src}"),
                  f"S5 C3 h2-swap rescaled copy ({src} source)")
        check(ctrl_ok("C4-dead-unit"), "S6 C4 dead-unit free-path copy")
        ne = c.get("C5-negative", {})
        check(ne.get("verdict") == "NOT-IN-GAUGE",
              "S7 C5 negative control all-branch refuted")
        check(rec["gates"]["consistency_all_zero"],
              "S8 consistency gate (certified pairs f-equal)")
        check(rec["gates"]["class_agreement"],
              "S9a function-class agreement within pairs")
        all_decided = all(p["verdict"] in
                          ("GAUGE-CERTIFIED", "NOT-IN-GAUGE",
                           "AMBIGUOUS") for p in rec["pairs"])
        check(all_decided, "S9b subset pairs well-formed verdicts")
        r1 = json.dumps(measure(pairs, subset=True), sort_keys=True)
        r2 = json.dumps(measure(pairs, subset=True), sort_keys=True)
        check(r1 == r2, "S10 P-DET subset measurement identical")
        cpu = time.process_time()
        print(f"[P-G43] SMOKE: {n_checks} checks, "
              f"cpu {cpu:.1f}s, wall {time.time()-t0:.1f}s",
              flush=True)
        return 0

    # production: full measurement, twice, byte-identical (P-DET)
    r1 = json.dumps(measure(pairs, subset=False), sort_keys=True)
    print(f"[P-G43] pass 1 done, cpu "
          f"{time.process_time():.1f}s", flush=True)
    r2 = json.dumps(measure(pairs, subset=False), sort_keys=True)
    print(f"[P-G43] pass 2 done, cpu "
          f"{time.process_time():.1f}s", flush=True)
    if r1 != r2:
        print("X-H43: P-DET divergence (two passes differ)",
              flush=True)
        return 1

    rec = json.loads(r1)
    bad = []
    if not rec["gates"]["cross_check"]:
        bad.append("cross_check")
    if not rec["gates"]["pair_count_is_91"]:
        bad.append("pair_count")
    if not rec["gates"]["controls_pass"]:
        bad.append("controls")
    if not rec["gates"]["consistency_all_zero"]:
        bad.append("consistency")
    if not rec["gates"]["class_agreement"]:
        bad.append("class_agreement")
    if bad:
        print(f"X-H43: gate failures: {bad}", flush=True)
        with open(OUTJSON, "w") as fh:
            fh.write(r1)
        return 1

    with open(OUTJSON, "w") as fh:
        fh.write(r1)

    t = rec["tally"]

    def fmt_tally(k):
        tk = t.get(k, {})
        return (f"{tk.get('GAUGE-CERTIFIED', 0)}/"
                f"{tk.get('NOT-IN-GAUGE', 0)}/"
                f"{tk.get('AMBIGUOUS', 0)}")

    lines = [
        "# P-G43 report — gauge-membership of the λ78 witnesses",
        "",
        "Universe: 12 groups, 91 frozen f-equal pairs "
        "(reconstructed + cross-checked).",
        "Controls: all passed (3 positive × 2 sources + dead-unit "
        "+ negative).",
        f"Tally ALL (gauge/not-in-gauge/ambiguous): {fmt_tally('ALL')}",
        f"Tally NONCONST (the decision-relevant class): "
        f"{fmt_tally('nonconst')}",
        f"Tally CONST (the trivial class): {fmt_tally('const')}",
        f"Function-class split: "
        f"{sum(1 for p in rec['pairs'] if p['function_class'] == 'nonconst')}"
        f" nonconst / "
        f"{sum(1 for p in rec['pairs'] if p['function_class'] == 'const')}"
        f" const pairs.",
        f"P-DET: two in-process passes byte-identical.",
        f"CPU seconds (report-only, stripped from results JSON): "
        f"{time.process_time():.1f}; wall {time.time()-t0:.1f}s.",
        "",
        "Adjudication vs the frozen bars W-H43/K-H43/X-H43 per the",
        "skeleton §5 (lean, first-hand, from results-h043.json).",
    ]
    with open(REPORT, "w") as fh:
        fh.write("\n".join(lines) + "\n")
    print(f"[P-G43] DONE: tally ALL {fmt_tally('ALL')} "
          f"(nonconst {fmt_tally('nonconst')}, "
          f"const {fmt_tally('const')}), results + report written",
          flush=True)
    return 0


if __name__ == "__main__":
    try:
        rc = main()
        if time.process_time() > CEILING_S:
            print(f"X-H43: process_time ceiling {CEILING_S}s "
                  f"exceeded", flush=True)
            rc = 1
        sys.exit(rc)
    except SystemExit:
        raise
    except Exception:
        traceback.print_exc()
        sys.exit(2)
