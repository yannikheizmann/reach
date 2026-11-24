#!/usr/bin/env python3
"""λ177 (unit 193) — C-3 W-TAIL executor: λ170's walk-vs-enumeration
replacement-ratio ladder measured at the on-box tail W ∈ {13,14,15} —
the 16 tail nets of the λ170 400-draw population (hist 13:11 / 14:4 /
15:1), on the pinned λ170 synthetic route.

PREREGISTRATION: report.md in this directory (frozen at commit adb020e,
pushed BEFORE this implementation existed). Bars (§2, VERBATIM), the
bar-reading operationalization incl. the pre-committed graded middle
(§2.1), falsifiers F1 (the two-leg control, §3) / F2 (the pilot + the
declared subsample + the mechanical ≤ 900 CPU-s gates, §5) / F3 (the
ENUM_GUARD sentinel, §3), the per-net design (§4), the plan + tiers
(§5), the negative bars (§7) and the mandatory credits (§8) are all
frozen there. This file implements exactly that prereg.

MACHINERY PROVENANCE (importlib-direct, sha-pinned, asserted at load;
NEVER reimplemented): l170_synth_walls.py — the λ170 registered module
— is imported WHOLE (its own nine-file PINS chain asserts at its load);
this lane consumes l170.synth_net / walls_and_box / build_form_synth /
control_net / median_exact / _tot / strip_timing / write_atomic and the
l157 machinery THROUGH it. The per-net driver `process_tail_net` mirrors
l170.process_synth_net with the ONE declared adaptation (prereg §4):
the meta-pin source is THIS lane's scan pin (n_walls_onbox per net,
all 400 ks) instead of λ170's pin3 (n_walls_onbox + bytes_SC1) — every
changed line carries a `λ177-ADAPT` comment; all else verbatim.

THE COUNTED PIPELINE (F3 scope): l157.derive_skip only. The λ135
baseline enumeration runs OUTSIDE it, in battery context,
ENUM_GUARD-counted (expected exactly 2 cells_of calls per net).

STAGES (prereg §5): scan (the cohort freeze + the hist byte-equal
generator control) | control (F1: LEG-1 the 28 primaries byte-exact vs
the frozen λ157 columns + LEG-2 the stratified λ170 cohort re-run
{syn0008, syn0015, syn0006, syn0003} byte-exact vs the frozen λ170
records — any divergence KILL, the probe STOPS) | pilot (the first
STREAM-OK W13 net ascending k — the declared extension to W14/W15 if
the W13 band measures no OK net; the F2 projection) | full (the
declared subsample [2nd W13, 1st W14, the lone W15] + T-PLUS, each net
gated by projected_total ≤ 900 CPU-s — projected_total = SPENT + the
current net's estimate + Σ(later planned nets at their band means,
growth anchors carrying the 1.25× conservative margin) + det_est; a
gate failure is a DESCOPED-BY-COST record, declared-and-reported never
silent; L2: the extended ladder + the bar read) | det (1-net
determinism byte-match, timing stripped — the λ172 cost-ledger
isolation: no persistent cross-stage ledger exists; each stage measures
its own process_time delta).

EXACTNESS: exact Fractions/integers in every value, structure, ratio
and bar comparison; ZERO floating arithmetic in any decision path
(floats ONLY in the timing records + the cost projections, which are
timing-class by construction). The λ170 §11.7 display-column rule
machine-enforced: every bar leg and per-net straddle entry records the
exact cross-multiplication products vs 4529/4160729.

probe_pair87.py NEVER imported; l78-fg-p1-verify2.py NEVER imported.
"""
import importlib.util
import json
import os
import sys
import time
from fractions import Fraction as F

sys.dont_write_bytecode = True

HERE = os.path.dirname(os.path.abspath(__file__))
L170D = os.path.join(os.path.dirname(HERE), "lambda170-synth-walls")

PINS = {
    os.path.join(L170D, "l170_synth_walls.py"):
        "2baa294408f27e5ec8346ee6a830fe6b0afb23b6efb5b7684e4f420f03f5fe32",
    os.path.join(L170D, "results-l170.json"):
        "7b64d1ef0d0d681f5d2bc846f5a05ffc6578e5648654341a3be10b233a0cffa7",
    os.path.join(L170D, "l170-bringup.json"):
        "4858e50b0ab5d91ae89e30d541800799c79e1aa12be9cf141647ba80eb475065",
}


def sha_check(path):
    import hashlib
    h = hashlib.sha256(open(path, "rb").read()).hexdigest()
    if PINS[path] != h:
        raise SystemExit("SHA256 PIN MISMATCH for %s: %s" % (path, h))


for p in PINS:
    sha_check(p)


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


l170 = _load("l170_l177", os.path.join(L170D, "l170_synth_walls.py"))
l157 = l170.l157
reps = l170.reps
M_BOX = l170.M_BOX
R170 = json.load(open(os.path.join(L170D, "results-l170.json")))
BRING = json.load(open(os.path.join(L170D, "l170-bringup.json")))

# ---------------- the frozen bar value (prereg §0 P1, VERBATIM) --------
W12_BAR = F(4529, 4160729)
_frozen_w12 = R170["band_r"]["12"]["median_exact"]
assert str(W12_BAR) == _frozen_w12, \
    "bar-value drift vs the frozen λ170 record: %s" % _frozen_w12
HARD_CEILING = 900.0            # CPU-s, all-inclusive (prereg §5/§6)
ANCHOR_MARGIN = 1.25            # the conservative margin on the
#                                growth-anchored (unmeasured-band) means
TAIL_BANDS = (13, 14, 15)
# 2026-11-22: the DEFECT RUN (the first pilot invocation) was killed at
# the 300-s shell timeout having already salvaged k=9 (W13, OK) and
# k=38 (W14, OK) as unregistered stdout-only observations (records lost
# with the process); its ~300 CPU-s wall is charged HONESTLY to this
# lane's budget in every F2 gate and the cost ledger — recorded never
# silent (prereg §5/§6). Root cause fixed at the pilot block (the loop
# ran on past the successful pilot into W14/W15).
DEFECT_RUN_CPU_SEC = 300.0
PROC_T0 = time.process_time()


# ---------------- the cohort freeze (prereg §1.1, the scan) -------------
def run_scan():
    """The deterministic 400-draw re-census: synth_net(k) → walls_and_box
    → the on-box count at M=4 (the P9 convention). The hist MUST
    reproduce the frozen pin_b_hist.onbox_hist byte-exactly (the
    generator-route control); the 16 tail nets are named — membership =
    ALL tail-band nets, no selection freedom."""
    c0 = time.process_time()
    hist_on = {}
    onbox_map = {}
    for k in range(1, 401):
        net, _pars = l170.synth_net(k)
        _walls_all, onbox, _Mcert = l170.walls_and_box(net)
        wo = len(onbox)
        hist_on[wo] = hist_on.get(wo, 0) + 1
        onbox_map[k] = wo
    hist_str = {str(a): b for a, b in sorted(hist_on.items())}
    frozen_hist = BRING["pin_b_hist"]["onbox_hist"]
    if hist_str != frozen_hist:
        raise SystemExit(
            "F1-CLASS KILL (scan): the re-census hist diverges from the "
            "frozen pin_b_hist.onbox_hist\n  got    %s\n  frozen %s"
            % (hist_str, frozen_hist))
    bands = {}
    for k, wo in onbox_map.items():
        if wo in TAIL_BANDS:
            bands.setdefault(wo, []).append(k)
    for w in TAIL_BANDS:
        bands[w] = sorted(bands.get(w, []))
    assert (len(bands[13]), len(bands[14]), len(bands[15])) == (11, 4, 1), \
        "tail band counts drift vs the frozen hist 13:11/14:4/15:1"
    per_net = []
    for w in TAIL_BANDS:
        for k in bands[w]:
            net, _pars = l170.synth_net(k)
            walls_all, onbox, Mcert = l170.walls_and_box(net)
            per_net.append({"k": k, "band": w,
                            "n_walls_total": len(walls_all),
                            "n_walls_onbox": len(onbox),
                            "cert_M": str(Mcert)})
    out = {"n_draws": 400,
           "onbox_hist": hist_str,
           "tail_bands": {str(w): bands[w] for w in TAIL_BANDS},
           "tail_per_net": per_net,
           "onbox_map": {str(k): onbox_map[k] for k in range(1, 401)},
           "cpu_sec": time.process_time() - c0}
    l170.write_atomic(os.path.join(HERE, "l177-pin-scan.json"), out)
    print("scan done: hist byte-equal the frozen record; tail bands %s"
          % {w: bands[w] for w in TAIL_BANDS}, flush=True)
    return out


def load_tail_meta(scan):
    """The driver's meta-pin source (the λ177-ADAPT, prereg §4): every
    draw's on-box wall count from the scan pin."""
    return {str(k): {"n_walls_onbox": v}
            for k, v in scan["onbox_map"].items()}


TAIL_META = {}


# ---------------- the per-net driver (prereg §4) ------------------------
def process_tail_net(k):
    """λ170.process_synth_net mirrored with the ONE declared adaptation
    (the scan-pin meta source; the pin3 bytes_SC1 re-assert dropped —
    prereg §1.2 P-DEVIATION). Changed lines carry `λ177-ADAPT`; all else
    verbatim (the λ165 ast-diff discipline)."""
    nid = "syn%04d" % k
    t_net0 = time.time()
    c0 = time.process_time()
    out = {"k": k, "nid": nid}
    # ---- 1. form (the declared synthetic route, uncounted substrate) ---
    net, pars = l170.synth_net(k)
    walls_all, onbox, Mcert = l170.walls_and_box(net)
    out["n_walls_total"] = len(walls_all)
    out["n_walls"] = len(onbox)               # the registered W (P9)
    out["cert_M"] = str(Mcert)
    meta_pin = TAIL_META[str(k)]              # λ177-ADAPT: the scan pin
    assert out["n_walls"] == meta_pin["n_walls_onbox"], "band drift vs scan"
    form, meta = l170.build_form_synth(net, onbox, M_BOX)
    assert meta["delta"] == meta["n_flats"] and not meta["kge4_any"], \
        "stream convention violated"           # λ177-ADAPT (message only)
    entries = []
    for fm, sg in zip(meta["flats_meta"], form["gens"]):
        ks = tuple(sorted(fm["lines"]))
        assert tuple(sorted(sg["sub_walls"])) == ks, \
            "gen sub-triple != flat's sorted line triple"
        entries.append((ks[0], ks[1], ks[2], sg["beta"]))
    b1, s = l157.ser1_bytes_SC1(nid, M_BOX, onbox, tuple(form["affine"]),
                                list(form["hinges"]), entries)
    # λ177-ADAPT: λ170's pin3 bytes_SC1 re-assert dropped (P-DEVIATION);
    # the roundtrip asserts below carry the substrate check.
    st = l157.parse_stream(s)                              # D1
    assert st["walls"] == onbox                            # R1 roundtrip
    assert st["aff"] == list(form["affine"])
    assert st["hinges"] == list(form["hinges"])
    assert st["M"] == M_BOX
    out.update({"n_flats": len(st["entries"]),
                "rank_zeroed_cols": meta["rank_zeroed_cols"],
                "rescaled_any": meta["rescaled_any"]})
    # ---- 2. G0-class + GEN battery (uncounted) --------------------------
    gens0, gp0 = l157.reconstruct_gens(st)
    fstr0 = l157.make_f_stream(st, gens0)
    mism0 = 0
    for i in range(9):
        for j in range(9):
            px = M_BOX * F(i - 4, 4)
            py = M_BOX * F(j - 4, 4)
            if fstr0(px, py) != reps.net_eval(net, (px, py)):
                mism0 += 1
    assert mism0 == 0, "G0: stream expansion != net_eval on the 9x9 sweep"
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
    # ---- 5. PI per net (the F1-class KILL-bar; net-local, in-lane) ------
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
    #         baseline cells; prereg P8) -----------------------------------
    Q, qmeta = l157.make_queries(struct135["cells"], M_BOX)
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
                != reps.net_eval(net, (x1, x2)):
            mism_S += 1
    ops_equal = (perq_W == perq_E)
    if pi_clean:
        assert ops_equal, "PI (e): per-query ops walk != enum"
    # ---- 8. G1-class (vs the direct forward pass) + G1.2 + G1.3 ---------
    assert mism_S == 0, "G1: derived eval != net_eval"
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
        if l157.uncf(val)[0] != reps.net_eval(net, (x1, x2)):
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
                != reps.net_eval(net, (x1, x2)):
            mism_red += 1
    assert mism_red == len(Q), "G1.3 red: corruption NOT detected"
    # ---- 9. the measured columns + r + the census (the datum) -----------
    walk_ops = l170._tot(Cw["phases"]["walk"]["cnt"])
    d4_ops = l170._tot(d4)
    r = F(walk_ops) / F(d4_ops)
    skip_total = Cw["phases"]["derive_skip_ops_total"]
    asm = l170._tot(Cw["phases"]["assembly"]["cnt"])
    out.update({
        "n_cells": n_final, "n_combos_enum": n_combos,
        "combo_grid": 2 ** n_walls,
        "density_exact": str(F(n_final, 2 ** n_walls)),
        "walk_meta": Pw["wmeta"], "verify_points": Pw["n_vpts"],
        "derive_skip_phases": {p: Cw["phases"][p]["cnt"]
                               for p in ("d2_gens", "walk", "pieces",
                                         "verify", "assembly")},
        "derive_skip_phase_totals": {
            p: l170._tot(Cw["phases"][p]["cnt"])
            for p in ("d2_gens", "walk", "pieces", "verify", "assembly")},
        "assembly_ride_ops": l170._tot(Cw["phases"]["assembly_ride"]["cnt"]),
        "derive_skip_ops_total": skip_total,
        "baseline_phases": {"d2_gens": d2, "d4_cells": d4,
                            "d5_fits": d5, "d6_structure": d6},
        "baseline_phase_totals": {"d2_gens": l170._tot(d2),
                                  "d4_cells": d4_ops,
                                  "d5_fits": l170._tot(d5),
                                  "d6_structure": l170._tot(d6)},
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


def attempt(k):
    """One net attempt (the gate is computed by the caller)."""
    t0 = time.time()
    c0 = time.process_time()
    try:
        rec = process_tail_net(k)
    except AssertionError as exc:
        rec = {"k": k, "nid": "syn%04d" % k,
               "status": "DESCOPE: %s" % (exc,),
               "times_sec": {"total": time.time() - t0,
                             "cpu": time.process_time() - c0}}
    except Exception as exc:
        rec = {"k": k, "nid": "syn%04d" % k,
               "status": "ERROR: %r" % (exc,),
               "times_sec": {"total": time.time() - t0,
                             "cpu": time.process_time() - c0}}
    print("[net] k=%d: %s band=%s cells=%s walk=%s d4=%s r=%s"
          % (k, rec.get("status"), rec.get("n_walls"),
             rec.get("n_cells"), rec.get("walk_ops"),
             rec.get("d4_baseline_ops"), rec.get("r_exact")),
          flush=True)
    return rec


def descope_by_cost(k, projected, limit=HARD_CEILING):
    rec = {"k": k, "nid": "syn%04d" % k,
           "status": "DESCOPE-BY-COST",
           "gate_projected_cpu_sec": projected,
           "gate_limit_cpu_sec": limit}
    print("[gate] k=%d DESCOPED-BY-COST (projected %.1f > %.0f)"
          % (k, projected, limit), flush=True)
    return rec


# ---------------- comparison + projection helpers ------------------------
def json_roundtrip(rec):
    """Normalize a live record exactly as the committed JSON (the λ175
    pre-commit discipline: comparisons at parsed-JSON grade)."""
    return json.loads(json.dumps(rec, default=str))


def strip_timing(rec):
    out = dict(rec)
    out.pop("times_sec", None)
    return out


def band_mean(recs, band):
    xs = [r["times_sec"]["cpu"] for r in recs
          if r.get("status") == "OK" and r.get("n_walls") == band]
    return (sum(xs) / len(xs)) if xs else None


# ---------------- the L2 bar read (prereg §2.1) ---------------------------
def xcmp(fr):
    """The exact cross-multiplication vs 4529/4160729 (the §11.7 rule,
    machine-enforced)."""
    return (fr.numerator * 4160729, 4529 * fr.denominator,
            fr.numerator * 4160729 < 4529 * fr.denominator)


def bar_read(all_recs):
    ok = [r for r in all_recs if r.get("status") == "OK"]
    band_r = {}
    for w in TAIL_BANDS:
        rs = [F(x["r_num"], x["r_den"]) for x in ok
              if x["n_walls"] == w]
        if rs:
            med = l170.median_exact(rs)
            a, b, below = xcmp(med)
            band_r[str(w)] = {"n": len(rs),
                              "median_exact": str(med),
                              "min_exact": str(min(rs)),
                              "max_exact": str(max(rs)),
                              "median_xcmp_vs_W12bar":
                                  {"median_num_x_4160729": a,
                                   "4529_x_median_den": b,
                                   "strictly_below_W12_median": below}}
    straddle = []
    for x in ok:
        fr = F(x["r_num"], x["r_den"])
        a, b, below = xcmp(fr)
        straddle.append({"nid": x["nid"], "k": x["k"], "W": x["n_walls"],
                         "r_exact": str(fr),
                         "r_num_x_4160729": a, "4529_x_r_den": b,
                         "strictly_below_W12_median": below})
    rs_all = [F(x["r_num"], x["r_den"]) for x in ok]
    overall = l170.median_exact(rs_all) if rs_all else None
    continues_c1 = (bool(band_r)
                    and all(band_r[w]["median_xcmp_vs_W12bar"]
                            ["strictly_below_W12_median"]
                            for w in band_r))
    pi_clean_all = all(r.get("pi_clean") for r in ok)
    g1_clean_all = all(r.get("g1", {}).get("mism_S") == 0
                       and r.get("g1", {}).get("dual_bad") == 0
                       and r.get("g1", {}).get("red_fired")
                       == r.get("g1", {}).get("n_query")
                       for r in ok)
    continues_c2 = bool(ok) and pi_clean_all and g1_clean_all
    saturates_c1 = any(not band_r[w]["median_xcmp_vs_W12bar"]
                       ["strictly_below_W12_median"] for w in band_r)
    saturates_c2 = any(not r.get("pi_clean", True)
                      for r in all_recs
                      if r.get("status") in ("OK",
                                             "KILL_F1_PRODUCT_IDENTITY"))
    n_above = sum(1 for e in straddle
                  if not e["strictly_below_W12_median"])
    return {"band_r": band_r, "straddle_census": straddle,
            "overall_median_exact": str(overall) if overall else None,
            "measured_bands": [w for w in TAIL_BANDS
                               if str(w) in band_r],
            "n_measured_ok": len(ok),
            "bar_read": {
                "continues_c1_every_band_median_below_W12_median":
                    bool(continues_c1),
                "continues_c2_pi_g1_clean": bool(continues_c2),
                "BAR_WTAIL_CONTINUES_fires":
                    bool(continues_c1 and continues_c2),
                "saturates_c1_some_band_median_ge_W12_median":
                    bool(saturates_c1),
                "saturates_c2_pi_fail": bool(saturates_c2),
                "BAR_WTAIL_SATURATES_fires":
                    bool(saturates_c1 or saturates_c2),
                "graded_middle_neither_bar": bool(
                    not (continues_c1 and continues_c2)
                    and not (saturates_c1 or saturates_c2)),
                "per_net_above_W12_median": n_above}}


def co_reports(all_recs):
    ok = [r for r in all_recs if r.get("status") == "OK"]
    dens = {}
    asm = {}
    for w in TAIL_BANDS:
        ds = [F(x["density_exact"]) for x in ok if x["n_walls"] == w]
        if ds:
            dens[str(w)] = {"n": len(ds),
                            "median_exact": str(l170.median_exact(ds)),
                            "min_exact": str(min(ds)),
                            "max_exact": str(max(ds))}
        ass = [F(x["assembly_share_exact"]) for x in ok
               if x["n_walls"] == w]
        if ass:
            asm[str(w)] = {"n": len(ass),
                           "min_exact": str(min(ass)),
                           "max_exact": str(max(ass))}
    return {"density_by_band": dens, "assembly_share_by_band": asm}


def extended_ladder(br):
    ladder = {}
    for w in ("9", "10", "11", "12"):
        ladder[w] = {"source": "frozen results-l170.json (λ170, T1)",
                     "median_exact": R170["band_r"][w]["median_exact"],
                     "n": R170["band_r"][w]["n"]}
    for w in TAIL_BANDS:
        if str(w) in br["band_r"]:
            ladder[str(w)] = {"source": "THIS LANE (λ177)",
                              "median_exact":
                                  br["band_r"][str(w)]["median_exact"],
                              "n": br["band_r"][str(w)]["n"]}
    return ladder


# ---------------- main ---------------------------------------------------
def main():
    stage = sys.argv[1] if len(sys.argv) > 1 else "all"
    stage_cpus = {}

    # ---------------- SCAN (the cohort freeze; a generator control) ----
    if stage in ("scan", "all"):
        scan = run_scan()
        stage_cpus["scan"] = scan["cpu_sec"]
        if stage == "scan":
            return finish()
    else:
        scan = json.load(open(os.path.join(HERE, "l177-pin-scan.json")))
        assert scan["onbox_hist"] == BRING["pin_b_hist"]["onbox_hist"], \
            "scan pin hist drift vs the frozen bring-up record"
        stage_cpus["scan"] = scan["cpu_sec"]
    TAIL_META.update(load_tail_meta(scan))
    bands = {int(w): ks for w, ks in scan["tail_bands"].items()}

    # ---------------- CONTROL (F1; before ANY W ≥ 13 measurement) ------
    if stage in ("control", "all"):
        c0 = time.process_time()
        leg1_recs = []
        for k in l170.PRIMARY_KS:
            try:
                r = l170.control_net(k)
            except Exception as exc:      # an exception IS a divergence
                r = {"k": k, "nid": "rand%02d" % k, "match": False,
                     "diffs": [{"field": "EXCEPTION",
                                "got": repr(exc)[:200],
                                "want": "the frozen λ157 record"}]}
            leg1_recs.append(r)
            if not r["match"]:
                print("[control LEG-1] DIVERGENCE at %s: %s"
                      % (r["nid"], r["diffs"]), flush=True)
        n_match1 = sum(1 for r in leg1_recs if r["match"])
        leg2_ks = [8, 15, 6, 3]   # the stratified 4-net set, one per band
        #                          (λ170's own pilot nets)
        frozen_by_k = {r["k"]: r for r in R170["records"]}
        leg2_recs = []
        leg2_bad = []
        for k in leg2_ks:
            try:
                rec = process_tail_net(k)
            except Exception as exc:      # an exception IS a divergence
                rec = {"k": k, "nid": "syn%04d" % k,
                       "status": "EXCEPTION: %r" % (exc,)}
                leg2_bad.append(k)
                leg2_recs.append(rec)
                print("[control LEG-2] syn%04d EXCEPTION (KILL): %r"
                      % (k, exc), flush=True)
                continue
            if strip_timing(json_roundtrip(rec)) \
                    != strip_timing(frozen_by_k[k]):
                leg2_bad.append(k)
            leg2_recs.append(rec)
            print("[control LEG-2] syn%04d byte-match=%s (%.1fs cpu)"
                  % (k, k not in leg2_bad, rec["times_sec"]["cpu"]),
                  flush=True)
        f1_fired = (n_match1 != 28) or bool(leg2_bad)
        ctrl = {"leg1_records": leg1_recs, "leg1_n_match": n_match1,
                "leg2_ks": leg2_ks, "leg2_records": leg2_recs,
                "leg2_byte_match": len(leg2_bad) == 0,
                "leg2_mismatches": leg2_bad,
                "f1_fired": f1_fired,
                "cpu_sec": time.process_time() - c0}
        l170.write_atomic(os.path.join(HERE, "l177-control.json"), ctrl)
        stage_cpus["control"] = ctrl["cpu_sec"]
        print("control done: LEG-1 %d/28, LEG-2 %d/4 byte-exact, %.1fs"
              % (n_match1, 4 - len(leg2_bad), ctrl["cpu_sec"]), flush=True)
        if f1_fired:
            print("F1 KILL: the control diverges from the frozen λ157/"
                  "λ170 columns — the probe STOPS (prereg §3).",
                  flush=True)
            return finish()
        if stage == "control":
            return finish()
    else:
        ctrl = json.load(open(os.path.join(HERE, "l177-control.json")))
        assert not ctrl["f1_fired"], "control stage not clean"
        stage_cpus["control"] = ctrl["cpu_sec"]

    # ---------------- PILOT (the first STREAM-OK W13 net) ----------------
    if stage in ("pilot", "all"):
        c0 = time.process_time()
        spent_base = sum(stage_cpus.values()) + DEFECT_RUN_CPU_SEC

        def spent_now():
            return spent_base + (time.process_time() - c0)

        W12_mean = band_mean(R170["records"], 12) or 30.3
        w13_anchor = 2.0 * W12_mean          # the P3 growth basis (~61)
        pilot_attempts = []
        pilot_rec = None
        pilot_band = None
        for band_try in (13, 14, 15):        # the declared extension rule
            anchor = w13_anchor * float(1 << (band_try - 13))
            for k in bands[band_try]:
                est = ANCHOR_MARGIN * anchor
                if spent_now() + est > HARD_CEILING:
                    print("[pilot] gate fails at band %d k=%d "
                          "(spent %.1f + est %.1f > %.0f) — band skipped"
                          % (band_try, k, spent_now(), est, HARD_CEILING),
                          flush=True)
                    break
                rec = attempt(k)
                pilot_attempts.append(rec)
                if rec.get("status") == "OK":
                    pilot_rec = rec
                    pilot_band = band_try
                    break
            if pilot_rec is not None:
                break   # 2026-11-22 the defect-run fix: STOP at the
                #         first OK net (the defect run's loop ran on
                #         into W14/W15 past the successful pilot)
        pilot_cpu = time.process_time() - c0
        stage_cpus["pilot"] = pilot_cpu
        if pilot_rec is None:
            print("PILOT EXHAUSTED: no tail net measured OK — the "
                  "shortfall declared (prereg §5)", flush=True)
            l170.write_atomic(os.path.join(HERE, "l177-pilot.json"),
                              {"pilot_attempts": pilot_attempts,
                               "pilot_k": None, "pilot_band": None,
                               "pilot_stage_cpu_sec": pilot_cpu,
                               "spent_at_pilot": spent_base + pilot_cpu,
                               "t_exhaust": True})
            return finish()     # nothing downstream can fire
        pmean = pilot_rec["times_sec"]["cpu"]
        w13_mean = (pmean if pilot_band == 13
                    else pmean / float(1 << (pilot_band - 13)))
        anchors = {13: w13_mean, 14: 2.0 * w13_mean, 15: 4.0 * w13_mean}
        det_est = anchors[13]
        plan = []
        for (label, band_) in (("W13#2", 13), ("W14#1", 14),
                               ("W15#1", 15)):
            ks_left = [k for k in bands[band_]
                       if k not in {a["k"]
                                    for a in pilot_attempts}]
            if ks_left:
                plan.append({"label": label, "band": band_,
                             "next_k": ks_left[0],
                             "anchor_cpu_sec": anchors[band_]})
        spent = spent_base + pilot_cpu
        l170.write_atomic(
            os.path.join(HERE, "l177-pilot.json"),
            {"pilot_attempts": pilot_attempts,
             "pilot_k": pilot_rec["k"], "pilot_band": pilot_band,
             "pilot_cpu_sec": pmean,
             "pilot_stage_cpu_sec": pilot_cpu,
             "w13_mean_cpu_sec": w13_mean,
             "growth_anchors": anchors,
             "spent_at_pilot": spent,
             "declared_plan": plan,
             "det_est_cpu_sec": det_est,
             "t_exhaust": False})
        print("pilot done: k=%d band=%d, %.1fs cpu; anchors %s; "
              "plan %s" % (pilot_rec["k"], pilot_band, pmean,
                           {w: round(anchors[w], 1)
                            for w in TAIL_BANDS},
                           [(p["label"], p["next_k"])
                            for p in plan]), flush=True)
        if stage == "pilot":
            return finish()
    else:
        pilot = json.load(open(os.path.join(HERE, "l177-pilot.json")))
        stage_cpus["pilot"] = pilot.get("pilot_stage_cpu_sec", 0.0)
        if stage == "full" and pilot.get("t_exhaust"):
            print("pilot exhausted — nothing to measure", flush=True)
            return finish()

    # ---------------- FULL (the declared subsample + T-PLUS + L2) --------
    if stage in ("full", "all"):
        c0 = time.process_time()
        pilot = json.load(open(os.path.join(HERE, "l177-pilot.json")))
        if pilot.get("t_exhaust"):
            print("pilot exhausted — nothing to measure", flush=True)
            return finish()
        attempts = list(pilot["pilot_attempts"])
        anchors = {int(w): v for w, v in
                   pilot["growth_anchors"].items()}  # JSON string keys
        #                     normalized to int band indices (2026-11-22
        #                     bring-up fix, key-type only, recorded never
        #                     silent — crashed pre-measurement, ZERO
        #                     nets attempted, ZERO CPU charged)
        det_est = pilot["det_est_cpu_sec"]
        spent_base = pilot["spent_at_pilot"]

        def spent_now2():
            return spent_base + (time.process_time() - c0)

        tried = {a["k"] for a in attempts}

        def left(band_):
            return [k for k in bands[band_] if k not in tried]

        def mean_now(band_):
            m = band_mean(attempts, band_)
            return (m, True) if m is not None else (anchors[band_], False)

        def est_now(band_):
            m, measured = mean_now(band_)
            return m if measured else ANCHOR_MARGIN * m

        subsample_log = []
        # ---- the declared plan, in order, each net gated by
        #      projected_total = spent + est_current + Σ(later plan
        #      nets' estimates) + det_est ≤ 900 (prereg §5) -----------
        for pi_, p in enumerate(pilot["declared_plan"]):
            band_ = p["band"]
            label = p["label"]
            got_ok = False
            while left(band_):
                k = left(band_)[0]
                later = 0.0
                for q in pilot["declared_plan"][pi_ + 1:]:
                    later += est_now(q["band"])   # one net per later
                    #                                plan entry
                projected = spent_now2() + est_now(band_) + later \
                    + det_est
                if projected > HARD_CEILING:
                    rec = descope_by_cost(k, projected)
                    subsample_log.append(
                        {"label": label, "k": k,
                         "projected_before": projected,
                         "status": rec["status"]})
                    attempts.append(rec)
                    tried.add(k)
                    break        # the band's net is descoped-by-cost;
                    #               the gate moves to the next plan entry
                rec = attempt(k)
                subsample_log.append({"label": label, "k": k,
                                      "projected_before": projected,
                                      "status": rec.get("status")})
                attempts.append(rec)
                tried.add(k)
                if rec.get("status") == "OK":
                    got_ok = True
                    break
                # a structural descope: continue to the next k in the
                # band (the while re-gates with the updated spent)
            if not got_ok and not left(band_):
                subsample_log.append(
                    {"label": label, "k": None,
                     "note": "band exhausted without an OK net"})
        # ---- T-PLUS (prereg §5): remaining W13 ascending, then W14 ------
        tplus_log = []
        for band_ in (13, 14):
            while left(band_):
                k = left(band_)[0]
                projected = spent_now2() + est_now(band_) + det_est
                if projected > HARD_CEILING:
                    tplus_log.append(
                        {"band": band_, "k": k,
                         "status": "STOP-BY-GATE",
                         "projected": projected})
                    break
                rec = attempt(k)
                tplus_log.append({"band": band_, "k": k,
                                  "status": rec.get("status")})
                attempts.append(rec)
                tried.add(k)
                if rec.get("status") != "OK":
                    continue
        full_cpu = time.process_time() - c0
        stage_cpus["full"] = full_cpu
        # ---- L2: the bar read + the co-reports ------------------------
        br = bar_read(attempts)
        cr = co_reports(attempts)
        ok = [r for r in attempts if r.get("status") == "OK"]
        descope_log = [r for r in attempts
                       if r.get("status", "").startswith(
                           ("DESCOPE", "ERROR", "KILL"))]
        total_cpu = (stage_cpus.get("scan", 0.0)
                     + stage_cpus.get("control", 0.0)
                     + DEFECT_RUN_CPU_SEC
                     + (pilot.get("pilot_stage_cpu_sec") or 0.0)
                     + full_cpu)
        results = {
            "records": attempts,
            "measured_ks": [r["k"] for r in ok],
            "cohort": scan["tail_bands"],
            "pilot_k": pilot["pilot_k"],
            "subsample_log": subsample_log,
            "tplus_log": tplus_log,
            "descope_log": descope_log,
            "band_r": br["band_r"],
            "straddle_census": br["straddle_census"],
            "overall_median_exact": br["overall_median_exact"],
            "bar_read": br["bar_read"],
            "measured_bands": br["measured_bands"],
            "n_measured_ok": br["n_measured_ok"],
            "extended_ladder": extended_ladder(br),
            "w8_min_context_only": str(l170.W8_MIN),
            "density_census": cr["density_by_band"],
            "assembly_share_census": cr["assembly_share_by_band"],
            "cost_ledger_cpu_sec": {
                "scan": stage_cpus.get("scan"),
                "control": stage_cpus.get("control"),
                "defect_run_bringup": DEFECT_RUN_CPU_SEC,
                "pilot": pilot.get("pilot_stage_cpu_sec"),
                "full": full_cpu},
            "cpu_sec_all_inclusive_before_det": total_cpu,
        }
        l170.write_atomic(os.path.join(HERE, "results-l177.json"),
                          results)
        print("full done: %d OK nets; band medians %s; bars %s; "
              "total %.1f CPU-s"
              % (len(ok), {w: v["median_exact"]
                           for w, v in br["band_r"].items()},
                 br["bar_read"], total_cpu), flush=True)
        if stage == "full":
            return finish()

    # ---------------- DET (1-net determinism byte-match) ------------------
    if stage in ("det", "all"):
        c0 = time.process_time()
        full = json.load(open(os.path.join(HERE, "results-l177.json")))
        by_k = {r["k"]: r for r in full["records"]}
        det_ks = []
        for r in full["records"]:
            if r.get("status") == "OK":
                det_ks.append(r["k"])
                break
        bad = []
        recs = []
        for k in det_ks:
            rec = attempt(k)
            recs.append(rec)
            if strip_timing(json_roundtrip(rec)) \
                    != strip_timing(by_k[k]):
                bad.append(k)
        det_cpu = time.process_time() - c0
        total = full["cpu_sec_all_inclusive_before_det"] + det_cpu
        l170.write_atomic(os.path.join(HERE, "l177-det.json"),
                          {"det_ks": det_ks,
                           "byte_match": len(bad) == 0,
                           "mismatches": bad,
                           "det_cpu_sec": det_cpu,
                           "cpu_sec_all_inclusive_with_det": total})
        print("det done: byte_match=%s; lane total %.1f CPU-s of the "
              "%.0f CPU-s ceiling"
              % (len(bad) == 0, total, HARD_CEILING), flush=True)
    return finish()


def finish():
    # import hygiene (the λ136 incident layer; asserted at run end)
    loaded = sorted(m for m in sys.modules
                     if m and ("probe_pair87" in m or "l78" in m))
    assert not loaded, "IMPORT HYGIENE: forbidden modules loaded: %s" \
        % loaded
    print("IMPORT HYGIENE: clean (no probe_pair87/l78 module loaded)")


if __name__ == "__main__":
    main()
