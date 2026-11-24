#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""executor.py — P-D42 the function-space dedup census (frozen
prereg: audits/h042-function-space-dedup/skeleton.md, committed
BEFORE this run). The instrument is IMPORTED, never
re-transcribed: WP-H (build_ipnet, eval_int, certified_error,
rebuild_corpus, loader_controls), WP-P7 (canonicalize_A), WP-P7R
(build_fresh_corpus — the frozen fresh-cohort recipe, called
verbatim). All imports sha-pinned (the skeleton's pins; drift =
exit before any measurement). Two-stage design per the skeleton:
stage 0/1 canonical census + key collisions; stage 2 direct
certified box-function equality (certified_error == 0) pairwise
with the declared time-capped fallback universe. Trivial class =
FUNCTIONAL box-const nets (certified against a value probe), the
structural/functional split reported as a datum. Bars W-D42 /
K-D42 / X-D42. Exact Fractions throughout (floats only:
wall-clock timing, display rounding). Exit 0 clean / 1
registered FAIL / 2 crash (executor-CRASH.txt, no results)."""

import hashlib
import itertools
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


# ---- frozen imports, sha-pinned (skeleton §pins) -------------------------
PINS = {
    "wp-harness-protocol/executor.py": "4c94b6a9390c8a7a",
    "wp-p7-canonical-form/executor.py": "b24933cac0f8358d",
    "wp-p7r-canonical-replication/executor.py": "bba452975f1c0074",
}
for _rel, _pin in PINS.items():
    _got = _sha16(os.path.join(ROOT, "audits", _rel))
    if _got != _pin:
        raise SystemExit(f"SHA-PIN VIOLATION: {_rel} {_got} != {_pin}")

WPH = _load("wph_executor", os.path.join(
    ROOT, "audits", "wp-harness-protocol", "executor.py"))
P7 = _load("p7_executor", os.path.join(
    ROOT, "audits", "wp-p7-canonical-form", "executor.py"))
P7R = _load("p7r_executor", os.path.join(
    ROOT, "audits", "wp-p7r-canonical-replication", "executor.py"))
CEN = WPH.CEN

FROZEN_CONST = set(json.load(open(os.path.join(
    ROOT, "audits", "wp-p7-canonical-form", "results-wpp7.json")))
    ["classification"]["const_tags"])


# ---- helpers ---------------------------------------------------------------

def frac_str(x):
    return str(F(x))


def canon_key(sizes, layers):
    doc = {"sizes": [int(s) for s in sizes],
           "layers": [[[[frac_str(x) for x in row] for row in W],
                       [frac_str(x) for x in b]]
                      for (W, b) in layers]}
    return json.dumps(doc, sort_keys=True)


def ip_value(ip, nx, ny, q):
    return F(WPH.eval_int(ip, nx, ny, q), q * ip["den_factor"])


def const_layers(value):
    """[2,2,3,1] all-zero weights, out bias = value: the constant
    function `value` everywhere (ReLU(0-weight) paths are dead)."""
    W1 = [[F(0), F(0)], [F(0), F(0)]]
    b1 = [F(1, 2), F(0)]
    W2 = [[F(0), F(0)], [F(0), F(0)], [F(0), F(0)]]
    b2 = [F(0), F(1, 3), F(2)]
    W3 = [[F(0), F(0), F(0)]]
    b3 = [F(value)]
    return [(W1, b1), (W2, b2), (W3, b3)]


def is_func_const(ip):
    """Certified box-constness: sup_{box} |f - f(0,0)| == 0."""
    v = ip_value(ip, 0, 0, 1)
    err, _ = WPH.certified_error(ip, WPH.build_ipnet(
        [2, 2, 3, 1], const_layers(v)))
    return err == 0


def gauge_clone(sizes, layers):
    """Hidden-layer-1 permutation + positive Fraction rescaling
    with matching downstream column inverse-scaling: f-preserving
    by ReLU positive homogeneity."""
    n1 = sizes[1]
    perm = list(range(n1))
    if n1 >= 2:
        perm[0], perm[1] = perm[1], perm[0]
    cs = [F(3, 2) if j % 2 == 0 else F(5, 4) for j in range(n1)]
    W1 = [[F(x) for x in row] for row in layers[0][0]]
    b1 = [F(x) for x in layers[0][1]]
    W2 = [[F(x) for x in row] for row in layers[1][0]]
    b2 = [F(x) for x in layers[1][1]]
    n_in = len(W1[0])
    newW1 = [[cs[j] * W1[perm[j]][c] for c in range(n_in)]
             for j in range(n1)]
    newb1 = [cs[j] * b1[perm[j]] for j in range(n1)]
    newW2 = [[W2[r][perm[j]] / cs[j] for j in range(n1)]
             for r in range(len(W2))]
    new_layers = [(newW1, newb1), (newW2, b2)]
    for (W, b) in layers[2:]:
        new_layers.append(([[F(x) for x in row] for row in W],
                           [F(x) for x in b]))
    return list(sizes), new_layers


# ---- smoke battery (hand pins; registered run proceeds only if clean) -----

def smoke():
    print("== smoke: P-D42 frozen hand pins ==")
    # (a) hand-built constant net: certified const, exact value
    ipc = WPH.build_ipnet([2, 2, 3, 1], const_layers(F(7, 4)))
    check(ip_value(ipc, 0, 0, 1) == F(7, 4), "S-a1: probe value != 7/4")
    check(is_func_const(ipc), "S-a2: const probe fails func-const test")
    sC, lC, _, _, isC = P7.canonicalize_A(
        [2, 2, 3, 1], const_layers(F(7, 4)))
    check(bool(isC), "S-a3: const probe canonicalizes non-const")
    # (b) hand-built tiny net + gauge clone
    sizesB = [2, 2, 1, 1]
    layersB = [([[F(1), F(2)], [F(3), F(1)]], [F(1, 2), F(-1)]),
               ([[F(2), F(-1)]], [F(1, 4)]),
               ([[F(3)]], [F(-2)])]
    ipB = WPH.build_ipnet(sizesB, layersB)
    check(not is_func_const(ipB), "S-b0: net B flagged const")
    sizesG, layersG = gauge_clone(sizesB, layersB)
    ipG = WPH.build_ipnet(sizesG, layersG)
    for (i, j) in [(0, 0), (31, 32), (10, 50), (60, 3), (45, 45)]:
        a, b_ = CEN.GRID[i], CEN.GRID[j]
        v1 = ip_value(ipB, WPH.grid_point_num(a),
                      WPH.grid_point_num(b_), 63)
        v2 = ip_value(ipG, WPH.grid_point_num(a),
                      WPH.grid_point_num(b_), 63)
        check(v1 == v2, f"S-b1: gauge eval mismatch at grid {(i, j)}")
    err, _ = WPH.certified_error(ipB, ipG)
    check(err == 0, f"S-b2: certified_error(net, gauge-clone) = {err}")
    sB1, lB1, *_ = P7.canonicalize_A(sizesB, layersB)
    sB2, lB2, *_ = P7.canonicalize_A(sizesB, layersB)
    check(canon_key(sB1, lB1) == canon_key(sB2, lB2),
          "S-b4: canonicalize_A not deterministic")
    # AMENDMENT-1 (dated 2026-11-23, pre-first-fire, from THIS smoke
    # battery's own finding): canonicalize_A is degeneracy-canonical
    # but NOT gauge-canonical on generic nets — the gauge pair's keys
    # DIFFER (measured: S-b3 fired on the first smoke pass). The
    # gauge-pair identity pins are the certified equality (S-b2) and
    # the direct evals (S-b1); canonical-key equality for gauge pairs
    # is a REPORTED datum (gauge_canon_hit), never a check.
    sG1, lG1, *_ = P7.canonicalize_A(sizesG, layersG)
    print(f"  datum S-b3: gauge pair canonical keys equal = "
          f"{canon_key(sB1, lB1) == canon_key(sG1, lG1)}")
    # (c) two different hand-built functions: sup > 0
    err, _ = WPH.certified_error(ipB, ipc)
    check(err > 0, f"S-c1: different functions sup = {err}")
    # (d) self pair: sup == 0
    err, _ = WPH.certified_error(ipB, ipB)
    check(err == 0, f"S-d1: self sup = {err}")


# ---- production ------------------------------------------------------------

def production():
    """One full census. Returns the DETERMINISTIC results dict
    (no timing fields — P-DET compares byte-identity of this)."""
    frozen, trained, random = WPH.rebuild_corpus()
    WPH.loader_controls(frozen, trained, random)
    check(len(WPH.FAILS) == 0, "P-REPRO: WP-H internal checks failed")
    fresh, attrition = P7R.build_fresh_corpus()
    check(len(P7R.FAILS) == 0, "FRESH: P7R internal checks failed")

    U = []
    for tag, rec in sorted(trained.items()):
        U.append(("O", tag, rec["net"]))
    for tag, rec in sorted(random.items()):
        U.append(("R", tag, rec["net"]))
    for tag, rec in sorted(fresh.items()):
        U.append(("F", tag, rec["net"]))

    # -- stage 0: canonical census + functional constness ---------------
    recs = {}
    for coh, tag, net in U:
        sC, lC, _, _, isC = P7.canonicalize_A(
            list(net.sizes), net.layers)
        key = canon_key(sC, lC)
        ip = WPH.build_ipnet(net.sizes, net.layers)
        fc = is_func_const(ip)
        v = ip_value(ip, 0, 0, 1) if fc else None
        recs[(coh, tag)] = {
            "coh": coh, "tag": tag, "sizes": [int(s) for s in net.sizes],
            "key": key, "is_const_struct": bool(isC),
            "func_const": bool(fc),
            "const_value": (str(v) if fc else None), "ip": ip}

    # canonicalize determinism spot-pins (3 nets, double call)
    for (coh, tag, net) in U[:3]:
        s1, l1, *_ = P7.canonicalize_A(list(net.sizes), net.layers)
        s2, l2, *_ = P7.canonicalize_A(list(net.sizes), net.layers)
        check(canon_key(s1, l1) == canon_key(s2, l2),
              f"DET: {coh}:{tag} canonicalize_A not deterministic")
        check(recs[(coh, tag)]["key"] == canon_key(s1, l1),
              f"DET: {coh}:{tag} stage-0 key not reproducible")

    # const-class pin: the frozen 14 are functionally const
    fO = sorted(t for (c, t) in recs
                if c == "O" and recs[(c, t)]["func_const"])
    check(FROZEN_CONST <= set(fO),
          "PIN: frozen const tags missing from the functional class")
    excess_const = sorted(set(fO) - FROZEN_CONST)
    split_disagree = sorted(
        (c, t) for (c, t) in recs
        if recs[(c, t)]["func_const"] != recs[(c, t)]["is_const_struct"])

    # -- instrument controls ---------------------------------------------
    NETS = {("O", t): rec["net"] for t, rec in trained.items()}
    nonconstO = sorted(
        t for (c, t) in recs
        if c == "O" and not recs[(c, t)]["func_const"])
    gauge_canon_hits = []
    for tag in nonconstO[:3]:
        net = NETS[("O", tag)]
        sG, lG = gauge_clone(list(net.sizes), net.layers)
        ipG = WPH.build_ipnet(sG, lG)
        err, _ = WPH.certified_error(recs[("O", tag)]["ip"], ipG)
        check(err == 0, f"INSTR-POS-B: {tag} gauge-clone sup = {err}")
        # AMENDMENT-1: canonical-key equality for gauge pairs is a
        # REPORTED datum (degeneracy-canonical, not gauge-canonical)
        sA1, lA1, *_ = P7.canonicalize_A(list(net.sizes), net.layers)
        sA2, lA2, *_ = P7.canonicalize_A(sG, lG)
        gauge_canon_hits.append(
            [tag, bool(canon_key(sA1, lA1) == canon_key(sA2, lA2))])
    tA = next((t for t in nonconstO if t.startswith("bump")), None)
    tB = next((t for t in nonconstO if t.startswith("fold")), None)
    if tA is not None and tB is not None:
        err, _ = WPH.certified_error(recs[("O", tA)]["ip"],
                                     recs[("O", tB)]["ip"])
        check(err > 0, f"INSTR-NEG: cross-task sup = {err}")

    # -- stage 1: canonical key collisions (functional nonconst) ---------
    by_key = {}
    for k in sorted(recs):
        if not recs[k]["func_const"]:
            by_key.setdefault(recs[k]["key"], []).append(k)
    s1_pairs = []
    for key, ks in by_key.items():
        if len(ks) >= 2:
            for a, b in itertools.combinations(ks, 2):
                s1_pairs.append((a, b))
    x_violations = []
    for (a, b) in s1_pairs:
        err, _ = WPH.certified_error(recs[a]["ip"], recs[b]["ip"])
        if err != 0:
            x_violations.append([f"{a[0]}:{a[1]}", f"{b[0]}:{b[1]}",
                                 str(err)])
    check(not x_violations,
          f"X-D42: canonical collisions with nonzero sup: {x_violations}")

    # const value table (the trivial-class dedup datum)
    const_by_value = {}
    for k in sorted(recs):
        if recs[k]["func_const"]:
            const_by_value.setdefault(recs[k]["const_value"],
                                      []).append(f"{k[0]}:{k[1]}")

    # -- stage 2: direct certified box-function census --------------------
    keys_all = sorted(recs.keys())
    all_pairs = list(itertools.combinations(keys_all, 2))
    t_proj = time.time()
    for a, b in all_pairs[:5]:
        WPH.certified_error(recs[a]["ip"], recs[b]["ip"])
    per_pair = (time.time() - t_proj) / 5.0
    projected = per_pair * len(all_pairs)
    fallback = projected > 1800.0
    if fallback:
        def task_of(k):
            return recs[k]["tag"].split("-")[0]
        pairs = {p for p in all_pairs
                 if all(recs[k]["coh"] in ("O", "F") for k in p)
                 and task_of(p[0]) == task_of(p[1])}
        pairs |= {p for p in all_pairs
                  if all(recs[k]["coh"] == "R" for k in p)}
        pairs |= {p for p in all_pairs
                  if all(recs[k]["func_const"] for k in p)}
        pairs = sorted(pairs)
    else:
        pairs = all_pairs

    zero_pairs = []
    for a, b in pairs:
        err, _ = WPH.certified_error(recs[a]["ip"], recs[b]["ip"])
        if err == 0:
            zero_pairs.append({
                "a": f"{a[0]}:{a[1]}", "b": f"{b[0]}:{b[1]}",
                "same_key": recs[a]["key"] == recs[b]["key"],
                "a_const": recs[a]["func_const"],
                "b_const": recs[b]["func_const"]})

    finds = [p for p in zero_pairs
             if not p["a_const"] and not p["b_const"]]
    trivial = [p for p in zero_pairs
               if p["a_const"] and p["b_const"]]
    mixed = [p for p in zero_pairs if p not in finds and p not in trivial]
    check(not mixed, f"MIXED: const/nonconst zero pairs impossible: "
                     f"{[p['a'] + '/' + p['b'] for p in mixed]}")
    under = [p for p in zero_pairs if not p["same_key"]]

    per_arch = {}
    for k in sorted(recs):
        arch = str(recs[k]["sizes"])
        per_arch.setdefault(arch, {"n": 0, "n_func_const": 0})
        per_arch[arch]["n"] += 1
        if recs[k]["func_const"]:
            per_arch[arch]["n_func_const"] += 1
    for arch in per_arch:
        per_arch[arch]["n_zero_pairs"] = 0
    for p in zero_pairs:
        for side in ("a", "b"):
            k = tuple(p[side].split(":"))
            per_arch[str(recs[k]["sizes"])]["n_zero_pairs"] += 1

    n_distinct_keys_nonconst = len(by_key)
    verdict = "W-D42" if finds else "K-D42"

    return {
        "counts": {
            "n_orig_trained": len(trained),
            "n_orig_random": len(random),
            "n_fresh": len(fresh), "n_attrition": len(attrition),
            "n_universe": len(U),
            "n_pairs_total_universe": len(all_pairs),
            "n_pairs_tested": len(pairs),
            "n_func_const": sum(
                1 for r in recs.values() if r["func_const"]),
            "n_struct_const": sum(
                1 for r in recs.values() if r["is_const_struct"]),
            "n_distinct_keys_nonconst": n_distinct_keys_nonconst,
            "n_s1_pairs": len(s1_pairs),
            "n_zero": len(zero_pairs), "n_trivial_zero": len(trivial),
            "n_finds": len(finds), "n_undercomplete": len(under)},
        "fallback": bool(fallback),
        "projection": {"per_pair_ms": round(per_pair * 1000.0, 3),
                      "projected_full_s": round(projected, 1)},
        "frozen_const_pin_ok": bool(FROZEN_CONST <= set(fO)),
        "excess_functional_const": excess_const,
        "split_disagreements": [f"{c}:{t}" for (c, t) in split_disagree],
        "x_violations": x_violations,
        "s1_collisions": [[f"{a[0]}:{a[1]}", f"{b[0]}:{b[1]}"]
                          for (a, b) in s1_pairs],
        "gauge_canon_hits": gauge_canon_hits,
        "const_by_value": const_by_value,
        "zero_pairs": zero_pairs,
        "finds": finds,
        "per_arch": per_arch,
        "verdict": verdict,
    }


def make_report(res):
    lines = []
    c = res["counts"]
    lines.append("# P-D42 report — the function-space dedup census")
    lines.append("")
    lines.append(f"Universe: {c['n_orig_trained']} ORIG-trained + "
                 f"{c['n_orig_random']} ORIG-random + "
                 f"{c['n_fresh']} FRESH "
                 f"({c['n_attrition']} attrition) = "
                 f"{c['n_universe']} nets.")
    lines.append(f"Stage 2: {c['n_pairs_tested']} of "
                 f"{c['n_pairs_total_universe']} universe pairs "
                 f"tested (fallback={res['fallback']}; per-pair "
                 f"{res['projection']['per_pair_ms']} ms, projected "
                 f"full {res['projection']['projected_full_s']} s).")
    lines.append("")
    lines.append(f"Const class: {c['n_func_const']} functional / "
                 f"{c['n_struct_const']} structural "
                 f"(frozen-14 pin ok={res['frozen_const_pin_ok']}; "
                 f"excess={res['excess_functional_const']}; "
                 f"split disagreements="
                 f"{res['split_disagreements']}).")
    lines.append("Const values (trivial dedup):")
    for v in sorted(res["const_by_value"]):
        tags = res["const_by_value"][v]
        lines.append(f"  {v}: {len(tags)} net(s)")
    lines.append("")
    lines.append(f"Canonical keys (nonconst): "
                 f"{c['n_distinct_keys_nonconst']} distinct; "
                 f"key collisions {c['n_s1_pairs']} "
                 f"(X-violations {len(res['x_violations'])}).")
    lines.append(f"Gauge-canonicality datum (AMENDMENT-1): "
                 f"{res['gauge_canon_hits']}")
    lines.append(f"Box-function zero pairs: {c['n_zero']} total = "
                 f"{c['n_trivial_zero']} trivial (const-class) + "
                 f"{c['n_finds']} FINDS (nonconst); "
                 f"under-complete (zero sup, different keys): "
                 f"{c['n_undercomplete']}.")
    lines.append("")
    lines.append("Per-arch (n / func-const / zero-pair touches):")
    for arch in sorted(res["per_arch"]):
        a = res["per_arch"][arch]
        hid = arch.split(",")[1:3]
        reading = ("hidden non-increasing" if int(hid[0]) >= int(hid[1])
                   else "hidden INCREASING")
        lines.append(f"  {arch} ({reading}): {a['n']} / "
                     f"{a['n_func_const']} / {a['n_zero_pairs']}")
    lines.append("")
    lines.append(f"VERDICT: {res['verdict']} — " + (
        "cross-seed nonconstant function-space collisions EXIST."
        if res["finds"] else
        "zero nonconstant cross-seed collisions: the Phuong–Lampert "
        "predicted null confirmed at toy scale with the exact "
        "bounded-box instrument; trivial const-class dedup reported "
        "above; no zoo-storage extrapolation beyond this corpus."))
    return "\n".join(lines) + "\n"


def main():
    t0 = time.time()
    print("P-D42: function-space dedup census (H042 toy leg)")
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
    with open(os.path.join(HERE, "results-pd42.json"), "w") as fh:
        fh.write(json.dumps(res, sort_keys=True))
    with open(os.path.join(HERE, "report.md"), "w") as fh:
        fh.write(make_report(res))
    print(f"TOTAL checks {N_CHECKS[0]}, FAILS {len(FAILS)}")
    print(f"verdict {res['verdict']}  "
          f"finds {res['counts']['n_finds']}  "
          f"zero {res['counts']['n_zero']}  "
          f"trivial {res['counts']['n_trivial_zero']}")
    print(f"wall {time.time() - t0:.1f}s")
    if FAILS:
        sys.exit(1)
    print("P-D42 COMPLETE")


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
