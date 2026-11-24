"""Item (vii)+(ix): find #80 geometry. Locate the two term-sharing
comps' cells, the separating band, the midpath 1/7 non-affine point
(genuine band or vertex-touch?), and exhibit the separating wall
segment with its term jump. Exact Fractions; frozen machinery."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
from fractions import Fraction as F

fd27 = load_machinery()
rp = fd27.rp; reps = fd27.reps

net80 = rp.Net([2, 2, 2, 1], [
    ([[F(1), F(-2)], [F(1), F(0)]], [F(0), F(-1)]),
    ([[F(-1), F(0)], [F(-2), F(-2)]], [F(1), F(1)]),
    ([[F(1), F(-1)]], [F(0)]),
])
region = reps.build(net80)["region"]
walls = region["walls"]; terms = region["terms"]
print("pieces", region["pieces"], "distinct terms", len(set(map(tuple, terms))))
print("walls:")
for w in walls: print("   ", [str(x) for x in w])
sh = shared_terms(region)
print("shared terms:", {term_str(t): c for t, c in sh.items()})

zof = lambda x: (F(1)*x[0] - 2*x[1] + 0, x[0] - 1)          # inner preacts z1,z2
uof = lambda x: (-zof(x)[0] + 1, -2*zof(x)[0] - 2*zof(x)[1] + 1)  # NOT relu-masked; use forward() for truth

for t, comps in sh.items():
    for ci in comps:
        w = comp_witness(region, ci, net80)
        pre, f = forward(net80, w)
        (z, u) = pre
        print("comp %d witness %s: z=(%s,%s) u=(%s,%s) f=%s term=%s"
              % (ci, (str(w[0]), str(w[1])), z[0], z[1], u[0], u[1], f,
                 term_str(terms[ci])))

# --- midpath reproduction (frozen convention: witnesses wa, wb from
# the frozen script's cell_witnesses -> recompute both, then k/8 path)
# use comp-witnesses found above; but the frozen script used
# cell_witnesses(pats[0])[0] (a cell VERTEX). Reproduce the vertex logic:
from itertools import combinations
def cell_witnesses(pattern):
    cons = [((F(1), F(0)), F(4)), ((F(-1), F(0)), F(4)),
            ((F(0), F(1)), F(4)), ((F(0), F(-1)), F(4))]
    for d, (a, b, c) in enumerate(walls):
        bit = (pattern >> (len(walls) - 1 - d)) & 1
        if bit:
            cons.append(((-a, -b), c))
        else:
            cons.append(((a, b), -c))
    pts = []
    for (c1, c2) in combinations(cons, 2):
        (a1, b1), (a2, b2) = c1, c2
        det = a1[0] * a2[1] - a1[1] * a2[0]
        if det == 0: continue
        px = (b1 * a2[1] - a1[1] * b2) / det
        py = (a1[0] * b2 - b1 * a2[0]) / det
        if all(q[0][0] * px + q[0][1] * py <= q[1] for q in cons):
            pts.append((px, py))
    trip = None
    for (p1, p2, p3) in combinations(sorted(set(pts)), 3):
        dd = (p2[0]-p1[0])*(p3[1]-p1[1]) - (p2[1]-p1[1])*(p3[0]-p1[0])
        if dd != 0:
            trip = (p1, p2, p3); break
    assert trip is not None
    return trip

comps = list(sh.values())[0]
wa = cell_witnesses(sorted(region["piece_patterns"][comps[0]])[0])[0]
wb = cell_witnesses(sorted(region["piece_patterns"][comps[1]])[0])[0]
print("frozen-convention witnesses:", (str(wa[0]), str(wa[1])), (str(wb[0]), str(wb[1])))
(g, c0) = terms[comps[0]]
nonaff = []
for k in range(1, 8):
    p = (wa[0] + (wb[0]-wa[0]) * F(k, 8), wa[1] + (wb[1]-wa[1]) * F(k, 8))
    fv = forward(net80, p)[1]
    if fv != g[0]*p[0] + g[1]*p[1] + c0:
        nonaff.append((k, p, fv))
print("midpath non-affine interior points: %d/7 -> %s"
      % (len(nonaff), [(k, str(fv)) for k, p, fv in nonaff]))

# dense scan of the whole path: where does f differ from 0?
diffs = []
for k in range(0, 801):
    t = F(k, 800)
    p = (wa[0] + (wb[0]-wa[0]) * t, wa[1] + (wb[1]-wa[1]) * t)
    fv = forward(net80, p)[1]
    if fv != 0:
        diffs.append(t)
print("path t in [0,1]: f != 0 on %d/801 sampled pts; t-range [%s, %s]"
      % (len(diffs), diffs[0] if diffs else None, diffs[-1] if diffs else None))

# the bad midpoint: locate it in (z1, z2) and exhibit the band around it
for k, p, fv in nonaff:
    z = zof(p)
    print("nonaffine k=%d at x=(%s,%s): z1=%s z2=%s f=%s" %
          (k, p[0], p[1], z[0], z[1], fv))
    # perpendicular probes: is f != 0 on a 2D band here?
    d = (wb[0]-wa[0], wb[1]-wa[1])
    nrm = (d[1], -d[0])
    band = 0
    for s in (-3, -2, -1, 1, 2, 3):
        q = (p[0] + s*F(1,8)*nrm[0], p[1] + s*F(1,8)*nrm[1])
        if forward(net80, q)[1] != 0:
            band += 1
    print("   perpendicular probes with f!=0: %d/6" % band)

# --- exhibit the separating band: {0 < z1 < 1, z2 <= 0}
print("\nband {0<z1<1, z2<=0}: f strictly positive on a grid:")
mx = 0
for i in range(-8, 9):
    z1 = F(i, 8)
    if not (0 < z1 < 1): continue
    for z2 in [F(-2), F(-1), F(0)]:
        x = (z2 + 1, (z2 + 1 - z1) / 2)   # invert z1=x1-2x2, z2=x1-1
        f = forward(net80, x)[1]
        exp = z1 if z1 < F(1,2) else 1 - z1
        assert f == exp, (x, f, exp)
        mx = max(mx, f)
print("   verified f = z1 (z1<1/2) resp. 1-z1 (z1>1/2) at 24 pts; max f = %s" % mx)

# --- the separating wall segment with its term jump:
# wall z1 = 1 (line x1 - 2x2 = 1), segment with z2 <= 0 (x1 <= 1):
print("\nwall segment on line x1-2x2=1, x1<=1 (z2<=0):")
p = (F(0), F(-1, 2))   # z1 = 0-2(-1/2) = 1, z2 = -1
for s, tag in ((F(1, 50), "z1>1 side (comp 4)"), (F(-1, 50), "z1<1 side (band)")):
    q = (p[0] + s*1, p[1] + s*(-2))
    pre, f = forward(net80, q)
    print("   %s: x=(%s,%s) f=%s u=%s" % (tag, q[0], q[1], f,
          [str(v) for v in pre[1]]))
# the affine terms on the two sides:
tA = terms[comps[1]]  # comp term 0
print("   comp-4 side affine term: %s" % term_str(tA))
print("   band side affine term:   (%s)*x1 + (%s)*x2 + (%s)  [1 - z1]"
      % (-1, 2, 1))
# value continuity across the wall (f continuous, term jump nonzero):
qq = [(F(0)+s, F(-1,2)-2*s) for s in (F(-3,50), F(-1,50), F(1,50), F(3,50))]
print("   f near wall:", [str(forward(net80, q)[1]) for q in qq])

# zero-jump wall z1=0 between comp0 and band:
print("\nwall z1=0 (x1-2x2=0) between comp %d (term %s) and band (term z1):"
      % (comps[0], term_str(tA)))
p0 = (F(0), F(0))
for s, tag in ((F(1, 50), "z1>0 side (band-a)"), (F(-1, 50), "z1<0 side (comp)")):
    q = (p0[0] + s*1, p0[1] + s*(-2))
    print("   %s: f=%s" % (tag, forward(net80, q)[1]))

# --- do the two comps' closures intersect anywhere? (vertex-touch test)
# comp0 cell = {z1<=0, z2<=0} cap box; comp4 = both-dead region.
# closures intersect iff some x has z1<=0 & z2<=0 & (dead cond with z1>=1) -> impossible.
print("\nclosure-intersection test: comp0 needs z1<=0; comp4 (part A) needs z1>=1; part B needs z1>=1. -> empty.")

# --- which kink lines cross the bridge ray {z1=0, z2<=0} = {(2t,t): t<=1/2}?
print("\nbridge ray {z1=0, z2<=0} = {(2t,t): t<=1/2}; wall crossings:")
for (a1, a2, c) in walls:
    # solve a1*2t + a2*t + c = 0 -> t = -c/(2a1+a2)
    den = 2*a1 + a2
    if den == 0:
        print("   wall (%s,%s,%s): parallel to ray" % (a1, a2, c)); continue
    t = -c / den
    print("   wall (%s,%s,%s): crosses at t=%s %s"
          % (a1, a2, c, t, "(INTERIOR of ray)" if t < F(1,2) else "(outside ray)"))

# --- causal family: is the sharing caused by the W2 zero (Mechanism-A
# stratum) or by outw.b2 == 0 (the all-inner-dead comp's constant term)?
print("\nfalsification family for #80:")
def probe(dW2, db2, doutw, tag):
    W2 = [[F(-1), F(0)+dW2], [F(-2), F(-2)]]
    b2 = [F(1)+db2[0], F(1)+db2[1]]
    ow = [F(1)+doutw[0], F(-1)+doutw[1]]
    net = rp.Net([2,2,2,1], [
        ([[F(1), F(-2)], [F(1), F(0)]], [F(0), F(-1)]),
        (W2, b2), ([ow], [F(0)])])
    try:
        r = reps.build(net)["region"]
    except Exception as e:
        print("   %-22s EXCEPTION %s" % (tag, type(e).__name__)); return
    s = shared_terms(r)
    print("   %-22s pieces %2d terms %2d shared %s  outw.b2=%s"
          % (tag, r["pieces"], len(set(map(tuple, r["terms"]))),
             list(s.keys()) and [term_str(t) for t in s],
             ow[0]*b2[0] + ow[1]*b2[1]))

probe(0, (0,0), (0,0), "BASE")
for d in (F(1,2), F(1), F(-1,2), F(-1)):
    probe(d, (0,0), (0,0), "W2[0][1] += %s" % d)
for d in (F(1,2), F(-1,2)):
    probe(0, (d,0), (0,0), "b2[0] += %s" % d)
    probe(0, (0,d), (0,0), "b2[1] += %s" % d)
    probe(0, (0,0), (d,0), "outw[0] += %s" % d)
    probe(0, (0,0), (0,d), "outw[1] += %s" % d)
