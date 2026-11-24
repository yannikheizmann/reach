#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""executor.py — P-V41 trajectory wall-crossing density
("computational viscosity", H041 toy leg; frozen prereg:
audits/h041-trajectory-viscosity/skeleton.md, committed BEFORE
this run). The instrument is IMPORTED, never re-transcribed:
WP-H (build_ipnet, certified_error, rebuild_corpus,
loader_controls), the frozen exp-018 machinery R (build — the
function-side fold set; ops_net — the forward-pass op count),
and the P-D42 executor (the certified functional-constness
test). All imports sha-pinned (the skeleton's pins). Families
RW-1 / RW-8 / SEG / DATA per the skeleton (declared seeds,
1/63 lattice, exact ℚ, strict-sign crossing convention, L1
displacement). SIGN-DETECTION framing (the binding reframe):
either sign is a result. Bars W-V41 / K-V41 / X-V41 per the
skeleton. Exit 0 clean / 1 registered FAIL / 2 crash
(executor-CRASH.txt, no results)."""

import hashlib
import json
import os
import random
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
R = WPH.R
CEN = WPH.CEN
rp = CEN.rp

# ---- the 1/63 lattice + declared trajectory families ----------------------
LAT = [F(-2) + F(k, 63) for k in range(253)]


def _reflect(k):
    if k < 0:
        return -k
    if k > 252:
        return 504 - k
    return k


def rw_segments(seed, step_ks, n_steps):
    rng = random.Random(seed)
    segs = []
    kx, ky = 126, 126
    for _ in range(n_steps):
        while True:
            r1 = rng.randint(-1, 1)
            r2 = rng.randint(-1, 1)
            if (r1, r2) != (0, 0):
                break
        nx, ny = _reflect(kx + r1 * step_ks), _reflect(ky + r2 * step_ks)
        segs.append(((kx, ky), (nx, ny)))
        kx, ky = nx, ny
    return segs


def seg_segments(seed, n_segs):
    rng = random.Random(seed)
    segs = []
    for _ in range(n_segs):
        a = (rng.randint(0, 252), rng.randint(0, 252))
        b = (rng.randint(0, 252), rng.randint(0, 252))
        segs.append((a, b))
    return segs


def data_segments(task):
    X = CEN.make_task(task, 300, CEN.TASK_SEED[task])[0]
    ks = []
    for (x, y) in X:
        kx = min(252, max(0, int(round((float(x) + 2.0) * 63.0))))
        ky = min(252, max(0, int(round((float(y) + 2.0) * 63.0))))
        ks.append((kx, ky))
    return [(ks[i], ks[i + 1]) for i in range(len(ks) - 1)]


def seg_pts(seg):
    (a, b) = seg
    return (LAT[a[0]], LAT[a[1]]), (LAT[b[0]], LAT[b[1]])


def crossings(S, p, q):
    """Strict-sign crossing count of fold set S along p->q."""
    n = 0
    for (a1, a2, c) in S:
        sp = a1 * p[0] + a2 * p[1] + c
        sq = a1 * q[0] + a2 * q[1] + c
        if (sp > 0) != (sq > 0):
            n += 1
    return n


def l1(p, q):
    return abs(q[0] - p[0]) + abs(q[1] - p[1])


def family_viscosity(S, segs):
    C = 0
    D = F(0)
    for seg in segs:
        p, q = seg_pts(seg)
        C += crossings(S, p, q)
        D += l1(p, q)
    return C, D


# ---- smoke battery (hand pins; registered run proceeds only if clean) -----

def smoke():
    print("== smoke: P-V41 frozen hand pins ==")
    zero, one = F(0), F(1)
    abs1 = rp.Net([2, 2, 1, 1], [
        ([[one, zero], [F(-1), zero]], [zero, zero]),
        ([[one, one]], [F(-1)]),
        ([[F(2)]], [F(1, 4)])])
    S = set(R.build(abs1)["region"]["walls"])
    # the |x1| kink at x1=0 is MASKED (f constant on (-1,1)):
    # the function-side fold set is EXACTLY {x1=-1, x1=+1}
    check(len(S) == 2, f"S-a0: C-ABS1 fold set {sorted(S)} != 2 lines")
    # pencil pin 1: crosses both folds
    p, q = (F(-2) + F(10, 63), F(0)), (F(-2) + F(200, 63), F(0))
    check(crossings(S, p, q) == 2,
          f"S-a1: pencil 2-crossing segment gave "
          f"{crossings(S, p, q)}")
    # pencil pin 2: parallel segment crosses 0
    p, q = (F(-2) + F(10, 63), F(-2) + F(10, 63)), \
           (F(-2) + F(10, 63), F(-2) + F(200, 63))
    check(crossings(S, p, q) == 0,
          f"S-a2: parallel segment gave {crossings(S, p, q)}")
    # pencil pin 3: on-wall start, strict-sign convention -> 0
    p, q = (F(-1), F(-2) + F(10, 63)), \
           (F(-2) + F(10, 63), F(-2) + F(10, 63))
    check(crossings(S, p, q) == 0,
          f"S-a3: on-wall start segment gave {crossings(S, p, q)}")
    # const pin: empty fold set, 0 crossings
    cnet = rp.Net([2, 2, 3, 1], PD42.const_layers(F(1, 4)))
    Sc = set(R.build(cnet)["region"]["walls"])
    check(len(Sc) == 0, f"S-b1: const fold set {sorted(Sc)} not empty")
    p, q = (F(-2), F(-2)), (F(2), F(2))
    check(crossings(Sc, p, q) == 0, "S-b2: const crossings != 0")
    # lattice sanity: 0 on lattice, reflection exact
    check(LAT[126] == 0 and LAT[0] == F(-2) and LAT[252] == F(2),
          "S-c1: lattice endpoints wrong")
    check(_reflect(-8) == 8 and _reflect(260) == 244,
          "S-c2: reflection rule wrong")
    # family determinism: same seed -> same segments
    check(rw_segments(11000, 1, 50) == rw_segments(11000, 1, 50),
          "S-d1: RW path not deterministic")
    print("  datum: smoke clean")


# ---- production --------------------------------------------------------------

def production():
    frozen, trained, random_nets = WPH.rebuild_corpus()
    WPH.loader_controls(frozen, trained, random_nets)
    check(len(WPH.FAILS) == 0, "P-REPRO: WP-H internal checks failed")

    U = []
    for tag, rec in sorted(trained.items()):
        U.append(("TR", tag, rec["net"]))
    for tag, rec in sorted(random_nets.items()):
        U.append(("RN", tag, rec["net"]))
    for ai, sizes in enumerate(CEN.ARCHS):
        for si in range(9):
            U.append(("RN", f"rndf-a{ai}-s{si}",
                      CEN.random_net(sizes, 8000 + 10 * ai + si)))

    rw1 = rw_segments(11000, 1, 200)
    rw8 = rw_segments(12000, 8, 200)
    seg = seg_segments(13000, 200)
    data_segs = {t: data_segments(t) for t in CEN.TASKS}

    per_net = {}
    n_const = 0
    n_skips = 0
    ops_sum = {"TR": 0, "RN": 0}
    for coh, tag, net in U:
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
        rec = {"coh": coh, "tag": tag,
               "sizes": [int(s) for s in net.sizes],
               "func_const": bool(fc), "skip": bool(skipped),
               "ops": R.ops_net(net)}
        if not fc:
            ops_sum[coh] += rec["ops"]
        if not skipped and not fc:
            c, d = family_viscosity(S, rw1)
            rec["rw1_C"] = c
            rec["rw1"] = F(c, 1) / d if d else None
            c, d = family_viscosity(S, rw8)
            rec["rw8"] = F(c, 1) / d if d else None
            c, d = family_viscosity(S, seg)
            rec["seg"] = F(c, 1) / d if d else None
            if coh == "TR":
                t = tag.split("-")[0]
                c, d = family_viscosity(S, data_segs[t])
                rec["data"] = F(c, 1) / d if d else None
                rec["data_task"] = t
            else:
                rec["data_by_task"] = {}
                vs = []
                for t in CEN.TASKS:
                    c, d = family_viscosity(S, data_segs[t])
                    v = F(c, 1) / d if d else F(0)
                    rec["data_by_task"][t] = v
                    vs.append(v)
                rec["data"] = sum(vs) / len(vs)
                rec["data_task"] = "mean4"
        per_net[(coh, tag)] = rec

    fams = ["rw1", "rw8", "seg", "data"]

    def mean(vals):
        vals = [v for v in vals if v is not None]
        return sum(vals) / len(vals) if vals else None

    def cohort(coh):
        return [r for (c, t), r in per_net.items()
                if c == coh and not r["func_const"] and not r["skip"]]

    tr, rn = cohort("TR"), cohort("RN")
    matrix = {}
    bar_met = []
    for fam in fams:
        v_t = mean([r[fam] for r in tr])
        v_r = mean([r[fam] for r in rn])
        arch_deltas = []
        for sizes in CEN.ARCHS:
            st = [r[fam] for r in tr if r["sizes"] == list(sizes)]
            sr = [r[fam] for r in rn if r["sizes"] == list(sizes)]
            arch_deltas.append(mean(st) - mean(sr))
        valid = (v_t is not None and v_r is not None and v_r != 0
                 and all(d is not None for d in arch_deltas)
                 and arch_deltas[0] != 0)
        ok = bool(valid and abs(v_t - v_r) >= v_r / 4 and all(
            (d > 0) if arch_deltas[0] > 0 else (d < 0)
            for d in arch_deltas))
        matrix[fam] = {
            "trained": (float(v_t) if v_t is not None else None),
            "random": (float(v_r) if v_r is not None else None),
            "rel_delta": (float((v_t - v_r) / v_r)
                          if valid else None),
            "arch_delta_signs": [("--" if d is None or d == 0
                                   else ("+" if d > 0 else "-"))
                                  for d in arch_deltas],
            "bar": ok}
        if ok:
            bar_met.append(fam)

    # DATA per-task subtable (trained-own vs random-on-task)
    data_sub = {}
    for t in CEN.TASKS:
        v_t = mean([r["data"] for r in tr if r.get("data_task") == t])
        v_r = mean([r["data_by_task"][t] for r in rn
                    if "data_by_task" in r])
        data_sub[t] = {
            "trained_own": (float(v_t) if v_t is not None else None),
            "random_on_task": (float(v_r)
                               if v_r is not None else None)}

    rw1_steps = mean([F(r["rw1_C"], 1) / 200 for r in tr])
    verdict = "W-V41" if bar_met else "K-V41"
    return {
        "counts": {
            "n_trained": sum(1 for r in per_net.values()
                             if r["coh"] == "TR"),
            "n_random": sum(1 for r in per_net.values()
                            if r["coh"] == "RN"),
            "n_func_const": n_const, "n_build_skips": n_skips},
        "matrix": matrix, "bar_families": bar_met,
        "rw1_crossings_per_step_trained": float(rw1_steps),
        "ops_mean": {"trained": float(F(ops_sum["TR"], 1) /
                                       max(1, len(tr))),
                     "random": float(F(ops_sum["RN"], 1) /
                                      max(1, len(rn)))},
        "data_subtable": data_sub,
        "per_net": {f"{c}:{t}": {
            "coh": r["coh"], "sizes": r["sizes"],
            "const": r["func_const"], "skip": r["skip"],
            "rw1": (float(r["rw1"]) if "rw1" in r else None),
            "rw8": (float(r["rw8"]) if "rw8" in r else None),
            "seg": (float(r["seg"]) if "seg" in r else None),
            "data": (float(r["data"]) if "data" in r else None)}
            for (c, t), r in sorted(per_net.items())},
        "verdict": verdict,
    }


def make_report(res):
    c = res["counts"]
    lines = []
    lines.append("# P-V41 report — trajectory wall-crossing "
                 "viscosity (trained vs random)")
    lines.append("")
    lines.append(f"Universe: {c['n_trained']} trained + "
                 f"{c['n_random']} random-parameter nets "
                 f"({c['n_func_const']} box-const trivial class; "
                 f"{c['n_build_skips']} build-skips). Families: "
                 "RW-1, RW-8, SEG, DATA; L1 displacement; "
                 "strict-sign crossings; exact ℚ.")
    lines.append("")
    lines.append("Viscosity matrix (crossings per unit L1):")
    lines.append("family | trained | random | rel_delta | arch "
                 "signs | bar")
    for fam in sorted(res["matrix"]):
        m = res["matrix"][fam]
        lines.append(f"  {fam}: {m['trained']} | {m['random']} | "
                     f"{m['rel_delta']} | {m['arch_delta_signs']} | "
                     f"{m['bar']}")
    lines.append("")
    lines.append(f"Cost-model datum: mean RW-1 crossings/step "
                 f"(trained) = "
                 f"{res['rw1_crossings_per_step_trained']}; mean "
                 f"forward ops = {res['ops_mean']}.")
    lines.append("")
    lines.append(f"VERDICT: {res['verdict']} — bar families "
                 f"{res['bar_families']}. " + (
        "A training-shaped viscosity law meets the declared bar."
        if res["bar_families"] else
        "No family meets the declared law-bar; the matrix is the "
        "toy-scale boundary datum (sign-detection result, either "
        "sign honest per the reframe); the real-net leg stays "
        "corpus-gated."))
    return "\n".join(lines) + "\n"


def main():
    t0 = time.time()
    print("P-V41: trajectory wall-crossing viscosity (H041 toy leg)")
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
    with open(os.path.join(HERE, "results-pv41.json"), "w") as fh:
        fh.write(json.dumps(res, sort_keys=True))
    with open(os.path.join(HERE, "report.md"), "w") as fh:
        fh.write(make_report(res))
    print(f"TOTAL checks {N_CHECKS[0]}, FAILS {len(FAILS)}")
    print(f"verdict {res['verdict']}  bar-families "
          f"{res['bar_families']}")
    print(f"wall {time.time() - t0:.1f}s")
    if FAILS:
        sys.exit(1)
    print("P-V41 COMPLETE")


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
