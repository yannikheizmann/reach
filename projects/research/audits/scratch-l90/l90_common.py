# λ90 common library — INDEPENDENT re-derivation machinery for the
# exp-041 landing audit.  Own geometry (boundary-stabbing segments,
# projection-parametrized subsegments), own jump evaluation in TWO
# independent paths:
#   (T) table path: fc1's reps.build region table (registered
#       machinery, read-only) — my own pattern/bit logic read from
#       experiments/exp-018-exact-rep-efficiency/reps.py first-hand
#       (wall d 0-indexed <-> bit W-1-d, tie >=0 -> 1);
#   (V) value path: reps.net_eval (rp.forward) — the network VALUE
#       function, no table at all.  Two-scale differences isolate the
#       one-sided value discontinuity sigma (continuity check) and the
#       normal jump component; a tangential probe isolates the
#       tangential component (perpendicularity check).
# Nothing is imported from run_fg2's probe engines.
import importlib.util
import os
from fractions import Fraction as F
from math import gcd

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
E028 = os.path.join(ROOT, "experiments", "exp-028-hinge-expansions")

# exp-038's frozen NETS list (verified verbatim against
# experiments/exp-038-dualpair-forms-census/run_exp038.py:52).
NETS = [2, 3, 5, 6, 15, 22, 23, 27, 30,
        7, 8, 9, 10, 11, 12, 14, 16, 17, 18, 19, 20, 21, 24, 26, 29,
        1, 4, 25]

BOXLO, BOXHI = F(-4), F(4)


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


# ------------------------------------------------------------ geometry --

def prim_norm(a, b):
    """Primitive integer normal of the line ax+by+c=0 (first-nonzero
    positive), my own."""
    aa, bb = a, b
    # scale to integers
    den = aa.denominator * bb.denominator // gcd(aa.denominator,
                                                 bb.denominator)
    n0, n1 = int(aa * den), int(bb * den)
    g = gcd(abs(n0), abs(n1))
    n0 //= g
    n1 //= g
    if n0 < 0 or (n0 == 0 and n1 < 0):
        n0, n1 = -n0, -n1
    return (n0, n1)


def line_box_segment(line):
    """line ∩ closed box, by boundary stabbing (independent of
    run_fg2's axis clipping).  Returns None (off-box) or
    ('TANGENT', P, P) or ('SEG', P1, P2) or ('EDGE', P1, P2)."""
    a, b, c = line
    if a == 0 and b == 0:
        return None
    corners = [(BOXLO, BOXLO), (BOXHI, BOXLO),
               (BOXHI, BOXHI), (BOXLO, BOXHI)]
    edges = list(zip(corners, corners[1:] + corners[:1]))
    pts = set()
    for (u, v) in edges:
        d = (v[0] - u[0], v[1] - u[1])
        L0 = a * u[0] + b * u[1] + c
        Ld = a * d[0] + b * d[1]
        if Ld == 0:
            if L0 == 0:
                return ("EDGE", u, v)
            continue
        s = -L0 / Ld
        if 0 <= s <= 1:
            pts.add((u[0] + s * d[0], u[1] + s * d[1]))
    pts = sorted(pts)
    if len(pts) == 0:
        return None
    if len(pts) == 1:
        return ("TANGENT", pts[0], pts[0])
    if len(pts) == 2:
        return ("SEG", pts[0], pts[1])
    raise AssertionError(f"impossible: {len(pts)} boundary points")


def seg_param(P1, P2, X):
    """Exact parameter s with X = P1 + s(P2-P1) (X on the line)."""
    dx, dy = P2[0] - P1[0], P2[1] - P1[1]
    if dx != 0:
        return (X[0] - P1[0]) / dx
    return (X[1] - P1[1]) / dy


def seg_point(P1, P2, s):
    return (P1[0] + s * (P2[0] - P1[0]), P1[1] + s * (P2[1] - P1[1]))


def line_meet(l1, l2):
    a1, a2, c1 = l1
    b1, b2, c2 = l2
    det = a1 * b2 - a2 * b1
    if det == 0:
        return None
    return ((a2 * c2 - c1 * b2) / det, (c1 * b1 - a1 * c2) / det)


def in_box(p):
    return (BOXLO <= p[0] <= BOXHI) and (BOXLO <= p[1] <= BOXHI)


# ------------------------------------------------------- ground truth ----

def ground_truth_mine(netk, deep_eval_nets=()):
    """My own ground truth for net fc1.random_net(netk).
    Table path for all walls; value path (net_eval) added when netk
    is in deep_eval_nets.  Returns a dict."""
    net, _ = fc1.random_net(netk)
    rep = reps.build(net)
    region = rep["region"]
    walls = list(region["walls"])
    table = region["table"]
    terms = region["terms"]
    W = len(walls)

    def pattern_at(p, skip_onwall_check=False):
        pi = 0
        onwall = False
        for d, (a1, a2, c) in enumerate(walls):
            v = a1 * p[0] + a2 * p[1] + c
            pi = (pi << 1) | (1 if v >= 0 else 0)   # fc1 convention
            if v == 0:
                onwall = True
        if not skip_onwall_check and onwall:
            return None
        return pi

    def table_jump(d, p):
        """Two-sided gradient jump across wall d at p (p on wall d,
        off every other wall line).  None if a side is unroutable."""
        pi = pattern_at(p, skip_onwall_check=True)
        bit = 1 << (W - 1 - d)
        if pi not in table or (pi ^ bit) not in table:
            return None
        g1 = terms[table[pi]][0]
        g0 = terms[table[pi ^ bit]][0]
        return (g1[0] - g0[0], g1[1] - g0[1])

    def value_jump(d, p):
        """Value-level jump recovery at p on wall d (p off other
        lines).  Returns (sigma, nrm, tang) with
          sigma = one-sided value discontinuity (should be 0),
          nrm   = (a,b) . jump  (nonzero <-> functional),
          tang  = (b,-a) . jump (nonzero <-> NOT perpendicular).
        Uses reps.net_eval only."""
        a, b, c = walls[d]
        n = (a, b)
        tv = (b, -a)
        # margins
        m = None
        M1 = M2 = F(0)
        for i, (a1, a2, c1) in enumerate(walls):
            if i == d:
                continue
            v = a1 * p[0] + a2 * p[1] + c1
            assert v != 0, "sample point on another wall line"
            m = abs(v) if m is None else min(m, abs(v))
            M1 = max(M1, abs(a1 * a + a2 * b))
            M2 = max(M2, abs(a1 * b - a2 * a))
        # box margin (min slack of the 4 probe points)
        def box_slack(delta, eta):
            sl = None
            for sgn1 in (2, 1, -1, -2):
                for sgn2 in (1, -1):
                    qx = p[0] + sgn1 * delta * a + sgn2 * eta * b
                    qy = p[1] + sgn1 * delta * b - sgn2 * eta * a
                    for (q, lo, hi) in ((qx, BOXLO, BOXHI),
                                       (qy, BOXLO, BOXHI)):
                        sl2 = min(hi - q, q - lo)
                        sl = sl2 if sl is None else min(sl, sl2)
            return sl

        delta = eta = None
        # pick the largest dyadic that fits: margins > 0 strictly
        for k in range(1, 40):
            d_try = eta_try = F(1, 2 ** k)
            if 2 * d_try * M1 + 2 * eta_try * M2 < m / 4:
                if box_slack(d_try, eta_try) > 0:
                    delta = d_try
                    eta = eta_try
                    break
        assert delta is not None, "no admissible probe scale"

        def fev(q):
            return reps.net_eval(net, q)

        # one-sided values at scales delta and 2*delta (all four points
        # in the two adjacent cells): D(s) = sigma + s*(g+ + g-).n
        fpP1 = fev((p[0] + delta * a, p[1] + delta * b))
        fpP2 = fev((p[0] + 2 * delta * a, p[1] + 2 * delta * b))
        fpM1 = fev((p[0] - delta * a, p[1] - delta * b))
        fpM2 = fev((p[0] - 2 * delta * a, p[1] - 2 * delta * b))
        D1 = fpP1 - fpM1
        D2 = fpP2 - fpM2
        sigma = 2 * D1 - D2            # value discontinuity (want 0)
        gplus_n = (fpP2 - fpP1) / delta    # g+ . n
        gminus_n = (fpM1 - fpM2) / delta   # g- . n
        nrm = gplus_n - gminus_n           # JUMP . n
        # tangential one-sided quotients (pairs inside each cell)
        qP = (p[0] + delta * a + eta * b, p[1] + delta * b - eta * a)
        qP0 = (p[0] + delta * a, p[1] + delta * b)
        qM = (p[0] - delta * a - eta * b, p[1] - delta * b + eta * a)
        qM0 = (p[0] - delta * a, p[1] - delta * b)
        gplus_t = (fev(qP) - fev(qP0)) / eta   # g+ . tv
        gminus_t = (fev(qM0) - fev(qM)) / eta  # g- . tv
        tang = gplus_t - gminus_t               # JUMP . tv
        return (sigma, nrm, tang)

    # duplicate-wall check (a wall coincidence would break the
    # subsegment/completeness argument)
    seen = {}
    dupes = []
    for d, ln in enumerate(walls):
        key = prim_norm(ln[0], ln[1])
        c_norm = (key[0] * ln[2] / ln[0] if ln[0] != 0
                  else key[1] * ln[2] / ln[1])
        k2 = (key, c_norm)
        if k2 in seen:
            dupes.append((seen[k2], d))
        seen[k2] = d

    segs = [line_box_segment(w) for w in walls]
    onbox = [d for d in range(W) if segs[d] is not None]

    cuts = {d: set() for d in onbox}
    corners = set()
    for i, di in enumerate(onbox):
        for dj in onbox[i + 1:]:
            P = line_meet(walls[di], walls[dj])
            if P is not None and in_box(P):
                s1 = seg_param(segs[di][1], segs[di][2], P)
                s2 = seg_param(segs[dj][1], segs[dj][2], P)
                if 0 <= s1 <= 1 and 0 <= s2 <= 1:
                    cuts[di].add(s1)
                    cuts[dj].add(s2)
                    corners.add(P)

    wallrec = []
    for d in range(W):
        line = walls[d]
        rec = {"line": [str(line[0]), str(line[1]), str(line[2])],
               "on_box": segs[d] is not None}
        if segs[d] is None:
            rec.update({"off_box": True, "kind": segs[d],
                        "functional": None})
            wallrec.append(rec)
            continue
        kind, P1, P2 = segs[d]
        ss = sorted({F(0), F(1)} | cuts[d])
        dx, dy = P2[0] - P1[0], P2[1] - P1[1]
        len2 = dx * dx + dy * dy
        if len2 == 0:
            ss = []          # zero-length (tangent) segment: no subsegs
        subs = [(ss[i], ss[i + 1]) for i in range(len(ss) - 1)
                if ss[i + 1] > ss[i]]
        functional = False
        n_zero_sub = 0
        subrec = []
        for (u, v) in subs:
            jumps = []
            for kk in range(1, 6):
                s = u + (v - u) * F(kk, 6)
                p = seg_point(P1, P2, s)
                j = table_jump(d, p)
                assert j is not None, f"unroutable side net {netk} w{d}"
                jumps.append(j)
            nz = any(j != (F(0), F(0)) for j in jumps)
            perp = all(j[0] * line[1] - j[1] * line[0] == 0
                       for j in jumps)
            const = len(set(jumps)) == 1
            if nz:
                functional = True
            else:
                n_zero_sub += 1
            subrec.append({"u": str(u), "v": str(v), "nz": nz,
                           "perp": perp, "const": const,
                           "jumps": [[str(x) for x in j]
                                     for j in jumps],
                           "len2": str(
                               (v - u) * (v - u) * len2)})
        rec.update({"off_box": False, "kind": kind, "len2": str(len2),
                    "n_subseg": len(subs), "n_zero_jump_subseg":
                    n_zero_sub, "functional": functional,
                    "subsegments": subrec})
        wallrec.append(rec)

    deep = None
    if netk in deep_eval_nets:
        deep = []
        for d in range(W):
            if segs[d] is None:
                continue
            kind, P1, P2 = segs[d]
            ss = sorted({F(0), F(1)} | cuts[d])
            subs = [(ss[i], ss[i + 1]) for i in range(len(ss) - 1)
                    if ss[i + 1] > ss[i]]
            for (u, v) in subs:
                for kk in range(1, 6):
                    s = u + (v - u) * F(kk, 6)
                    p = seg_point(P1, P2, s)
                    sig, nrm, tang = value_jump(d, p)
                    tj = table_jump(d, p)
                    a, b, c = walls[d]
                    tnrm = tj[0] * a + tj[1] * b
                    ttang = tj[0] * b - tj[1] * a
                    deep.append({
                        "wall": d, "u": str(u), "v": str(v), "k": kk,
                        "sigma": str(sig), "nrm": str(nrm),
                        "tang": str(tang), "table_nrm": str(tnrm),
                        "table_tang": str(ttang)})
    n_func = sum(1 for r in wallrec
                 if r["on_box"] and r["functional"])
    n_dead = sum(1 for r in wallrec
                 if r["on_box"] and not r["functional"])
    n_off = sum(1 for r in wallrec if r.get("off_box"))
    return {"net": netk, "n_walls": W, "n_onbox": len(onbox),
            "n_functional": n_func, "n_dead_on_box": n_dead,
            "n_off_box": n_off, "n_corners": len(corners),
            "duplicates": dupes, "walls": wallrec, "deep": deep,
            "num_walls": [[str(x) for x in w] for w in walls]}


def func_len_of(rec):
    """Functional extent length (float) + exact per-piece len2."""
    import math
    tot = 0.0
    pieces = []
    for s in rec["subsegments"]:
        if s["nz"]:
            l2 = F(s["len2"])
            pieces.append(s["len2"])
            tot += math.sqrt(float(l2))
    return tot, pieces
