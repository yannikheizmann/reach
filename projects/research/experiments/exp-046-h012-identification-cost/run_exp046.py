"""exp-046 EXECUTOR (H012): the identification-cost census —
Q(net) for two registered arms over two frozen cohorts.

REGISTERED 2026-11-20 evening; NOT LAUNCHED. Appended to the
frozen serial queue tail AFTER exp-045 (STATE.md). This file is
FROZEN at registration: later changes only as dated layers.

Arms (the treatment variable = the sweep plan; the acceptance
instrument is UNIFORM across arms):
  - NAIVE-32: 16 horizontal + 16 vertical sweeps at box
    fractions k/17 (the smoke's dense baseline plan).
  - ADAPTIVE-8: 3h + 3v at quarter fractions + the two corner
    diagonals (plan offset 0; the smoke's v1/v1.1 plan).

Uniform instrument (v6 — the smoke's v1.1 + two cohort-scale
necessities):
  - exact dual-slope breakpoint refinement (probe-v01), with
    BOX-SCALED subdivision depth (the smoke's absolute
    resolution preserved: depth = 11 + ceil(log2(M/12)) for
    certified boxes with M > 12 — trained nets reach M ~ 362);
  - candidate lines grouped by CANONICAL PRIMITIVE-INTEGER key
    (hash dedupe: a wall crossed k ways contributes C(k,2)
    pairs -> 1 candidate);
  - candidates processed in pair-count-descending order;
  - EXACT kink-at-zero verification (v5: window dirty AND both
    halves exactly affine; eps = span/128 offsets ALONG the
    candidate from its own crossings; delta = span/2048; one
    fire per crossing; need 2 distinct crossings);
  - STOPPING RULE (cohort-scale necessity #1: the smoke
    verified ALL candidates — at 32 sweeps the O(crossings^2)
    support-2 fake candidates would dominate; with exact
    verification, accepted real lines claim their crossings
    first and the loop stops when all crossings are explained);
  - hunts for lone crossings (asymmetric short windows; the
    center-coin lesson baked in), then residual support-2
    candidates for still-unexplained crossings only.

Cohorts (frozen):
  A (degenerate regime): the FG-P1 LCG stream (seed 20261120,
  F(next%5-2), [2,2,2,1]): the FIRST 50 census-successful nets
  within a 300-net scan (all wall counts — the 0-wall stratum is
  part of the cost curve).
  B (trained, bent-wall regime): the exp-024 cohort
  regenerated via its frozen conventions (4 tasks x 3 archs x
  3 train seeds = 1000+100*ti+10*ai+si; rationalized tie rule;
  the G-2 drift gate <= 1/16, failures EXCLUDED + logged).

Per net per arm, registered measurements: walls (census ground
truth, certified box), queries, crossings, hunts, refinement
anomalies, matched/spurious/missed/unexplained, and the
VERDICT: EXACT iff matched == walls and spurious == missed == 0.
Ground-truth comparison: geometric set equality via exact
collinearity (same_line), walls in the a*x+b*y+c=0 convention.
"""
import importlib.util
import json
import os
import sys
import time
from collections import defaultdict
from fractions import Fraction as F
from math import gcd

R = "/Users/yannikheizmann/github/research"
HERE = os.path.dirname(os.path.abspath(__file__))
E18 = os.path.join(R, "experiments/exp-018-exact-rep-efficiency")
CEN = os.path.join(R, "experiments/exp-024-trained-net-scale-probe",
                   "census.py")


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(m)
    except SystemExit:
        pass
    return m


reps = _load("reps", os.path.join(E18, "reps.py"))
rp = reps.rp
cen = _load("cen", CEN)

DEPTH = 11      # base; the effective depth is box-scaled:
                # resolution_depth keeps the smoke's ABSOLUTE
                # resolution ~ 24/2^11 for large certified boxes
                # (trained nets have M up to ~362; a fixed
                # depth-11 there would be 32x coarser and risk
                # two-breakpoint dirty intervals near vertices)


def resolution_depth(orc):
    import math
    M = orc.hi
    extra = 0 if M <= 12 else int(math.ceil(math.log2(M / 12)))
    return DEPTH + extra


# ------------------------------------------------------------------
# cohort A: the FG-P1 frozen LCG stream (exp-043 verbatim)
# ------------------------------------------------------------------

def lcg(seed):
    x = seed
    while True:
        x = (1664525 * x + 1013904223) % (2 ** 32)
        yield x


def net_at(g, v):
    W1 = [[v(), v()], [v(), v()]]
    b1 = [v(), v()]
    W2 = [[v(), v()], [v(), v()]]
    b2 = [v(), v()]
    outw = [v(), v()]
    return rp.Net([2, 2, 2, 1],
                  [(W1, b1), (W2, b2), ([outw], [F(0)])])


# ------------------------------------------------------------------
# the oracle (counted; per-net CERTIFIED box)
# ------------------------------------------------------------------

class Oracle:
    def __init__(self, net):
        self.net = net
        self.count = 0
        big, M = reps.tropics.certified_box(net)
        self.lo, self.hi = -M, M

    def f(self, x, y):
        self.count += 1
        return reps.net_eval(self.net, (x, y))


# ------------------------------------------------------------------
# the instrument
# ------------------------------------------------------------------

def refine_break(sample, p, q, gp, gq):
    """Dirty interval [p,q], exactly ONE breakpoint, p LEFT /
    q RIGHT, g-values known. Exact crossing via bisection +
    exact dual slopes. Returns (x*, ok)."""
    lp = [(p, gp)]
    rp = [(q, gq)]
    for _ in range(64):
        m = (p + q) / 2
        t = (p + m) / 2
        gm = sample(m)
        gt = sample(t)
        if (gt - gp) * (m - p) == (gm - gp) * (t - p):
            lp.append((t, gt))
            lp.append((m, gm))
            p, gp = m, gm
        else:
            if (gq - gt) * (m - t) == (gm - gt) * (q - t):
                rp.append((t, gt))
                rp.append((m, gm))
                q, gq = m, gm
            else:
                lp.append((t, gt))
                rp.append((m, gm))
                q, gq = m, gm
        if len(lp) >= 2 and len(rp) >= 2:
            (x1, y1), (x2, y2) = lp[-2], lp[-1]
            if x2 == x1:
                continue
            sL = (y2 - y1) / (x2 - x1)
            bL = y1 - sL * x1
            (u1, v1), (u2, v2) = rp[-2], rp[-1]
            if u2 == u1:
                continue
            sR = (v2 - v1) / (u2 - u1)
            bR = v1 - sR * u1
            if sL == sR:
                continue
            return (bR - bL) / (sL - sR), True
    return (p + q) / 2, False


def sweep(orc, mode, level, depth=DEPTH):
    """Exact breakpoints of the restriction along one sweep
    line. mode: 'h' (vary x at y=level), 'v' (vary y at
    x=level), 'd1' (points (u, u+level)), 'd2' (points
    (u, level-u))."""
    lo, hi = orc.lo, orc.hi
    depth = resolution_depth(orc)
    res = (hi - lo) / (2 ** depth)
    out = []

    def sample(u):
        if mode == "h":
            return orc.f(u, level)
        if mode == "v":
            return orc.f(level, u)
        if mode == "d1":
            return orc.f(u, u + level)
        return orc.f(u, level - u)

    def rec(p, q, gp, gq):
        m = (p + q) / 2
        gm = sample(m)
        if gm == (gp + gq) / 2:
            return
        if q - p <= res:
            xstar, ok = refine_break(sample, p, q, gp, gq)
            out.append((xstar, ok))
            return
        rec(p, m, gp, gm)
        rec(m, q, gm, gq)

    rec(lo, hi, sample(lo), sample(hi))
    ded = []
    for x, ok in sorted(out):
        if not ded or x != ded[-1][0]:
            ded.append((x, ok))
    return ded


def sweep_window(orc, mode, lev, u_lo, u_hi, depth=DEPTH):
    depth = resolution_depth(orc)
    res = (orc.hi - orc.lo) / (2 ** depth)
    out = []

    def sample(u):
        if mode == "h":
            return orc.f(u, lev)
        return orc.f(lev, u)

    def rec(p, q, gp, gq):
        m = (p + q) / 2
        gm = sample(m)
        if gm == (gp + gq) / 2:
            return
        if q - p <= res:
            xstar, ok = refine_break(sample, p, q, gp, gq)
            out.append((xstar, ok))
            return
        rec(p, m, gp, gm)
        rec(m, q, gm, gq)

    if not (u_lo < u_hi):
        return []
    rec(u_lo, u_hi, sample(u_lo), sample(u_hi))
    return out


def line_through(p, q):
    """(a,b,c) in the region convention a*x + b*y + c = 0,
    sign-normalized (a > 0, or a = 0 < b)."""
    (x1, y1), (x2, y2) = p, q
    a, b = y1 - y2, x2 - x1
    c = -(a * x1 + b * y1)
    if a == 0 and b == 0:
        return None
    if a < 0 or (a == 0 and b < 0):
        a, b, c = -a, -b, -c
    return (a, b, c)


def on_line(L, p):
    a, b, c = L
    return a * p[0] + b * p[1] + c == 0


def same_line(L1, L2):
    a1, b1, c1 = L1
    a2, b2, c2 = L2
    if a1 * b2 - a2 * b1 != 0:
        return False
    if a1 != 0:
        return a1 * c2 == a2 * c1
    return c1 * b2 == c2 * b1


def canonical_key(L):
    """Primitive-integer triple (hash-dedupe of candidate
    lines; cohort-scale necessity #2)."""
    a, b, c = L
    den = 1
    for v in (a, b, c):
        den = den * v.denominator // gcd(den, v.denominator)
    A, B, C = int(a * den), int(b * den), int(c * den)
    g = gcd(gcd(abs(A), abs(B)), abs(C))
    if g:
        A, B, C = A // g, B // g, C // g
    return (A, B, C)


def kink_exactly_at(orc, q, n_hat, delta):
    """EXACT: the normal restriction has a breakpoint EXACTLY
    at t=0 (window dirty AND both halves exactly affine)."""
    f0 = orc.f(q[0], q[1])
    fP = orc.f(q[0] + delta * n_hat[0], q[1] + delta * n_hat[1])
    fM = orc.f(q[0] - delta * n_hat[0], q[1] - delta * n_hat[1])
    if fP + fM == 2 * f0:
        return False

    def hs(t):
        return orc.f(q[0] + t * n_hat[0], q[1] + t * n_hat[1])

    midL = hs(-delta / 2)
    midR = hs(delta / 2)
    cleanL = (midL == (fM + f0) / 2)
    cleanR = (midR == (f0 + fP) / 2)
    return cleanL and cleanR


def verify_line(orc, L, cr_pts, need=2):
    """v5: exact kink-at-zero fires at eps-offset fresh points
    ON the candidate, one fire per crossing, need 2 distinct
    crossings."""
    a, b, cc = L
    m = max(abs(a), abs(b))
    n_hat = (a / m, b / m)
    d_hat = (b / m, -a / m)
    span = orc.hi - orc.lo
    delta = span * F(1, 2048)
    eps = span * F(1, 128)
    fires = 0
    for p in cr_pts[:4]:
        fired_this = False
        for sgn in (1, -1):
            q = (p[0] + sgn * eps * d_hat[0],
                 p[1] + sgn * eps * d_hat[1])
            if not (orc.lo < q[0] < orc.hi
                    and orc.lo < q[1] < orc.hi):
                continue
            if kink_exactly_at(orc, q, n_hat, delta):
                fired_this = True
                break
        if fired_this:
            fires += 1
            if fires >= need:
                return True
    return False


def hunt_second(orc, P):
    px, py = P
    span = orc.hi - orc.lo
    W = span * F(1, 16)
    d = span * F(1, 64)
    found = []
    for mode, lev in [("h", py + d), ("h", py - d),
                      ("v", px + d), ("v", px - d),
                      ("h", py + span * F(1, 32)),
                      ("v", px - span * F(1, 32))]:
        if not (orc.lo < lev < orc.hi):
            continue
        if mode == "h":
            lo = max(orc.lo, px - W)
            hi = min(orc.hi, px + W)
            hi = hi + (hi - lo) * F(1, 1024)
            if hi > orc.hi:
                hi = min(orc.hi, px + W)
                lo = lo - (hi - lo) * F(1, 1024)
            pts = sweep_window(orc, "h", lev, lo, hi)
            found += [(u, lev) for (u, ok) in pts if ok]
        else:
            lo = max(orc.lo, py - W)
            hi = min(orc.hi, py + W)
            hi = hi + (hi - lo) * F(1, 1024)
            if hi > orc.hi:
                hi = min(orc.hi, py + W)
                lo = lo - (hi - lo) * F(1, 1024)
            pts = sweep_window(orc, "v", lev, lo, hi)
            found += [(lev, u) for (u, ok) in pts if ok]
    return found


def identify(orc, crossings):
    """v6 acceptance: hash-grouped candidates, pair-count-desc
    order, exact verification, stopping rule, hunts, then
    residual support-2 candidates for unexplained crossings."""
    n = len(crossings)
    used = [False] * n
    accepted = []
    hunts = 0
    residual = 0
    keys = defaultdict(list)
    for i in range(n):
        for j in range(i + 1, n):
            L = line_through(crossings[i], crossings[j])
            if L is not None:
                keys[canonical_key(L)].append((i, j, L))

    def all_used():
        return all(used)

    order = sorted(keys.items(), key=lambda kv: -len(kv[1]))
    for key, plist in order:
        if all_used():
            break
        L = plist[0][2]
        supp = [k for k in range(n) if on_line(L, crossings[k])]
        if len(supp) < 2:
            continue
        if all(used[k] for k in supp):
            continue
        if any(same_line(L, M) for M in accepted):
            continue
        if verify_line(orc, L, [crossings[k] for k in supp]):
            accepted.append(L)
            for k in supp:
                used[k] = True
    # lone-crossing hunts
    for i in range(n):
        if used[i] or all_used() and False:
            pass
        if used[i]:
            continue
        hunts += 1
        for Q in hunt_second(orc, crossings[i]):
            L = line_through(crossings[i], Q)
            if L is None or any(same_line(L, M) for M in accepted):
                continue
            if verify_line(orc, L, [crossings[i], Q]):
                accepted.append(L)
                used[i] = True
                break
    # residual support-2 candidates (unexplained crossings)
    for i in range(n):
        if used[i]:
            continue
        for j in range(n):
            if j == i or used[j]:
                continue
            L = line_through(crossings[i], crossings[j])
            if L is None or any(same_line(L, M) for M in accepted):
                continue
            residual += 1
            if verify_line(orc, L, [crossings[i], crossings[j]]):
                accepted.append(L)
                used[i] = used[j] = True
                break
    return accepted, used, hunts, residual


# ------------------------------------------------------------------
# arms
# ------------------------------------------------------------------

def naive_plan():
    return ([("h", F(k, 17)) for k in range(1, 17)]
            + [("v", F(k, 17)) for k in range(1, 17)])


def adaptive_plan():
    return [("h", F(1, 4)), ("h", F(2, 4)), ("h", F(3, 4)),
            ("v", F(1, 4)), ("v", F(2, 4)), ("v", F(3, 4)),
            ("d1", F(0)), ("d2", F(0))]


def run_arm(net, walls, plan, name):
    orc = Oracle(net)
    crossings = []
    anomalies = 0
    for (mode, frac) in plan:
        lev = orc.lo + (orc.hi - orc.lo) * frac
        for (u, ok) in sweep(orc, mode, lev):
            anomalies += (not ok)
            if mode == "h":
                crossings.append((u, lev))
            elif mode == "v":
                crossings.append((lev, u))
            elif mode == "d1":
                crossings.append((u, u + lev))
            else:
                crossings.append((u, lev - u))
    accepted, used, hunts, residual = identify(orc, crossings)
    unexplained = sum(1 for u in used if not u)
    matched = spurious = 0
    for L in accepted:
        if any(same_line(L, T) for T in walls):
            matched += 1
        else:
            spurious += 1
    missed = sum(1 for T in walls
                 if not any(same_line(L, T) for L in accepted))
    verdict = ("EXACT" if matched == len(walls) and spurious == 0
               and missed == 0 and unexplained == 0 else "INEXACT")
    return {
        "arm": name, "walls": len(walls),
        "crossings": len(crossings), "recovered": len(accepted),
        "matched": matched, "spurious": spurious,
        "missed": missed, "unexplained": unexplained,
        "hunts": hunts, "residual_candidates": residual,
        "refine_anomalies": anomalies,
        "queries": orc.count,
        "q_per_wall": (orc.count / len(walls)) if walls else None,
        "verdict": verdict,
    }


# ------------------------------------------------------------------
# cohorts
# ------------------------------------------------------------------

def cohort_a():
    """FG-P1 frozen stream: first 50 census-successful nets
    within a 300-net scan."""
    g = lcg(20261120)

    def v():
        return F(next(g) % 5 - 2)

    nets = []
    n = 0
    while len(nets) < 50 and n < 300:
        net = net_at(g, v)
        n += 1
        try:
            walls = [(a, b, c) for (a, b, c)
                     in reps.build(net)["region"]["walls"]]
        except Exception:
            continue
        nets.append({"id": "fgp1-%d" % n, "net": net,
                     "walls": walls})
    return nets


def cohort_b():
    """The exp-024 trained cohort via its frozen conventions."""
    nets = []
    excluded = []
    for ti, task in enumerate(cen.TASKS):
        X, y = cen.make_task(task, 300, cen.TASK_SEED[task])
        for ai, sizes in enumerate(cen.ARCHS):
            for si in range(3):
                seed = 1000 + 100 * ti + 10 * ai + si
                Ws, bs = cen.train_mlp(sizes, X, y, seed)
                net = cen.rationalized_net(sizes, Ws, bs)
                drift = float(cen.max_drift(net, Ws, bs))
                if drift > 1.0 / 16:
                    excluded.append((task, sizes, seed, drift))
                    continue
                walls = [(a, b, c) for (a, b, c)
                         in reps.build(net)["region"]["walls"]]
                nets.append({
                    "id": "trained-%s-a%d-s%d" % (task, ai, si),
                    "net": net, "walls": walls})
    return nets, excluded


def main():
    t0 = time.time()
    out = {"started": time.strftime("%Y-%m-%dT%H:%M:%S"),
           "cases": [], "excluded_b": None}
    for entry in cohort_a():
        row = {"id": entry["id"], "cohort": "A",
               "walls_truth": len(entry["walls"])}
        for plan, name in [(naive_plan(), "naive32"),
                           (adaptive_plan(), "adaptive8")]:
            row[name] = run_arm(entry["net"], entry["walls"],
                                plan, name)
        out["cases"].append(row)
        print("%-16s A walls=%2d | naive32 Q=%6d %s |"
              " adaptive8 Q=%6d %s" % (
                  entry["id"], len(entry["walls"]),
                  row["naive32"]["queries"],
                  row["naive32"]["verdict"],
                  row["adaptive8"]["queries"],
                  row["adaptive8"]["verdict"]), flush=True)
    nets_b, excluded = cohort_b()
    out["excluded_b"] = [[e[0], str(e[1]), e[2], e[3]]
                         for e in excluded]
    for entry in nets_b:
        row = {"id": entry["id"], "cohort": "B",
               "walls_truth": len(entry["walls"])}
        for plan, name in [(naive_plan(), "naive32"),
                           (adaptive_plan(), "adaptive8")]:
            row[name] = run_arm(entry["net"], entry["walls"],
                                plan, name)
        out["cases"].append(row)
        print("%-16s B walls=%2d | naive32 Q=%6d %s |"
              " adaptive8 Q=%6d %s" % (
                  entry["id"], len(entry["walls"]),
                  row["naive32"]["queries"],
                  row["naive32"]["verdict"],
                  row["adaptive8"]["queries"],
                  row["adaptive8"]["verdict"]), flush=True)
    out["seconds"] = round(time.time() - t0, 1)
    json.dump(out, open(os.path.join(HERE,
              "results-exp046.json"), "w"), indent=1,
             default=str)
    print("-> results-exp046.json (%.1fs)" % out["seconds"])


if __name__ == "__main__":
    main()
