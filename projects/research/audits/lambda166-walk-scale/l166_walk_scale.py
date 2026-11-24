#!/usr/bin/env python3
"""λ166 (unit 182) — C-4 WALK-SCALE executor: the walk-vs-enumeration
replacement-share census on the corpus high-wall stratum (all 33 clean nets
with census n_onbox == 8; the pinned single populated band, prereg §1.1 P1).

PREREGISTRATION: report.md in this directory (frozen at commit 8ee3499,
BEFORE this implementation existed). Bars (§2, VERBATIM), the bar-reading
operationalization incl. the pre-committed graded middle (§2.1), falsifiers
F1/F2/F3 (§3), the per-net design (§4), the pilot/F2 plan (§5), the negative
bar (§7), and the mandatory credits (§8) are all frozen there. This file
implements exactly that prereg.

MACHINERY PROVENANCE (importlib-direct, sha-pinned, asserted at load;
NEVER reimplemented — prereg §1.1 P3):
  - l157_derive_skip.py (λ157, commit 864aa40 lineage): the incremental
    walk machinery (W1–W3, pieces, verify, A-VERBATIM assembly, A-RIDE) +
    the copied λ135 baseline machinery (reconstruct_gens / enumerate_cells /
    fit_terms / build_structure / derive_structure) with the F3 ENUM_GUARD
    sentinel in cells_of + the CF op counter + make_queries + eval_S +
    struct_divergences + ser1_bytes_SC1 / parse_stream + the batteries
    (gen_battery, hinge_battery, poly_battery). Consumed VERBATIM.
  - l153_regimeuniverse.py (λ153): the corpus form-building route
    (build_form_corpus: census params → on-box walls → flats → gens → V2b
    with the frozen §1.6 C-RANK resolution → V2c mandatory) + kv_probe
    (f_eval / parse_params / load_clean) + sc1_machinery, each pinned by
    λ153's own PINS at its import. Consumed VERBATIM.

THE COUNTED PIPELINE (F3 scope, prereg §3): l157.derive_skip only. The
λ135-baseline enumeration (plain derive_structure + the CF per-phase pass)
runs OUTSIDE it, in battery context, ENUM_GUARD-counted (expected exactly 2
cells_of calls per net: one plain, one CF).

EXACTNESS: exact Fractions everywhere in values, structure, ratios, and
bar comparisons; zero floating arithmetic in any decision path. Floats
ONLY in the timing records (the census/λ134 convention).

probe_pair87.py NEVER imported; l78-fg-p1-verify2.py NEVER imported (no
import path reaches either; asserted at run end).

STAGES: smoke (bring-up, 2 nets, never the registered record) | pilot
(the 6 seeded-shuffle nets + the F2 decision) | full (the registered
cohort — all 33 unless F2 fired) | det (3-net determinism byte-match).
"""
import hashlib
import importlib.util
import json
import os
import random
import sys
import time
from fractions import Fraction as F

sys.dont_write_bytecode = True

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
L157 = os.path.join(ROOT, "audits", "lambda157-derive-skip")
L153 = os.path.join(ROOT, "audits", "lambda153-regime-universe")
L105 = os.path.join(ROOT, "audits", "lambda105-census-base-rate")
CENSUS = os.path.join(L105, "census-records.jsonl")

# ---------------- sha256 pins (prereg §1.1 P3; asserted at load) ---------
PINS = {
    os.path.join(L157, "l157_derive_skip.py"):
        "41ba22c0cb66cc003b52a0022f3bcc288b37ccdf17df21ddeef5cda53b393f38",
    os.path.join(L153, "l153_regimeuniverse.py"):
        "d223bcf2e1d152e76f54e1c3fcc34800fd49622497217932da60dfa318ca23bb",
}


def sha_check(path):
    h = hashlib.sha256(open(path, "rb").read()).hexdigest()
    if PINS[path] != h:
        raise SystemExit("SHA256 PIN MISMATCH for %s: %s" % (path, h))
    return h


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(mod)
    except SystemExit:
        pass
    return mod


sha_check(os.path.join(L157, "l157_derive_skip.py"))
sha_check(os.path.join(L153, "l153_regimeuniverse.py"))
l157 = _load("l157_derive_skip_l166",
             os.path.join(L157, "l157_derive_skip.py"))
l153 = _load("l153_regimeuniverse_l166",
             os.path.join(L153, "l153_regimeuniverse.py"))
kv = l153.kv

# ---------------- the frozen comparison band (prereg §1.1 P2) -----------
# The 9 seven-wall primaries' r = walk/d4, exact, re-derived at L0 from the
# frozen results-l157.json / results-l135.json columns (prereg P2 table).
R7WALL_EXACT = ["1703/71059", "1705/71059", "3511/144398", "593/24053",
                "1795/72189", "1799/72199", "3613/144298", "3641/143838",
                "3641/143798"]
R7WALL = sorted(F(s) for s in R7WALL_EXACT)
R7_MIN = R7WALL[0]              # 1703/71059
R7_MEDIAN = R7WALL[4]           # 1795/72189
R7_MAX = R7WALL[8]              # 3641/143798
assert (R7_MIN, R7_MEDIAN, R7_MAX) == (F(1703, 71059), F(1795, 72189),
                                       F(3641, 143798))

SEED = 20261122                 # declared (prereg §5)
F2_TRIGGER_S = 13.5 * 60        # 90% of the ≤ 15 CPU-min ceiling (§5)
PILOT_N = 6
FALLBACK_N = 20                  # the declared stratified subsample (§5)
DET_N = 3


def load_stratum():
    """The pinned high-wall stratum (prereg §1.1 P1): clean census records
    with census.n_onbox >= 8 — exactly 33, all at W = 8."""
    out = []
    with open(CENSUS) as fh:
        for line in fh:
            r = json.loads(line)
            if r.get("status") != "ok":
                continue
            if r.get("stratum", {}).get("flagged"):
                continue
            if r["census"]["n_onbox"] >= 8:
                out.append(r)
    assert len(out) == 33, "stratum pin violated: %d nets" % len(out)
    assert all(r["census"]["n_onbox"] == 8 for r in out), \
        "stratum pin violated: non-8 wall counts present"
    out.sort(key=lambda r: r["net"])
    return out


def pilot_pick(strat):
    """The 6 pilot nets: seeded shuffle within the single band, net-id order
    (prereg §5; the λ153 idiom)."""
    rng = random.Random(SEED)
    pool = list(strat)
    rng.shuffle(pool)
    out = sorted(pool[:PILOT_N], key=lambda r: r["net"])
    return out


def fallback_pick(strat):
    """The declared 20-net stratified subsample (prereg §5 fallback)."""
    rng = random.Random(SEED)
    pool = list(strat)
    rng.shuffle(pool)
    out = sorted(pool[:FALLBACK_N], key=lambda r: r["net"])
    return out


def _tot(d):
    return d["mul"] + d["add"] + d["cmp"] + d["div"]


def median_exact(xs):
    """Exact median (λ135's median_frac convention)."""
    s = sorted(xs)
    n = len(s)
    if n % 2:
        return F(s[n // 2])
    return (F(s[n // 2 - 1]) + F(s[n // 2])) / 2


def process_net(rec):
    """The prereg §4 per-net battery. Returns the per-net record dict."""
    nid = "corpus%04d" % rec["net"]
    t_net0 = time.time()
    c0 = time.process_time()
    out = {"net": rec["net"], "par_key": rec["par_key"],
           "n_walls_census": rec["census"]["n_onbox"],
           "n_functional_census": rec["census"]["n_functional"]}
    # ---- 1. the form (λ153 route, uncounted substrate) -----------------
    form, meta = l153.build_form_corpus(rec)
    P_params = kv.parse_params(rec["params"])
    M = form["M"]
    walls = [tuple(w) for w in form["walls"]]
    aff = tuple(form["affine"])
    gam = list(form["hinges"])
    flats_meta = meta["flats_meta"]
    gens_ser = form["gens"]
    assert len(gens_ser) == len(flats_meta) == meta["delta"] \
        == meta["n_flats"], "stream convention: not one-gen-per-k3-flat"
    entries = []
    for fm, sg in zip(flats_meta, gens_ser):
        ks = tuple(sorted(fm["lines"]))
        assert tuple(sorted(sg["sub_walls"])) == ks, \
            "gen sub-triple != the flat's sorted line triple"
        entries.append((ks[0], ks[1], ks[2], sg["beta"]))
    b1, s = l157.ser1_bytes_SC1(nid, M, walls, aff, gam, entries)
    st = l157.parse_stream(s)                       # D1
    assert st["walls"] == walls                     # R1-class roundtrip
    assert st["aff"] == list(aff)
    assert st["hinges"] == gam
    assert st["M"] == M
    out.update({"n_flats": len(st["entries"]),
                "crank_zeroed_cols": meta["rank_zeroed_cols"],
                "kge4_any": any(f["flags"]["kge4"] for f in flats_meta),
                "rescaled_any": meta["rescaled_any"]})
    # ---- 2. G0-class + GEN battery (uncounted) -------------------------
    gens0, gp0 = l157.reconstruct_gens(st)
    fstr0 = l157.make_f_stream(st, gens0)
    mism0 = 0
    for i in range(9):
        for j in range(9):
            px = M * F(i - 4, 4)
            py = M * F(j - 4, 4)
            if fstr0(px, py) != kv.f_eval(P_params, (px, py)):
                mism0 += 1
    assert mism0 == 0, "G0: stream expansion != f_eval on the 9x9 sweep"
    l157.gen_battery(st, gens0, gp0)
    # ---- 3. the counted pipeline (F3 sentinel snapshotted around it) ----
    g0 = l157.ENUM_GUARD["cells_of_calls"]
    t0 = time.time()
    Pw = l157.derive_skip(st, wrap=False)
    t_plain = time.time() - t0
    t0 = time.time()
    Cw = l157.derive_skip(st, wrap=True)
    t_cf = time.time() - t0
    assert Cw["wmeta"] == Pw["wmeta"], "plain/CF walk-meta divergence"
    assert l157.ENUM_GUARD["cells_of_calls"] == g0, \
        "F3 VIOLATION: 2^n sign-combo enumeration fired inside the " \
        "counted incremental pipeline"
    n_walls = len(st["walls"])
    n_final = len(Pw["cells"])
    assert Pw["wmeta"]["created"] <= 1 + n_walls * n_final, \
        "F3: polynomiality bound violated (created > 1+n_walls*n_final)"
    assert not l157.struct_divergences(l157.uncf_struct(Cw["struct"]),
                                       Pw["struct"]), \
        "plain/CF struct divergence (F2-grade)"
    # ---- 4. the λ135-baseline enumeration (battery context) -------------
    t0 = time.time()
    struct135, gens135, fstr135, n_combos = l157.derive_structure(st)
    t_base_plain = time.time() - t0
    # CF per-phase pass (the derive_structure_cf decomposition over the
    # byte-identical l157 copies — d2/d4/d5/d6, prereg §1.1 P6)
    stc = {"nid": st["nid"], "M": l157.CF(st["M"]),
           "walls": l157.cfify(st["walls"]),
           "aff": l157.cfify(st["aff"]),
           "hinges": l157.cfify(st["hinges"]),
           "entries": [(i, j, m, l157.CF(b))
                       for (i, j, m, b) in st["entries"]]}
    t0 = time.time()
    l157.cnt_reset()
    gens_c, _gparams_c = l157.reconstruct_gens(stc)
    d2 = l157.cnt_snap()
    l157.cnt_reset()
    combos_c = l157.enumerate_cells(stc)
    d4 = l157.cnt_snap()
    l157.cnt_reset()
    cells_c = l157.fit_terms(stc, l157.make_f_stream(stc, gens_c),
                             combos_c)
    d5 = l157.cnt_snap()
    l157.cnt_reset()
    struct_cf = l157.build_structure(cells_c, stc["M"])
    d6 = l157.cnt_snap()
    t_base_cf = time.time() - t0
    n_batt_calls = l157.ENUM_GUARD["cells_of_calls"] - g0
    assert n_batt_calls == 2, \
        "battery cells_of calls = %d (expected 2: plain + CF baseline)" \
        % n_batt_calls
    assert not l157.struct_divergences(l157.uncf_struct(struct_cf),
                                       struct135), \
        "baseline CF/plain struct divergence (F2-grade)"
    # ---- 5. PI per net (the F1 KILL-bar; net-local, both sides in-lane) -
    div = l157.struct_divergences(Pw["struct"], struct135)
    pi_clean = (len(div) == 0)
    if pi_clean:
        assert n_final == n_combos, "PI (a): walked count != enumerated"
        for cell, cb in zip(Pw["walked"], Pw["cells"]):
            ref = [((-A, -B), C_) for (A, B, C_)
                   in l157.cons_for(st["walls"], cell["combo"],
                                    l157.box_cons(st["M"]))]
            assert cb["cons"] == ref, "W3: walked cons != cons_for"
        l157.hinge_battery(st, Pw["walked"])
        l157.poly_battery(Pw["cells"], Pw["polys"])
    # ---- 6. the declared query set (λ115 machinery over the ENUMERATED
    #         baseline cells; prereg §4.8) ---------------------------------
    Q, qmeta = l157.make_queries(struct135["cells"], M)
    # ---- 7. PI (e): per-query ops equality, walk vs enum, in-lane -------
    zero = F(0)
    perq_W = []
    perq_E = []
    mism_S = 0
    for (x1, x2) in Q:
        l157.ops_reset()
        l157.eval_S(Pw["struct"], x1, x2, zero)
        perq_W.append(list(l157.ops_snap()))
        l157.ops_reset()
        l157.eval_S(struct135, x1, x2, zero)
        perq_E.append(list(l157.ops_snap()))
        if l157.eval_S(Pw["struct"], x1, x2, zero)[0] \
                != kv.f_eval(P_params, (x1, x2)):
            mism_S += 1
    ops_equal = (perq_W == perq_E)
    if pi_clean:
        assert ops_equal, "PI (e): per-query ops walk != enum"
    # ---- 8. G1-class (vs the direct forward pass) + G1.2 + G1.3 --------
    assert mism_S == 0, "G1: derived eval != f_eval"
    cf_struct = {"bs": Cw["struct"]["bs"],
                 "slabs": Cw["struct"]["slabs"],
                 "trap": Cw["struct"]["trap"],
                 "cells": Cw["struct"]["cells"]}
    cf_zero = l157.CF(0)
    dual_bad = 0
    for qi, (x1, x2) in enumerate(Q):
        cx1 = l157.CF(x1)
        cx2 = l157.CF(x2)
        l157.cnt_reset()
        l157.ops_reset()
        val = l157.eval_S(cf_struct, cx1, cx2, cf_zero)
        arith = (l157.CNT["mul"], l157.CNT["add"], l157.CNT["cmp"])
        if l157.ops_snap() != arith:
            dual_bad += 1
        if l157.uncf(val)[0] != kv.f_eval(P_params, (x1, x2)):
            dual_bad += 1
    assert dual_bad == 0, "G1.2: dual-counter or value disagreement"
    red_cells = [{"cons": c["cons"], "combo": c["combo"],
                  "term": ((c["term"][0][0], c["term"][0][1]),
                           c["term"][1] + 1)} for c in Pw["cells"]]
    struct_red = dict(Pw["struct"])
    struct_red["cells"] = red_cells
    mism_red = 0
    for (x1, x2) in Q:
        if l157.eval_S(struct_red, x1, x2, zero)[0] \
                != kv.f_eval(P_params, (x1, x2)):
            mism_red += 1
    assert mism_red == len(Q), "G1.3 red: corruption NOT detected"
    # ---- 9. the measured columns + r (the datum) ------------------------
    walk_ops = _tot(Cw["phases"]["walk"]["cnt"])
    d4_ops = _tot(d4)
    r = F(walk_ops) / F(d4_ops)
    skip_total = Cw["phases"]["derive_skip_ops_total"]
    base_total = _tot(d2) + d4_ops + _tot(d5) + _tot(d6)
    asm = _tot(Cw["phases"]["assembly"]["cnt"])
    out.update({
        "n_cells": n_final, "n_combos_enum": n_combos,
        "walk_meta": Pw["wmeta"], "verify_points": Pw["n_vpts"],
        "derive_skip_phases": {p: Cw["phases"][p]["cnt"]
                               for p in ("d2_gens", "walk", "pieces",
                                         "verify", "assembly")},
        "derive_skip_phase_totals": {
            p: _tot(Cw["phases"][p]["cnt"])
            for p in ("d2_gens", "walk", "pieces", "verify", "assembly")},
        "assembly_ride_ops": _tot(Cw["phases"]["assembly_ride"]["cnt"]),
        "derive_skip_ops_total": skip_total,
        "baseline_phases": {"d2_gens": d2, "d4_cells": d4,
                            "d5_fits": d5, "d6_structure": d6},
        "baseline_phase_totals": {"d2_gens": _tot(d2), "d4_cells": d4_ops,
                                  "d5_fits": _tot(d5),
                                  "d6_structure": _tot(d6)},
        "derive_prime_ops_total_inlane": base_total,
        "assembly_share_exact": str(F(asm) / F(skip_total)),
        "walk_ops": walk_ops, "d4_baseline_ops": d4_ops,
        "r_exact": str(r), "r_num": r.numerator, "r_den": r.denominator,
        "enum_guard_pipeline_calls": 0,
        "battery_cells_of_calls": n_batt_calls,
        "pi_clean": pi_clean, "pi_divergences": div,
        "g1": {"mism_S": mism_S, "n_query": len(Q), "dual_bad": dual_bad,
               "red_fired": mism_red, "green": 0},
        "q_counts": qmeta,
        "times_sec": {"plain": t_plain, "cf": t_cf,
                      "baseline_plain": t_base_plain,
                      "baseline_cf": t_base_cf,
                      "cpu": time.process_time() - c0,
                      "total": time.time() - t_net0},
    })
    if not pi_clean:
        out["status"] = "KILL_F1_PRODUCT_IDENTITY"
    else:
        out["status"] = "OK"
    return out


def run_cohort(cohort, label):
    recs = []
    cpu0 = time.process_time()
    for i, rec in enumerate(cohort):
        t0 = time.time()
        r = process_net(rec)
        recs.append(r)
        print("[%s] %d/%d net %d: %s cells=%d walk=%d d4=%d r=%s "
              "(%.1fs wall, %.1fs cpu)"
              % (label, i + 1, len(cohort), r["net"], r["status"],
                 r["n_cells"], r["walk_ops"], r["d4_baseline_ops"],
                 r["r_exact"], time.time() - t0, r["times_sec"]["cpu"]),
              flush=True)
    return recs, time.process_time() - cpu0


def strip_timing(rec):
    out = dict(rec)
    out.pop("times_sec", None)
    return out


def write_atomic(path, obj):
    tmp = path + ".tmp"
    with open(tmp, "w") as fh:
        json.dump(obj, fh, indent=1, sort_keys=True, default=str)
        fh.write("\n")
    os.replace(tmp, path)


def main():
    stage = sys.argv[1] if len(sys.argv) > 1 else "all"
    strat = load_stratum()
    here = HERE
    if stage in ("smoke", "all"):
        cohort = strat[:2]
        recs, cpu = run_cohort(cohort, "smoke")
        write_atomic(os.path.join(here, "l166-smoke.json"),
                     {"records": recs, "cpu_sec": cpu})
        print("smoke done: %d nets, %.1f cpu-s" % (len(recs), cpu))
        if stage == "smoke":
            return
    if stage in ("pilot", "all"):
        cohort = pilot_pick(strat)
        recs, cpu = run_cohort(cohort, "pilot")
        spent = cpu
        mean = cpu / len(cohort)
        projected = mean * len(strat) + 0  # full-stratum projection incl.
        #                              the pilot's own share of the cohort
        f2 = projected > F2_TRIGGER_S
        write_atomic(os.path.join(here, "l166-pilot.json"),
                     {"records": recs, "pilot_nets": [r["net"] for r in recs],
                      "pilot_cpu_sec": cpu, "mean_cpu_sec_per_net": mean,
                      "projected_total_cpu_sec": projected,
                      "f2_trigger_sec": F2_TRIGGER_S, "f2_fired": f2})
        print("pilot done: %.1f cpu-s, mean %.2f s/net, projected %.1f s, "
              "F2 %s" % (cpu, mean, projected, "FIRES" if f2
                         else "does not fire"))
        if stage == "pilot":
            return
    if stage in ("full", "all"):
        pilot = json.load(open(os.path.join(here, "l166-pilot.json")))
        f2 = pilot["f2_fired"]
        cohort = fallback_pick(strat) if f2 else strat
        recs, cpu = run_cohort(cohort, "full")
        write_atomic(os.path.join(here, "results-l166.json"),
                     {"records": recs, "cohort": [r["net"] for r in recs],
                      "f2_fired": f2, "cohort_kind":
                      "fallback-20" if f2 else "full-stratum-33",
                      "cpu_sec": cpu})
        print("full done: %d nets, %.1f cpu-s" % (len(recs), cpu))
        if stage == "full":
            return
    if stage in ("det", "all"):
        full = json.load(open(os.path.join(here, "results-l166.json")))
        det_cohort = [r for r in strat
                      if r["net"] in set(full["cohort"])][:DET_N]
        recs, cpu = run_cohort(det_cohort, "det")
        by_net = {r["net"]: r for r in full["records"]}
        bad = []
        for r in recs:
            if strip_timing(r) != strip_timing(by_net[r["net"]]):
                bad.append(r["net"])
        write_atomic(os.path.join(here, "l166-det.json"),
                     {"det_nets": [r["net"] for r in recs],
                      "byte_match": len(bad) == 0, "mismatches": bad,
                      "cpu_sec": cpu})
        print("det done: byte_match=%s (%s)"
              % (len(bad) == 0, "clean" if not bad else bad))
    # import hygiene (the λ136 incident layer; asserted at run end)
    loaded = sorted(m for m in sys.modules
                    if m and ("probe_pair87" in m or "l78" in m))
    assert not loaded, "IMPORT HYGIENE: forbidden modules loaded: %s" % loaded
    print("IMPORT HYGIENE: clean (no probe_pair87/l78 module loaded)")


if __name__ == "__main__":
    main()
