"""H012 ADAPTIVE-ARM v1.1 (2026-11-20 evening) — the two fixes
for v1's diagnosed failure modes, measured on the same 3 nets.

v1 datum (preserved: probe-adaptive.py + smoke-results-adaptive
.json): 8 generic-direction sweeps = 4x cheaper than naive
(208-377 queries, 70-94/wall) but imperfect — net 1: fake
collinear support (x+y+4=0 grabbed 3 crossings from different
walls) + a lone-crossing wall missed; net 3: two fake-support
lines. EXACT collinearity of 3 crossings is NOT sufficient in
the degenerate (rational-coordinate) regime.

v1.1 fixes (the prereg treatment-arm design):
  1. TRANVERSE FUNCTIONAL VERIFICATION for every accepted
     candidate (support >= 2): probe a FRESH sweep level at the
     line's predicted crossing — a real wall manifests a
     breakpoint there; a fake collinear group does not (a
     coincidence at one fresh level is possible; up to 3 fresh
     levels are tried, and residues are reported vs ground
     truth). Rejected candidates do NOT consume crossings.
  2. LONE-CROSSING HUNT: an unpaired crossing P is hunted by
     short window scans (h-lines at py +/- delta, v-lines at
     px +/- delta, window ~ span/6): a second contact Q on the
     same wall pairs with P; the candidate then passes through
     fix 1's verification. Hunt failures (functional segment
     ended) are reported honestly as misses.

Cost model recorded BEFORE the run: verification ~3 queries x
<=3 levels per accepted line; hunt ~ subdivision cost of four
short windows (~10-25 each) per lone crossing. Expected total
~250-500 per net — between v1 (208-377) and naive (826-1658).
"""
import importlib.util
import json
import os
import sys
import time
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(m)
    except SystemExit:
        pass
    return m


pa = _load("pa", os.path.join(HERE, "probe-adaptive.py"))
reps = pa.reps
Oracle = pa.Oracle
sweep = pa.sweep
line_through = pa.line_through
on_line = pa.on_line
same_line = pa.same_line
sweep_local = pa.sweep_local
lcg = pa.lcg
net_at = pa.net_at
DEPTH = pa.DEPTH


def sweep_window(orc, mode, lev, u_lo, u_hi, depth=DEPTH):
    """Breakpoints of the restriction on a SHORT window (same
    subdivision + exact refinement instrument)."""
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
            xstar, ok = pa.refine_break(sample, p, q, gp, gq)
            out.append((xstar, ok))
            return
        rec(p, m, gp, gm)
        rec(m, q, gm, gq)

    if not (u_lo < u_hi):
        return []
    rec(u_lo, u_hi, sample(u_lo), sample(u_hi))
    return out


def jump_test(orc, p, n_hat, delta):
    """The 3-query jump primitive (validated by the direct
    functional map on net 2: True on the functional stretch,
    False outside): p lies on a functional wall transverse to
    n_hat iff f(p + d*n) + f(p - d*n) != 2 f(p) EXACTLY."""
    px, py = p
    f0 = orc.f(px, py)
    fp = orc.f(px + delta * n_hat[0], py + delta * n_hat[1])
    fm = orc.f(px - delta * n_hat[0], py - delta * n_hat[1])
    return fp + fm != 2 * f0


def kink_exactly_at(orc, q, n_hat, delta):
    """EXACT: does the normal restriction h(t) = f(q + t*n_hat)
    have a breakpoint EXACTLY at t = 0? The v4 jump test fired
    for any wall WITHIN the delta window (fakes pass through a
    crossing at near-parallel direction; their eps-offset point
    lands within delta of the REAL wall — 12 false accepts on
    net 3). Exact criterion (5 queries): the window is dirty
    AND both halves (-delta, 0) and (0, +delta) are EXACTLY
    affine — which holds iff the kink sits at the shared
    boundary t=0 (the same endpoint-affinity the center-coin
    bug revealed, used deliberately here)."""
    f0 = orc.f(q[0], q[1])
    fP = orc.f(q[0] + delta * n_hat[0], q[1] + delta * n_hat[1])
    fM = orc.f(q[0] - delta * n_hat[0], q[1] - delta * n_hat[1])
    if fP + fM == 2 * f0:
        return False                     # no kink in the window

    def hs(t):
        return orc.f(q[0] + t * n_hat[0], q[1] + t * n_hat[1])

    midL = hs(-delta / 2)
    midR = hs(delta / 2)
    cleanL = (midL == (fM + f0) / 2)
    cleanR = (midR == (f0 + fP) / 2)
    # window dirty + both halves EXACTLY affine ⟺ the kink sits
    # exactly at t=0 (v5 first draft inverted this: the kink at
    # the shared boundary makes the halves CLEAN)
    return cleanL and cleanR


def verify_line(orc, L, cr_pts, need=2):
    """v5 EXACT verification: the kink-exactly-at test at fresh
    points ON the candidate line, with EVIDENCE DIVERSITY (max
    one fire per crossing — v4 took both fires from the +/-
    offsets of a single crossing, which near-parallel fakes
    supplied from the same wall). A real wall fires at fresh
    points on its own functional stretch; a fake fires only at
    exact coincidences with other walls at >= 2 distinct
    crossings' neighborhoods."""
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


def hunt_second(orc, P, span):
    """Lone crossing P: short ASYMMETRIC window scans (the v3
    symmetric-window center bug is patched with a deliberate
    asymmetry so no breakpoint can sit on the first split) on
    nearby h/v lines; second contacts pair with P into
    candidates that must pass verify_line."""
    px, py = P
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
            hi = hi + (hi - lo) * F(1, 1024)   # asymmetry patch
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
    """v1.1 strategy: candidate lines from crossing pairs (any
    support), ordered by support; EVERY candidate must PASS
    transverse verification; then lone crossings hunted."""
    span = orc.hi - orc.lo
    # dedupe candidate lines with support
    cands = []
    for i in range(len(crossings)):
        for j in range(i + 1, len(crossings)):
            L = line_through(crossings[i], crossings[j])
            if L is None:
                continue
            if not any(same_line(L, M) for M in cands):
                cands.append(L)
    # order by support
    def support(L):
        return sum(1 for p in crossings if on_line(L, p))
    cands.sort(key=lambda L: -support(L))

    accepted = []
    used = [False] * len(crossings)
    for L in cands:
        supp = [k for k in range(len(crossings))
                if on_line(L, crossings[k])]
        if len(supp) < 2:
            continue
        cr_pts = [crossings[k] for k in supp]
        if verify_line(orc, L, cr_pts):
            accepted.append(L)
            for k in supp:
                used[k] = True
    # lone-crossing hunts
    hunts_tried = 0
    for i in range(len(crossings)):
        if used[i]:
            continue
        hunts_tried += 1
        for Q in hunt_second(orc, crossings[i], span):
            L = line_through(crossings[i], Q)
            if L is None or any(same_line(L, M) for M in accepted):
                continue
            if verify_line(orc, L, [crossings[i], Q]):
                accepted.append(L)
                used[i] = True
                break
    return accepted, used, hunts_tried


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
    plan = [("h", F(1, 4)), ("h", F(2, 4)), ("h", F(3, 4)),
            ("v", F(1, 4)), ("v", F(2, 4)), ("v", F(3, 4)),
            ("d1", F(0)), ("d2", F(0))]
    out = {"cases": [], "sweeps": len(plan), "arm": "adaptive-8-v1.1"}
    for n, net, w in cases:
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
        accepted, used, hunts = identify(orc, crossings)
        unexplained = sum(1 for u in used if not u)
        matched = spurious = 0
        for L in accepted:
            if any(same_line(L, T) for T in w):
                matched += 1
            else:
                spurious += 1
        missed = sum(1 for T in w
                     if not any(same_line(L, T) for L in accepted))
        out["cases"].append({
            "stream_n": n, "walls_truth": len(w),
            "walls_recovered": len(accepted),
            "matched": matched, "spurious": spurious,
            "missed": missed, "unexplained_crossings": unexplained,
            "hunts_tried": hunts, "refine_anomalies": anomalies,
            "queries": orc.count,
            "q_per_wall": (orc.count / len(w)) if w else None,
            "naive_baseline": {1: 1128, 2: 826, 3: 1658}.get(
                len(cases)),
            "adaptive_v1": {1: 282, 2: 208, 3: 377}.get(
                len(cases))})
        print("net %2d: truth %d | recovered %d (match %d spur %d"
              " miss %d) | unexpl %d hunts %d anomalies %d |"
              " QUERIES %d (%.1f/wall)"
              % (n, len(w), len(accepted), matched, spurious,
                 missed, unexplained, hunts, anomalies,
                 orc.count, (orc.count / len(w)) if w else 0))
    out["seconds"] = round(time.time() - t0, 1)
    json.dump(out, open(os.path.join(HERE,
              "smoke-results-adaptive11.json"), "w"), indent=1)
    print("-> smoke-results-adaptive11.json (%.1fs)"
          % out["seconds"])


if __name__ == "__main__":
    main()
