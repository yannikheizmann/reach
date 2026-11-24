"""H012 precondition smoke (2026-11-20 evening) — single-net
active identification strategy v0: line sweeps + exact dyadic
subdivision + breakpoint recovery, measured in QUERIES, validated
against the exact census ground truth.

Sanctioned seconds-scale probe per the CPU policy (nice 19; the
serial queue head is exp-038b, the concurrent auditor reanalysis
5234).

PURPOSE (recorded BEFORE the run):
  (1) Validate that an adaptive query strategy can recover a
      net's wall arrangement EXACTLY (geometric set equality vs
      census ground truth) — the instrument's viability check.
  (2) MEASURE the query count Q(net) for the v0 strategy on a
      few FG-P1 frozen-stream nets — the cost datum for the
      H012 prereg.
  (3) Record failure modes honestly (missed walls, tangent
      sweeps, double-breakpoint refinements).

Black-box model (frozen for the smoke): queries are exact-
rational points in the box [-4,4]^2, answered exactly by
net_eval; ONLY net_eval calls count as queries; the census
(reps.build) is ground truth and never counted.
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
    """One net from the frozen FG-P1 LCG stream (exp-043 verbatim)."""
    W1 = [[v(), v()], [v(), v()]]
    b1 = [v(), v()]
    W2 = [[v(), v()], [v(), v()]]
    b2 = [v(), v()]
    outw = [v(), v()]
    return rp.Net([2, 2, 2, 1], [(W1, b1), (W2, b2), ([outw], [F(0)])])


class Oracle:
    """Counted black-box: exact net_eval queries only."""

    def __init__(self, net):
        self.net = net
        self.count = 0

    def f(self, x, y):
        self.count += 1
        return reps.net_eval(self.net, (x, y))


LO, HI = F(-4), F(4)


def clean_interval(g, u, v, oracle):
    """3-point exact test: True iff g is affine-compatible on
    [u,v] (necessary, near-always sufficient at fine scales;
    double-breakpoint coincidences are caught by recursion)."""
    m = (u + v) / 2
    return oracle.f(m, g) == (oracle.f(u, g) + oracle.f(v, g)) / 2


def find_breakpoints(oracle, g, depth=11):
    """All breakpoints of x -> f(x, g) on [LO, HI]: recursive
    dyadic subdivision; dirty intervals bisected to resolution
    8/2^depth; returns sorted exact breakpoint list."""
    res = (HI - LO) / (2 ** depth)
    out = []

    def rec(u, v):
        if not clean_interval(g, u, v, oracle):
            if v - u <= res:
                out.append((u + v) / 2)
                return
            rec(u, (u + v) / 2)
            rec((u + v) / 2, v)

    rec(LO, HI)
    # dedupe (resolution-level duplicates at triple points)
    ded = []
    for b in sorted(out):
        if not ded or b != ded[-1]:
            ded.append(b)
    return ded


def sweep_h(oracle, y0):
    pts = find_breakpoints(oracle, y0)
    return [(x, y0) for x in pts]


def sweep_v(oracle, x0):
    pts = find_breakpoints_v(oracle, x0)
    return [(x0, y) for y in pts]


class VOracle:
    """Vertical-sweep adapter: count the same oracle."""

    def __init__(self, oracle, x0):
        self.oracle = oracle
        self.x0 = x0

    def f(self, dummy_y, g):
        # g is the fixed x0 here; uniform signature abuse kept
        # local and explicit
        return self.oracle.f(self.x0, g)


def find_breakpoints_v(oracle, x0, depth=11):
    res = (HI - LO) / (2 ** depth)
    out = []

    def clean(u, v):
        m = (u + v) / 2
        return oracle.f(x0, m) == \
            (oracle.f(x0, u) + oracle.f(x0, v)) / 2

    def rec(u, v):
        if not clean(u, v):
            if v - u <= res:
                out.append((u + v) / 2)
                return
            rec(u, (u + v) / 2)
            rec((u + v) / 2, v)

    rec(LO, HI)
    ded = []
    for b in sorted(out):
        if not ded or b != ded[-1]:
            ded.append(b)
    return ded


def line_through(p, q):
    """(a,b,c) with a*x + b*y = c, from two exact points."""
    x1, y1 = p
    x2, y2 = q
    a = y1 - y2
    b = x2 - x1
    c = a * x1 + b * y1
    if a == 0 and b == 0:
        return None
    if a < 0 or (a == 0 and b < 0):
        a, b, c = -a, -b, -c
    return (a, b, c)


def on_line(L, p, tol=None):
    a, b, c = L
    x, y = p
    return a * x + b * y == c


def same_line(L1, L2):
    a1, b1, c1 = L1
    a2, b2, c2 = L2
    return a1 * b2 - a2 * b1 == 0 and a1 * c2 - a2 * c1 == 0


def identify(oracle, n_h=6, n_v=6):
    """v0 strategy: n_h horizontal + n_v vertical sweeps;
    crossings -> wall lines by exact 2-point fits; verify every
    crossing lies on a recovered line."""
    cr = []
    for k in range(1, n_h + 1):
        y0 = LO + (HI - LO) * F(k, n_h + 1)
        cr += sweep_h(oracle, y0)
    for k in range(1, n_v + 1):
        x0 = LO + (HI - LO) * F(k, n_v + 1)
        cr += sweep_v(oracle, x0)
    lines = []
    for i in range(len(cr)):
        for j in range(i + 1, len(cr)):
            if cr[i][0] == cr[j][0] and cr[i][1] == cr[j][1]:
                continue
            L = line_through(cr[i], cr[j])
            if L is None:
                continue
            # a candidate line must pass through >= 2 crossings;
            # accept if no existing same-geometric line
            if not any(same_line(M, L) for M in lines):
                lines.append(L)
    # discard spurious candidates (only 1-2 crossings on them
    # but consistency-checked): keep lines with >= 2 crossings
    keep = [L for L in lines
            if sum(1 for p in cr if on_line(L, p)) >= 2]
    unexplained = [p for p in cr
                   if not any(on_line(L, p) for L in keep)]
    return keep, cr, unexplained


def ground_truth_walls(net):
    region = reps.build(net)["region"]
    return [(a, b, c) for (a, b, c) in region["walls"]]


def match_lines(recovered, truth):
    matched_t = set()
    unmatched_r = []
    for L in recovered:
        hit = None
        for ti, T in enumerate(truth):
            if ti not in matched_t and same_line(L, T):
                hit = ti
                break
        if hit is None:
            unmatched_r.append(L)
        else:
            matched_t.add(hit)
    missed_t = [truth[i] for i in range(len(truth))
                if i not in matched_t]
    return len(matched_t), unmatched_r, missed_t


def main():
    t0 = time.time()
    g = lcg(20261120)
    v = lambda: F(next(g))  # noqa: E731
    # scan the frozen stream for nets with >= 3 walls (census
    # ground truth is part of the probe, not counted)
    cases = []
    n = 0
    while len(cases) < 3 and n < 60:
        net = net_at(g, v)
        n += 1
        try:
            w = ground_truth_walls(net)
        except Exception:
            continue
        if len(w) >= 3:
            cases.append((n, net, w))
        if len(cases) == 0 and n >= 40 and len(w) >= 2:
            cases.append((n, net, w))  # fallback: a 2-wall net
    out = {"cases": []}
    for n, net, w in cases:
        oracle = Oracle(net)
        keep, cr, unexpl = identify(oracle)
        n_match, spur, missed = match_lines(keep, w)
        out["cases"].append({
            "stream_n": n, "walls_truth": len(w),
            "walls_recovered": len(keep), "matched": n_match,
            "spurious": len(spur), "missed": len(missed),
            "unexplained_crossings": len(unexpl),
            "queries": oracle.count,
            "q_per_wall": (oracle.count / len(w)) if w else None,
        })
        print("net %2d: truth walls %d | recovered %d (matched %d,"
              " spurious %d, missed %d) | crossings %d"
              " (unexplained %d) | QUERIES %d (%.1f/wall)"
              % (n, len(w), len(keep), n_match, len(spur),
                 len(missed), len(cr), len(unexpl),
                 oracle.count,
                 (oracle.count / len(w)) if w else 0))
    out["seconds"] = round(time.time() - t0, 1)
    json.dump(out, open(os.path.join(HERE,
               "smoke-results.json"), "w"), indent=1)
    print("-> smoke-results.json (%.1fs)" % out["seconds"])


if __name__ == "__main__":
    main()
