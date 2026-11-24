#!/usr/bin/env python3
"""λ121 — W5-1 shallow-certification repair for the census machinery
(H026 follow-on #1; the 1,067 clean-incomplete nets of the frozen λ105
universe census).

PREREGISTRATION: report.md in this directory (frozen at commit
a46fcc1, BEFORE any measurement computation). Bars frozen there.

MACHINERY PROVENANCE (dated 2026-11-21 evening; all copies VERBATIM
with line references; nothing imported that executes at module level
against frozen data — probe_l92.py and l78-fg-p1-verify2.py are NEVER
imported; the frozen JSONs are read-only):

  LOADED (sanctioned read-only idioms):
    - audits/lambda99-h017-profile-seed/profile.py  (λ99-adjudicated,
      importable-safe: module level only defines functions + a fresh,
      unconsumed generator `_g`). Used for: build_params (called
      EXACTLY ONCE per process — the λ109 single-call rule; the result
      is indexed), detectors_l92, par_key, f2s, empty_profile (the
      DUP/CLEAN control), profile (class context).
    - experiments/exp-028-hinge-expansions/run_fc1.py (fc1; main guard
      verified first-hand l.595 `if __name__ == "__main__":`, main()
      l.527 — no module-level side effects; the λ105-sanctioned idiom)
      → fc1.reps (exp-018 reps.py: build/route_eval/net_eval/
      canonical_line/distinct_live_forms/_UF/_hamming1_pairs/ops models)
      → reps.tropics (exp-017 tropics.py: masked_forms_direct,
      net_sigma1, net_outw, subset_cells, tropical_box, _monomials),
      reps.e4 (exp-007 exact 2D dimension prober), reps.e2b.

  COPIED VERBATIM from audits/lambda105-census-base-rate/
  base_rate_census.py (the FROZEN census machinery; it itself copied
  them with provenance — see its module docstring):
    - lcg_stream                    ~ base_rate_census.py l.94-99
    - state_masked_forms            ~ l.121-133
    - canonical_line                ~ l.192-196
    - clip_interval / seg_of_line / seg_point / seg_t / line_intersect
                                    ~ l.199-255
    - flats_of                      ~ l.258-282 (h019 frozen flat census)
    - universe_net                  ~ l.308-317
    - sample_ids                    ~ l.320-331 (the frozen λ105 sample)
    - origin_lines                  ~ l.336-351 (report §4.4)
    - ground_census core            ~ l.354-548 — PARAMETERIZED: the
      rep is passed in (deepened or original) and an optional
      `collect` list records walk sample points + oracle points for
      the joint value check (a collection hook; the arithmetic is
      untouched; declared here).
    - census_net                    ~ l.551-577 — PARAMETERIZED: the
      build function is passed in.

  RE-DERIVED VERBATIM with ONE declared change:
    - deep_build(net, M_target)     ~ exp-018 reps.py build l.145-277
      with `big, M = tropics.certified_box(net)` (l.151) replaced by
      the explicit census box [−M_target, M_target]² (constraints in
      certified_box's `big` format). The f_B==pieces cross-assert
      (l.267-269) is KEPT, on the deepened box.
    - certified_box_parts(net)      ~ exp-017 tropics.py
      certified_box l.277-330, additionally exposing (M0, M2) for the
      BAR-MECHANISM depth decomposition. Arithmetic verbatim.

  λ121-ORIGINAL (this lane's independent second engine — no table,
  no routing; direct exact forward evaluation of the net):
    - e2_canon / e2_origins / e2_seg / e2_pt / e2_intersect /
      e2_wall_analysis (per-wall functional status by exact second
      differences) / e2_flats (triple-based concurrence) /
      engine2_verify / joint_check / compare_deep_stored /
      repair_one / all modes.

EXACTNESS: exact Fractions everywhere in the census/repair path
(walls, forms, intersections, concurrence, jumps, ε offsets, grid).
Floats appear ONLY in (a) the frozen records' own wall-clock timing
fields (build_seconds/census_seconds — copied verbatim where
preserved, EXCLUDED from every byte-comparison per the frozen
BAR-NEUTRAL declaration) and (b) timing/rate display lines.

UNIVERSE INDEXING (prompt-pinned): λ92 net n ↔ params[n−1], 1-based.
"""
import hashlib
import importlib.util
import json
import os
import subprocess
import sys
import time
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations

sys.dont_write_bytecode = True

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
CENSUS_PATH = os.path.join(ROOT, "audits", "lambda105-census-base-rate",
                           "census-records.jsonl")
SUMMARY105_PATH = os.path.join(ROOT, "audits", "lambda105-census-base-rate",
                               "summary.json")
ATLAS_PATH = os.path.join(ROOT, "audits", "lambda114-stratum-atlas",
                          "atlas-join.json")
KEYS_PATH = os.path.join(ROOT, "experiments", "exp-039-fg1-entropy-headroom",
                         "keys-fg-p1b.json")
PROFILE_PATH = os.path.join(ROOT, "audits", "lambda99-h017-profile-seed",
                            "profile.py")
FC1_PATH = os.path.join(ROOT, "experiments", "exp-028-hinge-expansions",
                        "run_fc1.py")

M_BOX = F(4)          # census box [-4,4]^2 (λ105 M_BOX / run_fg2 BOX)
SAMPLE_SEED = 20261122  # λ105 frozen sample seed
SAMPLE_N = 500
GRID_STEP = F(1, 2)    # joint-check grid step (17x17 over [-4,4]^2)
N_ALPHA = 8 * 4096     # the frozen oracle grid denominator


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


profile = _load("profile_l99", PROFILE_PATH)
fc1 = _load("fc1_l105", FC1_PATH)
reps = fc1.reps
tropics = reps.tropics
e4 = reps.e4
e2b = reps.e2b
f2s = profile.f2s
par_key = profile.par_key

_STREAM = None


def get_stream():
    """The pinned universe stream — profile.build_params() called
    EXACTLY ONCE per process (the λ109 single-call rule: it consumes
    the module-global LCG; a second call would silently return the
    WRONG stream). The result is indexed: net n ↔ stream[n-1]."""
    global _STREAM
    if _STREAM is None:
        _STREAM = profile.build_params()
    return _STREAM


# ============ copied VERBATIM from λ105 base_rate_census.py ============

def lcg_stream(seed):
    """base_rate_census.py l.94-99 (profile.py l.112-116), verbatim."""
    x = seed
    while True:
        x = (1664525 * x + 1013904223) % (2 ** 32)
        yield x


def state_masked_forms(W1, b1, W2, b2, s):
    """base_rate_census.py l.121-133, verbatim (profile.py l.154-169)."""
    fs = []
    for j in range(2):
        r0 = F(0); r1 = F(0); bb = F(b2[j])
        for ii in range(2):
            if s[ii] == 1:
                w = F(W2[j][ii])
                r0 += w * F(W1[ii][0])
                r1 += w * F(W1[ii][1])
                bb += w * F(b1[ii])
        fs.append((r0, r1, bb))
    return fs


def canonical_line(a1, a2, c):
    """base_rate_census.py l.192-196, verbatim (reps.py l.96-101)."""
    if a1 < 0 or (a1 == 0 and a2 < 0):
        return (-a1, -a2, -c)
    return (a1, a2, c)


def clip_interval(alpha, beta, lo, hi):
    """base_rate_census.py l.199-209, verbatim (run_fg2 l.124-134)."""
    if alpha == 0:
        if lo <= beta <= hi:
            return (None, None)
        return ("empty",)
    l1 = (lo - beta) / alpha
    h1 = (hi - beta) / alpha
    if alpha < 0:
        l1, h1 = h1, l1
    return (l1, h1)


def seg_of_line(line, lo=-M_BOX, hi=M_BOX):
    """base_rate_census.py l.212-234, verbatim (run_fg2 l.137-160)."""
    a1, a2, c = line
    if a2 != 0 and abs(a2) >= abs(a1):
        axis, alpha, beta = 0, -a1 / a2, -c / a2
        scale = (a1 * a1 + a2 * a2) / (a2 * a2)
    elif a1 != 0:
        axis, alpha, beta = 1, -a2 / a1, -c / a1
        scale = (a1 * a1 + a2 * a2) / (a1 * a1)
    else:
        return None
    iv = clip_interval(alpha, beta, lo, hi)
    if iv == ("empty",):
        return None
    l1, h1 = iv
    if l1 is None:
        l1, h1 = lo, hi
    tlo, thi = max(l1, lo), min(h1, hi)
    if tlo > thi:
        return None
    return {"axis": axis, "alpha": alpha, "beta": beta,
            "tlo": tlo, "thi": thi,
            "len2": (thi - tlo) * (thi - tlo) * scale}


def seg_point(seg, t):
    if seg["axis"] == 0:
        return (F(t), seg["alpha"] * t + seg["beta"])
    return (seg["alpha"] * t + seg["beta"], F(t))


def seg_t(seg, p):
    return p[seg["axis"]]


def line_intersect(l1, l2):
    """base_rate_census.py l.245-255, verbatim (run_fg2 l.173-180)."""
    a1, a2, c1 = l1
    b1, b2, c2 = l2
    det = a1 * b2 - a2 * b1
    if det == 0:
        return None
    return ((a2 * c2 - c1 * b2) / det,
            (c1 * b1 - a1 * c2) / det)


def flats_of(lines):
    """base_rate_census.py l.258-282, VERBATIM (the frozen h019 flat
    census: exact concurrence classes with k >= 3 lines, in-box)."""
    n = len(lines)
    pts = {}
    for i in range(n):
        for j in range(i + 1, n):
            (a1, b1, c1), (a2, b2, c2) = lines[i], lines[j]
            det = a1 * b2 - a2 * b1
            if det == 0:
                continue
            x = ((-c1) * b2 - b1 * (-c2)) / det
            y = (a1 * (-c2) - (-c1) * a2) / det
            if abs(x) > M_BOX or abs(y) > M_BOX:
                continue
            ks = [k for k in range(n)
                  if lines[k][0] * x + lines[k][1] * y
                  + lines[k][2] == 0]
            if len(ks) >= 3:
                pts.setdefault((x, y), set()).update(ks)
    out = {}
    for (x, y), ks in pts.items():
        out[(x, y)] = max(out.get((x, y), 0), len(ks))
    return out


def universe_net(params_n):
    """base_rate_census.py l.308-317, verbatim."""
    W1, b1, W2, b2, outw = params_n
    return reps.rp.Net([2, 2, 2, 1], [
        ([[F(W1[0][0]), F(W1[0][1])], [F(W1[1][0]), F(W1[1][1])]],
         [F(b1[0]), F(b1[1])]),
        ([[F(W2[0][0]), F(W2[0][1])], [F(W2[1][0]), F(W2[1][1])]],
         [F(b2[0]), F(b2[1])]),
        ([[F(outw[0]), F(outw[1])]], [F(0)]),
    ])


def sample_ids():
    """base_rate_census.py l.320-331, VERBATIM (the FROZEN λ105 sample
    draw: first SAMPLE_N distinct 1-based ids, in draw order)."""
    g = lcg_stream(SAMPLE_SEED)
    ids = []
    seen = set()
    while len(ids) < SAMPLE_N:
        nid = next(g) % 10000 + 1
        if nid not in seen:
            seen.add(nid)
            ids.append(nid)
    return ids


def origin_lines(params_n):
    """base_rate_census.py l.336-351, verbatim (λ105 report §4.4)."""
    W1, b1, W2, b2, outw = params_n
    L1 = set()
    for i in range(2):
        if (F(W1[i][0]), F(W1[i][1])) != (F(0), F(0)):
            L1.add(canonical_line(F(W1[i][0]), F(W1[i][1]), F(b1[i])))
    L2 = set()
    live = [j for j in range(2) if F(outw[j]) != 0]
    for s in [(0, 0), (0, 1), (1, 0), (1, 1)]:
        fs = state_masked_forms(W1, b1, W2, b2, s)
        for j in live:
            (r0, r1, bb) = fs[j]
            if (r0, r1) != (F(0), F(0)):
                L2.add(canonical_line(r0, r1, bb))
    return L1, L2


def ground_census(net, params_n, rep, oracle_seed=90210, collect=None):
    """base_rate_census.py l.354-548 VERBATIM core, with the frozen
    λ105 modifications DECLARED in the module docstring:
    (i) the rep (region machinery dict) is PASSED IN instead of
    reps.build(net) at l.360 — the deepened or original build;
    (ii) optional `collect` list: walk subsegment sample points and
    oracle-accepted points are appended (collection hook for the
    joint value check; arithmetic untouched).
    The wall walk, subsegment cuts, 5-point sampling, sides_jump
    routing, anomaly bookkeeping, flat census, origin classification
    and oracle are the frozen census machinery."""
    t0 = time.perf_counter()
    region = rep["region"]
    walls = list(region["walls"])
    W = len(walls)
    table = region["table"]
    terms = region["terms"]

    def pattern_and_onwall(x):
        pi = 0
        onwall = False
        for (a1, a2, c) in walls:
            v = a1 * x[0] + a2 * x[1] + c
            pi = (pi << 1) | (1 if v >= 0 else 0)
            if v == 0:
                onwall = True
        return pi, onwall

    def sides_jump(d, p):
        pi, _ = pattern_and_onwall(p)
        bit = 1 << (W - 1 - d)
        if pi not in table or (pi ^ bit) not in table:
            return None
        g1 = terms[table[pi]][0]
        g0 = terms[table[pi ^ bit]][0]
        return (g1[0] - g0[0], g1[1] - g0[1])

    segs = [seg_of_line(w) for w in walls]
    onbox = [d for d in range(W) if segs[d] is not None]

    cuts = {d: set() for d in onbox}
    for i, di in enumerate(onbox):
        for dj in onbox[i + 1:]:
            p = line_intersect(walls[di], walls[dj])
            if p is None:
                continue
            si, sj = segs[di], segs[dj]
            if (si["tlo"] <= seg_t(si, p) <= si["thi"] and
                    sj["tlo"] <= seg_t(sj, p) <= sj["thi"]):
                cuts[di].add(seg_t(si, p))
                cuts[dj].add(seg_t(sj, p))

    wallrec = []
    n_anom = 0
    undetermined = []
    for d in range(W):
        line = walls[d]
        rec = {"line": [f2s(line[0]), f2s(line[1]), f2s(line[2])],
               "on_box": segs[d] is not None}
        if segs[d] is None:
            wallrec.append(rec)
            continue
        s = segs[d]
        ts = sorted(set([s["tlo"], s["thi"]]) | cuts[d])
        subs = [(ts[i], ts[i + 1])
                for i in range(len(ts) - 1) if ts[i + 1] > ts[i]]
        functional = False
        n_zero_sub = 0
        sub_anom = 0
        for (u, v) in subs:
            pjs = []
            anomaly = False
            for kk in range(1, 6):
                t = u + (v - u) * F(kk, 6)
                pt = seg_point(s, t)
                if collect is not None:
                    collect.append(pt)
                j = sides_jump(d, pt)
                if j is None:
                    anomaly = True
                    break
                pjs.append(j)
            if anomaly:
                sub_anom += 1
                continue
            if any(j != (F(0), F(0)) for j in pjs):
                functional = True
            else:
                n_zero_sub += 1
        n_anom += sub_anom
        rec.update({"n_subseg": len(subs),
                    "n_zero_jump_subseg": n_zero_sub,
                    "n_anomalous_subseg": sub_anom,
                    "functional": functional})
        if subs and sub_anom == len(subs):
            rec["functional"] = None
            undetermined.append(d)
        wallrec.append(rec)

    func_lines = []
    func_idx = []
    for d in range(W):
        r = wallrec[d]
        if r["on_box"] and r.get("functional"):
            func_lines.append(tuple(F(x) for x in walls[d]))
            func_idx.append(d)
    all_lines = [tuple(F(x) for x in walls[d]) for d in onbox]

    # ---- flats (frozen census) + origin classification
    L1, L2 = origin_lines(params_n)
    origin_violations = []
    for d in range(W):
        wl = tuple(F(x) for x in walls[d])
        o = []
        if wl in L1:
            o.append("L1")
        if wl in L2:
            o.append("L2")
        wallrec[d]["origins"] = o
        if not o:
            origin_violations.append(d)

    def flat_records(lines, idxs):
        fl = flats_of(lines)
        out = []
        for (x, y), k in sorted(fl.items()):
            conc = [kk for kk in range(len(lines))
                    if lines[kk][0] * x + lines[kk][1] * y
                    + lines[kk][2] == 0]
            orgs = [wallrec[idxs[kk]]["origins"] for kk in conc]
            hasL1 = any("L1" in o for o in orgs)
            hasL2 = any("L2" in o for o in orgs)
            out.append({
                "xy": [f2s(x), f2s(y)], "k": k,
                "walls": [idxs[kk] for kk in conc],
                "origins": orgs,
                "cross_axis": bool(hasL1 and hasL2),
                "axes": sorted({a for o in orgs for a in o})})
        return out

    fl_func = flat_records(func_lines, func_idx)
    fl_all_map = flats_of(all_lines)
    for fr in fl_func:
        pt = (F(fr["xy"][0]), F(fr["xy"][1]))
        fr["k_allwalls"] = fl_all_map.get(pt, None)
    fl_all = flat_records(all_lines, onbox)

    # oracle spot-check (run_fg2 l.349-378 idiom, 10 points, recorded)
    g = lcg_stream(oracle_seed)
    checked = match = 0
    tries = 0
    while checked < 10 and tries < 400:
        tries += 1
        x = (F(next(g) % N_ALPHA, 4096) - 4,
             F(next(g) % N_ALPHA, 4096) - 4)
        pi = 0
        onwall = False
        for (a1, a2, c) in walls:
            v = a1 * x[0] + a2 * x[1] + c
            pi = (pi << 1) | (1 if v >= 0 else 0)
            if v == 0:
                onwall = True
        if onwall or pi not in table:
            continue
        (t0_, t1_), tb = terms[table[pi]]
        val = t0_ * x[0] + t1_ * x[1] + tb
        netval = reps.net_eval(net, x)
        checked += 1
        if collect is not None:
            collect.append(x)
        if val == netval:
            match += 1

    pm_walls = sum(1 for r in wallrec
                   if r["on_box"] and r.get("functional")
                   and r["n_zero_jump_subseg"] >= 1)
    rec = {
        "n_walls": W, "n_onbox": len(onbox),
        "n_functional": len(func_idx),
        "n_dead_on_box": sum(1 for r in wallrec
                             if r["on_box"] and r.get("functional") is False),
        "n_off_box": sum(1 for r in wallrec if not r["on_box"]),
        "n_anomalous_subseg": n_anom,
        "n_undetermined_walls": len(undetermined),
        "undetermined_walls": undetermined,
        "origin_violations": origin_violations,
        "piece_merge_walls": pm_walls,
        "piece_merge_net": pm_walls >= 1,
        "flats_func": fl_func,
        "n_flats_func": len(fl_func),
        "n_flats_all": len(fl_all),
        "flat_rich": len(fl_func) >= 1,
        "certified_M": f2s(rep["M"]),
        "census_box_exceeds_certified": rep["M"] < M_BOX,
        "oracle_check": {"n_checked": checked, "n_match": match},
        "walls": wallrec,
        "census_seconds": round(time.perf_counter() - t0, 3),
    }
    return rec


def census_net(net_id, params_n, build_fn):
    """base_rate_census.py l.551-577, verbatim shape — PARAMETERIZED:
    the build function is passed in (reps.build for the frozen path,
    deep_build for the deepened path). Uses the λ99-adjudicated
    profile.detectors_l92 / profile.par_key (identical implementations
    to the λ105 copies — declared)."""
    W1, b1, W2, b2, outw = params_n
    det = profile.detectors_l92(W1, b1, W2, b2, outw)
    flagged = bool(det["rb2"]) or det["lvl1"] is not None
    rec = {
        "net": net_id,
        "par_key": par_key(W1, b1, W2, b2, outw),
        "params": [[[f2s(x) for x in r] for r in W1],
                   [f2s(x) for x in b1],
                   [[f2s(x) for x in r] for r in W2],
                   [f2s(x) for x in b2],
                   [f2s(x) for x in outw]],
        "stratum": {
            "regimeB_candidates": det["rb2"],
            "lvl1_config": det["lvl1"],
            "flagged": flagged},
        "status": "ok",
    }
    try:
        net = universe_net(params_n)
        t0 = time.perf_counter()
        rep = build_fn(net)
        build_s = time.perf_counter() - t0
        cc = ground_census(net, params_n, rep,
                           oracle_seed=90210 + net_id)
        cc["build_seconds"] = round(build_s, 3)
        rec["census"] = cc
    except AssertionError as e:
        rec["status"] = "build_fail"
        rec["build_fail"] = str(e)
    return rec


# ============ deepened build + certified-box depth arithmetic ========

def deep_build(net, M_target):
    """exp-018 reps.py `build` l.145-277 VERBATIM with ONE declared
    change: `big, M = tropics.certified_box(net)` (l.151) is replaced
    by the explicit census box [−M_target, M_target]² in certified_
    box's `big` constraint format. The f_B==pieces cross-assert
    (l.267-269) is KEPT, computed on the deepened box."""
    reps.DIM2D_CALLS[0] = 0
    sigma1 = tropics.net_sigma1(net)
    forms_all = tropics.masked_forms_direct(net)
    M = F(M_target)
    big = [((F(1), F(0)), M), ((F(-1), F(0)), M),
           ((F(0), F(1)), M), ((F(0), F(-1)), M)]
    outw = tropics.net_outw(net)
    n1, n2 = net.sizes[1], net.sizes[2]
    W1, b1 = net.layers[0]
    live = [j for j in range(n2) if outw[j] != 0]
    wF = {j: outw[j] for j in live}

    cells = []
    per_parent = {}
    for s in sorted(forms_all.keys()):
        forms = forms_all[s]
        cons1 = e2b.unit_cons_from_state(sigma1, s) + big
        if e4.dim2d(cons1) != 2:
            continue
        cL, _ = tropics.subset_cells(forms, live, wF, cons1)
        dist = reps.distinct_live_forms(forms, live)
        per_parent[s] = {"k": len(dist), "C": len(cL), "distinct": dist}
        for c in cL:
            cells.append({"s": s, "cons": c["cons"], "term": c["term"],
                          "combo": c["combo"], "idx": len(cells)})
    n_cells = len(cells)

    by_parent = defaultdict(list)
    for c in cells:
        by_parent[c["s"]].append(c)
    uf = reps._UF(n_cells)
    walls = set()
    adj_checks = 0
    for s, cs in by_parent.items():
        for i in range(len(cs)):
            for j in range(i + 1, len(cs)):
                ca, cb = cs[i], cs[j]
                diff = [d for d in range(len(ca["combo"]))
                        if ca["combo"][d] != cb["combo"][d]]
                if len(diff) != 1:
                    continue
                adj_checks += 1
                if e4.dim2d(ca["cons"] + cb["cons"]) in (1, 2):
                    if ca["term"] == cb["term"]:
                        uf.union(ca["idx"], cb["idx"])
                    else:
                        (r, bb) = per_parent[s]["distinct"][diff[0]]
                        walls.add(reps.canonical_line(r[0], r[1], bb))
    states = sorted(by_parent.keys())
    for sa, sb in reps._hamming1_pairs(states):
        ibit = [i for i in range(n1) if sa[i] != sb[i]][0]
        uline = reps.canonical_line(F(W1[ibit][0]), F(W1[ibit][1]),
                                    F(b1[ibit]))
        for ca in by_parent[sa]:
            for cb in by_parent[sb]:
                adj_checks += 1
                if e4.dim2d(ca["cons"] + cb["cons"]) in (1, 2):
                    if ca["term"] == cb["term"]:
                        uf.union(ca["idx"], cb["idx"])
                    else:
                        walls.add(uline)
    walls = sorted(walls)

    comp_of = [uf.find(i) for i in range(n_cells)]
    comps = sorted(set(comp_of))
    comp_id = {c: i for i, c in enumerate(comps)}
    terms = []
    for ci, croot in enumerate(comps):
        member = [c for c in cells if comp_id[comp_of[c["idx"]]] == ci]
        ts = {c["term"] for c in member}
        assert len(ts) == 1, f"piece {ci} has {len(ts)} terms"
        terms.append(member[0]["term"])
    W = len(walls)

    wall_cons = []
    for (a1, a2, c) in walls:
        cons0 = ((a1, a2), F(-1) * c)
        cons1 = ((F(-1) * a1, F(-1) * a2), c)
        wall_cons.append((cons0, cons1))
    table = {}
    piece_patterns = defaultdict(set)
    for pi in range(2 ** W):
        bits = tuple(1 if (pi >> (W - 1 - d)) & 1 else 0 for d in range(W))
        cons_pi = [wall_cons[d][bits[d]] for d in range(W)]
        hit = None
        for c in cells:
            if e4.dim2d(c["cons"] + cons_pi) == 2:
                hit = comp_id[comp_of[c["idx"]]]
                break
        if hit is not None:
            key = int(sum(b << (W - 1 - d) for d, b in enumerate(bits)))
            assert key not in table or table[key] == hit, \
                f"pattern {bits} hits two pieces"
            table[key] = hit
            piece_patterns[hit].add(key)

    region = {
        "pieces": len(comps), "terms": terms, "walls": walls,
        "table": table,
        "piece_patterns": {k: sorted(v) for k, v in piece_patterns.items()},
        "ops": reps.ops_region(walls), "bytes": reps.bytes_region(terms, walls),
    }

    tb = tropics.tropical_box(net, big, with_paths=False)
    assert tb["f_B"] == len(comps), \
        f"f_B {tb['f_B']} != pieces {len(comps)}"

    return {
        "M": M, "region": region, "big": big,
        "n_cells": n_cells, "adj_checks": adj_checks,
        "dim2d_calls": reps.DIM2D_CALLS[0],
    }


def certified_box_parts(net):
    """exp-017 tropics.py `certified_box` l.277-330, VERBATIM
    arithmetic, additionally exposing (M0, M2) for the BAR-MECHANISM
    depth decomposition. Returns (big, M, M0, M2)."""
    forms_all = tropics.masked_forms_direct(net)
    n2 = net.sizes[2]
    outw = tropics.net_outw(net)
    Jp = [j for j in range(n2) if outw[j] > 0]
    Jm = [j for j in range(n2) if outw[j] < 0]
    live = sorted(set(Jp) | set(Jm))
    W0, b0 = net.layers[0]
    lines = []
    for i in range(net.sizes[1]):
        lines.append((F(W0[i][0]), F(W0[i][1]), F(-b0[i])))
    for s, forms in forms_all.items():
        for j in live:
            (r, bb) = forms[j]
            if r != (0, 0):
                lines.append((r[0], r[1], -bb))
        for rows, wts in ((Jp, {j: outw[j] for j in Jp}),
                          (Jm, {j: -outw[j] for j in Jm})):
            ms = tropics._monomials(forms, rows, wts)
            for (ra, ba), (rb, bb) in combinations(ms, 2):
                d0 = ra[0] - rb[0]; d1 = ra[1] - rb[1]
                if (d0, d1) != (0, 0):
                    lines.append((d0, d1, bb - ba))
    lines = list(dict.fromkeys(lines))
    M0 = F(0); M2 = F(0)
    for (a1, a2, c) in lines:
        if a1 != 0:
            M2 = max(M2, abs(c / a1))
        if a2 != 0:
            M2 = max(M2, abs(c / a2))
    for (a1, a2, c1), (b1, b2, c2) in combinations(lines, 2):
        det = a1 * b2 - a2 * b1
        if det == 0:
            continue
        x = (c1 * b2 - a2 * c2) / det
        y = (a1 * c2 - c1 * b1) / det
        M0 = max(M0, abs(x), abs(y))
    M = F(2) + M0 + M2
    big = [((F(1), F(0)), M), ((F(-1), F(0)), M),
           ((F(0), F(1)), M), ((F(0), F(-1)), M)]
    return big, M, M0, M2


# ===================== ENGINE 2 (λ121-original) =======================
# Independent second engine: direct exact forward evaluation of the
# net (reps.net_eval → rp.forward); NO pattern table, NO routing, NO
# build machinery. Re-derives the claim fields on its own code path.

def e2_canon(a1, a2, c):
    """Own sign-canonicalization (same geometric rule as the frozen
    canonical_line; independent code)."""
    if a1 < 0 or (a1 == 0 and a2 < 0):
        return (-a1, -a2, -c)
    return (a1, a2, c)


def e2_origins(params_n):
    """Own L1/L2 origin-line derivation from the parameters."""
    W1, b1, W2, b2, outw = params_n
    L1 = set()
    for i in range(2):
        w0, w1, bb = F(W1[i][0]), F(W1[i][1]), F(b1[i])
        if (w0, w1) != (F(0), F(0)):
            L1.add(e2_canon(w0, w1, bb))
    L2 = set()
    for sx in (0, 1):
        for sy in (0, 1):
            s = (sx, sy)
            for j in range(2):
                if F(outw[j]) == F(0):
                    continue
                r0 = F(0); r1 = F(0); bb = F(b2[j])
                for i in range(2):
                    if s[i] == 1:
                        w = F(W2[j][i])
                        r0 += w * F(W1[i][0])
                        r1 += w * F(W1[i][1])
                        bb += w * F(b1[i])
                if (r0, r1) != (F(0), F(0)):
                    L2.add(e2_canon(r0, r1, bb))
    return L1, L2


def e2_seg(line):
    """Own in-box clip → param segment dict (axis convention = the
    FROZEN sampling rule: param by x iff a2 != 0 and |a2| >= |a1|;
    the clip arithmetic is derived here independently of
    clip_interval/seg_of_line).

    BUG-REPAIR 2026-11-21 (found by code audit during the net-56
    diagnosis, recorded honestly in report.md): the first draft
    skipped the constant-coordinate range test when alpha == 0, so a
    horizontal/vertical line lying entirely OUTSIDE the box would
    wrongly be reported on-box. The frozen clip_interval returns
    'empty' in that case; this now mirrors that semantic."""
    a1, a2, c = line
    if a2 != 0 and abs(a2) >= abs(a1):
        axis, alpha, beta = 0, -a1 / a2, -c / a2
    elif a1 != 0:
        axis, alpha, beta = 1, -a2 / a1, -c / a1
    else:
        return None
    lo, hi = -M_BOX, M_BOX
    if alpha != 0:
        d1 = (lo - beta) / alpha
        d2 = (hi - beta) / alpha
        if d1 > d2:
            d1, d2 = d2, d1
        tlo = max(lo, d1)
        thi = min(hi, d2)
    else:
        if not (lo <= beta <= hi):
            return None
        tlo, thi = lo, hi
    if tlo > thi:
        return None
    return {"axis": axis, "alpha": alpha, "beta": beta,
            "tlo": tlo, "thi": thi}


def e2_pt(seg, t):
    if seg["axis"] == 0:
        return (F(t), seg["alpha"] * t + seg["beta"])
    return (seg["alpha"] * t + seg["beta"], F(t))


def e2_intersect(l1, l2):
    """Own 2-line intersection solver (Cramer on the a.x + c = 0 form:
    a1 x + a2 y = -c1, b1 x + b2 y = -c2).

    BUG-REPAIR 2026-11-21 (recorded honestly in report.md): the first
    draft of this solver had both Cramer numerators sign-flipped — it
    returned the point NEGATION of the true intersection. The pilot's
    two-engine comparison caught it on net 56 (subsegment cuts placed
    at the mirrored point); tiny-epsilon direct probing confirmed the
    frozen table and convicted this function. The frozen machinery
    was correct throughout."""
    a1, a2, c1 = l1
    b1, b2, c2 = l2
    det = a1 * b2 - a2 * b1
    if det == 0:
        return None
    return ((a2 * c2 - c1 * b2) / det,
            (c1 * b1 - a1 * c2) / det)


def e2_wall_analysis(net, walls, arr_lines):
    """Engine-2 per-wall re-derivation from the AGREED wall list: own
    clip, own cuts, own functional determination by exact second
    differences f(p+εn) + f(p−εn) − 2f(p) at the frozen 5 sample
    points per subsegment (k/6).

    ε soundness (reworked 2026-11-21 during the net-56 diagnosis,
    recorded in report.md): the probe offsets are constrained against
    every GLOBAL ARRANGEMENT line in `arr_lines` (= the level-1 kink
    lines ∪ all state-masked form lines; f's global kink set is
    contained in exactly these — level-1 kinks are the L1 lines, and
    within each level-1 state region f changes expression only across
    that state's masked-form lines), EXCLUDING wall d's own line (the
    line under test) and lines through p itself (v=0: crossing those
    at p is either unavoidable or in-box-safe — for a LISTED wall a
    v=0 sample point is impossible, since any in-box point on a
    listed wall's line lies on its clipped segment and is registered
    as a cut, hence a subsegment boundary, never a sample point; any
    residual pollution would surface as a disagreement and be
    diagnosed). This is strictly stronger than the first draft,
    which constrained ε only against the in-box wall list and could
    in principle have crossed an arrangement line whose kink the
    build never detects in-box."""
    W = len(walls)
    onbox = [d for d in range(W) if e2_seg(walls[d]) is not None]
    segs = {d: e2_seg(walls[d]) for d in onbox}
    cuts = {d: set() for d in onbox}
    for i, di in enumerate(onbox):
        for dj in onbox[i + 1:]:
            p = e2_intersect(walls[di], walls[dj])
            if p is None:
                continue
            si, sj = segs[di], segs[dj]
            ti, tj = p[si["axis"]], p[sj["axis"]]
            if (si["tlo"] <= ti <= si["thi"] and
                    sj["tlo"] <= tj <= sj["thi"]):
                cuts[di].add(ti)
                cuts[dj].add(tj)
    info = {}
    for d in range(W):
        if d not in onbox:
            info[d] = {"on_box": False}
            continue
        s = segs[d]
        a1, a2, c = walls[d]
        line_d = walls[d]
        ts = sorted({s["tlo"], s["thi"]} | cuts[d])
        subs = [(ts[i], ts[i + 1]) for i in range(len(ts) - 1)
                if ts[i + 1] > ts[i]]
        functional = False
        n_zero = 0
        for (u, v) in subs:
            jump_any = False
            for kk in range(1, 6):
                t = u + (v - u) * F(kk, 6)
                p = e2_pt(s, t)
                eps = None
                for ln in arr_lines:
                    if ln == line_d:
                        continue
                    b1_, b2_, ce = ln
                    ve = b1_ * p[0] + b2_ * p[1] + ce
                    if ve == 0:
                        continue
                    dn = b1_ * a1 + b2_ * a2
                    if dn == 0:
                        continue
                    cand = abs(ve) / abs(dn)
                    if eps is None or cand < eps:
                        eps = cand
                eps = F(1, 2) if eps is None else eps / 2
                q1 = (p[0] + eps * a1, p[1] + eps * a2)
                q0 = (p[0] - eps * a1, p[1] - eps * a2)
                dd = (reps.net_eval(net, q1) + reps.net_eval(net, q0)
                      - 2 * reps.net_eval(net, p))
                if dd != 0:
                    jump_any = True
            if jump_any:
                functional = True
            else:
                n_zero += 1
        info[d] = {"on_box": True, "n_subseg": len(subs),
                   "n_zero_jump_subseg": n_zero,
                   "functional": functional}
    return info


def e2_flats(walls, info, origins_by_wall, which):
    """Engine-2 concurrence enumeration (TRIPLE-based — independent
    of the frozen pairwise flats_of code): candidate points from
    triples of the considered wall list, k = #considered walls
    through the point, in-box test per the frozen convention
    (exclude only strict > 4)."""
    idxs = [d for d in range(len(walls)) if info[d]["on_box"] and
            (which == "all" or info[d]["functional"])]
    lines = [walls[d] for d in idxs]
    n = len(lines)
    pts = {}
    for (i, j, k) in combinations(range(n), 3):
        p = e2_intersect(lines[i], lines[j])
        if p is None:
            continue
        if (lines[k][0] * p[0] + lines[k][1] * p[1]
                + lines[k][2] != 0):
            continue
        if abs(p[0]) > M_BOX or abs(p[1]) > M_BOX:
            continue
        if p in pts:
            continue
        conc = [kk for kk in range(n)
                if lines[kk][0] * p[0] + lines[kk][1] * p[1]
                + lines[kk][2] == 0]
        pts[p] = conc
    out = []
    for (x, y) in sorted(pts):
        conc = pts[(x, y)]
        orgs = [list(origins_by_wall[idxs[kk]]) for kk in conc]
        hasL1 = any("L1" in o for o in orgs)
        hasL2 = any("L2" in o for o in orgs)
        out.append({"xy": [f2s(x), f2s(y)], "k": len(conc),
                    "walls": [idxs[kk] for kk in conc],
                    "origins": orgs,
                    "cross_axis": bool(hasL1 and hasL2),
                    "axes": sorted({a for o in orgs for a in o})})
    return out


def claims_from_census(cc):
    """Extract the engine-2 comparison claims from a census block."""
    walls = []
    for r in cc["walls"]:
        walls.append({
            "line": tuple(F(x) for x in r["line"]),
            "on_box": r["on_box"],
            "functional": r.get("functional"),
            "n_zero_jump_subseg": r.get("n_zero_jump_subseg"),
            "n_subseg": r.get("n_subseg"),
            "origins": list(r.get("origins", [])),
        })
    return {
        "walls": walls,
        "flats_func": cc["flats_func"],
        "n_onbox": cc["n_onbox"], "n_functional": cc["n_functional"],
        "n_dead_on_box": cc["n_dead_on_box"],
        "n_off_box": cc["n_off_box"],
        "piece_merge_walls": cc["piece_merge_walls"],
        "piece_merge_net": cc["piece_merge_net"],
        "n_flats_func": cc["n_flats_func"],
        "n_flats_all": cc["n_flats_all"],
        "flat_rich": cc["flat_rich"],
        "origin_violations": list(cc["origin_violations"]),
    }


def engine2_verify(net, params_n, claims):
    """The independent second engine: re-derives every claim field by
    direct exact evaluation and reports disagreements."""
    walls = [c["line"] for c in claims["walls"]]
    W = len(walls)
    L1, L2 = e2_origins(params_n)
    arr_lines = L1 | L2
    info = e2_wall_analysis(net, walls, arr_lines)
    origins_by_wall = {}
    e2_origin_violations = []
    for d in range(W):
        o = []
        if walls[d] in L1:
            o.append("L1")
        if walls[d] in L2:
            o.append("L2")
        origins_by_wall[d] = o
        if not o:
            e2_origin_violations.append(d)
    fl_func = e2_flats(walls, info, origins_by_wall, "func")
    fl_all = e2_flats(walls, info, origins_by_wall, "all")
    fl_all_map = {(F(f["xy"][0]), F(f["xy"][1])): f["k"] for f in fl_all}
    for f in fl_func:
        pt = (F(f["xy"][0]), F(f["xy"][1]))
        f["k_allwalls"] = fl_all_map.get(pt, None)

    dis = []
    n_checks = 0
    for d in range(W):
        cw = claims["walls"][d]
        n_checks += 1
        if info[d]["on_box"] != cw["on_box"]:
            dis.append(f"wall{d}:on_box")
        if cw["on_box"]:
            if cw["functional"] is None:
                dis.append(f"wall{d}:functional_undetermined_claim")
            elif info[d]["functional"] != cw["functional"]:
                dis.append(f"wall{d}:functional")
            if info[d]["n_zero_jump_subseg"] != cw["n_zero_jump_subseg"]:
                dis.append(f"wall{d}:n_zero_jump_subseg")
            if info[d]["n_subseg"] != cw["n_subseg"]:
                dis.append(f"wall{d}:n_subseg")
        if origins_by_wall[d] != cw["origins"]:
            dis.append(f"wall{d}:origins")
    n_checks += 1
    if fl_func != claims["flats_func"]:
        dis.append("flats_func")
    derived_counts = {
        "n_onbox": sum(1 for d in range(W) if info[d]["on_box"]),
        "n_functional": sum(1 for d in range(W)
                            if info[d]["on_box"] and info[d]["functional"]),
        "n_dead_on_box": sum(1 for d in range(W)
                             if info[d]["on_box"]
                             and not info[d]["functional"]),
        "n_off_box": sum(1 for d in range(W) if not info[d]["on_box"]),
        "piece_merge_walls": sum(1 for d in range(W)
                                 if info[d]["on_box"]
                                 and info[d]["functional"]
                                 and info[d]["n_zero_jump_subseg"] >= 1),
        "n_flats_func": len(fl_func), "n_flats_all": len(fl_all),
    }
    derived_counts["piece_merge_net"] = derived_counts["piece_merge_walls"] >= 1
    derived_counts["flat_rich"] = derived_counts["n_flats_func"] >= 1
    for k, v in derived_counts.items():
        n_checks += 1
        if claims[k] != v:
            dis.append(f"{k}")
    n_checks += 1
    if e2_origin_violations != claims["origin_violations"]:
        dis.append("origin_violations")
    return {"disagreements": dis, "n_checks": n_checks,
            "n_walls": W}


def joint_check(net, deep_rep, extra_points):
    """Joint engine-1/engine-2 value check: the declared exact grid
    over [-4,4]^2 (step 1/2 → 17x17 = 289 points) plus every collected
    walk sample point and oracle point: deepened-table routed value ==
    direct net value at every point."""
    pts = []
    k = 0
    while True:
        x = -M_BOX + GRID_STEP * k
        if x > M_BOX:
            break
        k += 1
        for j in range(17):
            y = -M_BOX + GRID_STEP * j
            pts.append((x, y))
    pts.extend(extra_points)
    n_pts = len(pts)
    n_agree = 0
    bad = []
    for x in pts:
        routed = reps.route_eval(net, deep_rep, x)
        direct = reps.net_eval(net, x)
        if routed is not None and routed == direct:
            n_agree += 1
        else:
            bad.append([f2s(x[0]), f2s(x[1]), str(routed), str(direct)])
            if len(bad) > 20:
                break
    return {"n_points": n_pts, "n_agree": n_agree, "n_bad": len(bad)}


# ===================== comparison + repair ============================

def complete_predicate(cc):
    """λ105 complete() (base_rate_census.py mode_summary), independent
    reimplementation for this lane's recount."""
    oc = cc["oracle_check"]
    return (cc["n_anomalous_subseg"] == 0
            and cc["n_undetermined_walls"] == 0
            and not cc["origin_violations"]
            and oc["n_checked"] >= 8
            and oc["n_match"] == oc["n_checked"]
            and not cc["census_box_exceeds_certified"])


def mechanism_class(cc):
    """This lane's mechanism partition (from the frozen record's own
    fields; BAR-MECHANISM)."""
    oc = cc["oracle_check"]
    why = []
    if cc["n_anomalous_subseg"]:
        why.append("anom")
    if cc["n_undetermined_walls"]:
        why.append("undet")
    if cc["origin_violations"]:
        why.append("origviol")
    if oc["n_match"] != oc["n_checked"]:
        why.append("oracle_mismatch")
    if oc["n_checked"] < 8:
        why.append("oracle_depth")
    if cc["census_box_exceeds_certified"]:
        why.append("box_exceeds")
    return "+".join(why) if why else "none"


def compare_deep_stored(dc, sc):
    """Zero-contradiction check (skeleton §3.3): the deepened
    re-derivation vs every stored DETERMINED field. Oracle handling:
    a real mismatch (n_match != n_checked) in either run is a
    contradiction; a depth INCREASE (n_checked grows on the deepened
    table) is the rescue of a depth-limited field — mirroring the
    skeleton's declared rule for previously-undetermined walls."""
    ctd = []
    if dc["n_walls"] != sc["n_walls"]:
        ctd.append(f"n_walls:{sc['n_walls']}->{dc['n_walls']}")
    for d in range(min(len(dc["walls"]), len(sc["walls"]))):
        dw, sw = dc["walls"][d], sc["walls"][d]
        if tuple(F(x) for x in dw["line"]) != tuple(F(x) for x in sw["line"]):
            ctd.append(f"wall{d}:line")
        if dw["on_box"] != sw["on_box"]:
            ctd.append(f"wall{d}:on_box")
        if list(dw.get("origins", [])) != list(sw.get("origins", [])):
            ctd.append(f"wall{d}:origins")
        if sw["on_box"]:
            sf = sw.get("functional")
            df = dw.get("functional")
            if sf is not None and df != sf:
                ctd.append(f"wall{d}:functional:{sf}->{df}")
            if sw.get("n_zero_jump_subseg") != dw.get("n_zero_jump_subseg"):
                ctd.append(f"wall{d}:n_zero_jump_subseg")
            if sw.get("n_subseg") != dw.get("n_subseg"):
                ctd.append(f"wall{d}:n_subseg")
    if dc["flats_func"] != sc["flats_func"]:
        ctd.append("flats_func")
    for k in ("n_onbox", "n_functional", "n_dead_on_box", "n_off_box",
              "piece_merge_walls", "piece_merge_net", "n_flats_func",
              "n_flats_all", "flat_rich"):
        if dc[k] != sc[k]:
            ctd.append(k)
    if list(dc["origin_violations"]) != list(sc["origin_violations"]):
        ctd.append("origin_violations")
    so = sc["oracle_check"]; do = dc["oracle_check"]
    if so["n_match"] != so["n_checked"]:
        ctd.append("stored_oracle_mismatch(pre-existing)")
    if do["n_match"] != do["n_checked"]:
        ctd.append("deepened_oracle_mismatch")
    if do["n_checked"] < so["n_checked"]:
        ctd.append("oracle_depth_shrank")
    return ctd


def strip_timings(cc):
    out = dict(cc)
    out.pop("build_seconds", None)
    out.pop("census_seconds", None)
    return out


def repair_one(net_id, params_n, stored):
    """The per-net repair procedure (skeleton §3). Returns the
    repaired record dict. Raises nothing (failures recorded)."""
    rec = {"net": net_id, "par_key": stored["par_key"],
           "reasons_original": mechanism_class(stored["census"]),
           "census_block_original": stored["census"],
           "rescue": None}
    t0 = time.perf_counter()
    tc0 = time.process_time()
    try:
        net = universe_net(params_n)
        deep = deep_build(net, M_BOX)
    except AssertionError as e:
        rec["rescue"] = {
            "mechanism_class": rec["reasons_original"],
            "region_box_M": "4",
            "build_assert": str(e)[:200],
            "contradictions": ["build_assert"],
            "engine2": {"n_disagreements": -1, "n_checks": 0},
            "joint": {"n_points": 0, "n_agree": 0, "n_bad": 0},
            "census_complete": False, "rescued_fields": [],
        }
        rec["rescue"]["_seconds"] = round(time.perf_counter() - t0, 4)
        return rec
    collect = []
    dc = ground_census(net, params_n, deep,
                       oracle_seed=90210 + net_id, collect=collect)
    ctd = compare_deep_stored(dc, stored["census"])
    claims = claims_from_census(dc)
    e2 = engine2_verify(net, params_n, claims)
    joint = joint_check(net, deep, collect)
    oc = dc["oracle_check"]
    oracle_ok = oc["n_checked"] >= 8 and oc["n_match"] == oc["n_checked"]
    complete = (dc["n_anomalous_subseg"] == 0
                and dc["n_undetermined_walls"] == 0
                and not dc["origin_violations"]
                and not stored["census"]["origin_violations"]
                and oracle_ok
                and not ctd
                and not e2["disagreements"]
                and joint["n_bad"] == 0)
    rescued = ["census_complete"]
    if oc["n_checked"] > stored["census"]["oracle_check"]["n_checked"]:
        rescued.append("oracle_depth")
    for d in range(min(len(dc["walls"]),
                       len(stored["census"]["walls"]))):
        sfl = stored["census"]["walls"][d].get("functional")
        if sfl is None and dc["walls"][d].get("functional") is not None \
                and stored["census"]["walls"][d]["on_box"]:
            rescued.append(f"wall{d}:functional")
    rec["rescue"] = {
        "mechanism_class": rec["reasons_original"],
        "region_box_M": "4",
        "deepened": strip_timings(dc),
        "contradictions": ctd,
        "engine2": {"n_disagreements": len(e2["disagreements"]),
                    "n_checks": e2["n_checks"],
                    "disagreements": e2["disagreements"][:20],
                    "n_walls": e2["n_walls"]},
        "joint": {"n_points": joint["n_points"],
                  "n_agree": joint["n_agree"], "n_bad": joint["n_bad"]},
        "oracle_rescue_depth": bool(
            oc["n_checked"] > stored["census"]["oracle_check"]["n_checked"]),
        "census_complete": bool(complete),
        "rescued_fields": rescued,
    }
    rec["rescue"]["_seconds"] = round(time.perf_counter() - t0, 4)
    rec["rescue"]["_cpu_seconds"] = round(time.process_time() - tc0, 4)
    return rec


# ============================ records I/O =============================

def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def load_records():
    recs = []
    with open(CENSUS_PATH) as fh:
        for line in fh:
            line = line.strip()
            if line:
                recs.append(json.loads(line))
    return recs


def params_from_record(r):
    W1 = [[F(x) for x in row] for row in r["params"][0]]
    b1 = [F(x) for x in r["params"][1]]
    W2 = [[F(x) for x in row] for row in r["params"][2]]
    b2 = [F(x) for x in r["params"][3]]
    outw = [F(x) for x in r["params"][4]]
    return (W1, b1, W2, b2, outw)


# ============================== modes =================================

def mode_characterize():
    print("=== λ121 CHARACTERIZE (frozen records; READ ONLY) ===",
          flush=True)
    sha0 = sha256_file(CENSUS_PATH)
    print(f"census-records.jsonl sha256: {sha0}", flush=True)
    t0 = time.time()
    recs = load_records()
    assert len(recs) == 10000, f"expected 10000 records, got {len(recs)}"
    assert [r["net"] for r in recs] == list(range(1, 10001)), \
        "record order/coverage broken"

    # ---- V1: stream + par_key integrity (build_params ONCE) ----------
    print("\n-- V1 record+stream integrity --", flush=True)
    stream = get_stream()          # single-call rule enforced
    keys = json.load(open(KEYS_PATH))
    par_stream_mismatch = 0
    par_key_mismatch = 0
    par_key_keys_mismatch = 0
    par_key_self_mismatch = 0
    for n, r in enumerate(recs, start=1):
        pn = stream[n - 1]
        if par_key(*pn) != r["par_key"]:
            par_stream_mismatch += 1
        rp = params_from_record(r)
        if par_key(*rp) != r["par_key"]:
            par_key_self_mismatch += 1
        if pn != rp:
            par_key_mismatch += 1
        if r["par_key"] != keys[n - 1]["par"]:
            par_key_keys_mismatch += 1
    print(f"stream params == record params: "
          f"{10000 - par_key_mismatch}/10000 (mismatches {par_key_mismatch})",
          flush=True)
    print(f"par_key(stream) == record par_key: "
          f"{10000 - par_stream_mismatch}/10000", flush=True)
    print(f"par_key(record params) == record par_key: "
          f"{10000 - par_key_self_mismatch}/10000", flush=True)
    print(f"record par_key == frozen keys-fg-p1b.json: "
          f"{10000 - par_key_keys_mismatch}/10000", flush=True)
    assert (par_key_mismatch == 0 and par_stream_mismatch == 0
            and par_key_keys_mismatch == 0 and par_key_self_mismatch == 0)

    # ---- classification + independent detector recount ---------------
    print("\n-- strata + independent detector recount (V5 anchors) --",
          flush=True)
    build_fail = [r for r in recs if r["status"] == "build_fail"]
    ok = [r for r in recs if r["status"] == "ok"]
    det_flag_mismatch = 0
    for r in ok:
        pn = params_from_record(r)
        det = profile.detectors_l92(*pn)
        fl = bool(det["rb2"]) or det["lvl1"] is not None
        if fl != r["stratum"]["flagged"]:
            det_flag_mismatch += 1
    clean = [r for r in ok if not r["stratum"]["flagged"]]
    complete = [r for r in clean if complete_predicate(r["census"])]
    incomplete = [r for r in clean if not complete_predicate(r["census"])]
    print(f"build_fail {len(build_fail)} (anchor 140); built {len(ok)} "
          f"(anchor 9860); clean {len(clean)} (anchor 8821); "
          f"complete {len(complete)} (anchor 7754); "
          f"INCOMPLETE {len(incomplete)} (anchor 1067)", flush=True)
    print(f"independent detector recount vs stored stratum.flagged: "
          f"{len(ok) - det_flag_mismatch}/{len(ok)} agree", flush=True)
    fr = [r for r in complete if r["census"]["flat_rich"]]
    k_hist = {}
    for r in complete:
        for f in r["census"]["flats_func"]:
            k_hist[f["k"]] = k_hist.get(f["k"], 0) + 1
    pm = [r for r in complete if r["census"]["piece_merge_net"]]
    pm_counter = sorted(r["net"] for r in pm
                        if not r["census"]["flat_rich"])
    summary105 = json.load(open(SUMMARY105_PATH))
    pm105 = summary105["fails"]["pm_converse_counterexamples"]
    fr_all_clean = sum(1 for r in clean if r["census"]["flat_rich"])
    print(f"flat-rich complete: {len(fr)}/{len(complete)} "
          f"(anchor 3737/7754); k-hist {dict(sorted(k_hist.items()))} "
          f"(anchor {{3: 5625, 4: 35}})", flush=True)
    print(f"PM counterexamples: {len(pm_counter)} (anchor 29); "
          f"id-list equal to frozen summary.json: "
          f"{pm_counter == sorted(pm105)}", flush=True)
    print(f"flat-rich among ALL clean built: {fr_all_clean}/{len(clean)} "
          f"(anchor 3902/8821)", flush=True)
    ids5 = set(sample_ids())
    slice_complete = [r for r in complete if r["net"] in ids5]
    print(f"frozen-500 sample ∩ complete: {len(slice_complete)} "
          f"(anchor 394 — the BAR-NEUTRAL N2 slice)", flush=True)

    # ---- the mechanism partition (BAR-MECHANISM) ----------------------
    print("\n-- mechanism partition over the 1,067 (BAR-MECHANISM) --",
          flush=True)
    mech = {}
    for r in incomplete:
        m = mechanism_class(r["census"])
        mech[m] = mech.get(m, 0) + 1
    print(f"mechanism classes: {dict(sorted(mech.items()))}", flush=True)
    undet_any = sum(1 for r in incomplete
                    if r["census"]["n_undetermined_walls"])
    anom_any = sum(1 for r in incomplete
                   if r["census"]["n_anomalous_subseg"])
    origviol_any = sum(1 for r in incomplete
                       if r["census"]["origin_violations"])
    oracle_short = sum(1 for r in incomplete
                       if r["census"]["oracle_check"]["n_checked"] < 8)
    oracle_mism = sum(1 for r in incomplete
                      if r["census"]["oracle_check"]["n_match"]
                      != r["census"]["oracle_check"]["n_checked"])
    print(f"per-field incidence among the 1,067: undetermined-walls nets "
          f"{undet_any}; anomalous-subseg nets {anom_any}; "
          f"origin-violation nets {origviol_any}; oracle-depth<8 nets "
          f"{oracle_short}; oracle-mismatch nets {oracle_mism}",
          flush=True)

    # ---- per machinery-safety class (independent + atlas cross-check) --
    print("\n-- per-M-class breakdown (λ114 machinery-safety classes) --",
          flush=True)
    atlas = {row["net"]: row for row in json.load(open(ATLAS_PATH))}
    mclass = {}
    atlas_mismatch = 0
    for r in incomplete:
        pn = params_from_record(r)
        det = profile.detectors_l92(*pn)
        flagged = bool(det["rb2"]) or det["lvl1"] is not None
        if flagged:
            cls = "FLAGGED(unexpected)"
        elif profile.empty_profile(*pn):
            cls = "CLEAN"
        else:
            cls = "DUP"
        mclass[cls] = mclass.get(cls, 0) + 1
        if atlas[r["net"]]["M"] != cls:
            atlas_mismatch += 1
    print(f"independent recount: {dict(sorted(mclass.items()))} "
          f"(anchors: CLEAN 1036 / DUP 31)", flush=True)
    print(f"cross-check vs λ114 atlas-join.json labels: "
          f"{len(incomplete) - atlas_mismatch}/{len(incomplete)} agree",
          flush=True)
    tcount = {}
    for r in incomplete:
        t = atlas[r["net"]]["T"]
        tcount[t] = tcount.get(t, 0) + 1
    top_t = sorted(tcount.items(), key=lambda kv: -kv[1])[:12]
    print(f"top T-types among the 1,067 (atlas labels, context): "
          f"{top_t}", flush=True)

    # ---- the depth decomposition (C2): M = 2 + M0 + M2 -----------------
    print("\n-- certification-depth decomposition (conjecture C2) --",
          flush=True)
    m_hist = {}
    m_recompute_mismatch = 0
    m0m2_ge2 = 0
    zero_wall = 0
    for r in incomplete:
        cm = F(r["census"]["certified_M"])
        m_hist[f2s(cm)] = m_hist.get(f2s(cm), 0) + 1
        if r["census"]["n_walls"] == 0:
            zero_wall += 1
        net = universe_net(params_from_record(r))
        _, M, M0, M2 = certified_box_parts(net)
        if M != cm:
            m_recompute_mismatch += 1
        if M0 + M2 >= 2:
            m0m2_ge2 += 1
    print(f"certified_M histogram: {dict(sorted(m_hist.items()))}",
          flush=True)
    print(f"certified_box recompute (M = 2+M0+M2) matches stored "
          f"certified_M: {len(incomplete) - m_recompute_mismatch}"
          f"/{len(incomplete)}", flush=True)
    print(f"M0+M2 < 2 on all (the depth arithmetic): "
          f"{len(incomplete) - m0m2_ge2}/{len(incomplete)}", flush=True)
    print(f"0-wall nets among the 1,067: {zero_wall} (anchor 357)",
          flush=True)
    oc_checked_hist = {}
    for r in incomplete:
        c = r["census"]["oracle_check"]["n_checked"]
        oc_checked_hist[c] = oc_checked_hist.get(c, 0) + 1
    print(f"oracle n_checked histogram over the 1,067: "
          f"{dict(sorted(oc_checked_hist.items()))}", flush=True)

    # ---- cost baseline B (BAR-COST) -----------------------------------
    B = sum(r["census"]["build_seconds"] + r["census"]["census_seconds"]
            for r in incomplete)
    print(f"\nBAR-COST baseline B = summed stored (build+census) seconds "
          f"over the 1,067: {B:.3f} s", flush=True)
    fr_inc = sum(1 for r in incomplete if r["census"]["flat_rich"])
    print(f"context: flat-rich among the 1,067: {fr_inc}/{len(incomplete)}",
          flush=True)
    print(f"characterize wall-clock: {time.time() - t0:.1f} s", flush=True)
    sha1 = sha256_file(CENSUS_PATH)
    print(f"census-records.jsonl sha256 after: {sha1} "
          f"(unchanged: {sha0 == sha1})", flush=True)

    out = {
        "census_sha256": sha0,
        "counts": {"build_fail": len(build_fail), "built": len(ok),
                   "clean": len(clean), "complete": len(complete),
                   "incomplete": len(incomplete)},
        "flat_rich_complete": [len(fr), len(complete)],
        "k_hist": k_hist,
        "pm_counterexamples_n": len(pm_counter),
        "pm_counterexamples_ids_equal_frozen": pm_counter == sorted(pm105),
        "flat_rich_all_clean": [fr_all_clean, len(clean)],
        "slice500_complete_n": len(slice_complete),
        "mechanism_partition": mech,
        "field_incidence": {"undetermined": undet_any, "anomalous": anom_any,
                            "origin_violations": origviol_any,
                            "oracle_depth_lt8": oracle_short,
                            "oracle_mismatch": oracle_mism},
        "mclass_recount": mclass,
        "atlas_mismatch": atlas_mismatch,
        "top_T_types": top_t,
        "certified_M_hist": m_hist,
        "m_recompute_mismatch": m_recompute_mismatch,
        "M0M2_ge2": m0m2_ge2,
        "zero_wall_nets": zero_wall,
        "oracle_checked_hist": oc_checked_hist,
        "baseline_B_seconds": B,
        "flat_rich_incomplete": fr_inc,
        "detector_recount_mismatch": det_flag_mismatch,
        "stream_mismatches": par_key_mismatch,
    }
    with open(os.path.join(HERE, "characterize.json"), "w") as fh:
        json.dump(out, fh, indent=1)
    print("wrote characterize.json", flush=True)


def _incomplete_ids(recs):
    clean_ok = [r for r in recs if r["status"] == "ok"
                and not r["stratum"]["flagged"]]
    return [r["net"] for r in clean_ok
            if not complete_predicate(r["census"])]


def mode_pilot(n_nets=20):
    print("=== λ121 PILOT (first 20 of the 1,067, id order) ===", flush=True)
    recs = load_records()
    inc_ids = _incomplete_ids(recs)
    by_id = {r["net"]: r for r in recs}
    stream = get_stream()          # single-call rule enforced
    times = []
    for nid in inc_ids[:n_nets]:
        t0 = time.perf_counter()
        out = repair_one(nid, stream[nid - 1], by_id[nid])
        dt = time.perf_counter() - t0
        times.append(dt)
        r = out["rescue"]
        print(f"net {nid}: complete={r['census_complete']} "
              f"ctd={len(r['contradictions'])} "
              f"e2_dis={r['engine2']['n_disagreements']} "
              f"joint={r['joint']['n_agree']}/{r['joint']['n_points']} "
              f"{dt:.3f}s", flush=True)
    mean = sum(times) / len(times)
    print(f"pilot mean {mean:.3f}s max {max(times):.3f}s -> projection "
          f"for {len(inc_ids)} nets: {mean * len(inc_ids):.0f}s "
          f"(frozen cap 900s; bound rule: first 500 in id order if "
          f"exceeded)", flush=True)


def mode_repair(bound=None):
    print("=== λ121 REPAIR RUN (ps-audit first; nice 19; single process) ===",
          flush=True)
    try:
        ps = subprocess.run(["ps", "aux"], capture_output=True,
                            text=True, timeout=10)
        heavy = [ln for ln in ps.stdout.splitlines()
                 if ("python" in ln.lower() or "Python" in ln)
                 and "grep" not in ln]
        for ln in heavy[:10]:
            print("PS | " + ln[:160], flush=True)
    except Exception as e:
        print(f"ps audit failed: {e}", flush=True)
    sha0 = sha256_file(CENSUS_PATH)
    print(f"census-records.jsonl sha256 before: {sha0}", flush=True)
    recs = load_records()
    inc_ids = _incomplete_ids(recs)
    by_id = {r["net"]: r for r in recs}
    stream = get_stream()          # single-call rule enforced
    if bound is not None:
        run_ids = inc_ids[:bound]
        print(f"BOUNDED RUN (frozen decision tree): first {bound} of "
              f"{len(inc_ids)} in id order", flush=True)
    else:
        run_ids = inc_ids
        print(f"FULL RUN: {len(run_ids)} nets", flush=True)
    t0 = time.time()
    tc0 = time.process_time()
    wall_start = time.time()
    n_rescued = 0
    n_ctd = 0
    n_e2dis = 0
    n_joint_bad = 0
    timings = []
    out_path = os.path.join(HERE, "repaired-records.jsonl")
    with open(out_path, "w") as out:
        for k, nid in enumerate(run_ids, start=1):
            t1 = time.perf_counter()
            rec = repair_one(nid, stream[nid - 1], by_id[nid])
            dt = time.perf_counter() - t1
            timings.append({"net": nid, "seconds": dt,
                            "cpu": rec["rescue"].pop("_cpu_seconds", None)})
            sec = rec["rescue"].pop("_seconds", None)
            r = rec["rescue"]
            if r["census_complete"]:
                n_rescued += 1
            n_ctd += len(r["contradictions"])
            n_e2dis += r["engine2"]["n_disagreements"]
            n_joint_bad += r["joint"]["n_bad"]
            out.write(json.dumps(rec, sort_keys=True) + "\n")
            if k % 100 == 0 or k == len(run_ids):
                print(f"[repair] {k}/{len(run_ids)} rescued={n_rescued} "
                      f"contradictions={n_ctd} e2_dis={n_e2dis} "
                      f"joint_bad={n_joint_bad} "
                      f"({time.time() - wall_start:.1f}s)", flush=True)
    wall = time.time() - t0
    cpu = time.process_time() - tc0
    print(f"\n[repair] done: {len(run_ids)} nets; rescued "
          f"{n_rescued}/{len(run_ids)} = "
          f"{n_rescued / len(run_ids):.4f}; contradictions total "
          f"{n_ctd}; engine-2 disagreements total {n_e2dis}; joint "
          f"bad points {n_joint_bad}; wall {wall:.1f}s; cpu {cpu:.1f}s",
          flush=True)
    with open(os.path.join(HERE, "repair-timings.json"), "w") as fh:
        json.dump({"n_nets": len(run_ids), "wall_seconds": wall,
                   "cpu_seconds": cpu, "per_net": timings}, fh)
    print("wrote repair-timings.json", flush=True)
    sha1 = sha256_file(CENSUS_PATH)
    print(f"census-records.jsonl sha256 after: {sha1} "
          f"(unchanged: {sha0 == sha1})", flush=True)


def _strip_for_compare(rec):
    r = json.loads(json.dumps(rec, sort_keys=True))
    if "census" in r:
        r["census"].pop("build_seconds", None)
        r["census"].pop("census_seconds", None)
    return json.dumps(r, sort_keys=True)


def mode_neutral():
    """BAR-NEUTRAL N2: phase-A re-run (the ORIGINAL build path, the
    frozen census machinery verbatim) on the frozen 500-id sample ∩
    complete slice; byte-compare vs the frozen records modulo the two
    declared wall-clock fields; verify phase B would not fire."""
    print("=== λ121 BAR-NEUTRAL N2 (byte-match determinism floor) ===",
          flush=True)
    sha0 = sha256_file(CENSUS_PATH)
    recs = load_records()
    by_id = {r["net"]: r for r in recs}
    slice_ids = sorted(set(sample_ids())
                       & {r["net"] for r in recs
                          if r["status"] == "ok"
                          and not r["stratum"]["flagged"]
                          and complete_predicate(r["census"])})
    print(f"N2 slice: {len(slice_ids)} nets (anchor 394)", flush=True)
    stream = get_stream()          # single-call rule enforced
    t0 = time.time()
    mism = 0
    phaseB_would_fire = 0
    for nid in slice_ids:
        rec2 = census_net(nid, stream[nid - 1], reps.build)
        if _strip_for_compare(rec2) != _strip_for_compare(by_id[nid]):
            mism += 1
            if mism <= 5:
                print(f"  !! MISMATCH net {nid}", flush=True)
        if rec2["status"] != "ok" or not complete_predicate(rec2["census"]):
            phaseB_would_fire += 1
    print(f"N2 byte-match (modulo the 2 declared timing fields): "
          f"{len(slice_ids) - mism}/{len(slice_ids)} equal; mismatches "
          f"{mism}; phase-B would-fire count {phaseB_would_fire} "
          f"(required 0)", flush=True)
    print(f"wall-clock {time.time() - t0:.1f}s", flush=True)
    sha1 = sha256_file(CENSUS_PATH)
    print(f"census-records.jsonl sha256 after: {sha1} "
          f"(unchanged: {sha0 == sha1})", flush=True)


def mode_shadow(bound=500):
    """BAR-NEUTRAL N3: deepening shadow on complete nets with
    certified_M == '4' (the exact-equality class): the ±4 deepened
    re-derivation must reproduce every stored census field."""
    print("=== λ121 BAR-NEUTRAL N3 (deepening shadow, M == 4) ===",
          flush=True)
    recs = load_records()
    by_id = {r["net"]: r for r in recs}
    elig = sorted(r["net"] for r in recs
                  if r["status"] == "ok" and not r["stratum"]["flagged"]
                  and complete_predicate(r["census"])
                  and r["census"]["certified_M"] == "4")
    print(f"eligible complete M=4 nets: {len(elig)}; running first "
          f"{min(bound, len(elig))} in id order (frozen cap)", flush=True)
    stream = get_stream()          # single-call rule enforced
    t0 = time.time()
    diffs = 0
    run = elig[:bound]
    for nid in run:
        stored = by_id[nid]
        net = universe_net(stream[nid - 1])
        deep = deep_build(net, M_BOX)
        dc = ground_census(net, stream[nid - 1], deep,
                           oracle_seed=90210 + nid)
        ctd = compare_deep_stored(dc, stored["census"])
        # on the equal box even the oracle depth must be identical
        if dc["oracle_check"] != stored["census"]["oracle_check"]:
            ctd.append("oracle_block")
        if ctd:
            diffs += 1
            if diffs <= 5:
                print(f"  !! SHADOW DIFF net {nid}: {ctd[:6]}", flush=True)
    print(f"N3 shadow: {len(run) - diffs}/{len(run)} nets with 0 diffs; "
          f"diffs {diffs} (required 0)", flush=True)
    print(f"wall-clock {time.time() - t0:.1f}s", flush=True)


def mode_redgreen():
    """V3 red/green sensitivity: seeded corruptions must be REJECTED."""
    print("=== λ121 RED/GREEN SENSITIVITY (V3) ===", flush=True)
    recs = load_records()
    by_id = {r["net"]: r for r in recs}
    rep_path = os.path.join(HERE, "repaired-records.jsonl")
    rescued = []
    with open(rep_path) as fh:
        for line in fh:
            line = line.strip()
            if line:
                r = json.loads(line)
                if r["rescue"]["census_complete"]:
                    rescued.append(r)
    witnesses = [r for r in rescued
                 if any(w["on_box"] for w in r["rescue"]["deepened"]["walls"])]
    witnesses = witnesses[:5]
    print(f"witnesses (first 5 rescued nets in id order with >= 1 "
          f"on-box wall): {[r['net'] for r in witnesses]}", flush=True)
    stream = get_stream()          # single-call rule enforced
    results = []
    for r in witnesses:
        nid = r["net"]
        pn = stream[nid - 1]
        net = universe_net(pn)
        stored = by_id[nid]
        # green control: uncorrupted deep claims
        deep = deep_build(net, M_BOX)
        dc = ground_census(net, pn, deep, oracle_seed=90210 + nid)
        claims = claims_from_census(dc)
        green = engine2_verify(net, pn, claims)
        # corruption A: perturbed wall (c -> c+1) in the claims handed
        # to engine 2
        cl_a = claims_from_census(dc)
        j = next(d for d, w in enumerate(cl_a["walls"]) if w["on_box"])
        cl_a["walls"][j]["line"] = (cl_a["walls"][j]["line"][0],
                                   cl_a["walls"][j]["line"][1],
                                   cl_a["walls"][j]["line"][2] + 1)
        red_a = engine2_verify(net, pn, cl_a)
        # corruption B: flipped functional flag in the claims
        cl_b = claims_from_census(dc)
        j = next(d for d, w in enumerate(cl_b["walls"]) if w["on_box"])
        cl_b["walls"][j]["functional"] = \
            not cl_b["walls"][j]["functional"]
        red_b = engine2_verify(net, pn, cl_b)
        ok = (len(green["disagreements"]) == 0
              and len(red_a["disagreements"]) > 0
              and len(red_b["disagreements"]) > 0)
        results.append({"net": nid, "green_dis": len(green["disagreements"]),
                         "red_perturbed_wall_dis": len(red_a["disagreements"]),
                         "red_flipped_flag_dis": len(red_b["disagreements"]),
                         "rejected": ok})
        print(f"net {nid}: green dis={len(green['disagreements'])} "
              f"(want 0); perturbed-wall dis="
              f"{len(red_a['disagreements'])} (want >0); flipped-flag "
              f"dis={len(red_b['disagreements'])} (want >0) -> "
              f"{'REJECTS corruption' if ok else '!! INSENSITIVE'}",
              flush=True)
    n_ok = sum(1 for x in results if x["rejected"])
    print(f"\nred/green: {n_ok}/{len(results)} witnesses reject every "
          f"seeded corruption; green controls all pass: "
          f"{sum(1 for x in results if x['green_dis'] == 0)}/{len(results)}",
          flush=True)
    if len(results) == 0 or n_ok < len(results):
        print("RUN-INVALID: validator insensitive on some witness",
              flush=True)
    with open(os.path.join(HERE, "redgreen.json"), "w") as fh:
        json.dump(results, fh, indent=1)


def mode_determinism(bound=50):
    """V4 determinism: the repair re-run twice on the first 50 rescued
    nets in id order → byte-identical rescue blocks."""
    print("=== λ121 DETERMINISM RE-RUN (V4) ===", flush=True)
    recs = load_records()
    by_id = {r["net"]: r for r in recs}
    rep_path = os.path.join(HERE, "repaired-records.jsonl")
    rescued = []
    with open(rep_path) as fh:
        for line in fh:
            line = line.strip()
            if line:
                r = json.loads(line)
                if r["rescue"]["census_complete"]:
                    rescued.append(r)
    witnesses = rescued[:bound]
    stream = get_stream()          # single-call rule enforced
    diffs = 0
    for r in witnesses:
        nid = r["net"]
        rec2 = repair_one(nid, stream[nid - 1], by_id[nid])
        rec2["rescue"].pop("_seconds", None)
        rec2["rescue"].pop("_cpu_seconds", None)
        r1 = json.loads(json.dumps(r["rescue"], sort_keys=True))
        r1.pop("_seconds", None); r1.pop("_cpu_seconds", None)
        r2 = json.loads(json.dumps(rec2["rescue"], sort_keys=True))
        if json.dumps(r1, sort_keys=True) != json.dumps(r2, sort_keys=True):
            diffs += 1
            if diffs <= 5:
                print(f"  !! DETERMINISM DIFF net {nid}", flush=True)
    print(f"determinism: {len(witnesses) - diffs}/{len(witnesses)} "
          f"byte-identical rescue blocks on re-run; diffs {diffs} "
          f"(required 0)", flush=True)


def main():
    modes = [a for a in sys.argv[1:] if a.startswith("--")]
    if "--characterize" in modes:
        mode_characterize()
    if "--pilot" in modes:
        mode_pilot()
    if "--repair" in modes:
        bound = None
        for a in sys.argv[1:]:
            if a.startswith("--bound="):
                bound = int(a.split("=", 1)[1])
        mode_repair(bound=bound)
    if "--neutral" in modes:
        mode_neutral()
    if "--shadow" in modes:
        mode_shadow()
    if "--redgreen" in modes:
        mode_redgreen()
    if "--determinism" in modes:
        mode_determinism()


if __name__ == "__main__":
    main()
