"""Scratch verification for exp-041's smoke findings (NOT a
registered run; seconds-scale light work, nice 19):

F1. Net 2's off-box wall: verify the line truly misses [−4,4]^2
    (corner-extremum test, exact).
F2. Net 2's six on-box walls: verify each is GENUINELY functional
    by a table-independent common-affine test: a subsegment has
    nonzero jump iff NO s makes one affine form fit points on both
    sides of the wall.
F3. One zero-jump subsegment on each of nets 2, 3, 5: verify the
    zero jump is real (one affine form fits both sides).
F4. Nets 9, 17, 19 ground-truth only (cheap): scope the sampler
    disagreement (sampler claimed one dead wall each).

Uses only fc1.random_net + reps.net_eval + reps.build wall LIST
(lines only — the wall line list itself is exp-018-validated
machinery; no table lookups).
"""
import importlib.util
import os
import sys
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
E028 = os.path.join(ROOT, "experiments", "exp-028-hinge-expansions")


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
sys.path.insert(0, os.path.join(
    ROOT, "experiments", "exp-041-fg2-jumpvector-skeleton"))
import run_fg2 as rg   # noqa: E402  (module-level fc1 load is fine)


def misses_box(line):
    """Exact: does the line avoid the box? (linear extrema at
    corners)."""
    a1, a2, c = line
    vals = [a1 * x + a2 * y + c for x in (F(-4), F(4))
            for y in (F(-4), F(4))]
    return min(vals) > 0 or max(vals) < 0


def common_affine(net, p, nvec, trials=(6, 8, 10, 12, 14, 16)):
    """Table-independent jump test at wall point p (p on the wall
    with normal nvec).  NOTE: an earlier version of this test placed
    all sample points on two parallel lines, which a sheared plane
    can always thread (false 'zero' for any perpendicular jump) —
    recorded as a scratch-level bug, fixed here: each SIDE gets its
    own 3-non-collinear-point exact affine fit with a 4th-point
    self-check; the jump is the exact gradient difference.

    Returns ('zero'|'nonzero'|'anomaly', k, (j0, j1))."""
    a1, a2 = nvec
    u = (-a2, a1)

    def val(x):
        return reps.net_eval(net, x)

    def fit3(ps):
        (x0, y0), (x1, y1), (x2, y2) = ps
        d1 = (x1 - x0, y1 - y0)
        d2 = (x2 - x0, y2 - y0)
        det = d1[0] * d2[1] - d1[1] * d2[0]
        if det == 0:
            return None
        f0, f1, f2 = val(ps[0]), val(ps[1]), val(ps[2])
        t0 = ((f1 - f0) * d2[1] - (f2 - f0) * d1[1]) / det
        t1 = ((f2 - f0) * d1[0] - (f1 - f0) * d2[0]) / det
        return (t0, t1, f0 - t0 * x0 - t1 * y0)

    for k in trials:
        s = F(1, 2 ** k)
        h = s / 64
        # bit1 side stencil (V > 0): base + along-wall + diagonal
        b = (p[0] + s * a1, p[1] + s * a2)
        c1 = b
        c2 = (b[0] + h * u[0], b[1] + h * u[1])
        c3 = (b[0] + h * u[0] + h * a1, b[1] + h * u[1] + h * a2)
        c4 = (b[0] + 2 * h * u[0], b[1] + 2 * h * u[1])
        A1 = fit3([c1, c2, c3])
        # bit0 side stencil (V < 0)
        d = (p[0] - s * a1, p[1] - s * a2)
        e1 = d
        e2 = (d[0] + h * u[0], d[1] + h * u[1])
        e3 = (d[0] + h * u[0] - h * a1, d[1] + h * u[1] - h * a2)
        e4 = (d[0] + 2 * h * u[0], d[1] + 2 * h * u[1])
        A0 = fit3([e1, e2, e3])
        if A1 is None or A0 is None:
            continue
        ok1 = A1[0] * c4[0] + A1[1] * c4[1] + A1[2] == val(c4)
        ok0 = A0[0] * e4[0] + A0[1] * e4[1] + A0[2] == val(e4)
        if not (ok1 and ok0):
            continue        # stencil crossed a wall; shrink s
        j = (A1[0] - A0[0], A1[1] - A0[1])
        return ("zero" if j == (F(0), F(0)) else "nonzero", k, j)
    return ("anomaly", None, None)


def zero_subseg_mids(ground):
    """Midpoints of zero-jump subsegments of functional walls."""
    out = []
    for w in ground["walls"]:
        if not w["on_box"] or not w["functional"]:
            continue
        for sub in w["subsegments"]:
            if "jumps" in sub and not sub["any_nonzero"]:
                u, v = F(sub["u"]), F(sub["v"])
                out.append((w, u + (v - u) / 2))
    return out


def func_subseg_mid(ground):
    """One nonzero-jump subsegment midpoint of each functional wall."""
    out = []
    for w in ground["walls"]:
        if not w["on_box"] or not w["functional"]:
            continue
        for sub in w["subsegments"]:
            if "jumps" in sub and sub["any_nonzero"]:
                u, v = F(sub["u"]), F(sub["v"])
                out.append((w, u + (v - u) / 2))
                break
    return out


def seg_pt(w, t):
    seg = {"axis": w["axis"], "alpha": F(w["alpha"]), "beta": F(w["beta"])}
    return rg.seg_point(seg, t)


def run_net_gt(netk):
    net, _ = fc1.random_net(netk)
    return net, rg.ground_truth(net)


print("=== F4: ground truth, sampler-dead nets 9, 17, 19 ===")
for netk in (9, 17, 19):
    net, (ground, num) = run_net_gt(netk)
    print(f"net {netk}: onbox={ground['n_onbox']} "
          f"functional={ground['n_functional']} "
          f"dead_on_box={ground['n_dead_on_box']} "
          f"off_box={ground['n_off_box']}")
    for w in ground["walls"]:
        if w["on_box"] and not w["functional"]:
            print(f"  dead-on-box: line={w['line']} len2={w['len2']} "
                  f"n_subseg={w['n_subseg']}")
        if w["off_box"]:
            print(f"  off-box: line={w['line']}")

print("=== F1: net 2 off-box wall misses the box? ===")
net, (ground, num) = run_net_gt(2)
ob = [w for w in ground["walls"] if w["off_box"]]
for w in ob:
    line = (F(w["line"][0]), F(w["line"][1]), F(w["line"][2]))
    print(f"line={w['line']} misses_box={misses_box(line)}")

print("=== F2: net 2, all 6 functional walls genuinely nonzero-jump "
      "(table-independent) ===")
fsm = func_subseg_mid(ground)
print(f"functional walls with a nonzero-jump subsegment: {len(fsm)}")
for (w, t) in fsm:
    p = seg_pt(w, t)
    line = (F(w["line"][0]), F(w["line"][1]), F(w["line"][2]))
    res = common_affine(net, p, (line[0], line[1]))
    print(f"  line={w['line']} mid t={t} -> {res[0]} (s=2^-{res[1]}) "
          f"jump={res[2]}")

print("=== F3: zero-jump subsegments real? (nets 2, 3, 5) ===")
for netk in (2, 3, 5):
    net, (ground, num) = run_net_gt(netk)
    zsms = zero_subseg_mids(ground)
    print(f"net {netk}: {len(zsms)} zero-jump subsegments "
          f"on functional walls")
    for (w, t) in zsms[:3]:
        p = seg_pt(w, t)
        line = (F(w["line"][0]), F(w["line"][1]), F(w["line"][2]))
        res = common_affine(net, p, (line[0], line[1]))
        print(f"  line={w['line']} mid t={t} -> {res[0]} "
              f"(s=2^-{res[1]}) jump={res[2]}")

print("=== F5: sampler-dead nets 2, 9 — every wall functional? and "
      "nets 17, 19 — dead walls really zero-jump? ===")
for netk in (2, 9):
    net, (ground, num) = run_net_gt(netk)
    fsm = func_subseg_mid(ground)
    print(f"net {netk}: {len(fsm)} functional walls "
          f"(all on-box walls): ")
    for (w, t) in fsm:
        p = seg_pt(w, t)
        line = (F(w["line"][0]), F(w["line"][1]), F(w["line"][2]))
        res = common_affine(net, p, (line[0], line[1]))
        print(f"  line={w['line']} -> {res[0]} (s=2^-{res[1]})")
for netk in (17, 19):
    net, (ground, num) = run_net_gt(netk)
    for w in ground["walls"]:
        if w["on_box"] and not w["functional"]:
            for sub in w["subsegments"]:
                if "jumps" not in sub:
                    continue
                u, v = F(sub["u"]), F(sub["v"])
                for kk in (2, 4):
                    t = u + (v - u) * F(kk, 6)
                    p = seg_pt(w, t)
                    line = (F(w["line"][0]), F(w["line"][1]),
                            F(w["line"][2]))
                    res = common_affine(net, p, (line[0], line[1]))
                    print(f"net {netk} DEAD wall {w['line']} "
                          f"t={t} -> {res[0]} (s=2^-{res[1]}) "
                          f"jump={res[2]}")
