"""exp-041 — FG-P2: passive jump-vector identification of the wall
skeleton (H003 legs P1 + P2; the statistical-identifiability family's
first probe).

REGISTERED 2026-11-20 — NOT LAUNCHED.  Queue-bound behind the frozen
post-queue order (λ77 → FG-P1b → λ78 → λ79) per the user CPU policy;
knowledge/frontiers/FG/PREREGISTRATION-FG-P2.md is the binding spec.

Import idiom: fc1/reps VERBATIM read-only (the exp-037/038 idiom);
all arithmetic exact Fractions; LCG pinned (fc1's generator
verbatim); no random module; single process; nice 19; serial queue
only.

INTERPRETATION NOTES — recorded at writing time, BEFORE any launch.
All are deterministic choices inside the frozen spec's ambiguity
margins; each is checkable post hoc from the stored raw data.
  (i)   "net index" in the seed formula = the 1-based position in
        the frozen NETS list.
  (ii)  Per-ε stream derivation (the prereg pins one seed per
        (net, ε) but gives no ε-derivation rule):
        seed(net, ε) = 20261120*1000 + net_index + 7919*eps_index,
        eps_index in {0,1,2} for ε ∈ {1/4, 1/8, 1/16} (prereg order).
  (iii) Detection: within an exact direction class, votes are
        grouped greedily by sorted perpendicular projection with
        span ≤ ε (normalized; compared exactly via squares against
        (n0²+n1²)·ε²); a group of ≥2 votes is a detected line; the
        offset strip = the intersection of the per-vote ±ε
        projection intervals.  The full vote/strip data is stored
        per detected line so the prereg's "within ε/2" parenthetical
        can be adjudicated post hoc without a rerun.
  (iv)  Oracle-unroutable pairs (pattern absent from the table;
        possible only outside the certified box) are counted as
        oracle_fails and redrawn — the analog of the frozen on-wall
        RESAMPLE rule; reported per net.  They do NOT count toward N.
  (v)   P1 sampling density: 5 interior points per open subsegment
        (parameter fractions k/6, k = 1..5).
  (vi)  First-detection index = the smallest ladder rung N at which
        the wall is matched (the accepted-pair index of each vote
        is also stored; the coupon fit uses the RUNG estimator).
  (vii) Spurious-line attribution is best-effort and recorded as
        such: single/2-sum jump matching against ON-BOX wall jumps;
        off-box wall lines whose perpendicular offset falls within
        the strip window (widened by 2s) are FLAGGED
        (off_box_line_in_window) but not jump-matched (their off-box
        extent is out of the measured object).
  (viii) The coupon-shape constant fit (P2-recall) is descriptive
        statistics computed in FLOAT from the exact records; the
        estimator is recorded with the output: for a wall first
        matched at rung N_i with previous rung N_p, the
        interval-censored MLE of the detection rate is
        λ̂ = ln(N_i/N_p)/(N_i − N_p) and c_i = 64·λ̂/(ε·ℓ_i).
        Walls first matched at the FIRST rung have unbounded MLE
        (bucket "fast"); unmatched walls are censored at max N.
"""
import importlib.util
import json
import os
import sys
import time
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
EXP = os.path.dirname(HERE)
E028 = os.path.join(EXP, "exp-028-hinge-expansions")

SMOKE = "--smoke" in sys.argv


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

# ---- frozen cohort (exp-038 NETS list verbatim) ------------------------
NETS = [2, 3, 5, 6, 15, 22, 23, 27, 30,
        7, 8, 9, 10, 11, 12, 14, 16, 17, 18, 19, 20, 21, 24, 26, 29,
        1, 4, 25]
BOXLO, BOXHI = F(-4), F(4)
EPS_LIST = [(0, F(1, 4)), (1, F(1, 8)), (2, F(1, 16))]   # prereg order
LADDER = [50, 100, 200, 400, 800, 1600, 3200, 6400]
MAXN = LADDER[-1]
SEEDBASE = 20261120 * 1000


def lcg_stream(seed):
    """fc1's pinned generator, verbatim."""
    x = seed
    while True:
        x = (1664525 * x + 1013904223) % (2 ** 32)
        yield x


def fr(x):
    return str(x)


# ----------------------------------------------------- geometry helpers --

def prim_dir(v0, v1):
    """Canonical primitive integer direction ±(v0,v1)
    (first-nonzero-positive), exact."""
    from math import gcd
    d0, d1 = v0.denominator, v1.denominator
    L = d0 * d1 // gcd(d0, d1)
    n0 = int(v0 * L)
    n1 = int(v1 * L)
    g = gcd(abs(n0), abs(n1))
    if g:
        n0 //= g
        n1 //= g
    if n0 < 0 or (n0 == 0 and n1 < 0):
        n0, n1 = -n0, -n1
    return (n0, n1)


def clip_interval(alpha, beta, lo, hi):
    """t-range where lo <= alpha*t + beta <= hi (alpha rational)."""
    if alpha == 0:
        if lo <= beta <= hi:
            return (None, None)          # unbounded
        return ("empty",)
    l1 = (lo - beta) / alpha
    h1 = (hi - beta) / alpha
    if alpha < 0:
        l1, h1 = h1, l1
    return (l1, h1)


def seg_of_line(line, lo=BOXLO, hi=BOXHI):
    """Box-clipped segment of line (a1,a2,c): dict with axis
    (0: x=t, 1: y=t), alpha, beta, tlo, thi, len2; None if empty."""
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
    a1, a2, c1 = l1
    b1, b2, c2 = l2
    det = a1 * b2 - a2 * b1
    if det == 0:
        return None
    return ((a2 * c2 - c1 * b2) / det,
            (c1 * b1 - a1 * c2) / det)


def wall_offset(line, n):
    """Perpendicular offset t = n·x for a point x on the line
    (n = canonical primitive direction of the normal)."""
    a1, a2, c = line
    if a1 != 0:
        return n[0] * (-c / a1)
    return n[1] * (-c / a2)


# ------------------------------------------------------- ground truth ----

def ground_truth(net):
    """Per net, exact: on-box wall list with functional flags,
    subsegment structure, on-box lengths, corner count, P1 reference
    table.  Returns (serializable_dict, numeric_helper)."""
    rep = reps.build(net)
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
        """Two-sided gradient jump g(bit=1) − g(bit=0) at point p on
        wall d (p off all other wall lines).  None if either side is
        unroutable."""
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
    corners = set()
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
                corners.add(p)

    wallrec = []
    numeric = []        # per ON-BOX wall: match/attribution helper
    p1_all_ok = True
    p1_strict_ok = True     # the prereg's strict P1 bar (see below)
    for d in range(W):
        line = walls[d]
        rec = {"line": [fr(line[0]), fr(line[1]), fr(line[2])],
               "on_box": segs[d] is not None, "off_box": segs[d] is None}
        if segs[d] is None:
            rec.update({"len2": None, "n_subseg": 0,
                        "functional": None, "degenerate": False,
                        "p1_strict_ok": True})
            wallrec.append(rec)
            continue
        s = segs[d]
        ts = sorted(set([s["tlo"], s["thi"]]) | cuts[d])
        subs = [(ts[i], ts[i + 1])
                for i in range(len(ts) - 1) if ts[i + 1] > ts[i]]
        functional = False
        subrec = []
        jumps_all = []
        n_zero_sub = 0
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
                subrec.append({"u": fr(u), "v": fr(v),
                               "anomaly": "unroutable-side"})
                p1_all_ok = False
                continue
            a1, a2, c = line
            perp_ok = all(j[0] * a2 - j[1] * a1 == 0 for j in pjs)
            if not perp_ok:
                p1_all_ok = False
            nz = any(j != (F(0), F(0)) for j in pjs)
            if nz:
                functional = True
            else:
                n_zero_sub += 1
            jumps_all.extend(pjs)
            subrec.append({
                "u": fr(u), "v": fr(v),
                "jumps": [[fr(j[0]), fr(j[1])] for j in pjs],
                "any_nonzero": nz, "perp_ok": perp_ok})
        # Strict P1 bookkeeping (the prereg's own FLAW path): the bar
        # says every sampled point of a functional wall has nonzero
        # perpendicular jump and every sampled point of a dead wall
        # has zero jump.  Zero-jump subsegments on a functional wall
        # (piece merging along part of the line) fire this honestly.
        strict = True
        if functional and n_zero_sub > 0:
            strict = False
        if not functional:
            for sub in subrec:
                if "jumps" in sub and any(
                        j != ["0", "0"] for j in sub["jumps"]):
                    strict = False
        if not all(sub.get("perp_ok", True) for sub in subrec):
            strict = False
        if not strict:
            p1_strict_ok = False
        rec.update({
            "len2": fr(s["len2"]), "n_subseg": len(subs),
            "n_zero_jump_subseg": n_zero_sub,
            "subsegments": subrec, "functional": functional,
            "dead_on_box": not functional,
            "degenerate": len(subs) == 0,
            "axis": s["axis"], "tlo": fr(s["tlo"]), "thi": fr(s["thi"]),
            "alpha": fr(s["alpha"]), "beta": fr(s["beta"]),
            "p1_strict_ok": strict})
        wallrec.append(rec)
        numeric.append({
            "idx": d,
            "line": line,
            "pdir": prim_dir(line[0], line[1]),
            "t": wall_offset(line, prim_dir(line[0], line[1])),
            "functional": functional,
            "len2": s["len2"],
            "jumps": sorted(set(jumps_all))})

    out = {
        "n_walls": W, "n_onbox": len(onbox),
        "n_functional": sum(1 for r in wallrec
                            if r["on_box"] and r["functional"]),
        "n_dead_on_box": sum(1 for r in wallrec
                             if r["on_box"] and not r["functional"]),
        "n_off_box": sum(1 for r in wallrec if r["off_box"]),
        "n_corners": len(corners),
        "p1_all_samples_ok": p1_all_ok,
        "p1_strict_ok": p1_strict_ok,
        "walls": wallrec}
    num = {"walls": walls, "table": table, "terms": terms,
           "numeric": numeric, "W": W,
           "offbox_lines": [walls[d] for d in range(W)
                            if segs[d] is None]}
    return out, num


def oracle_crosscheck(net, num, net_index):
    """End-to-end oracle validation on deterministic off-wall grid
    points: routed affine value t0·x + t1·y + tb == reps.net_eval,
    exactly.  Returns (n_checked, n_match)."""
    walls = num["walls"]
    table = num["table"]
    terms = num["terms"]
    g = lcg_stream(90210 + net_index)
    checked = match = 0
    tries = 0
    while checked < 25 and tries < 400:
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
        (t0, t1), tb = terms[table[pi]]
        val = t0 * x[0] + t1 * x[1] + tb
        netval = reps.net_eval(net, x)
        checked += 1
        if val == netval:
            match += 1
    return checked, match


# ------------------------------------------------------- probe phase -----

def gradient_at(num, x):
    """(t0,t1) of the cell containing x; "onwall" if on any wall
    line; None if unroutable (interpretation note iv)."""
    walls = num["walls"]
    pi = 0
    for (a1, a2, c) in walls:
        v = a1 * x[0] + a2 * x[1] + c
        pi = (pi << 1) | (1 if v >= 0 else 0)
        if v == 0:
            return "onwall"
    table = num["table"]
    if pi not in table:
        return None
    return num["terms"][table[pi]][0]


def strip_match_ids(num, n, dmin, dmax, eps):
    """On-box functional walls with primitive dir n whose offset
    lies inside the strip [dmax − s, dmin + s], s = eps·|n| — exact
    via squared comparisons (no irrational sqrt in comparisons)."""
    s2 = (n[0] * n[0] + n[1] * n[1]) * eps * eps
    out = []
    for w in num["numeric"]:
        if not w["functional"] or w["pdir"] != n:
            continue
        t = w["t"]
        lo_ok = (t >= dmax) or (dmax - t) * (dmax - t) <= s2
        hi_ok = (t <= dmin) or (t - dmin) * (t - dmin) <= s2
        if lo_ok and hi_ok:
            out.append(w["idx"])
    return out


def attribute_spurious(num, n, votes, eps):
    """Best-effort causal attribution of a spurious detected line
    (interpretation note vii).  votes = [(vidx, d, mid, j, pq)]."""
    s2 = (n[0] * n[0] + n[1] * n[1]) * eps * eps
    dmin = min(v[1] for v in votes)
    dmax = max(v[1] for v in votes)
    same_dir = [w for w in num["numeric"] if w["pdir"] == n]
    tally = {"single_votes": 0, "double_crossing_votes": 0,
             "unexplained_votes": 0,
             "single_walls_hit": set()}
    off_box_flag = False
    for line in num["offbox_lines"]:
        if prim_dir(line[0], line[1]) != n:
            continue
        t = wall_offset(line, n)
        if (t - dmax) * (t - dmax) <= 9 * s2 or \
           (t - dmin) * (t - dmin) <= 9 * s2 or (dmin <= t <= dmax):
            off_box_flag = True
    for (vidx, d, mid, j, pq) in votes:
        cands = [w for w in same_dir
                 if (w["t"] - d) * (w["t"] - d) <= s2]
        if not cands:
            tally["unexplained_votes"] += 1
            continue
        singles = []
        for w in cands:
            for jw in w["jumps"]:
                if j == jw or j == (-jw[0], -jw[1]):
                    singles.append(w["idx"])
                    break
        if singles:
            tally["single_votes"] += 1
            tally["single_walls_hit"].update(singles)
            continue
        hit2 = False
        for i, u in enumerate(cands):
            for v in cands[i + 1:]:
                for ju in u["jumps"]:
                    for jv in v["jumps"]:
                        s_ = (ju[0] + jv[0], ju[1] + jv[1])
                        if j == s_ or j == (-s_[0], -s_[1]):
                            hit2 = True
        if hit2:
            tally["double_crossing_votes"] += 1
        else:
            tally["unexplained_votes"] += 1
    if len(tally["single_walls_hit"]) >= 2:
        label = "parallel_merge"
    elif tally["double_crossing_votes"] > 0:
        label = "double_crossing"
    elif tally["single_walls_hit"]:
        label = "single_unmatched"
    elif off_box_flag:
        label = "off_box_line_suspected"
    else:
        label = "other"
    return {"label": label,
            "single_votes": tally["single_votes"],
            "double_crossing_votes": tally["double_crossing_votes"],
            "unexplained_votes": tally["unexplained_votes"],
            "single_walls_hit": sorted(tally["single_walls_hit"]),
            "off_box_line_in_window": off_box_flag}


def cluster_and_match(num, votes, eps):
    """One clustering+matching pass over all votes so far.
    votes = [(vidx, ndir, dproj, mid, jvec, pq)].  Returns a record
    with per-rung recall/precision bookkeeping and the detected
    lines (with matched walls and per-line vote data)."""
    bydir = {}
    for v in votes:
        bydir.setdefault(v[1], []).append(v)
    detected = []
    for n in sorted(bydir):
        vs = sorted(bydir[n], key=lambda r: r[2])
        s2 = (n[0] * n[0] + n[1] * n[1]) * eps * eps
        clusters = []
        cur = [vs[0]]
        for r in vs[1:]:
            if (r[2] - cur[0][2]) * (r[2] - cur[0][2]) <= s2:
                cur.append(r)
            else:
                clusters.append(cur)
                cur = [r]
        clusters.append(cur)
        for cl in clusters:
            if len(cl) < 2:
                continue
            dmin = min(r[2] for r in cl)
            dmax = max(r[2] for r in cl)
            matched = strip_match_ids(num, n, dmin, dmax, eps)
            detected.append({
                "dir": [n[0], n[1]],
                "dmin": fr(dmin), "dmax": fr(dmax),
                "min_vote_idx": min(r[0] for r in cl),
                "votes": [[r[0], fr(r[2])] for r in cl],
                "matched_walls": matched})
    func_ids = [w["idx"] for w in num["numeric"] if w["functional"]]
    len2 = {w["idx"]: w["len2"] for w in num["numeric"]}
    matched_walls = sorted({w for d in detected for w in d["matched_walls"]})
    ge_half = [w for w in func_ids if len2[w] >= F(1, 4)]
    return {
        "n_detected": len(detected),
        "n_matched_lines": sum(1 for d in detected if d["matched_walls"]),
        "precision": (F(sum(1 for d in detected if d["matched_walls"]),
                        len(detected)) if detected else None),
        "matched_functional_walls": matched_walls,
        "recall_all": (F(len(matched_walls), len(func_ids))
                       if func_ids else None),
        "recall_ge_half": (F(len([w for w in matched_walls
                                  if len2[w] >= F(1, 4)]),
                             len(ge_half)) if ge_half else None),
        "short_walls_reported": sorted(
            [w for w in func_ids if len2[w] < F(1, 4)]),
        "detected": detected}


def coupon_fit(num, per_wall_first_rung, eps, ladder):
    """Descriptive float fit of the coupon shape (interpretation
    note viii).  per_wall_first_rung = {wall_idx: rung N}."""
    import math
    rows, fast, censored = [], [], []
    for w in num["numeric"]:
        if not w["functional"]:
            continue
        ell = math.sqrt(float(w["len2"]))
        if w["idx"] in per_wall_first_rung:
            Ni = per_wall_first_rung[w["idx"]]
            pos = ladder.index(Ni)
            if pos == 0:
                fast.append({"wall": w["idx"], "ell": ell})
                continue
            Np = ladder[pos - 1]
            lam = math.log(Ni / Np) / (Ni - Np)
            rows.append({"wall": w["idx"], "first_rung": Ni,
                         "ell": ell, "c": 64.0 * lam / (float(eps) * ell)})
        else:
            censored.append({"wall": w["idx"], "ell": ell})
    cs = sorted(r["c"] for r in rows)
    return {"walls": rows, "fast_bucket": fast, "censored": censored,
            "c_median": cs[len(cs) // 2] if cs else None,
            "c_iqr": [cs[len(cs) // 4], cs[(3 * len(cs)) // 4]]
            if cs else None,
            "estimator": "lambda_hat=ln(N_i/N_p)/(N_i-N_p); "
                         "c=64*lambda/(eps*ell); float, descriptive"}


def probe_pass(num, eps, eps_index, net_index, max_n, ladder):
    seed = SEEDBASE + net_index + 7919 * eps_index
    g = lcg_stream(seed)
    k2 = eps * eps
    accepted = 0
    discards = 0
    oracle_fails = 0
    resample_dir = 0
    votes = []
    rungs = {}
    rung_i = 0
    per_wall_first_rung = {}
    per_wall_first_vote = {}
    t0 = time.time()
    while accepted < max_n:
        x0 = F(next(g) % (8 * 4096), 4096) - 4
        x1 = F(next(g) % (8 * 4096), 4096) - 4
        while True:
            p = F(next(g) % 129, 64) - 1
            q = F(next(g) % 129, 64) - 1
            if (p, q) == (0, 0) or p * p + q * q > k2:
                resample_dir += 1
                continue
            break
        ga = gradient_at(num, (x0, x1))
        if ga == "onwall":
            discards += 1
            continue
        gb = gradient_at(num, (x0 + p, x1 + q))
        if gb == "onwall":
            discards += 1
            continue
        if ga is None or gb is None:
            oracle_fails += 1
            continue
        accepted += 1
        if ga != gb:
            j = (gb[0] - ga[0], gb[1] - ga[1])
            n = prim_dir(j[0], j[1])
            mid = (x0 + p / 2, x1 + q / 2)
            d = n[0] * mid[0] + n[1] * mid[1]
            votes.append((accepted, n, d, mid, j, (p, q)))
        if rung_i < len(ladder) and accepted == ladder[rung_i]:
            N = ladder[rung_i]
            rec = cluster_and_match(num, votes, eps)
            for widx in rec["matched_functional_walls"]:
                per_wall_first_rung.setdefault(widx, N)
            for det in rec["detected"]:
                for widx in det["matched_walls"]:
                    per_wall_first_vote[widx] = min(
                        per_wall_first_vote.get(widx, 10 ** 9),
                        det["min_vote_idx"])
            rungs[str(N)] = {
                "n_votes": len(votes),
                "n_detected": rec["n_detected"],
                "n_matched_lines": rec["n_matched_lines"],
                "precision": fr(rec["precision"])
                if rec["precision"] is not None else None,
                "matched_functional_walls":
                    rec["matched_functional_walls"],
                "recall_all": fr(rec["recall_all"])
                if rec["recall_all"] is not None else None,
                "recall_ge_half": fr(rec["recall_ge_half"])
                if rec["recall_ge_half"] is not None else None}
            rung_i += 1
    final = cluster_and_match(num, votes, eps)
    spurious = []
    for det in final["detected"]:
        if det["matched_walls"]:
            continue
        vts = []
        for v in votes:
            if [v[0], fr(v[2])] in det["votes"]:
                vts.append((v[0], v[2], v[3], v[4], v[5]))
        att = attribute_spurious(
            num, (det["dir"][0], det["dir"][1]), vts, eps)
        spurious.append({"dir": det["dir"], "dmin": det["dmin"],
                         "dmax": det["dmax"], "votes": det["votes"],
                         "attribution": att})
    return {
        "eps": fr(eps), "seed": seed, "max_n": max_n,
        "n_accepted": accepted, "n_votes": len(votes),
        "discards": discards, "oracle_fails": oracle_fails,
        "direction_resamples": resample_dir,
        "wallclock_s": round(time.time() - t0, 3),
        "rungs": rungs,
        "final": {"n_detected": final["n_detected"],
                  "n_matched_lines": final["n_matched_lines"],
                  "precision": fr(final["precision"])
                  if final["precision"] is not None else None,
                  "recall_all": fr(final["recall_all"])
                  if final["recall_all"] is not None else None,
                  "recall_ge_half": fr(final["recall_ge_half"])
                  if final["recall_ge_half"] is not None else None,
                  "short_walls_reported": final["short_walls_reported"],
                  "detected_lines": final["detected"]},
        "per_wall_first_rung": {str(k): v
                                for k, v in per_wall_first_rung.items()},
        "per_wall_first_vote": {str(k): v
                                for k, v in per_wall_first_vote.items()},
        "spurious": spurious,
        "coupon_fit": None if SMOKE else
        coupon_fit(num, per_wall_first_rung, eps, ladder)}


# ----------------------------------------------------------- per-net -----

def run_net(netk, net_index, do_probes=True, max_n=MAXN,
            eps_list=None, ladder=None):
    ladder = ladder if ladder is not None else LADDER
    net, _ = fc1.random_net(netk)
    ground, num = ground_truth(net)
    chk, mch = oracle_crosscheck(net, num, net_index)
    assert chk >= 15 and chk == mch, \
        f"oracle crosscheck FAILED on net {netk}: {mch}/{chk}"
    res = {"net": netk, "net_index": net_index, "ground": ground,
           "oracle_crosscheck": {"n_checked": chk, "n_match": mch}}
    if do_probes:
        probes = {}
        for (eps_index, eps) in (eps_list if eps_list is not None
                                 else EPS_LIST):
            t0 = time.time()
            probes[fr(eps)] = probe_pass(num, eps, eps_index,
                                         net_index, max_n, ladder)
            pr = probes[fr(eps)]
            print(f"net {netk} eps {fr(eps)}: {pr['n_votes']} votes, "
                  f"recall_ge_half={pr['final']['recall_ge_half']}, "
                  f"{round(time.time() - t0, 1)}s", flush=True)
        res["probes"] = probes
    res["match"] = {"walls": [
        {"idx": w["idx"],
         "line": [fr(w["line"][0]), fr(w["line"][1]), fr(w["line"][2])],
         "pdir": list(w["pdir"]), "t": fr(w["t"]),
         "functional": w["functional"], "len2": fr(w["len2"]),
         "jumps": [[fr(j[0]), fr(j[1])] for j in w["jumps"]]}
        for w in num["numeric"]]}
    return res


def main():
    t0 = time.time()
    if SMOKE:
        print("=== exp-041 SMOKE (ground truth x3 nets + one "
              "200-pair probe pass) ===", flush=True)
        for pos, netk in enumerate(NETS[:3], start=1):
            t1 = time.time()
            r = run_net(netk, pos, do_probes=(netk == NETS[0]),
                        max_n=200, eps_list=[(2, F(1, 16))],
                        ladder=[50, 100, 200])
            g = r["ground"]
            print(f"net {netk}: walls={g['n_walls']} "
                  f"onbox={g['n_onbox']} "
                  f"functional={g['n_functional']} "
                  f"dead_on_box={g['n_dead_on_box']} "
                  f"off_box={g['n_off_box']} "
                  f"corners={g['n_corners']} "
                  f"p1_strict={g['p1_strict_ok']} "
                  f"({round(time.time() - t1, 1)}s)", flush=True)
            if netk == NETS[0]:
                pr = r["probes"][fr(F(1, 16))]
                print(f"  probe(eps=1/16, N=200): votes={pr['n_votes']} "
                      f"discards={pr['discards']} "
                      f"oracle_fails={pr['oracle_fails']} "
                      f"detected={pr['final']['n_detected']} "
                      f"recall_all={pr['final']['recall_all']} "
                      f"precision={pr['final']['precision']}",
                      flush=True)
                for sp in pr["spurious"]:
                    print(f"  spurious: dir={sp['dir']} "
                          f"attr={sp['attribution']['label']}",
                          flush=True)
            for w in r["ground"]["walls"]:
                if w["on_box"] and not w["functional"]:
                    print(f"  DEAD-ON-BOX wall (net {netk}): "
                          f"line={w['line']} len2={w['len2']} "
                          f"n_subseg={w['n_subseg']}", flush=True)
        print(f"smoke total {round(time.time() - t0, 1)}s", flush=True)
        return
    print("=== exp-041 FG-P2 FULL RUN (28 nets x 3 eps x 6400) ===",
          flush=True)
    for pos, netk in enumerate(NETS, start=1):
        t1 = time.time()
        r = run_net(netk, pos)
        with open(os.path.join(
                HERE, f"results-net{netk}.json"), "w") as fh:
            json.dump(r, fh, indent=1)
        g = r["ground"]
        print(f"[{pos}/28] net {netk}: functional={g['n_functional']} "
              f"dead={g['n_dead_on_box']} off_box={g['n_off_box']} "
              f"p1_strict={g['p1_strict_ok']} "
              f"({round(time.time() - t1, 1)}s)", flush=True)
    print(f"FULL RUN total {round(time.time() - t0, 1)}s", flush=True)


if __name__ == "__main__":
    main()
