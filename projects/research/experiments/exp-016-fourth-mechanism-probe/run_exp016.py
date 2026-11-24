#!/usr/bin/env python3
"""Exp-016 REGISTERED RUN: the fourth-invisibility-mechanism probe.

Frozen registration: experiments/exp-016-fourth-mechanism-probe/README.md
(round 2, after the round-1 smoke probe falsification — see correction
log there). Machinery: structure()/transports() imported VERBATIM from
exp-015 (Prop 2' literal levels full/fd).

Protocol (README S8):
  - 6 designed nets (D1, D1p, D2, D3, D4, D5), ALL 36 ordered pairs,
    both levels, full (eps1, eps2, pi1, pi2) enumeration.
  - Kill attribution via a LOCAL stage mirror (T1 -> T2 -> T3 in
    transports() order), cross-validated against transports() output
    (PASS sets must agree exactly).
  - Registered predictions P1-P6 (README S6) adjudicated and written
    to results/results.json.

Exact Fractions; no randomness; CPU-only (Apple M1).
"""

import importlib.util
import itertools
import json
import os
import time
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
EXP7 = os.path.normpath(os.path.join(HERE, "..", "exp-007-deep-frontier"))
EXP15 = os.path.normpath(
    os.path.join(HERE, "..", "exp-015-admissible-sign-census"))


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


e7 = _load("run_exp007", os.path.join(EXP7, "run_exp007.py"))
e15 = _load("run_exp015", os.path.join(EXP15, "run_exp015.py"))
rp = e7.e4.rp
structure = e15.structure
transports = e15.transports
all_bits, xorb, perm = e15.all_bits, e15.xorb, e15.perm

ORDER = ["D1", "D1p", "D2", "D3", "D4", "D5"]


# ---------------------------------------------------------------- nets --

def net_D(b1, rows, outw):
    n2 = len(rows)
    W2 = [[F(c) for c in r] for r, _ in rows]
    b2 = [F(b) for _, b in rows]
    return rp.Net([2, 2, n2, 1], [
        ([[F(1), F(0)], [F(0), F(1)]], [F(b1[0]), F(b1[1])]),
        (W2, b2),
        ([[F(c) for c in outw]], [F(0)]),
    ])


NETS = {
    "D1":  net_D((1, 1), [((1, -1), 0), ((1, 1), 0)], (0, 1)),
    "D1p": net_D((0, 0), [((1, -1), 0), ((1, 1), 0)], (0, 1)),
    "D2":  net_D((1, 1), [((1, -1), 2), ((1, 1), 0)], (0, 1)),
    "D3":  net_D((1, 1), [((1, -1), 0), ((2, -1), 0), ((1, 1), 0)],
                 (0, 0, 1)),
    "D4":  net_D((3, 1), [((1, -1), -3), ((1, 1), 0)], (0, 1)),
    "D5":  net_D((1, 1), [((1, -1), 0), ((0, 0), 1)], (0, 1)),
}
STS = {name: structure(net) for name, net in NETS.items()}


# ------------------------------------------------- stage mirror (T1-T3) --

def stage_check(A, B, level, e1, e2, p1, p2):
    """EXACT mirror of transports() logic (same order, same conditions);
    returns the first failing stage, or None on full pass."""
    if A["n1"] != B["n1"] or A["n2"] != B["n2"]:
        return "SHAPE"
    n1, n2 = A["n1"], A["n2"]
    fda = {s for s in all_bits(n1) if A["dims1"][s] == 2}
    fdb = {s for s in all_bits(n1) if B["dims1"][s] == 2}
    if level == "full":
        if any(A["dims1"][s] != B["dims1"][perm(p1, xorb(e1, s))]
               for s in all_bits(n1)):
            return "T1"
    else:
        if {perm(p1, xorb(e1, s)) for s in fda} != fdb:
            return "T1"
    if level == "full":
        if not all(A["paths"].get((s, t)) ==
                   B["paths"].get((perm(p1, xorb(e1, s)),
                                   perm(p2, xorb(e2, t))))
                   for s in all_bits(n1) for t in all_bits(n2)):
            return "T2"
    else:
        img = {(perm(p1, xorb(e1, s)), perm(p2, xorb(e2, t)))
               for (s, t) in A["fd"]}
        if img != B["fd"]:
            return "T2"
    if all(A["terms"][k] == B["terms"][
            (perm(p1, xorb(e1, k[0])),
             perm(p2, xorb(e2, k[1])))] for k in A["fd"]):
        return None
    return "T3"


def enum_signs(A, B):
    for e1 in all_bits(A["n1"]):
        for p1 in itertools.permutations(range(A["n1"])):
            for e2 in all_bits(A["n2"]):
                for p2 in itertools.permutations(range(A["n2"])):
                    yield (e1, e2, p1, p2)


def ser(tup):
    """(e1, e2, p1, p2) of int tuples -> JSON-able nested lists."""
    return [list(tup[0]), list(tup[1]), list(tup[2]), list(tup[3])]


def kill_stage(hist):
    """Pair-level kill attribution when count == 0: the DEEPEST stage
    any tuple reaches (a tuple dying at T3 passed T1 and T2)."""
    if hist.get("pass", 0) > 0:
        return None
    for st in ("T3", "T2", "T1"):
        if hist.get(st, 0) > 0:
            return st
    return "NONE"          # no sign tuples at all (shape guard)


# ------------------------------------------------------ registered census --

def main():
    t0 = time.time()
    census = {}
    xval_fail = []
    n_checks = 0

    for a in ORDER:
        for b in ORDER:
            A, B = STS[a], STS[b]
            rec = {"n2_A": A["n2"], "n2_B": B["n2"]}
            for level in ("full", "fd"):
                adm = transports(A, B, level)
                adm_set = set(adm)
                if A["n2"] != B["n2"]:
                    rec[level] = {"count": 0, "transports": [],
                                  "shape_guard": True}
                    continue
                stages = {}
                for tup in enum_signs(A, B):
                    stages[tup] = stage_check(A, B, level, *tup)
                    n_checks += 1
                pass_set = {k for k, v in stages.items() if v is None}
                if pass_set != adm_set:
                    xval_fail.append((a, b, level,
                                      sorted(pass_set - adm_set),
                                      sorted(adm_set - pass_set)))
                hist = {"T1": 0, "T2": 0, "T3": 0, "pass": len(adm_set)}
                for v in stages.values():
                    if v is not None:
                        hist[v] += 1
                rec[level] = {
                    "count": len(adm),
                    "transports": sorted(ser(t) for t in adm),
                    "stage_histogram": hist,
                    "survive_T1": hist["T2"] + hist["T3"] + hist["pass"],
                    "survive_T2": hist["T3"] + hist["pass"],
                }
            if rec["full"]["count"] == 0 and not rec["full"].get(
                    "shape_guard"):
                rec["kill_full"] = kill_stage(rec["full"]
                                               ["stage_histogram"])
            census["%s x %s" % (a, b)] = rec

    # ------------------------------------------------ predictions -----
    P = {}

    # P1: self counts and exact admissible sets.
    ID2, SW2 = (0, 1), (1, 0)
    SELF_SETS = {
        "D1":  [((0, 0), (0, 0), ID2, ID2)],
        "D1p": [((0, 0), (0, 0), ID2, ID2)],
        "D2":  [((0, 0), (0, 0), ID2, ID2)],
        "D3":  [((0, 0), (0, 0, 0), ID2, (0, 1, 2))],
        "D4":  [((0, 0), (0, 0), ID2, ID2),
                ((0, 0), (1, 0), ID2, ID2)],
        "D5":  [((0, 0), (0, 0), ID2, ID2),
                ((0, 0), (1, 0), SW2, ID2),
                ((1, 1), (1, 0), ID2, ID2),
                ((1, 1), (0, 0), SW2, ID2)],
    }
    p1_details = {}
    p1_ok = True
    for name in ORDER:
        for level in ("full", "fd"):
            got = census["%s x %s" % (name, name)][level]["transports"]
            got_t = sorted(tuple(map(tuple, t)) for t in got)
            want_t = sorted(SELF_SETS[name])
            ok = got_t == want_t
            p1_details["%s/%s" % (name, level)] = {
                "ok": ok, "count": len(got_t),
                "got": [ser(t) for t in got_t],
                "want": [ser(t) for t in want_t]}
            p1_ok = p1_ok and ok
    P["P1_self_sets"] = {"ok": p1_ok, "details": p1_details}

    # P2: mechanism verdicts (structural witnesses already probed).
    d4 = set(map(tuple, map(lambda t: tuple(map(tuple, t)),
                            census["D4 x D4"]["full"]["transports"])))
    flip = ((0, 0), (1, 0), ID2, ID2)          # pure t1-flip, id parents
    d5 = set(map(tuple, map(lambda t: tuple(map(tuple, t)),
                            census["D5 x D5"]["full"]["transports"])))
    p2_ok = (flip in d4
             and all(tuple(t[0]) == (0, 0) for t in d4)
             and all(tuple(t[2]) == ID2 for t in d4)
             and all(tuple(t[3]) == ID2 for t in d4)
             and all(tuple(t[1]) == tuple([0] * len(t[1]))
                     for name in ("D1", "D1p", "D2", "D3")
                     for t in census["%s x %s" % (name, name)]
                     ["full"]["transports"]))
    P["P2_mechanism"] = {
        "ok": p2_ok,
        "d4_pure_flip_certified": flip in d4,
        "d4_all_identity_parent_maps": all(tuple(t[0]) == (0, 0)
                                          and tuple(t[2]) == ID2
                                          and tuple(t[3]) == ID2
                                          for t in d4),
        "negative_nets_no_flip": all(
            tuple(t[1]) == (0, 0)
            for name in ("D1", "D1p", "D2", "D3")
            for t in census["%s x %s" % (name, name)]["full"]
            ["transports"]),
        "d5_compound_count": len(d5),
    }

    # P3: crosses and kill attribution.
    p3 = {"ok": True, "checks": []}
    def expect(pair, level, stage):
        rec = census[pair][level]
        if rec.get("shape_guard"):
            got = "SHAPE"
        elif rec["count"] > 0:
            got = "ALIVE"
        else:
            got = kill_stage(rec["stage_histogram"])
        ok = got == stage
        p3["ok"] = p3["ok"] and ok
        p3["checks"].append({"pair": pair, "level": level,
                             "want": stage, "got": got, "ok": ok})
    for name in ORDER:
        if name == "D3":
            continue
        for level in ("full", "fd"):
            expect("D3 x %s" % name, level, "SHAPE")
            if name != "D3":
                expect("%s x D3" % name, level, "SHAPE")
    for name in ("D1", "D1p", "D2", "D5"):
        for level in ("full", "fd"):
            expect("D4 x %s" % name, level, "T1")
            expect("%s x D4" % name, level, "T1")
    for name in ("D1", "D1p", "D2"):
        for level in ("full", "fd"):
            expect("D5 x %s" % name, level, "T2")
            expect("%s x D5" % name, level, "T2")
    for a in ("D1", "D1p", "D2"):
        for b in ("D1", "D1p", "D2"):
            if a == b:
                continue
            for level in ("full", "fd"):
                stage = "T3" if {a, b} == {"D1", "D1p"} else "T2"
                expect("%s x %s" % (a, b), level, stage)
    P["P3_kills"] = p3

    # P4: self eps2-sets are xor-subgroups (contain 00, closed).
    p4 = {"ok": True, "sets": {}}
    for name in ORDER:
        E = sorted({tuple(t[1]) for t in
                    census["%s x %s" % (name, name)]["full"]
                    ["transports"]})
        closed = all((tuple(x ^ y for x, y in zip(u, v)) in
                      {tuple(e) for e in E}) for u in E for v in E)
        has0 = tuple([0] * len(E[0])) in {tuple(e) for e in E} if E \
            else True
        ok = bool(E) and closed and has0
        p4["ok"] = p4["ok"] and ok
        p4["sets"][name] = {"eps2_set": [list(e) for e in E],
                            "closed": closed, "has_zero": has0,
                            "ok": ok}
    P["P4_cosets"] = p4

    # P5: decoupling. (a) f(D1)=f(D2)=f(D3) by exact grid comparison;
    # (b) D1 vs D1p: identical dims1 + identical all-joint dim tables,
    #     different FD terms.
    def relu(x):
        return x if x > 0 else F(0)

    def eval_net(net, x):
        v = [F(x[0]), F(x[1])]
        for W, b in net.layers[:-1]:
            v = [relu(sum((F(W[j][k]) * v[k]
                           for k in range(len(v))), F(0)) + F(b[j]))
                 for j in range(len(b))]
        W, b = net.layers[-1]
        return sum((F(W[0][k]) * v[k] for k in range(len(v))), F(0)) \
            + F(b[0])

    grid = [F(-2) + F(i, 4) for i in range(17)]
    fn_eq = {}
    for other in ("D2", "D3"):
        bad = [(x1, x2) for x1 in grid for x2 in grid
               if eval_net(NETS["D1"], (x1, x2))
               != eval_net(NETS[other], (x1, x2))]
        fn_eq["D1_vs_%s" % other] = {"ok": not bad, "bad": len(bad)}
    same_dims = (STS["D1"]["dims1"] == STS["D1p"]["dims1"]
                 and STS["D1"]["paths"] == STS["D1p"]["paths"])
    diff_terms = STS["D1"]["terms"] != STS["D1p"]["terms"]
    p5_ok = all(v["ok"] for v in fn_eq.values()) and same_dims \
        and diff_terms
    P["P5_decoupling"] = {"ok": p5_ok, "function_equalities": fn_eq,
                          "D1_D1p_same_dim_tables": same_dims,
                          "D1_D1p_different_terms": diff_terms}

    # P6: T3 load-bearing: D1 x D1p dies ONLY at T3 (T2-passers exist).
    p6 = {"ok": True, "pairs": {}}
    for pair in ("D1 x D1p", "D1p x D1"):
        d = {}
        for level in ("full", "fd"):
            rec = census[pair][level]
            d[level] = {"count": rec["count"],
                        "survive_T2": rec["survive_T2"],
                        "kill": kill_stage(rec["stage_histogram"])}
            p6["ok"] = p6["ok"] and d[level]["count"] == 0 \
                and d[level]["survive_T2"] > 0 \
                and d[level]["kill"] == "T3"
        p6["pairs"][pair] = d
    P["P6_T3_load_bearing"] = p6

    # ------------------------------------------------------------ out --
    out = {
        "experiment": "exp-016-fourth-mechanism-probe",
        "registered": "README.md round 2 (see correction log)",
        "machinery": "exp-015 structure()/transports() verbatim",
        "census": census,
        "predictions": P,
        "cross_validation": {
            "transports_vs_stage_mirror": ("PASS" if not xval_fail
                                           else "FAIL"),
            "failures": xval_fail},
        "cost": {"seconds": round(time.time() - t0, 3),
                 "stage_checks": n_checks,
                 "pairs": 36, "levels": 2},
    }
    resdir = os.path.join(HERE, "results")
    os.makedirs(resdir, exist_ok=True)
    with open(os.path.join(resdir, "results.json"), "w") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)

    # ------------------------------------------------------- report --
    print("=== exp-016 registered run ===")
    print("cross-validation transports vs stage mirror: %s"
          % out["cross_validation"]
          ["transports_vs_stage_mirror"])
    hdr = "        " + "".join("%-8s" % n for n in ORDER)
    for level in ("full", "fd"):
        print("--- %s-level transport counts ---" % level)
        print(hdr)
        for a in ORDER:
            row = "%-7s " % a
            for b in ORDER:
                row += "%-8d" % census["%s x %s" % (a, b)][level][
                    "count"]
            print(row)
    for name in ORDER:
        s = census["%s x %s" % (name, name)]
        print("self %s: full %s  fd %s  eps2-set %s"
              % (name,
                 [tuple(t[1]) for t in s["full"]["transports"]],
                 [tuple(t[1]) for t in s["fd"]["transports"]],
                 p4["sets"][name]["eps2_set"]))
    print("P1 self sets exact:      %s" % p1_ok)
    print("P2 mechanism verdict:    %s (D4 flip=%s)"
          % (P["P2_mechanism"]["ok"],
             P["P2_mechanism"]["d4_pure_flip_certified"]))
    print("P3 kill attribution:     %s" % p3["ok"])
    print("P4 coset law:            %s" % p4["ok"])
    print("P5 decoupling:           %s" % p5_ok)
    print("P6 T3 load-bearing:      %s" % p6["ok"])
    print("cost: %.2fs, %d stage checks"
          % (out["cost"]["seconds"], n_checks))
    print("=== VERDICT: %s ==="
          % ("ALL_PREDICTIONS_PASS" if all(
              v["ok"] for v in P.values()) else
              "PREDICTION FAILURES PRESENT"))
    return out


if __name__ == "__main__":
    main()
