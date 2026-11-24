#!/usr/bin/env python3
"""λ105 — H019 C-CENSUS universe base-rate census (worker lane).

PREREGISTRATION: report.md in this directory (frozen at commit
2fd9c24, BEFORE any measurement computation).  Bars frozen there.

MACHINERY PROVENANCE (dated 2026-11-22; all copies VERBATIM with
line references; nothing imported that executes at module level —
probe_l92.py and profile.py are NEVER imported; frozen JSONs are
read-only):

  COPIED VERBATIM from audits/lambda99-h017-profile-seed/profile.py
  (itself the validated λ99 copy of probe_l92.py):
    - lcg_stream        ~ profile.py l.112-116 (probe_l92 l.116-119)
    - the universe stream constants + draw order + build_params
                        ~ profile.py l.119-135 (probe_l92 l.121-135)
                        (FRESH local generator per call — profile.py's
                        module-level `_g` would advance state)
    - state_masked_forms~ profile.py l.154-169 (probe_l92 l.494-502)
    - prop_ratio        ~ profile.py l.71-81  (probe_l92 l.64-74)
    - detectors_l92     ~ profile.py l.340-368 (the λ92 Phase-D
                        parameter-level detectors)
    - f2s / sha / par_key ~ profile.py l.108-110, 138-140, 143-151

  COPIED VERBATIM from experiments/exp-041-fg2-jumpvector-skeleton/
  run_fg2.py (the frozen exp-041 ground-truth machinery):
    - clip_interval / seg_of_line / seg_point / seg_t /
      line_intersect          ~ run_fg2.py l.124-180
    - ground-truth wall walk (walls, on_box, subsegment cuts,
      5-point-per-subsegment sampling, sides_jump, functional,
      n_zero_jump_subseg, anomaly bookkeeping)
                              ~ run_fg2.py l.194-346 (ground_truth),
                              probe/strict-P1 bookkeeping OMITTED
                              (not part of the census object; the
                              frozen census consumed only walls /
                              functional / n_zero_jump_subseg)
    - oracle crosscheck       ~ run_fg2.py l.349-378 (10-point
                              variant, recorded not asserted)
    - census box ±4           ~ run_fg2.py l.86

  COPIED VERBATIM from audits/scratch-h019-dim-battery/
  h019_triple_point_census.py (the frozen flat census):
    - flats_of                ~ l.46-70 (M = F(4); in-box |x| <= 4;
                              k >= 3 concurrence; dedup by exact
                              coordinates, k = max)

  COPIED VERBATIM from experiments/exp-018-exact-rep-efficiency/
  reps.py: canonical_line ~ l.96-101 (sign canonicalization).

  LOADED READ-ONLY via the sanctioned exp-041 idiom (sys.dont_write_
  bytecode set; no module-level side effects in run_fc1.py — main
  guard verified l.595): fc1 = exp-028/run_fc1.py → fc1.reps
  (reps.build / reps.net_eval), fc1.random_net (cohort nets only).

EXACTNESS: exact Fractions everywhere in the census path; every
line tuple loaded from a stored string is coerced F(...) at load
(the witness-#1 silent-float lesson).  Floats appear ONLY in
timing records and the declared Clopper-Pearson CI summary
(report §5.5), computed from exact integer counts.

UNIVERSE INDEXING (prompt-pinned): λ92 net n ↔ params[n-1], n
1-based (1..10000).

SAMPLE (frozen in report §5.3): g = lcg_stream(20261122);
u = next(g) % 10000; net id = u + 1; first 500 DISTINCT ids;
pilot = first 10 distinct ids of the same stream.
"""
import hashlib
import importlib.util
import json
import math
import os
import sys
import time
from fractions import Fraction as F
from itertools import product as _product

sys.dont_write_bytecode = True

HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.normpath(os.path.join(HERE, "..", ".."))
E028 = os.path.join(R, "experiments", "exp-028-hinge-expansions")
E041 = os.path.join(R, "experiments", "exp-041-fg2-jumpvector-skeleton")
KEYS = os.path.join(R, "experiments", "exp-039-fg1-entropy-headroom",
                    "keys-fg-p1b.json")

M_BOX = F(4)          # census box [-4,4]^2 (run_fg2 BOXLO/BOXHI)
SAMPLE_SEED = 20261122
SAMPLE_N = 500
PILOT_N = 10

# ================= copied VERBATIM (provenance in module docstring) ====

def lcg_stream(seed):
    """profile.py l.112-116 (probe_l92 l.116-119), verbatim shape."""
    x = seed
    while True:
        x = (1664525 * x + 1013904223) % (2 ** 32)
        yield x


def build_params():
    """The pinned λ92/universe stream: 10,000 [2,2,2,1] nets.
    Verbatim from profile.py l.119-135 with a FRESH local generator
    (profile.py's module-level _g would advance state on re-call —
    never imported)."""
    g = lcg_stream(20261120)

    def v():
        # λ178 (unit 194) VALUE-LADDER-4 provenance: the ONE declared
        # change vs audits/lambda105-census-base-rate/base_rate_census.py —
        # the widened 11-value integer grid {-5..5}, zero retained (report §3).
        return F(next(g) % 11 - 5)

    params = []
    for _ in range(10000):
        W1 = [[v(), v()], [v(), v()]]; b1 = [v(), v()]
        W2 = [[v(), v()], [v(), v()]]; b2 = [v(), v()]
        outw = [v(), v()]
        params.append((W1, b1, W2, b2, outw))
    return params


def state_masked_forms(W1, b1, W2, b2, s):
    """profile.py l.154-169, verbatim (probe_l92 l.494-502)."""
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


def prop_ratio(v0, v1):
    """profile.py l.71-81, verbatim (probe_l92 l.64-74)."""
    if all(x == 0 for x in v0) or all(x == 0 for x in v1):
        return None
    c = (v0[1] * v1[2] - v0[2] * v1[1],
         v0[2] * v1[0] - v0[0] * v1[2],
         v0[0] * v1[1] - v0[1] * v1[0])
    if any(x != 0 for x in c):
        return None
    for i in range(3):
        if v0[i] != 0:
            return v1[i] / v0[i]
    return None


def detectors_l92(W1, b1, W2, b2, outw):
    """profile.py l.340-368, verbatim: the λ92 Phase-D parameter-level
    detectors (level-2 regime-B class candidates + level-1 configs)."""
    rb2 = []
    for s in _product((0, 1), repeat=2):
        fs = state_masked_forms(W1, b1, W2, b2, s)
        if any(x != 0 for x in fs[0]) and any(x != 0 for x in fs[1]) \
                and fs[0][:2] != (F(0), F(0)) \
                and fs[1][:2] != (F(0), F(0)):
            lam = prop_ratio(fs[0], fs[1])
            if lam is not None and lam != 1 and F(outw[0]) != 0 \
                    and F(outw[1]) != 0:
                rb2.append({"s": list(s), "lam": str(lam)})
    lv = [(F(W1[0][0]), F(W1[0][1]), F(b1[0])),
          (F(W1[1][0]), F(W1[1][1]), F(b1[1]))]
    lvl1 = None
    if all(x == 0 for x in lv[0]) or all(x == 0 for x in lv[1]):
        lvl1 = "P2b-zero-row"
    else:
        kap = prop_ratio(lv[0], lv[1])
        if kap is not None:
            lvl1 = f"P2a kappa={kap}"
    return {"rb2": rb2, "lvl1": lvl1}


def f2s(x):
    return str(F(x))


def sha(obj):
    s = json.dumps(obj, sort_keys=True, default=str)
    return hashlib.sha256(s.encode()).hexdigest()


def par_key(W1, b1, W2, b2, outw):
    """profile.py l.143-151, verbatim (the exp-039 par serialization)."""
    return sha([[[f2s(x) for x in r] for r in W1], [f2s(x) for x in b1],
                [[f2s(x) for x in r] for r in W2], [f2s(x) for x in b2],
                [f2s(x) for x in outw]])


def canonical_line(a1, a2, c):
    """reps.py l.96-101, verbatim."""
    if a1 < 0 or (a1 == 0 and a2 < 0):
        return (-a1, -a2, -c)
    return (a1, a2, c)


def clip_interval(alpha, beta, lo, hi):
    """run_fg2.py l.124-134, verbatim."""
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
    """run_fg2.py l.137-160, verbatim."""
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
    """run_fg2.py l.173-180, verbatim."""
    a1, a2, c1 = l1
    b1, b2, c2 = l2
    det = a1 * b2 - a2 * b1
    if det == 0:
        return None
    return ((a2 * c2 - c1 * b2) / det,
            (c1 * b1 - a1 * c2) / det)


def flats_of(lines):
    """h019_triple_point_census.py l.46-70, VERBATIM (the frozen flat
    census): exact concurrence classes with k >= 3 lines, in-box
    (|x| <= 4)."""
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


# ---------------------------------------------------- fc1 (read-only) --

def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(mod)
    except SystemExit:
        pass
    return mod


fc1 = _load("fc1", os.path.join(E028, "run_fc1.py"))
reps = fc1.reps

# exp-038 NETS list verbatim (run_fg2.py l.83-85 / run_exp038 l.52-54)
COHORT_NETS = [2, 3, 5, 6, 15, 22, 23, 27, 30,
               7, 8, 9, 10, 11, 12, 14, 16, 17, 18, 19, 20, 21, 24,
               26, 29, 1, 4, 25]


# ---------------------------------------------------- universe helpers --

def universe_net(params_n):
    """rp.Net construction matching fc1.random_net's layer layout."""
    W1, b1, W2, b2, outw = params_n
    return reps.rp.Net([2, 2, 2, 1], [
        ([[F(W1[0][0]), F(W1[0][1])], [F(W1[1][0]), F(W1[1][1])]],
         [F(b1[0]), F(b1[1])]),
        ([[F(W2[0][0]), F(W2[0][1])], [F(W2[1][0]), F(W2[1][1])]],
         [F(b2[0]), F(b2[1])]),
        ([[F(outw[0]), F(outw[1])]], [F(0)]),
    ])


def sample_ids():
    """The FROZEN sample draw (report §5.3): first SAMPLE_N distinct
    1-based ids from lcg_stream(SAMPLE_SEED), in draw order."""
    g = lcg_stream(SAMPLE_SEED)
    ids = []
    seen = set()
    while len(ids) < SAMPLE_N:
        nid = next(g) % 10000 + 1
        if nid not in seen:
            seen.add(nid)
            ids.append(nid)
    return ids


# ------------------------------------------------- the per-net census --

def origin_lines(params_n):
    """Wall-origin line sets (report §4.4)."""
    W1, b1, W2, b2, outw = params_n
    L1 = set()
    for i in range(2):
        if (F(W1[i][0]), F(W1[i][1])) != (F(0), F(0)):
            L1.add(canonical_line(F(W1[i][0]), F(W1[i][1]), F(b1[i])))
    L2 = set()
    live = [j for j in range(2) if F(outw[j]) != 0]
    for s in _product((0, 1), repeat=2):
        fs = state_masked_forms(W1, b1, W2, b2, s)
        for j in live:
            (r0, r1, bb) = fs[j]
            if (r0, r1) != (F(0), F(0)):
                L2.add(canonical_line(r0, r1, bb))
    return L1, L2


def ground_census(net, params_n, oracle_seed=90210):
    """The per-net census: run_fg2.ground_truth's wall walk (verbatim
    core, provenance in the module docstring) + flat census + origins.
    Returns a serializable record; raises nothing except the
    reps.build assert (caught by the caller)."""
    t0 = time.perf_counter()
    rep = reps.build(net)
    build_s = time.perf_counter() - t0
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
        """run_fg2.py l.215-225, verbatim."""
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
                j = sides_jump(d, seg_point(s, t))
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
            # every subsegment unroutable: functional status unknown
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
        pos = {i: k for k, i in enumerate(idxs)}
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
    # all-wall concurrence k at the same points (descriptive)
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
        x = (F(next(g) % (8 * 4096), 4096) - 4,
             F(next(g) % (8 * 4096), 4096) - 4)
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
        "build_seconds": round(build_s, 3),
        "census_seconds": round(time.perf_counter() - t0, 3),
    }
    return rec


def census_net(net_id, params_n):
    """Full per-net record incl. stratum flags and build-failure catch."""
    W1, b1, W2, b2, outw = params_n
    det = detectors_l92(W1, b1, W2, b2, outw)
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
        rec["census"] = ground_census(net, params_n,
                                      oracle_seed=90210 + net_id)
    except AssertionError as e:
        rec["status"] = "build_fail"
        rec["build_fail"] = str(e)
    return rec


# ---------------------------------------------------- Clopper-Pearson --

def _log_choose(n, k):
    return math.lgamma(n + 1) - math.lgamma(k + 1) - math.lgamma(n - k + 1)


def _binom_cdf(k, n, p):
    """P(X <= k) for X ~ Bin(n, p), log-space."""
    if k < 0:
        return 0.0
    if k >= n:
        return 1.0
    total = 0.0
    for i in range(k + 1):
        total += math.exp(_log_choose(n, i)
                          + i * math.log(p) + (n - i) * math.log1p(-p))
    return min(1.0, total)


def clopper_pearson(k, n, alpha=0.05):
    """Exact two-sided CP bounds by bisection on the binomial tail
    (declared in report §5.5; float statistical summary only).

    Per §5.5: lower = Beta^-1(alpha/2; k, n-k+1), i.e. the root of
    P(X <= k-1 | Bin(n,p)) = 1 - alpha/2; upper = Beta^-1(1-alpha/2;
    k+1, n-k), i.e. the root of P(X <= k | Bin(n,p)) = alpha/2.
    (Bug fix 2026-11-21: the committed version had the two tail
    thresholds swapped, collapsing both bounds to the interval ends;
    caught by the k=n and k=0 sanity checks before any summary run.)"""
    if k == 0:
        lo = 0.0
    else:
        a, b = 1e-12, 1 - 1e-12
        for _ in range(200):
            m = (a + b) / 2
            if _binom_cdf(k - 1, n, m) > 1 - alpha / 2:
                a = m
            else:
                b = m
        lo = a
    if k == n:
        hi = 1.0
    else:
        a, b = 1e-12, 1 - 1e-12
        for _ in range(200):
            m = (a + b) / 2
            if _binom_cdf(k, n, m) > alpha / 2:
                a = m
            else:
                b = m
        hi = b
    return lo, hi


# ---------------------------------------------------------- summary ----

def _load_records():
    path = os.path.join(HERE, "census-records.jsonl")
    recs = []
    with open(path) as fh:
        for line in fh:
            line = line.strip()
            if line:
                recs.append(json.loads(line))
    return recs


def mode_summary():
    """Rate tables + CIs + enrichment + FAIL records + mechanical bar
    reading against the FROZEN bars (report §5.4)."""
    print("=== SUMMARY: universe base-rate census ===", flush=True)
    recs = _load_records()
    assert len(recs) == 10000, f"expected 10000 records, got {len(recs)}"
    assert [r["net"] for r in recs] == list(range(1, 10001)), \
        "record order/coverage broken"

    def c(rec):
        return rec.get("census")

    build_fail = [r for r in recs if r["status"] == "build_fail"]
    ok = [r for r in recs if r["status"] == "ok"]
    clean = [r for r in ok if not r["stratum"]["flagged"]]
    flagged = [r for r in ok if r["stratum"]["flagged"]]

    def complete(r):
        cc = c(r)
        oc = cc["oracle_check"]
        return (cc["n_anomalous_subseg"] == 0
                and cc["n_undetermined_walls"] == 0
                and not cc["origin_violations"]
                and oc["n_checked"] >= 8
                and oc["n_match"] == oc["n_checked"]
                and not cc["census_box_exceeds_certified"])

    def incomplete_reason(r):
        cc = c(r)
        oc = cc["oracle_check"]
        why = []
        if cc["n_anomalous_subseg"]:
            why.append(f"anom={cc['n_anomalous_subseg']}")
        if cc["n_undetermined_walls"]:
            why.append(f"undet={cc['n_undetermined_walls']}")
        if cc["origin_violations"]:
            why.append(f"origviol={cc['origin_violations']}")
        if oc["n_match"] != oc["n_checked"] or oc["n_checked"] < 8:
            why.append(f"oracle={oc['n_match']}/{oc['n_checked']}")
        if cc["census_box_exceeds_certified"]:
            why.append(f"M<censusbox (M={cc['certified_M']})")
        return ";".join(why)

    clean_incomplete = [r for r in clean if not complete(r)]
    clean_complete = [r for r in clean if complete(r)]
    flagged_incomplete = [r for r in flagged if not complete(r)]

    print(f"build_fail: {len(build_fail)} (expected: the lambda92 "
          f"140-skip class, all flagged) — flagged among them: "
          f"{sum(1 for r in build_fail if r['stratum']['flagged'])}",
          flush=True)
    print(f"built OK: {len(ok)}; clean: {len(clean)}; flagged: "
          f"{len(flagged)}", flush=True)
    print(f"clean census-complete: {len(clean_complete)}; "
          f"clean INCOMPLETE (FAIL records): {len(clean_incomplete)}",
          flush=True)

    # ---------------- PRIMARY: flat-rich rate on clean complete ------
    fr = [r for r in clean_complete if c(r)["flat_rich"]]
    n_clean = len(clean_complete)
    k_fr = len(fr)
    p_hat = k_fr / n_clean
    lo, hi = clopper_pearson(k_fr, n_clean)
    print(f"\nPRIMARY flat-rich rate (clean census-complete): "
          f"{k_fr}/{n_clean} = {p_hat:.6f} "
          f"[CP95 {lo:.6f}, {hi:.6f}]", flush=True)
    print(f"  NOTE: full-universe census => the rate is a POPULATION "
          f"value; the CP interval is vacuous-conservative context.",
          flush=True)
    def bar_strength(lo, hi, thr):
        """FROZEN §5.4 boundary rule: a fired bar whose 95% CI crosses
        the threshold is recorded 'fires (weak, CI-crossing)'; a bar
        whose point estimate does not reach the threshold does not
        fire, whatever the CI."""
        return (" (weak, CI-crossing)" if lo < thr < hi
                else " (strong)")

    if p_hat <= 0.60:
        v_flat = "BAR-SURPRISING fires (p <= 0.60)" + bar_strength(lo, hi, 0.60)
    elif p_hat >= 0.95:
        v_flat = "BAR-UNIVERSAL fires (p >= 0.95)" + bar_strength(lo, hi, 0.95)
    else:
        v_flat = ("INTERMEDIATE band (0.60 < p < 0.95): report with "
                  "CI + enrichment; calibrate at adjudication")

    # ---------------- cross-axis rate --------------------------------
    tot_flats = 0
    tot_cross = 0
    single_axis = []
    k_hist = {}
    flat_pts_per_net = []
    for r in clean_complete:
        cc = c(r)
        flat_pts_per_net.append(cc["n_flats_func"])
        for f in cc["flats_func"]:
            tot_flats += 1
            tot_cross += 1 if f["cross_axis"] else 0
            k_hist[f["k"]] = k_hist.get(f["k"], 0) + 1
            if not f["cross_axis"]:
                single_axis.append(
                    {"net": r["net"], "xy": f["xy"], "k": f["k"],
                     "origins": f["origins"], "axes": f["axes"]})
    q_hat = (tot_cross / tot_flats) if tot_flats else float("nan")
    lo_q, hi_q = clopper_pearson(tot_cross, tot_flats)
    print(f"CROSS-AXIS rate (in-box functional-wall flats, clean "
          f"complete): {tot_cross}/{tot_flats} = {q_hat:.6f} "
          f"[CP95 {lo_q:.6f}, {hi_q:.6f}]", flush=True)
    print(f"  k-histogram of flats: {dict(sorted(k_hist.items()))}",
          flush=True)
    if tot_flats == 0:
        v_cross = "NO FLATS in the clean universe stratum (degenerate)"
    elif q_hat <= 0.60:
        v_cross = ("BAR-X-SURPRISING fires (q <= 0.60)"
                   + bar_strength(lo_q, hi_q, 0.60))
    elif q_hat >= 0.95:
        v_cross = ("BAR-X-UNIVERSAL fires (q >= 0.95)"
                   + bar_strength(lo_q, hi_q, 0.95))
    else:
        v_cross = ("INTERMEDIATE band: report with CI + enrichment")
    n_fr_nets = sum(1 for x in flat_pts_per_net if x > 0)
    mean_flats = (sum(flat_pts_per_net) / n_fr_nets) if n_fr_nets else 0

    # ---------------- PM converse ------------------------------------
    pm = [r for r in clean_complete if c(r)["piece_merge_net"]]
    pm_fr = [r for r in pm if c(r)["flat_rich"]]
    pm_counter = [r["net"] for r in pm if not c(r)["flat_rich"]]
    print(f"PM-CONVERSE: piece-merge nets (clean complete): {len(pm)}; "
          f"flat-rich among them: {len(pm_fr)}; COUNTEREXAMPLES: "
          f"{len(pm_counter)}"
          + (f" -> {pm_counter[:20]}" if pm_counter else ""), flush=True)

    # ---------------- secondary raw / flagged -------------------------
    raw_fr = [r for r in ok if c(r)["flat_rich"]]
    print(f"RAW rate (all built nets): {len(raw_fr)}/{len(ok)} = "
          f"{len(raw_fr)/len(ok):.6f} (censored by {len(build_fail)} "
          f"build-fails)", flush=True)
    fl_fr = [r for r in flagged if c(r)["flat_rich"]]
    fl_complete = [r for r in flagged if complete(r)]
    print(f"FLAGGED stratum (caveat: wall sets possibly incomplete): "
          f"flat-rich {len(fl_fr)}/{len(flagged)} built "
          f"({len(fl_complete)} census-complete of them)", flush=True)

    # ---------------- walls / structure context -----------------------
    wall_counts = [c(r)["n_walls"] for r in clean_complete]
    func_counts = [c(r)["n_functional"] for r in clean_complete]
    zero_wall = sum(1 for r in clean_complete if c(r)["n_walls"] == 0)
    no_func = sum(1 for r in clean_complete if c(r)["n_functional"] == 0)
    print(f"walls/net (clean complete): mean "
          f"{sum(wall_counts)/len(wall_counts):.3f}, max "
          f"{max(wall_counts)}; 0-wall nets: {zero_wall}; "
          f"no-functional-wall nets: {no_func}", flush=True)
    print(f"cohort comparison: biased-cohort walls/net mean 154/28 = "
          f"{154/28:.3f}; cohort flats/flat-rich-net mean 48/28 = "
          f"{48/28:.3f} vs universe {mean_flats:.3f}", flush=True)

    # ---------------- enrichment -------------------------------------
    enr_flat = (1.0 / p_hat) if p_hat > 0 else float("inf")
    enr_cross = (1.0 / q_hat) if q_hat > 0 else float("nan")
    print(f"\nENRICHMENT vs cohort: flat-rich 28/28 vs p={p_hat:.4f} "
          f"-> factor {enr_flat:.2f}x; cross-axis 48/48 vs "
          f"q={q_hat:.4f} -> factor {enr_cross:.2f}x", flush=True)

    # ---------------- consistency: the frozen 500-id sample -----------
    ids5 = set(sample_ids())
    samp = [r for r in clean_complete if r["net"] in ids5]
    samp_fr = [r for r in samp if c(r)["flat_rich"]]
    if samp:
        print(f"CONSISTENCY: the frozen 500-id sample inside the full "
              f"census: flat-rich {len(samp_fr)}/{len(samp)} = "
              f"{len(samp_fr)/len(samp):.4f} (clean-complete slice)",
              flush=True)

    # ---------------- FAIL records ------------------------------------
    fails = {
        "build_fail_ids": [r["net"] for r in build_fail],
        "clean_incomplete": [
            {"net": r["net"], "reason": incomplete_reason(r)}
            for r in clean_incomplete],
        "clean_build_fail_ids": [r["net"] for r in build_fail
                                 if not r["stratum"]["flagged"]],
        "origin_violations_any": [
            {"net": r["net"], "walls": c(r)["origin_violations"]}
            for r in ok if c(r)["origin_violations"]],
        "flagged_incomplete_ids": [r["net"] for r in flagged_incomplete],
        "single_axis_flats": single_axis,
        "pm_converse_counterexamples": pm_counter,
    }
    print(f"\nFAIL RECORDS: clean build-fails "
          f"{len(fails['clean_build_fail_ids'])}; clean "
          f"census-incomplete {len(fails['clean_incomplete'])}; "
          f"origin violations anywhere "
          f"{len(fails['origin_violations_any'])}; single-axis flats "
          f"{len(single_axis)}; PM-converse counterexamples "
          f"{len(pm_counter)}", flush=True)

    print(f"\n=== BAR READINGS (FROZEN §5.4, mechanical) ===\n"
          f"FLAT-RICH:  {v_flat}\n"
          f"CROSS-AXIS: {v_cross}\n"
          f"PM-CONVERSE: "
          + ("100% holds (converse extends to the universe)"
               if pm and not pm_counter else
               ("COUNTEREXAMPLES EXIST — flat-localized piece-merge "
                "FALSIFIED at universe level" if pm_counter else
                "no piece-merge nets in stratum (degenerate)")),
          flush=True)

    summary = {
        "counts": {
            "universe": 10000, "build_fail": len(build_fail),
            "built_ok": len(ok), "clean": len(clean),
            "flagged": len(flagged),
            "clean_census_complete": n_clean,
            "clean_incomplete": len(clean_incomplete)},
        "primary_flat_rich": {
            "k": k_fr, "n": n_clean, "rate": p_hat,
            "cp95": [lo, hi], "bar": v_flat},
        "cross_axis": {
            "cross": tot_cross, "total": tot_flats, "rate": q_hat,
            "cp95": [lo_q, hi_q], "k_hist": k_hist,
            "bar": v_cross},
        "pm_converse": {
            "pm_nets": len(pm), "flat_rich": len(pm_fr),
            "counterexamples": pm_counter},
        "raw": {"flat_rich": len(raw_fr), "built": len(ok)},
        "flagged_stratum": {
            "flat_rich": len(fl_fr), "built": len(flagged),
            "complete": len(fl_complete)},
        "walls_context": {
            "mean_walls": sum(wall_counts) / len(wall_counts),
            "max_walls": max(wall_counts),
            "zero_wall_nets": zero_wall,
            "no_func_wall_nets": no_func,
            "mean_flats_per_flat_rich_net": mean_flats},
        "enrichment": {"flat_rich_factor": enr_flat,
                       "cross_axis_factor": enr_cross},
        "fails": fails,
    }
    with open(os.path.join(HERE, "summary.json"), "w") as fh:
        json.dump(summary, fh, indent=1)
    print("wrote summary.json", flush=True)


def mode_validate_cohort():
    """Anchor A2 (+A3 spot): the reconstructed census on the frozen
    28-net cohort must reproduce the frozen census results."""
    print("=== A2: reconstructed census on the frozen cohort (28 nets) ===",
          flush=True)
    n_flatrich = 0
    n_pm = 0
    total_flats = 0
    total_cross = 0
    net1_flats = None
    net11 = None
    ok = True
    for k in COHORT_NETS:
        net, pars = fc1.random_net(k)
        W1 = [[F(1), F(0)], [F(0), F(1)]]
        pn = (W1,
              [F(pars["b1"][0]), F(pars["b1"][1])],
              [[F(pars["W2"][0][0]), F(pars["W2"][0][1])],
               [F(pars["W2"][1][0]), F(pars["W2"][1][1])]],
              [F(pars["b2"][0]), F(pars["b2"][1])],
              [F(pars["outw"][0]), F(pars["outw"][1])])
        det = detectors_l92(*pn)
        assert not (bool(det["rb2"]) or det["lvl1"] is not None), \
            f"cohort net {k} unexpectedly flagged!"
        rec = ground_census(net, pn, oracle_seed=90210 + k)
        fl = rec["flats_func"]
        klist = sorted((f["k"] for f in fl), reverse=True)
        cross = sum(1 for f in fl if f["cross_axis"])
        n_flatrich += 1 if rec["flat_rich"] else 0
        n_pm += 1 if rec["piece_merge_net"] else 0
        total_flats += len(fl)
        total_cross += cross
        ks_ok = all(f["k"] == 3 for f in fl)
        # functional flats must equal all-wall flats per net (frozen datum)
        fl_all_pts = {(f["xy"][0], f["xy"][1]) for f in fl} if fl else set()
        print(f"net {k:2d}: walls={rec['n_walls']} "
              f"func={rec['n_functional']} pm={rec['piece_merge_walls']} "
              f"flats_func={len(fl)} k={klist} cross={cross}/{len(fl)} "
              f"flats_all={rec['n_flats_all']} "
              f"M={rec['certified_M']} "
              f"anom={rec['n_anomalous_subseg']} "
              f"origviol={len(rec['origin_violations'])} "
              f"oracle={rec['oracle_check']['n_match']}/"
              f"{rec['oracle_check']['n_checked']}", flush=True)
        if k == 1:
            net1_flats = [f["xy"] for f in fl]
        if k == 11:
            net11 = (rec["n_walls"], len(fl), klist)
        if not ks_ok or rec["n_flats_all"] != len(fl) \
                or rec["origin_violations"] or rec["n_anomalous_subseg"] \
                or cross != len(fl) \
                or rec["oracle_check"]["n_match"] \
                != rec["oracle_check"]["n_checked"]:
            ok = False
            print(f"  !! ANCHOR MISMATCH net {k}", flush=True)
    print(f"\ncohort summary: flat-rich {n_flatrich}/28 "
          f"(frozen census: 28/28); piece-merge {n_pm}/28 "
          f"(exp-041: 28/28); in-box functional flats {total_flats} "
          f"(frozen: 48); cross-axis {total_cross}/{total_flats} "
          f"(frozen: 48/48); net1 flats {net1_flats}; "
          f"net11 (walls, flats, k) {net11}", flush=True)
    print("A2 " + ("PASS" if (ok and n_flatrich == 28 and n_pm == 28
                              and total_flats == 48
                              and total_cross == 48) else "FAIL"),
          flush=True)


def mode_scan_params():
    """Anchors A3/A4: stratum scan over all 10,000 universe nets."""
    print("=== A3/A4: parameter-level stratum scan (10,000 nets) ===",
          flush=True)
    t0 = time.time()
    params = build_params()
    keys = json.load(open(KEYS))
    skip_ids = {e["n"] for e in keys if e["func"] is None}
    n_rb = n_p2a = n_p2b = 0
    flagged = set()
    par_mismatch = 0
    spot = set([1, 113, 175, 2193]) | set(list(skip_ids)[:40])
    spot_checked = 0
    for n in range(1, 10001):
        pn = params[n - 1]
        det = detectors_l92(*pn)
        fl = bool(det["rb2"]) or det["lvl1"] is not None
        if det["rb2"]:
            n_rb += 1
        if det["lvl1"] == "P2b-zero-row":
            n_p2b += 1
        elif det["lvl1"] is not None:
            n_p2a += 1
        if fl:
            flagged.add(n)
        if n in spot:
            spot_checked += 1
            if par_key(*pn) != keys[n - 1]["par"]:
                par_mismatch += 1
    skips_flagged = len(skip_ids - flagged)
    print(f"regime-B candidate nets: {n_rb} (lambda92 recorded 828)",
          flush=True)
    print(f"P2a nets: {n_p2a} (recorded 203); P2b nets: {n_p2b} "
          f"(recorded 172)", flush=True)
    print(f"flagged total: {len(flagged)}; clean: {10000 - len(flagged)}",
          flush=True)
    print(f"frozen 140 skip ids: {len(skip_ids)}; of them NOT flagged by "
          f"my detectors: {skips_flagged} (A3 requires 0)", flush=True)
    print(f"par_key spot-checks: {spot_checked} nets, mismatches: "
          f"{par_mismatch} (A3 requires 0)", flush=True)
    print(f"scan wall-clock: {time.time() - t0:.1f}s", flush=True)
    out = {"n_regimeB": n_rb, "n_p2a": n_p2a, "n_p2b": n_p2b,
           "n_flagged": len(flagged), "n_clean": 10000 - len(flagged),
           "flagged_ids": sorted(flagged),
           "skip_ids": sorted(skip_ids),
           "skips_not_flagged": sorted(skip_ids - flagged),
           "par_spot_checked": spot_checked,
           "par_mismatches": par_mismatch}
    with open(os.path.join(HERE, "scan-params.json"), "w") as fh:
        json.dump(out, fh, indent=1)
    print("wrote scan-params.json", flush=True)


def _run_nets(ids, params, write_records, label):
    t0 = time.time()
    times = []
    for nid in ids:
        t1 = time.perf_counter()
        rec = census_net(nid, params[nid - 1])
        dt = time.perf_counter() - t1
        times.append(dt)
        if write_records:
            with open(os.path.join(HERE, "records",
                                   f"net{nid:05d}.json"), "w") as fh:
                json.dump(rec, fh, indent=1)
        c = rec.get("census")
        if c is None:
            print(f"[{label}] net {nid}: BUILD FAIL "
                  f"({rec.get('build_fail', '')[:60]}) "
                  f"flagged={rec['stratum']['flagged']} "
                  f"{dt:.2f}s", flush=True)
        else:
            print(f"[{label}] net {nid}: flagged="
                  f"{rec['stratum']['flagged']} walls={c['n_walls']} "
                  f"func={c['n_functional']} flats={c['n_flats_func']} "
                  f"flat_rich={c['flat_rich']} M={c['certified_M']} "
                  f"anom={c['n_anomalous_subseg']} "
                  f"{dt:.2f}s", flush=True)
    mean = sum(times) / len(times)
    mx = max(times)
    print(f"[{label}] nets={len(ids)} mean={mean:.3f}s max={mx:.3f}s "
          f"total={time.time() - t0:.1f}s", flush=True)
    print(f"[{label}] projected full universe (mean x 10000): "
          f"{mean * 10000 / 60:.1f} min; projected 500-net run: "
          f"{mean * 500 / 60:.1f} min (worst-case {mx * 500 / 60:.1f} min)",
          flush=True)
    return times


def mode_pilot():
    print("=== A5: timing pilot (first 10 distinct sample ids) ===",
          flush=True)
    ids = sample_ids()
    params = build_params()
    pilot_ids = ids[:PILOT_N]
    print(f"pilot ids (draw order): {pilot_ids}", flush=True)
    print(f"full 500-id sample: min={min(ids)} max={max(ids)} "
          f"distinct={len(set(ids))}", flush=True)
    os.makedirs(os.path.join(HERE, "records"), exist_ok=True)
    _run_nets(pilot_ids, params, True, "pilot")


def mode_run():
    print("=== MAIN RUN: 500-net frozen sample census ===", flush=True)
    ids = sorted(sample_ids())
    params = build_params()
    os.makedirs(os.path.join(HERE, "records"), exist_ok=True)
    _run_nets(ids, params, True, "run")


def mode_run_full():
    """Full-universe branch selected by the FROZEN pilot decision tree
    (report §5.3 rule 1: pilot-projected full-universe time 14.9 min
    <= 20 min cap; recorded in pilot-output.txt).  All 10,000 nets in
    id order; one JSON record per net, appended to
    census-records.jsonl (resumable: restart skips the lines already
    written)."""
    print("=== MAIN RUN: FULL UNIVERSE census (10,000 nets) ===", flush=True)
    params = build_params()
    out_path = os.path.join(HERE, "census-records.jsonl")
    done = 0
    if os.path.exists(out_path):
        with open(out_path) as fh:
            done = sum(1 for _ in fh)
        print(f"resuming: {done} records already present", flush=True)
    t0 = time.time()
    t_mark = t0
    with open(out_path, "a") as out:
        for nid in range(done + 1, 10001):
            rec = census_net(nid, params[nid - 1])
            out.write(json.dumps(rec, sort_keys=True) + "\n")
            out.flush()
            if nid % 100 == 0 or nid == 10000:
                t_now = time.time()
                print(f"[full] {nid}/10000 records "
                      f"({t_now - t_mark:.1f}s last block, "
                      f"{t_now - t0:.1f}s this session)", flush=True)
                t_mark = t_now
    print(f"[full] done: 10000 records in {time.time() - t0:.1f}s "
          f"(this session)", flush=True)


def main():
    modes = [a for a in sys.argv[1:] if a.startswith("--")]
    if "--validate-cohort" in modes:
        mode_validate_cohort()
    if "--scan-params" in modes:
        mode_scan_params()
    if "--pilot" in modes:
        mode_pilot()
    if "--run" in modes:
        mode_run()
    if "--run-full" in modes:
        mode_run_full()
    if "--summary" in modes:
        mode_summary()


if __name__ == "__main__":
    main()
