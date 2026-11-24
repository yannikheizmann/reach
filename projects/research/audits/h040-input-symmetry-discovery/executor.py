#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""executor.py — P-S40 exact affine input-symmetry discovery via
function-side fold-set automorphisms (frozen prereg:
audits/h040-input-symmetry-discovery/skeleton.md, committed
BEFORE this run). The instrument is IMPORTED, never
re-transcribed: WP-H (build_ipnet, certified_error, rebuild_corpus,
loader_controls), the frozen exp-018 machinery R (build — the
function-side fold set: walls enter ONLY from adjacent cells
with DIFFERING affine terms, the Grigsby design rule), the
frozen exp-013 module (the 408-net ν-family constructor), and
the P-D42 executor (the certified functional-constness test).
All imports sha-pinned (the skeleton's pins; drift = exit before
any measurement). Two-stage design: stage 1 fold-set preservation
(the discovery filter, DATA only); stage 2 the certified
certificate sup_{box} |f(Ax) - f(x)| == 0 (ground truth, run for
ALL net x candidate pairs). Candidate group = B2, the 8 signed
coordinate permutations (declared scope). Bars W-S40 / K-S40 /
X-S40 per the skeleton. Exact Fractions throughout (floats only:
wall-clock timing, display rounding). Exit 0 clean / 1
registered FAIL / 2 crash (executor-CRASH.txt, no results)."""

import hashlib
import json
import os
import sys
import time
import traceback
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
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


def _sha16(path):
    with open(path, "rb") as fh:
        return hashlib.sha256(fh.read()).hexdigest()[:16]


# ---- frozen imports, sha-pinned (skeleton §pins) --------------------------
PINS = {
    "audits/wp-harness-protocol/executor.py": "4c94b6a9390c8a7a",
    "experiments/exp-018-exact-rep-efficiency/reps.py":
        "25b56075435dc402",
    "experiments/exp-013-nu-family-phase-diagram/run_exp013.py":
        "1ca299738abdd867",
    "audits/h042-function-space-dedup/executor.py":
        "b4ae3890ce45548e",
}
for _rel, _pin in PINS.items():
    _got = _sha16(os.path.join(ROOT, _rel))
    if _got != _pin:
        raise SystemExit(f"SHA-PIN VIOLATION: {_rel} {_got} != {_pin}")

WPH = _load("wph_executor", os.path.join(
    ROOT, "audits", "wp-harness-protocol", "executor.py"))
PD42 = _load("pd42_executor", os.path.join(
    ROOT, "audits", "h042-function-space-dedup", "executor.py"))
M13 = _load("run_exp013", os.path.join(
    ROOT, "experiments", "exp-013-nu-family-phase-diagram",
    "run_exp013.py"))
R = WPH.R
rp = WPH.CEN.rp

# ---- the candidate group B2 (declared scope; 8 signed perms) --------------
B2 = [
    ("id", [[F(1), F(0)], [F(0), F(1)]]),
    ("neg1", [[F(-1), F(0)], [F(0), F(1)]]),
    ("neg2", [[F(1), F(0)], [F(0), F(-1)]]),
    ("neg12", [[F(-1), F(0)], [F(0), F(-1)]]),
    ("swap", [[F(0), F(1)], [F(1), F(0)]]),
    ("swap*neg1", [[F(0), F(1)], [F(-1), F(0)]]),
    ("swap*neg2", [[F(0), F(-1)], [F(1), F(0)]]),
    ("swap*neg12", [[F(0), F(-1)], [F(-1), F(0)]]),
]
ALL_LABELS = [lab for lab, _ in B2]


# ---- helpers ----------------------------------------------------------------

def mapped_line(A, w):
    """Image of fold line (a, c) under x -> Ax (A orthogonal:
    image normal = Aa, same offset); re-canonicalized."""
    a1, a2, c = F(w[0]), F(w[1]), F(w[2])
    na1 = F(A[0][0]) * a1 + F(A[0][1]) * a2
    na2 = F(A[1][0]) * a1 + F(A[1][1]) * a2
    return R.canonical_line(na1, na2, c)


def stage1(S, A):
    """Fold-set preservation (the discovery filter)."""
    return {mapped_line(A, w) for w in S} == set(S)


def compose_layers(net, A):
    """f o A: precompose the input layer, W1 <- W1·A (exact)."""
    W1, b1 = net.layers[0]
    newW1 = [[sum(F(W1[i][j]) * F(A[j][k]) for j in range(2))
              for k in range(2)] for i in range(len(W1))]
    layers = [(newW1, [F(x) for x in b1])]
    for (W, b) in net.layers[1:]:
        layers.append(([[F(x) for x in row] for row in W],
                       [F(x) for x in b]))
    return layers


def control_nets():
    zero, one = F(0), F(1)
    nets = {}
    nets["C-SWAP"] = rp.Net([2, 1, 1, 1], [
        ([[one, one]], [F(-1)]),
        ([[F(2)]], [zero]),
        ([[one]], [F(1, 4)])])
    nets["C-ABS1"] = rp.Net([2, 2, 1, 1], [
        ([[one, zero], [F(-1), zero]], [zero, zero]),
        ([[one, one]], [F(-1)]),
        ([[F(2)]], [F(1, 4)])])
    nets["C-ABS2"] = rp.Net([2, 4, 1, 1], [
        ([[one, zero], [F(-1), zero], [zero, one],
          [zero, F(-1)]], [zero, zero, zero, zero]),
        ([[one, one, one, one]], [F(-1)]),
        ([[F(2)]], [F(1, 4)])])
    nets["C-NEG"] = rp.Net([2, 2, 1, 1], [
        ([[one, F(2)], [F(3), one]], [F(1, 2), F(-1)]),
        ([[F(2), F(-1)]], [F(1, 4)]),
        ([[F(3)]], [F(-2)])])
    return nets


EXPECTED_CTRL = {
    "C-SWAP": {"id", "swap"},
    "C-ABS1": {"id", "neg1", "neg2", "neg12"},
    "C-ABS2": set(ALL_LABELS),
    # C-NEG: no pencil group claim — agreement datum only
}


# ---- smoke battery (hand pins; registered run proceeds only if clean) -----

def smoke():
    print("== smoke: P-S40 frozen hand pins ==")
    nets = control_nets()
    # (a) direct-eval pencil pins on the controls
    pins = [
        ("C-SWAP", (F(1), F(2)), (F(2), F(1))),      # f(1,2)=f(2,1)
        ("C-ABS1", (F(1), F(3)), (F(1), F(-3))),      # x2 irrelevant
        ("C-ABS1", (F(1), F(3)), (F(-1), F(3))),      # even in x1
        ("C-ABS2", (F(1), F(2)), (F(-2), F(1))),      # signed perm
    ]
    for name, xa, xb in pins:
        va = R.net_eval(nets[name], xa)
        vb = R.net_eval(nets[name], xb)
        check(va == vb, f"S-a: {name} pencil pair {xa} vs {xb}: "
                        f"{va} != {vb}")
    # (b) fold-set stage on C-ABS2: all 8 preserve; C-ABS1: diag 4 only
    S = set(R.build(nets["C-ABS2"])["region"]["walls"])
    check(len(S) >= 5, f"S-b0: C-ABS2 fold set surprisingly small: {S}")
    for lab, A in B2:
        check(stage1(S, A), f"S-b1: C-ABS2 fold set not preserved by {lab}")
    S1 = set(R.build(nets["C-ABS1"])["region"]["walls"])
    for lab, A in B2:
        want = lab in EXPECTED_CTRL["C-ABS1"]
        check(stage1(S1, A) == want,
              f"S-b2: C-ABS1 fold-set filter wrong on {lab}")
    # (c) certified composition: C-ABS2 under swap == 0; C-NEG under swap > 0
    for name, lab, want_zero in [("C-ABS2", "swap", True),
                                 ("C-NEG", "swap", False)]:
        A = dict(B2)[lab]
        ipA = WPH.build_ipnet(list(nets[name].sizes),
                              compose_layers(nets[name], A))
        ipF = WPH.build_ipnet(nets[name].sizes, nets[name].layers)
        err, _ = WPH.certified_error(ipA, ipF)
        check((err == 0) == want_zero,
              f"S-c: {name} under {lab}: sup = {err}")
    # (d) time projection basis: one trained-net build
    frozen, trained, random = WPH.rebuild_corpus()
    t0 = time.time()
    R.build(trained["bump-a0-s1"]["net"])
    print(f"  datum: trained-net R.build {time.time() - t0:.2f}s")


# ---- production --------------------------------------------------------------

def production():
    """One full census. Returns the DETERMINISTIC results dict
    (no timing fields — P-DET compares byte-identity of this)."""
    frozen, trained, random = WPH.rebuild_corpus()
    WPH.loader_controls(frozen, trained, random)
    check(len(WPH.FAILS) == 0, "P-REPRO: WP-H internal checks failed")

    U = []
    for name, net in sorted(control_nets().items()):
        U.append(("CTRL", name, net, EXPECTED_CTRL.get(name)))
    for tag, rec in sorted(trained.items()):
        U.append(("O", tag, rec["net"], None))
    for tag, rec in sorted(random.items()):
        U.append(("R", tag, rec["net"], None))
    for w in M13.WS:
        for d in M13.DS:
            for nu in M13.NUS:
                U.append(("NU", f"nu:{w}:{d}:{nu}",
                          M13.net_wnu(w, d, nu), None))

    # declared time-cap projection (skeleton §costs)
    t0 = time.time()
    for (coh, tag, net, _) in U[:5]:
        try:
            R.build(net)
        except Exception:
            pass
    ip0 = WPH.build_ipnet(U[0][2].sizes, U[0][2].layers)
    for _, A in B2:
        WPH.certified_error(
            WPH.build_ipnet(list(U[0][2].sizes),
                            compose_layers(U[0][2], A)), ip0)
    per_net = (time.time() - t0) / 5.0
    fallback = per_net * 8.0 * len(U) > 1800.0
    if fallback:
        U = [u for u in U if u[0] != "NU"]

    conf = {"both": 0, "s1_only_false": 0, "s2_only_recall": 0,
            "neither": 0, "s1_none_skip": 0, "n_tests": 0}
    n_const = 0
    n_skips = 0
    per_trained = {}
    finds = []
    random_nontriv = []
    nu_nontriv = []
    nu_hist = {}
    ctrl_groups = {}
    false_ex = []
    min_false_dist = None
    const_full = True

    for coh, tag, net, expected in U:
        ip = WPH.build_ipnet(net.sizes, net.layers)
        fc = PD42.is_func_const(ip)
        if fc:
            n_const += 1
        try:
            S = set(R.build(net)["region"]["walls"])
            skipped = False
        except Exception:
            S = None
            skipped = True
            n_skips += 1
        group = []
        for lab, A in B2:
            s1 = None if skipped else stage1(S, A)
            ipA = WPH.build_ipnet(list(net.sizes), compose_layers(net, A))
            err, _ = WPH.certified_error(ipA, ip)
            s2 = err == 0
            conf["n_tests"] += 1
            if s2:
                group.append(lab)
            if s1 is None:
                conf["s1_none_skip"] += 1
            elif s1 and s2:
                conf["both"] += 1
            elif s1 and not s2:
                conf["s1_only_false"] += 1
                d = err
                if min_false_dist is None or d < min_false_dist:
                    min_false_dist = d
                if len(false_ex) < 10:
                    false_ex.append([f"{coh}:{tag}", lab, str(err)])
            elif s2 and not s1:
                conf["s2_only_recall"] += 1
                check(False, f"RECALL (X-S40): {coh}:{tag} certified "
                             f"under {lab} but fold set NOT preserved")
            else:
                conf["neither"] += 1
        group_set = set(group)
        if fc and group_set != set(ALL_LABELS):
            const_full = False
            check(False, f"CONST (X-S40): {coh}:{tag} box-const but "
                         f"certified group {sorted(group_set)}")
        if coh == "CTRL":
            ctrl_groups[tag] = sorted(group_set)
            if expected is not None:
                check(group_set == expected,
                      f"CTRL-PIN: {tag} certified {sorted(group_set)} "
                      f"!= pencil-expected {sorted(expected)}")
        elif fc:
            pass                      # trivial class, no group claim
        elif coh == "O":
            per_trained[tag] = len(group_set)
            if group_set != {"id"}:
                finds.append([tag, sorted(group_set)])
        elif coh == "R":
            if group_set != {"id"}:
                random_nontriv.append([tag, sorted(group_set)])
        elif coh == "NU":
            nu_hist[str(len(group_set))] = \
                nu_hist.get(str(len(group_set)), 0) + 1
            if group_set != {"id"} and len(nu_nontriv) < 40:
                nu_nontriv.append([tag, sorted(group_set)])

    verdict = "W-S40" if finds else "K-S40"
    return {
        "counts": {
            "n_universe": len(U), "n_ctrl": sum(
                1 for u in U if u[0] == "CTRL"),
            "n_orig_trained": sum(1 for u in U if u[0] == "O"),
            "n_orig_random": sum(1 for u in U if u[0] == "R"),
            "n_nu": sum(1 for u in U if u[0] == "NU"),
            "n_func_const": n_const, "n_build_skips": n_skips},
        "fallback": bool(fallback),
        "confusion": conf,
        "controls": ctrl_groups,
        "const_class": {"n": n_const, "all_full_B2": bool(const_full)},
        "finds": finds,
        "per_trained_group_sizes": per_trained,
        "random_nontrivial": random_nontriv,
        "n_random_nontrivial": len(random_nontriv),
        "nu_group_histogram": nu_hist,
        "nu_nontrivial_example": nu_nontriv,
        "false_candidates": {
            "n": conf["s1_only_false"],
            "min_dist": (str(min_false_dist)
                         if min_false_dist is not None else None),
            "examples": false_ex},
        "recall_failures": conf["s2_only_recall"],
        "verdict": verdict,
    }


def make_report(res):
    c = res["counts"]
    cf = res["confusion"]
    lines = []
    lines.append("# P-S40 report — exact input-symmetry discovery "
                 "(B2 signed permutations)")
    lines.append("")
    lines.append(f"Universe: {c['n_universe']} nets "
                 f"({c['n_ctrl']} controls + {c['n_orig_trained']} "
                 f"trained + {c['n_orig_random']} random + "
                 f"{c['n_nu']} ν-family; fallback="
                 f"{res['fallback']}; {c['n_func_const']} box-const; "
                 f"{c['n_build_skips']} build-skips).")
    lines.append(f"Candidate tests: {cf['n_tests']} (both stages "
                 f"agree {cf['both']}; false candidates "
                 f"{cf['s1_only_false']}; recall failures "
                 f"{cf['s2_only_recall']} (must be 0); neither "
                 f"{cf['neither']}; stage-1 unavailable "
                 f"{cf['s1_none_skip']}).")
    if res["false_candidates"]["n"]:
        lines.append(f"False candidates: {res['false_candidates']['n']} "
                     f"(min distance-to-symmetry "
                     f"{res['false_candidates']['min_dist']}; the "
                     f"fold-set filter is DATA, the certificate is "
                     f"stage 2).")
    lines.append("")
    lines.append("Controls (certified groups):")
    for name in sorted(res["controls"]):
        lines.append(f"  {name}: {res['controls'][name]}")
    lines.append(f"Const class: {res['const_class']['n']} nets, "
                 f"all full-B2 = {res['const_class']['all_full_B2']} "
                 f"(trivial class).")
    lines.append("")
    lines.append(f"TRAINED cohort: group sizes "
                 f"{res['per_trained_group_sizes']} — FINDS: "
                 f"{res['finds'] if res['finds'] else 'none'}.")
    lines.append(f"RANDOM cohort: {res['n_random_nontrivial']} "
                 f"nontrivial {res['random_nontrivial']}.")
    lines.append(f"ν-family (designed): group-size histogram "
                 f"{res['nu_group_histogram']}; examples "
                 f"{res['nu_nontrivial_example'][:5]}.")
    lines.append("")
    lines.append(f"VERDICT: {res['verdict']} — " + (
        "exact nontrivial input symmetries EXIST in trained nets "
        "(the F-G anchor candidate)."
        if res["finds"] else
        "B2-genericity of trained toy nets: every nonconst "
        "trained net has trivial symmetry group; the fold-set "
        "filter's precision is reported above; scope = B2 only "
        "(no claim within Aff(2)); no orbit-compute or "
        "quotient-storage claim beyond this corpus."))
    return "\n".join(lines) + "\n"


def main():
    t0 = time.time()
    print("P-S40: exact input-symmetry discovery (H040 toy leg)")
    smoke()
    print(f"smoke: {N_CHECKS[0]} checks, {len(FAILS)} fails")
    if FAILS:
        print("SMOKE FAILED — no registered run")
        print(f"TOTAL checks {N_CHECKS[0]}, FAILS {len(FAILS)}")
        sys.exit(1)
    r1 = production()
    r2 = production()
    s1 = json.dumps(r1, sort_keys=True)
    s2 = json.dumps(r2, sort_keys=True)
    check(s1 == s2, "P-DET: production x2 serialization diverges")
    res = r1
    with open(os.path.join(HERE, "results-ps40.json"), "w") as fh:
        fh.write(json.dumps(res, sort_keys=True))
    with open(os.path.join(HERE, "report.md"), "w") as fh:
        fh.write(make_report(res))
    print(f"TOTAL checks {N_CHECKS[0]}, FAILS {len(FAILS)}")
    print(f"verdict {res['verdict']}  finds {len(res['finds'])}  "
          f"false-candidates {res['confusion']['s1_only_false']}  "
          f"recall-failures {res['confusion']['s2_only_recall']}")
    print(f"wall {time.time() - t0:.1f}s")
    if FAILS:
        sys.exit(1)
    print("P-S40 COMPLETE")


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
