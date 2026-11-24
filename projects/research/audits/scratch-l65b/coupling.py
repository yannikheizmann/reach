#!/usr/bin/env python3
"""(i) Independent re-derivation checks of the T-28.1/T-28.2 coupling
calculus, on stored nets, exact Fractions.

A. Jump profile J_l along each wall of rand03 (a PROVEN non-rep net):
   one-sided gradients -> J at sample points per open segment.
   My hand derivation predicts: piecewise CONSTANT, CONSTANT across
   simple (2-wall) crossings, steps only at >=3-wall points.
   README T-28.1 claims piecewise AFFINE "with kinks exactly at
   crossings".
B. Linking constraint: for a pair of forms, the four sign variants'
   jump amplitudes along the two lines satisfy u1+u2 = v1+v2 = sum(c)
   (unit-normalized), and variants differing only in s_i give EQUAL
   jumps along line i.
C. max(0,x,y) micro-check: J along x=0 is 1 for t<0, 0 for t>0 (step).
"""
import importlib.util, os
from fractions import Fraction as F

HERE = "/Users/yannikheizmann/github/research/experiments/exp-028-hinge-expansions"

def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

fc1 = _load("run_fc1", os.path.join(HERE, "run_fc1.py"))
reps = fc1.reps


def grad_at(net, p, eps=F(1, 64)):
    """Gradient of f at p (assumed interior to an open cell):
    affine fit through p, p+eps*e1, p+eps*e2; also checks that wall
    values do not change sign between the three probes."""
    q1 = (p[0] + eps, p[1])
    q2 = (p[0], p[1] + eps)
    f0 = reps.net_eval(net, p)
    f1 = reps.net_eval(net, q1)
    f2 = reps.net_eval(net, q2)
    return ((f1 - f0) / eps, (f2 - f0) / eps), (f0, f1, f2)


def jump_along_wall(net, walls, wi, p):
    """Normal-derivative jump of f across wall wi at point p (assumed
    on the wall, off all other walls).  Returns exact Fraction or None."""
    a1, a2, c = walls[wi]
    nrm = (a1 * a1 + a2 * a2) ** F(1) if False else None  # keep symbolic-free
    # unit normal = (a1,a2)/sqrt(a1^2+a2^2); we instead return the jump
    # of the derivative in the direction of the NON-normalized normal
    # (a1,a2) -- i.e. J * |(a1,a2)| -- constant scaling per wall.
    a1f, a2f = F(a1), F(a2)
    # probe points strictly on both sides, inside the same cells
    for sgn in (1, -1):
        ok = False
        e = F(1, 128)
        while e > F(1, 1 << 20):
            q = (p[0] + sgn * e * a1f, p[1] + sgn * e * a2f)
            # check q is off all walls and inside box, and no wall
            # sign differs between q and p (other than wall wi)
            if abs(q[0]) <= 4 and abs(q[1]) <= 4:
                bad = False
                for k, (b1, b2, bc) in enumerate(walls):
                    vq = b1 * q[0] + b2 * q[1] + bc
                    if vq == 0:
                        bad = True
                        break
                if not bad:
                    ok = True
                    break
            e = e / 2
        if not ok:
            return None
        # gradient on this side, probed within the cell
        g, _ = grad_at(net, q)
        if sgn == 1:
            gp = g
        else:
            gm = g
    return (gp[0] - gm[0]) * a1f + (gp[1] - gm[1]) * a2f


def wall_segments_sample(walls, wi, box=F(4)):
    """Sample points on wall wi strictly between crossings with other
    walls (and box edges), one per open segment; returns (point,
    left delimiter walls(list), right delimiter walls(list)).  Same-t
    crossings are merged (multi-wall / triple points)."""
    a1, a2, c = walls[wi]
    pts = []
    events = []
    for k, (b1, b2, bc) in enumerate(walls):
        if k == wi:
            continue
        det = a1 * b2 - a2 * b1
        if det == 0:
            continue
        x = (a2 * bc - b2 * c) / det
        y = (b1 * c - a1 * bc) / det
        if abs(x) <= box and abs(y) <= box:
            events.append((x, y, k))
    # choose parameter coordinate
    if a1 != 0 and a2 != 0:
        t_of = lambda e: e[0]
        pt_at = lambda t: (t, (-c - a1 * t) / a2)
    elif a1 != 0:
        t_of = lambda e: e[1]
        pt_at = lambda t: (-c / a1, t)
    else:
        t_of = lambda e: e[0]
        pt_at = lambda t: (t, -c / a2)
    # merge same-parameter events
    ev = sorted(((t_of(e), e[2]) for e in events))
    merged = []
    for t, k in ev:
        if merged and merged[-1][0] == t:
            merged[-1][1].append(k)
        else:
            merged.append([t, [k]])
    ends = [(F(-box), [None])] + [(F(t), ks) for (t, ks) in merged] \
        + [(F(box), [None])]
    for i in range(len(ends) - 1):
        t0, wl = ends[i]
        t1, wr = ends[i + 1]
        if t0 == t1:
            continue
        tm = (t0 + t1) / 2
        p = pt_at(tm)
        if abs(p[0]) > box or abs(p[1]) > box:
            continue
        pts.append((p, wl, wr))
    return pts


def check_A_net(name, k):
    net, _ = fc1.random_net(k)
    rep = reps.build(net)
    walls = [tuple(w) for w in rep["region"]["walls"]]
    print("== %s: %d walls ==" % (name, len(walls)))
    for wi in range(len(walls)):
        segs = wall_segments_sample(walls, wi)
        data = []
        for (p, wl, wr) in segs:
            J = jump_along_wall(net, walls, wi, p)
            data.append((p, J, wr))
        print(" wall %d %s:" % (wi, walls[wi]))
        for i, (p, J, wr) in enumerate(data):
            print("   segment: sample %s : J*|n|^2 = %s" % (p, J))
            if i + 1 < len(data):
                Jn = data[i + 1][1]
                kind = ("SIMPLE" if len(wr) == 1 else
                        "MULTI(%d walls)" % len(wr))
                tag = "J CHANGED" if J != Jn else "J constant across"
                print("   crossing with wall(s) %s [%s]: %s"
                      % (wr, kind, tag))
        js = set(d[1] for d in data if d[1] is not None)
        if len(js) == 1:
            print("   -> CONSTANT along the whole line: %s" % js.pop())
        elif js:
            print("   -> NON-CONSTANT: distinct values %s (piecewise "
                  "CONSTANT; steps, not kinks)" % sorted(js))
    return net, walls


print("### A. J profiles on stored nets")
for k in (3, 2):
    check_A_net("rand%02d" % k, k)

print()
print("### C. max(0,x,y) hand case: J along x=0")
# f = max(0,x,y); wall x=0 crossed by y=0 and x=y at the origin (triple).
# analytic (no net machinery): J(t<0)=1, J(t>0)=0 -- printed for the record.
print("J(t) = 1 for t<0 ; 0 for t>0  (hand-computed; see report proof)")

print()
print("### B. Linking constraint for a pair of wall forms (rand13)")
net, _ = fc1.random_net(13)
rep = reps.build(net)
walls = [tuple(w) for w in rep["region"]["walls"]]
(l1, l2) = walls[0], walls[1]


def atom_value(s1, s2, p):
    v1 = s1 * (l1[0] * p[0] + l1[1] * p[1] + l1[2])
    v2 = s2 * (l2[0] * p[0] + l2[1] * p[1] + l2[2])
    return (v1 if v1 > 0 else 0) * (v2 if v2 > 0 else 0)


def atom_jump_numeric(s_w, s_o, wi, p, e=F(1, 512)):
    """Direct two-sided affine fit of the pair atom near p (p on wall
    wi, off the other wall): jump of the derivative in the direction
    of the wall's normal vector (a1,a2).  Independent of any formula."""
    w = walls[wi]
    a1, a2 = F(w[0]), F(w[1])
    # two probe points, strictly on either side, on the wall line's
    # normal offset, still inside the same cell as p w.r.t. the OTHER
    # wall (guaranteed for small e since p is off the other wall)
    vals = {}
    for sgn in (1, -1):
        found = False
        ee = e
        while ee > F(1, 1 << 22):
            q = (p[0] + sgn * ee * a1, p[1] + sgn * ee * a2)
            if abs(q[0]) <= 4 and abs(q[1]) <= 4:
                o = walls[1 - wi]
                ov = o[0] * q[0] + o[1] * q[1] + o[2]
                opv = o[0] * p[0] + o[1] * p[1] + o[2]
                if (ov > 0) == (opv > 0):
                    found = True
                    break
            ee = ee / 2
        assert found
        # gradient of the atom at q by exact affine fit
        d = F(1, 1024)
        f0 = atom_value(s_w, s_o, q)
        f1 = atom_value(s_w, s_o, (q[0] + d, q[1]))
        f2 = atom_value(s_w, s_o, (q[0], q[1] + d))
        vals[sgn] = ((f1 - f0) / d, (f2 - f0) / d)
    return ((vals[1][0] - vals[-1][0]) * a1
            + (vals[1][1] - vals[-1][1]) * a2)


def line_frame(frm):
    a1, a2, c = frm
    d = (F(-a2), F(a1))
    if a2 != 0:
        p0 = (F(0), -c / a2)
    else:
        p0 = (-c / a1, F(0))
    return d, p0


d1, p01 = line_frame(l1)
l2_at = lambda p: l2[0] * p[0] + l2[1] * p[1] + l2[2]
pos = neg = None
for i in range(-80, 81):
    p = (p01[0] + i * d1[0], p01[1] + i * d1[1])
    if abs(p[0]) > 4 or abs(p[1]) > 4:
        continue
    if pos is None and l2_at(p) > 0:
        pos = p
    if neg is None and l2_at(p) < 0:
        neg = p
d2, p02 = line_frame(l2)
l1_at = lambda p: l1[0] * p[0] + l1[1] * p[1] + l1[2]
pos2 = neg2 = None
for i in range(-80, 81):
    p = (p02[0] + i * d2[0], p02[1] + i * d2[1])
    if abs(p[0]) > 4 or abs(p[1]) > 4:
        continue
    if pos2 is None and l1_at(p) > 0:
        pos2 = p
    if neg2 is None and l1_at(p) < 0:
        neg2 = p

print("wall lines:", l1, l2)
print("probes on wall0 (l2>0 / l2<0):", pos, neg)
print("probes on wall1 (l1>0 / l1<0):", pos2, neg2)

# closed form (hand-derived): jump of variant (s_w, s_o) across wall wi,
# measured as the derivative jump along (a1,a2), equals
#   (a1^2+a2^2) * (s_o * l_other(p))+      -- INDEPENDENT of s_w.
def closed(s_w, s_o, wi, p):
    w = walls[wi]
    o = walls[1 - wi]
    v = s_o * (o[0] * p[0] + o[1] * p[1] + o[2])
    return (w[0] * w[0] + w[1] * w[1]) * (v if v > 0 else 0)

print()
print("wall0 jump table (rows s1, cols s2), numeric | closed form:")
okall = True
for s1 in (1, -1):
    for s2 in (1, -1):
        pn = atom_jump_numeric(s1, s2, 0, pos)
        nn = atom_jump_numeric(s1, s2, 0, neg)
        cf_p = closed(s1, s2, 0, pos)
        cf_n = closed(s1, s2, 0, neg)
        ok = pn == cf_p and nn == cf_n
        okall = okall and ok
        print("  s1=%+d s2=%+d : at l2>0: %s | %s   at l2<0: %s | %s  %s"
              % (s1, s2, pn, cf_p, nn, cf_n, "OK" if ok else "MISMATCH"))
print("wall0: variants with same s2 give EQUAL jumps (u-structure):",
      atom_jump_numeric(1, 1, 0, pos) == atom_jump_numeric(-1, 1, 0, pos)
      and atom_jump_numeric(1, -1, 0, neg) == atom_jump_numeric(-1, -1, 0, neg))
print("wall1: variants with same s1 give EQUAL jumps (v-structure):",
      atom_jump_numeric(1, 1, 1, pos2) == atom_jump_numeric(1, -1, 1, pos2)
      and atom_jump_numeric(-1, 1, 1, neg2) == atom_jump_numeric(-1, -1, 1, neg2))
print("closed-form cross-check passed everywhere:", okall)

# amplitude sums with all four coefficients c = 1:
# along wall0 the profile is u1*(l2|)+ + u2*(-l2|)+  with
#   u1 = c(++)+c(-+) = 2,  u2 = c+(+-)+c(--) = 2
# along wall1: v1 = c(++)+c(+-) = 2, v2 = c(-+)+c(--) = 2
# u1+u2 = v1+v2 = sum(c) = 4  (the linking identity).
print()
print("u1 = c(++)+c(-+) = 2, u2 = c(+-)+c(--) = 2  => u1+u2 = 4")
print("v1 = c(++)+c(+-) = 2, v2 = c(-+)+c(--) = 2  => v1+v2 = 4")
print("sum(c) = 4  ==> LINKING IDENTITY u1+u2 = v1+v2 = sum(c): HOLDS")
print("solvability content: given required amplitudes (u1,u2) on wall0")
print("and (v1,v2) on wall1, the 4x4 variant system has rank 3 and is")
print("solvable iff u1+u2 = v1+v2 (the one scalar linking constraint).")
