#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""executor.py — WP-P7-R canonical-form REPLICATION lane (frozen
prereg: audits/wp-p7r-canonical-replication/skeleton.md, commit
3714049, BEFORE this run). The instrument (overlay-vertex certified
error, quantization sweep, entropy accounting) is IMPORTED from the
frozen WP-H executor (never re-transcribed; the ORIGINAL corpus's
row zero is never recomputed — frozen results-wph.json is not read
for any bar); arm A is IMPORTED from the frozen WP-P7 executor with
its per-step certified certificates. The confirmation corpus is 36
FRESH trained nets (train seeds 2000 + 100·ti + 10·ai + si, disjoint
from the original 1000-block), same census.py recipe verbatim.
Smoke battery first; the registered run proceeds only if the battery
is clean. All certified-error value paths are exact integer/Fraction
(floats only in: the drift recompute mirroring census verbatim, the
entropy log2 costs, display rounding). Exit 0 pass, 1 registered
FAIL, 2 crash (preserved)."""

import inspect
import json
import math
import os
import statistics
import subprocess
import sys
import time
import traceback
from fractions import Fraction

import numpy as np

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


# ---- the frozen executors, IMPORTED (never re-transcribed) ---------------
# WP-H's module level guards sys.argv and imports census.py; P7's module
# level loads the frozen artifacts it needs. Neither reads argv further.
WPH = _load("wph_executor", os.path.join(
    ROOT, "audits", "wp-harness-protocol", "executor.py"))
P7 = _load("p7_executor", os.path.join(
    ROOT, "audits", "wp-p7-canonical-form", "executor.py"))
CEN = WPH.CEN                          # census.py, imported by WP-H
R = WPH.R                              # the frozen exp-018 machinery
rp = CEN.rp
SWEEP = WPH.SWEEP                      # b = 0..10 (frozen)
GATES = WPH.GATES                      # 1/16 (bar) + 1/256 (context)

FROZEN_RUN3 = json.load(open(os.path.join(
    ROOT, "experiments", "exp-024-trained-net-scale-probe",
    "results", "results-run3.json")))


# ---- INSTR-SRC: the imported arm-A machinery certifies against -----------
# the same instrument (bytecode + filtered-consts identity of every
# instrument function across the two frozen executors).

INSTR_FUNCS = ["build_ipnet", "eval_int", "certified_error",
               "canon_line", "q_b", "quantize_layers",
               "entropy_accounting"]


def instr_src_control():
    for fn in INSTR_FUNCS:
        a, b = getattr(WPH, fn), getattr(P7, fn)
        check(a.__code__.co_code == b.__code__.co_code,
              f"INSTR-SRC: {fn} bytecode diverges between executors")
        ca = [c for c in a.__code__.co_consts
              if not (isinstance(c, str) and len(c) >= 60)]
        cb = [c for c in b.__code__.co_consts
              if not (isinstance(c, str) and len(c) >= 60)]
        check(ca == cb, f"INSTR-SRC: {fn} consts diverge")


def instr_behavior_control(nets):
    """WPH.build_ipnet == P7.build_ipnet (full dict) and
    WPH.certified_error == P7.certified_error on declared nets."""
    for tag, net in nets:
        d1 = WPH.build_ipnet(net.sizes, net.layers)
        d2 = P7.build_ipnet(net.sizes, net.layers)
        check(d1 == d2, f"INSTR-X: {tag} build_ipnet dicts diverge")
    for (tagA, nA), (tagB, nB) in zip(nets, nets[1:]):
        e1 = WPH.certified_error(WPH.build_ipnet(nA.sizes, nA.layers),
                                 WPH.build_ipnet(nB.sizes, nB.layers))
        e2 = P7.certified_error(P7.build_ipnet(nA.sizes, nA.layers),
                                P7.build_ipnet(nB.sizes, nB.layers))
        check(e1 == e2, f"INSTR-X: {tagA}/{tagB} certified errors "
                        f"diverge {e1} vs {e2}")


# ---- the confirmation corpus (skeleton §1; FRESH seeds) -----------------

FRESH_SEED_BASE = 2000                 # frozen in the skeleton


def build_fresh_corpus():
    """36 fresh trained nets, same recipe verbatim, train seeds
    2000 + 100*ti + 10*ai + si; drift gate + attrition as registered."""
    attrition = []
    fresh = {}
    for ti, task in enumerate(CEN.TASKS):
        X, y = CEN.make_task(task, 300, CEN.TASK_SEED[task])
        for ai, sizes in enumerate(CEN.ARCHS):
            for si in range(3):
                tag = f"{task}-a{ai}-s{si}-r"
                seed = FRESH_SEED_BASE + 100 * ti + 10 * ai + si
                # seed-block disjointness, asserted structurally
                check(2000 <= seed <= 2322 and
                      not (1000 <= seed <= 1322) and
                      not (7000 <= seed <= 7022),
                      f"SEED: {tag} seed {seed} outside fresh block")
                Ws, bs = CEN.train_mlp(sizes, X, y, seed)
                net = CEN.rationalized_net(sizes, Ws, bs)
                drift = CEN.max_drift(net, Ws, bs)
                mse = float(((CEN.f_float(Ws, bs, X).ravel() - y) ** 2)
                            .mean())
                if drift > 1.0 / 16.0:
                    attrition.append({"tag": tag, "drift": drift})
                    print(f"  ATTRIT  {tag}  drift={drift:.6f}")
                    continue
                fresh[tag] = {"sizes": list(sizes), "net": net,
                              "drift": drift, "mse": mse, "seed": seed}
    # tag disjointness vs the original corpus (structural, asserted)
    check(set(fresh.keys()).isdisjoint(
        set(FROZEN_RUN3["trained"].keys())),
        "SEED: fresh tag set collides with original corpus keys")
    check(len(fresh) + len(attrition) == 36,
          f"CORPUS: fresh survivors {len(fresh)} + attrition "
          f"{len(attrition)} != 36")
    return fresh, attrition


# ---- per-net processing (imported instrument + imported arm A) ----------

def sweep_vs(ipW, sizes_c, layers_c):
    """(b -> raw/ent bytes, exact eps vs ORIGINAL W) for a candidate
    net — thin composition of the imported WP-H primitives (the same
    composition as WP-H.sweep_net/P7.sweep_candidate)."""
    curve = []
    for b in SWEEP:
        ql = WPH.quantize_layers(layers_c, b)
        ent_bits, per_layer, raw_bits = WPH.entropy_accounting(ql, b)
        ipC = WPH.build_ipnet(list(sizes_c), ql)
        err, arg = WPH.certified_error(ipW, ipC)
        assert isinstance(err, Fraction)
        curve.append({
            "b": b,
            "raw_bits": raw_bits,
            "raw_bytes": -(-raw_bits // 8),
            "ent_bits": round(ent_bits, 6),
            "ent_bytes": math.ceil(ent_bits / 8),
            "per_layer": per_layer,
            "err": str(err),
            "err_f": float(err),
            "argmax": arg,
        })
    return curve


def process_fresh(tag, sizes0, layers0):
    ipW = WPH.build_ipnet(list(sizes0), layers0)
    rec = {"sizes": list(sizes0),
           "params": WPH.net_params(sizes0),
           "n_lines": len(ipW["lines"])}
    # P5 self-error
    e_self, _ = WPH.certified_error(ipW, ipW)
    check(e_self == 0, f"P5: {tag} self-error {e_self} != 0")
    # the fresh net's row-zero baseline (computed ONCE, first time —
    # not a recomputation of the original corpus's row zero)
    curve0 = sweep_vs(ipW, list(sizes0), layers0)
    rec["row_zero"] = curve0
    # E0: fresh trained weights are k/256 dyadics -> b >= 8 identity
    for b in (8, 9, 10):
        check(F(curve0[b]["err"]) == 0,
              f"E0: {tag} b={b} identity error {curve0[b]['err']}")
    # ---- arm A (imported, with per-step certificates)
    sizesA, layersA, fired, certs, is_const = P7.canonicalize_A(
        list(sizes0), layers0)
    rec["const"] = is_const
    changed = not P7.same_net(sizes0, layers0, sizesA, layersA)
    lattice_only = (not is_const and not fired["C5"]
                    and not fired["C6"])
    rec["armA"] = {"sizes": list(sizesA), "fired": fired,
                   "n_certs": len(certs), "changed": changed,
                   "lattice_only": lattice_only}
    curveA = sweep_vs(ipW, sizesA, layersA)
    # B-EXACT: the whole-pipeline certificate
    e = WPH.certified_error(ipW, WPH.build_ipnet(sizesA, layersA))[0]
    check(e == 0, f"B-EXACT: {tag} armA eps {e} != 0")
    rec["armA"]["eps_exact"] = str(e)
    rec["armA"]["curve"] = curveA
    # E0': lattice-only nets identity-quantized at b >= 8
    if lattice_only:
        for b in (8, 9, 10):
            check(F(curveA[b]["err"]) == 0,
                  f"E0p: {tag} b={b} identity error "
                  f"{curveA[b]['err']}")
    # ---- floors (frozen charge convention: ent_bytes + side tag)
    side = 1 if changed else 0
    rec["armA"]["floors"] = {"side": side}
    for g, key in ((F(1, 16), "1_16"), (F(1, 256), "1_256")):
        bs = WPH.bytes_star(curveA, g)
        rec["armA"]["floors"][key] = (bs + side
                                      if bs is not None else None)
    # descriptive context: the +/- pair census (P7's B-PM analog)
    rec["pm_pairs"] = P7.pm_pairs(list(sizes0), layers0)
    return rec


def machinery_equality(tag, net, rec):
    """Integer path == reps.net_eval on the full 64x64 grid, original
    AND canonical forms (degenerate canonical -> constant check)."""
    ip = WPH.build_ipnet(net.sizes, net.layers)
    mism = 0
    for a in CEN.GRID:
        for b_ in CEN.GRID:
            got = F(WPH.eval_int(ip, WPH.grid_point_num(a),
                                 WPH.grid_point_num(b_), 63),
                    63 * ip["den_factor"])
            if got != R.net_eval(net, (a, b_)):
                mism += 1
    check(mism == 0, f"P6: {tag} {mism} machinery-eval mismatches")
    sA = rec["armA"]["sizes"]
    _, layersA, _, _, _ = P7.canonicalize_A(list(net.sizes),
                                            net.layers)
    if sA[1] >= 1 and sA[2] >= 1:
        cnet = rp.Net(sA, layersA)
        ipC = WPH.build_ipnet(sA, layersA)
        mism = 0
        for a in CEN.GRID:
            for b_ in CEN.GRID:
                got = F(WPH.eval_int(ipC, WPH.grid_point_num(a),
                                     WPH.grid_point_num(b_), 63),
                        63 * ipC["den_factor"])
                if got != R.net_eval(cnet, (a, b_)):
                    mism += 1
        check(mism == 0,
              f"P6c: {tag} canonical {mism} mismatches")
    else:
        ipC = WPH.build_ipnet(sA, layersA)
        f0 = F(WPH.eval_int(ipC, 0, 0, 1), ipC["den_factor"])
        okc = all(
            F(WPH.eval_int(ipC, WPH.grid_point_num(a),
                           WPH.grid_point_num(b_), 63),
              63 * ipC["den_factor"]) == f0
            for a in CEN.GRID for b_ in CEN.GRID)
        check(okc, f"P6c: {tag} degenerate canonical not const")


# ---- production ---------------------------------------------------------

def compute_production():
    # P-REPRO (recipe fidelity): the imported WP-H control suite,
    # verbatim — original-seed corpus rebuild vs frozen run3
    # (P1-P4: keys, sizes, drift, mse, bitwise). This certifies
    # same-recipe-ness; it does NOT touch results-wph.json (the
    # original row zero is never recomputed).
    frozen, trained, random = WPH.rebuild_corpus()
    WPH.loader_controls(frozen, trained, random)
    print(f"  P-REPRO: original corpus reproduced "
          f"({len(trained)} trained + {len(random)} random)")

    # the fresh confirmation corpus
    fresh, attrition = build_fresh_corpus()
    rec = {"trained_r": {}, "attrition": attrition}
    for tag, r in fresh.items():
        rec["trained_r"][tag] = process_fresh(
            tag, r["sizes"], r["net"].layers)
        print(f"  done {tag}")

    # INSTR-X behavioral + machinery equality on 4 declared fresh nets
    declared = ["pwl3-a0-s0-r", "fold-a1-s1-r", "bump-a2-s2-r",
                "xor4-a2-s0-r"]
    nets4 = [(t, fresh[t]["net"]) for t in declared]
    instr_behavior_control(nets4)
    for tag, net in nets4:
        machinery_equality(tag, net, rec["trained_r"][tag])

    # P8 grid domination on the declared fresh net, all 11 budgets
    bad8 = WPH.p8_grid_domination(
        fresh["xor4-a2-s0-r"]["net"],
        rec["trained_r"]["xor4-a2-s0-r"]["row_zero"])
    check(not bad8, f"P8: grid domination violated at {bad8}")
    rec["p8_violations"] = bad8

    # ---- classification (the same certified C1 instrument)
    const_tags = sorted(t for t, r in rec["trained_r"].items()
                        if r["const"])
    nonconst = sorted(t for t, r in rec["trained_r"].items()
                      if not r["const"])
    n_prime = len(nonconst)
    rec["classification"] = {
        "const_tags": const_tags, "n_const": len(const_tags),
        "n_nonconst": n_prime}
    # the fresh constant class is a replication readout (orig: 14/36)
    print(f"  classification: {len(const_tags)} const / "
          f"{n_prime} nonconstant (attrition {len(attrition)})")

    # ---- frozen bars (skeleton §4)
    T = math.ceil(11 * n_prime / 22) if n_prime else None
    stats = {"win": 0, "ge25": 0, "eq": 0, "worse": 0, "infeas": 0}
    ratios_ent = []
    per_net = {}
    for tag in nonconst:
        r = rec["trained_r"][tag]
        rz16 = WPH.bytes_star(r["row_zero"], F(1, 16))
        c16 = r["armA"]["floors"]["1_16"]
        cls = None
        if c16 is None:
            cls = "infeas"
        elif c16 < rz16:
            cls = "win"
        elif c16 == rz16:
            cls = "eq"
        else:
            cls = "worse"
        stats[cls] += 1
        if c16 is not None and 4 * c16 <= 3 * rz16:
            stats["ge25"] += 1
        per_net[tag] = {
            "rz16": rz16, "c16": c16, "class": cls,
            "rz256": WPH.bytes_star(r["row_zero"], F(1, 256)),
            "c256": r["armA"]["floors"]["1_256"],
            "armA_b8_ent_bits": r["armA"]["curve"][8]["ent_bits"],
            "rz_b8_ent_bits": r["row_zero"][8]["ent_bits"],
            "b8_ratio": (r["armA"]["curve"][8]["ent_bits"] /
                         r["row_zero"][8]["ent_bits"]),
            "fired": {k: v for k, v in r["armA"]["fired"].items()
                      if v},
            "side": r["armA"]["floors"]["side"],
        }
        ratios_ent.append(per_net[tag]["b8_ratio"])
    med = statistics.median(ratios_ent) if ratios_ent else None

    if n_prime == 0:
        rwin = "UNDEFINED (n' = 0)"
        rwin25 = "UNDEFINED (n' = 0)"
    else:
        rwin = ("REPLICATES (REGISTERS)"
                if stats["win"] >= T and med is not None and med < 1
                else "DOES NOT REPLICATE (registration re-scopes "
                     "to the original corpus)")
        rwin25 = ("REGISTERS"
                  if stats["ge25"] >= T and med is not None
                  and med <= 0.85
                  else "DOES NOT REGISTER")
    rec["bars"] = {
        "R_WIN": {"n_nonconst": n_prime, "threshold_T": T,
                  **stats, "median_ratio_b8": med,
                  "verdict": rwin},
        "R_WIN_25": {"n_nonconst": n_prime, "threshold_T": T,
                    "ge25": stats["ge25"], "median_ratio_b8": med,
                    "verdict": rwin25},
        "nonconst_table": per_net,
    }
    return rec


def writer(rec, meta):
    """Serialize with type asserts: every curve eps must be an exact
    Fraction string."""
    for tag, r in rec["trained_r"].items():
        for c in r["row_zero"] + r["armA"]["curve"]:
            e = F(c["err"])
            assert isinstance(e, Fraction)
            assert c["err"] == str(e)
    out = {"meta": meta}
    out.update(rec)
    return json.dumps(out, indent=1, sort_keys=True)


def run_batteries():
    """The imported frozen batteries, each twice in-process for
    determinism; fails merged ONCE per module after both passes."""
    s1 = WPH.smoke_battery()
    s2 = WPH.smoke_battery()
    check(json.dumps(s1, sort_keys=True) ==
          json.dumps(s2, sort_keys=True),
          "smoke determinism: WP-H battery not byte-identical")
    p1 = P7.battery()
    p2 = P7.battery()
    check(json.dumps(p1, sort_keys=True) ==
          json.dumps(p2, sort_keys=True),
          "smoke determinism: P7 battery not byte-identical")
    instr_src_control()
    return {"wph_smoke": s1, "p7_smoke": p1}


def main():
    t0 = time.time()
    date0 = subprocess.run(["date"], capture_output=True,
                           text=True).stdout.strip()
    print(f"WP-P7-R executor — start {date0}")
    print(f"python {sys.version.split()[0]}, numpy {np.__version__}")

    print("SMOKE BATTERY (imported, frozen)")
    smoke = run_batteries()
    for mod, name in ((WPH, "WP-H"), (P7, "WP-P7")):
        FAILS.extend(mod.FAILS)
        N_CHECKS[0] += mod.N_CHECKS[0]
    print(f"smoke done: {N_CHECKS[0]} checks, {len(FAILS)} fails")
    if FAILS:
        print("SMOKE FAILED — registered run NOT performed")
        sys.exit(1)

    print("REGISTERED RUN")
    rec1 = compute_production()
    ser1 = writer(rec1, {})
    print("determinism pass 2 ...")
    rec2 = compute_production()
    ser2 = writer(rec2, {})
    check(ser1 == ser2, "P7-R: production not byte-identical")
    # merge the imported modules' production-pass check counts
    for mod in (WPH, P7):
        FAILS.extend(mod.FAILS)
        N_CHECKS[0] += mod.N_CHECKS[0]

    date1 = subprocess.run(["date"], capture_output=True,
                           text=True).stdout.strip()
    meta = {
        "start_date": date0, "end_date": date1,
        "wall_sec": round(time.time() - t0, 1),
        "checks": N_CHECKS[0], "fails": len(FAILS),
        "sweep": SWEEP, "box": "[-2,2]^2",
        "gates": ["1/16", "1/256"],
        "skeleton_commit": "3714049",
        "instrument_import": "audits/wp-harness-protocol/executor.py",
        "armA_import": "audits/wp-p7-canonical-form/executor.py",
        "fresh_seed_rule": "2000 + 100*ti + 10*ai + si",
        "smoke": smoke,
    }
    final = writer(rec1, meta)
    path = os.path.join(HERE, "results-wpp7r.json")
    with open(path, "w") as fh:
        fh.write(final)
    reparsed = json.load(open(path))
    check(reparsed == json.loads(final), "production write round-trip")

    print()
    print("=" * 64)
    b = rec1["bars"]
    cl = rec1["classification"]
    print(f"corpus: {len(rec1['trained_r'])} fresh survivors, "
          f"attrition {len(rec1['attrition'])}; const "
          f"{cl['n_const']}, nonconst {cl['n_nonconst']}")
    r = b["R_WIN"]
    print(f"R-WIN (primary): {r['verdict']} — strict wins "
          f"{r['win']}/{r['n_nonconst']} vs T={r['threshold_T']}, "
          f"ge25 {r['ge25']}, eq {r['eq']}, worse {r['worse']}, "
          f"infeas {r['infeas']}, median b8 ratio "
          f"{r['median_ratio_b8']}")
    print(f"R-WIN-25 (secondary): {b['R_WIN_25']['verdict']} — "
          f"ge25 {b['R_WIN_25']['ge25']}/{b['R_WIN_25']['n_nonconst']}"
          f" vs T={b['R_WIN_25']['threshold_T']}")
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
