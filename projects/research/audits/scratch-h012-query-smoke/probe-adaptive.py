"""H012 ADAPTIVE-ARM probe (2026-11-20 evening) — 8 generic-
direction sweeps (3h+3v+2 diagonals) vs the naive 32-sweep
baseline (probe-v01.py); the second cost datum for the prereg's
treatment-arm design. Same exact-refinement instrument.

v0 lesson (recorded; preserved as probe.py + smoke-results.json
in this directory): dyadic-midpoint breakpoints are NOT exact
crossings — 0/85 recovered lines were exactly collinear with
census truth; and pairwise line proposals explode spuriously.
v0.1 fixes both with the real instrument:

  1. EXACT REFINEMENT per dirty interval [p,q] (exactly one
     breakpoint, p on the LEFT affine piece, q on the RIGHT;
     g(p), g(q) already known from the subdivision): halve with
     m=(p+q)/2, t=(p+m)/2 (2 queries). Collinear(p,t,m)
     (cross-multiplied exact test) ⟺ left piece extends to m
     (t,m become exact LEFT points). Else the breakpoint is in
     (p,m): collinear(t,m,q) ⟺ it is in (p,t) (t,m,q all
     RIGHT points) else it is in (t,m) (t LEFT, m RIGHT).
     Once ≥2 left and ≥2 right points exist, s_L, s_R are
     EXACT and the crossing is the exact intersection
     x* = (bR - bL)/(sL - sR) — no further queries. ~4-10
     queries per breakpoint.
  2. GROUPING: dense 16×16 sweeps; maximal exact-collinear
     crossing subsets; ≥3 crossings accepted; 2-crossing
     candidates PROBE-VERIFIED on a fresh sweep (a real wall
     shows a breakpoint at the predicted crossing).

Cost model recorded BEFORE the run: clean sweep ~3 queries;
per crossing ~3·levels + ~4-10 refinement; per net expected
O(300–1500) queries at 16×16 — the measured number IS the
datum (naive-strategy cost vs the ~2-3/wall theoretical floor).
"""
import importlib.util
import json
import os
import time
from fractions import Fraction as F

R = "/Users/yannikheizmann/github/research"
HERE = os.path.dirname(os.path.abspath(__file__))
E18 = os.path.join(R, "experiments/exp-018-exact-rep-efficiency")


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


def lcg(seed):
    x = seed
    while True:
        x = (1664525 * x + 1013904223) % (2 ** 32)
        yield x


def net_at(g, v):
    """One net from the frozen FG-P1 LCG stream (exp-043
    verbatim, INCLUDING the value mapping F(x%5-2))."""
    W1 = [[v(), v()], [v(), v()]]
    b1 = [v(), v()]
    W2 = [[v(), v()], [v(), v()]]
    b2 = [v(), v()]
    outw = [v(), v()]
    return rp.Net([2, 2, 2, 1], [(W1, b1), (W2, b2), ([outw], [F(0)])])


LO, HI = F(-4), F(4)      # default; overridden per net by the
                            # CERTIFIED box (tropics.certified_box)
DEPTH = 11


class Oracle:
    """Counted black-box: exact net_eval queries only; the query
    domain = the net's CERTIFIED box (where the census ground
    truth lives)."""

    def __init__(self, net):
        self.net = net
        self.count = 0
        big, M = reps.tropics.certified_box(net)
        self.lo, self.hi = -M, M

    def f(self, x, y):
        self.count += 1
        return reps.net_eval(self.net, (x, y))


def refine_break(sample, p, q, gp, gq):
    """sample(u) -> exact g(u) along the sweep (counted).
    Dirty interval [p,q] with EXACTLY ONE breakpoint; p LEFT,
    q RIGHT; gp, gq known. Returns (x*, True) exact or
    ((p+q)/2, False) anomaly."""
    lp = [(p, gp)]      # points on the LEFT affine piece
    rp = [(q, gq)]      # points on the RIGHT affine piece
    for _ in range(64):
        m = (p + q) / 2
        t = (p + m) / 2
        gm = sample(m)
        gt = sample(t)
        if (gt - gp) * (m - p) == (gm - gp) * (t - p):
            # collinear(p, t, m): breakpoint in (m, q) -> LEFT
            lp.append((t, gt))
            lp.append((m, gm))
            p, gp = m, gm
        else:
            # breakpoint in (p, m)
            if (gq - gt) * (m - t) == (gm - gt) * (q - t):
                # collinear(t, m, q): breakpoint in (p, t);
                # t, m, q all RIGHT
                rp.append((t, gt))
                rp.append((m, gm))
                q, gq = m, gm
            else:
                # breakpoint in (t, m): t LEFT, m RIGHT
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
                continue        # degenerate; keep bisecting
            xstar = (bR - bL) / (sL - sR)
            return xstar, True
    return (p + q) / 2, False


def sweep(orc, mode, level, depth=DEPTH):
    """All exact breakpoints along one sweep line.
    mode='h': vary x at y=level; mode='v': vary y at x=level.
    Returns [(exact_param, refined_ok)]."""
    lo, hi = orc.lo, orc.hi
    res = (hi - lo) / (2 ** depth)
    out = []

    def sample(u):
        if mode == "h":
            return orc.f(u, level)
        if mode == "v":
            return orc.f(level, u)
        if mode == "d1":        # points (u, u + level)
            return orc.f(u, u + level)
        return orc.f(u, level - u)   # d2: points (u, level - u)

    def rec(p, q, gp, gq):
        m = (p + q) / 2
        gm = sample(m)
        if gm == (gp + gq) / 2:
            return                      # clean 3-point test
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


def line_through(p, q):
    """(a,b,c) in the REGION convention: a*x + b*y + c = 0."""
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
    return c1 * b2 == c2 * b1     # both vertical (b>0 normalized)


def sweep_local(orc, mode, lev, xpred):
    """Probe-verify a predicted crossing on a fresh sweep:
    a breakpoint inside a small window? ~3 queries."""
    d = (orc.hi - orc.lo) / 64
    lo, hi = max(orc.lo, xpred - d), min(orc.hi, xpred + d)
    if not (lo < hi):
        return False

    def sample(u):
        if mode == "h":
            return orc.f(u, lev)
        return orc.f(lev, u)

    glo, ghi = sample(lo), sample(hi)
    gm = sample((lo + hi) / 2)
    return gm != (glo + ghi) / 2


def main():
    t0 = time.time()
    g = lcg(20261120)
    v = lambda: F(next(g) % 5 - 2)  # noqa: E731
    cases = []
    n = 0
    while len(cases) < 3 and n < 60:
        net = net_at(g, v)
        n += 1
        try:
            w = [(a, b, c) for (a, b, c)
                 in reps.build(net)["region"]["walls"]]
        except Exception:
            continue
        if len(w) >= 2:
            cases.append((n, net, w))
    # ADAPTIVE ARM: 8 sweeps in generic directions (3 h + 3 v +
    # the two main diagonals) instead of the naive 32-axis sweep
    plan = [("h", F(1, 4)), ("h", F(2, 4)), ("h", F(3, 4)),
            ("v", F(1, 4)), ("v", F(2, 4)), ("v", F(3, 4)),
            ("d1", F(0)), ("d2", F(0))]
    out = {"cases": [], "sweeps": len(plan), "arm": "adaptive-8"}
    for n, net, w in cases:
        orc = Oracle(net)
        crossings = []
        anomalies = 0
        span = orc.hi - orc.lo
        for (mode, frac) in plan:
            lev = orc.lo + span * frac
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
        # maximal collinear grouping (exact)
        used = [False] * len(crossings)
        supports = []
        for i in range(len(crossings)):
            for j in range(i + 1, len(crossings)):
                L = line_through(crossings[i], crossings[j])
                if L is None:
                    continue
                supports.append((
                    sum(1 for k in range(len(crossings))
                        if on_line(L, crossings[k])),
                    L))
        supports.sort(key=lambda s: -s[0])
        chosen = []
        for sz, L in supports:
            if sz < 3:
                break
            supp = [k for k in range(len(crossings))
                    if on_line(L, crossings[k])]
            if all(used[k] for k in supp):
                continue
            if any(same_line(L, M) for M in chosen):
                continue
            chosen.append(L)
            for k in supp:
                used[k] = True
        # 2-crossing candidates: probe-verify on a fresh sweep
        for i in range(len(crossings)):
            if used[i]:
                continue
            for j in range(i + 1, len(crossings)):
                if used[j]:
                    continue
                L = line_through(crossings[i], crossings[j])
                if L is None:
                    continue
                a, b, c = L
                verified = False
                if a != 0:
                    lev = (crossings[i][1] + crossings[j][1]) / 2
                    if orc.lo < lev < orc.hi and \
                            lev not in (crossings[i][1],
                                        crossings[j][1]):
                        xpred = (-c - b * lev) / a
                        if orc.lo < xpred < orc.hi:
                            verified = sweep_local(orc, "h", lev,
                                                   xpred)
                else:
                    lev = (crossings[i][0] + crossings[j][0]) / 2
                    if orc.lo < lev < orc.hi:
                        ypred = (-c - a * lev) / b
                        if orc.lo < ypred < orc.hi:
                            verified = sweep_local(orc, "v", lev,
                                                   ypred)
                if verified:
                    chosen.append(L)
                    used[i] = used[j] = True
                    break
        unexplained = sum(1 for u in used if not u)
        matched = spurious = 0
        for L in chosen:
            if any(same_line(L, T) for T in w):
                matched += 1
            else:
                spurious += 1
        missed = sum(1 for T in w
                     if not any(same_line(L, T) for L in chosen))
        out["cases"].append({
            "stream_n": n, "walls_truth": len(w),
            "walls_recovered": len(chosen), "matched": matched,
            "spurious": spurious, "missed": missed,
            "unexplained_crossings": unexplained,
            "refine_anomalies": anomalies, "queries": orc.count,
            "q_per_wall": (orc.count / len(w)) if w else None})
        print("net %2d: truth %d | recovered %d (match %d spur %d"
              " miss %d) | unexpl %d anomalies %d | QUERIES %d"
              " (%.1f/wall)"
              % (n, len(w), len(chosen), matched, spurious,
                 missed, unexplained, anomalies, orc.count,
                 (orc.count / len(w)) if w else 0))
    out["seconds"] = round(time.time() - t0, 1)
    json.dump(out, open(os.path.join(HERE,
              "smoke-results.json"), "w"), indent=1)
    print("-> smoke-results.json (%.1fs)" % out["seconds"])


if __name__ == "__main__":
    main()
