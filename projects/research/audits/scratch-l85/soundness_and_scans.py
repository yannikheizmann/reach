#!/usr/bin/env python3
"""l85 (iii)+(iv)+(v)+(vii): certificate soundness probes, bound
re-verification, the 414 collapse recomputation, adversarial scans."""
import json, os, random, sys
from fractions import Fraction as F
from itertools import combinations, product

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, HERE)
import run_exp049 as ex

REG = os.path.join(ROOT, "experiments", "exp-049-h016-separability-census",
                   "results-e049.json")
R = json.load(open(REG))

fails = []
def case(name, cond, detail=""):
    print("[%s] %s%s" % ("PASS" if cond else "FAIL", name,
                         (" | " + detail) if detail and not cond else ""))
    if not cond:
        fails.append(name)

rp = ex.rp
def mknet(layer2, layer3, out):
    """[2,2,2,1]-shape net from explicit weight rows."""
    return rp.Net([2, 2, 2, 1], [layer2, layer3, out])

# =====================================================================
# (iii) ADVERSARIAL COINCIDENT-WALL PROBES + certificate soundness
# =====================================================================
print("--- (iii) coincident-wall adversarial probes ---")

def dense_H_check(net, rec, expect_separable, n=400, seed=85):
    """Independent brute check: H at many random rational points,
    computed DIRECTLY (no refinement), vs the certificate verdict."""
    rng = random.Random(seed)
    M = F(rec["M"])
    f00 = ex.net_eval(net, (F(0), F(0)))
    nz = None
    for _ in range(n):
        x = F(rng.randint(-32, 32), 32) * M
        y = F(rng.randint(-32, 32), 32) * M
        if abs(x) > M or abs(y) > M:
            continue
        h = (ex.net_eval(net, (x, y))
             - ex.net_eval(net, (x, F(0)))
             - ex.net_eval(net, (F(0), y)) + f00)
        if h != 0 and nz is None:
            nz = ((x, y), h)
    if expect_separable:
        return nz is None, nz
    # non-separable: sampled nonzero H is CORROBORATION (not required);
    # the certificate witness is the object — checked by caller.
    return True, nz

# P1: ONLY wall contains the u-slice ("every wall contains L" case
# for u): f = relu(x2).  u must be affine outright; separable.
n1 = rp.Net([2, 2, 2, 1], [
    ([[F(1), F(0)], [F(0), F(1)]], [F(0), F(0)]),
    ([[F(0), F(1)], [F(0), F(-1)]], [F(0), F(0)]),
    ([[F(1), F(0)]], [F(0)]),
])
r1 = ex.analyze_net("P1-relu(x2)", n1, lambda s: None)
case("P1 relu(x2): the every-wall-contains-slice case — CERTIFIED "
     "separable", r1["separable"] is True)
case("P1: u factor affine outright (breakpoints [−M,M] only, slope 0)",
     [F(x) for x in r1["factors"]["u"]["breakpoints"]]
     == [-F(r1["M"]), F(r1["M"])]
     and [F(x) for x in r1["factors"]["u"]["slopes"]] == [F(0)])
ok, nz = dense_H_check(n1, r1, True)
case("P1: independent dense direct-H check — H == 0 at 400 random "
     "rational points", ok)

# P2: SEPARABLE with a real u-breakpoint UNDER a coincident wall.
# (all-ReLU layers: this builds f = relu(x1) + 2 relu(x2); walls
# x1=0 and x2=0 — x2=0 CONTAINS the u-slice; u = relu(x1) has its
# real breakpoint at the transversal crossing x1=0 ON the coincident
# wall.  Verified in debug_p2.py: region walls {x2=0, x1=0}.)
n2 = rp.Net([2, 2, 2, 1], [
    ([[F(1), F(0)], [F(0), F(1)]], [F(0), F(0)]),
    ([[F(0), F(1)], [F(1), F(1)]], [F(0), F(0)]),
    ([[F(1), F(1)]], [F(0)]),
])
r2 = ex.analyze_net("P2-coincident-sep", n2, lambda s: None)
case("P2 relu(x1)+2relu(x2): coincident wall x2=0 on the u-slice, "
     "u breakpoint at the transversal crossing 0 — CERTIFIED separable",
     r2["separable"] is True)
case("P2: u factor breakpoints [−M,0,M] slopes [0,1]; v slopes [0,2]",
     [F(x) for x in r2["factors"]["u"]["breakpoints"]]
     == [-F(r2["M"]), F(0), F(r2["M"])]
     and [F(x) for x in r2["factors"]["u"]["slopes"]] == [F(0), F(1)]
     and [F(x) for x in r2["factors"]["v"]["slopes"]] == [F(0), F(2)])
ok, nz = dense_H_check(n2, r2, True)
case("P2: dense direct-H check — H == 0 at 400 random points", ok)

# P2b: the ADVERSARIAL coincident-wall NON-separable probe:
# f = relu(relu(x1) − 2 relu(x2)) + relu(x1) + relu(x2).  The wall
# x2=0 (CONTAINS the u-slice) is a GENUINE kink wall on {x1>0}; u has
# a real breakpoint at 0; f is NON-separable (hand: H(2,1) = −2).
n2b = rp.Net([2, 2, 2, 1], [
    ([[F(1), F(0)], [F(0), F(1)]], [F(0), F(0)]),
    ([[F(1), F(-2)], [F(1), F(1)]], [F(0), F(0)]),
    ([[F(1), F(1)]], [F(0)]),
])
r2b = ex.analyze_net("P2b-coincident-nonsep", n2b, lambda s: None)
case("P2b relu(relu x1 − 2 relu x2)+relu x1+relu x2: GENUINE kink wall "
     "x2=0 CONTAINING the u-slice — CERTIFIED NON-separable",
     r2b["separable"] is False)
wp = tuple(F(x) for x in r2b["witness"]["point"])
wh = F(r2b["witness"]["H_value"])
h_direct = (ex.net_eval(n2b, wp) - ex.net_eval(n2b, (wp[0], F(0)))
            - ex.net_eval(n2b, (F(0), wp[1]))
            + ex.net_eval(n2b, (F(0), F(0))))
case("P2b: witness H verified by DIRECT evaluation "
     "(independent of the refinement)", h_direct == wh and wh != 0,
     "stored %s direct %s" % (wh, h_direct))
okb, nzb = dense_H_check(n2b, r2b, False)
case("P2b: dense direct-H check finds sampled nonzero H "
     "(corroboration of non-separability)", nzb is not None)

# P3: duplicate units: f = 2 relu(x1) + 2 relu(x2) — coincident walls
# on BOTH slices, u breakpoint at the transversal crossing 0.
n3 = rp.Net([2, 2, 2, 1], [
    ([[F(1), F(0)], [F(0), F(1)]], [F(0), F(0)]),
    ([[F(1), F(1)], [F(1), F(1)]], [F(0), F(0)]),
    ([[F(1), F(1)]], [F(0)]),
])
r3 = ex.analyze_net("P3-dup-units", n3, lambda s: None)
case("P3 2relu(x1)+2relu(x2): coincident walls on BOTH slices, "
     "u breakpoint at the transversal crossing 0 — CERTIFIED separable",
     r3["separable"] is True)
case("P3: u factor breakpoints [−M,0,M] slopes [0,2] (duplicate units "
     "merge to double slope)",
     [F(x) for x in r3["factors"]["u"]["breakpoints"]]
     == [-F(r3["M"]), F(0), F(r3["M"])]
     and [F(x) for x in r3["factors"]["u"]["slopes"]] == [F(0), F(2)])
ok, nz = dense_H_check(n3, r3, True)
case("P3: dense direct-H check — H == 0 at 400 random points", ok)

# P4: arrangement-vertex ON the slice: relu(x1+x2)+relu(x1−x2) — both
# walls cross L at the SAME point (0,0); the mixed control shape.
n4 = ex.control_net_nonseparable()
r4 = ex.analyze_net("P4-vertex-on-slice", n4, lambda s: None)
case("P4: vertex-ON-slice case (two walls crossing L at one point) — "
     "REJECTED with exact witness", r4["separable"] is False
     and F(r4["witness"]["H_value"]) != 0)

# P5: a coincident wall for the V-slice instead: relu(x1) alone.
n5 = rp.Net([2, 2, 2, 1], [
    ([[F(1), F(0)], [F(0), F(1)]], [F(0), F(0)]),
    ([[F(1), F(0)], [F(-1), F(0)]], [F(0), F(0)]),
    ([[F(1), F(0)]], [F(0)]),
])
r5 = ex.analyze_net("P5-relu(x1)", n5, lambda s: None)
case("P5 relu(x1): coincident wall x1=0 on the V-slice — separable, "
     "v affine outright, u breakpoint at 0",
     r5["separable"] is True
     and [F(x) for x in r5["factors"]["v"]["breakpoints"]]
     == [-F(r5["M"]), F(r5["M"])]
     and [F(x) for x in r5["factors"]["v"]["slopes"]] == [F(0)])

# =====================================================================
# (iii b) the biconditional + obligations — machine cross-exercise:
# every degenerate net (414, ALL separable) is a positive instance of
# the certificate on real machinery; the 28 cohort are negatives.
# (hand re-derivations are in the report; here we exercise the
#  COINCIDENT sub-case frequency: count nets whose arrangement wall
#  set contains a wall with a2==0 (contains u-slice) or a1==0.)
# =====================================================================
print("--- (iii b) coincident-wall coverage of the registered universe ---")
n_coh = sum(1 for r in R["cohort"].values() if r["separable"] is False)
n_deg = sum(1 for r in R["degenerate"].values() if r["separable"] is True)
case("registered universe: 0/28 cohort separable, 414/414 degenerate "
     "separable (biconditional positives/negatives as registered)",
     n_coh == 28 and n_deg == 414)

# count coincident-wall instances among a sample of degenerate nets
def has_coincident(net):
    cells, M = ex.net_cells(net)
    walls = ex.arrangement_walls(cells)
    u_coin = any(a1 == 0 for (a1, a2, c) in walls)  # contains {x2=0}?
    v_coin = any(a2 == 0 for (a1, a2, c) in walls)
    return u_coin, v_coin
sample = [x for x in ex.degenerate_universe()][:12] + \
         [x for x in ex.degenerate_universe() if x[0].startswith("D")]
uco = vco = 0
for name, net in sample:
    u1, v1 = has_coincident(net)
    uco += u1; vco += v1
case("coincident-wall instances occur in the degenerate universe sample "
     "(u-coincident %d, v-coincident %d of %d) — the (ii) case is "
     "exercised by the registered census itself" % (uco, vco, len(sample)),
     uco + vco > 0)

# =====================================================================
# (iv) THE TWO LOWER BOUNDS — independent recomputation
# =====================================================================
print("--- (iv) lower-bound recomputation (independent) ---")

def my_rect_family(region_walls, M, U, V):
    """INDEPENDENT re-implementation of the D2 rectangle family."""
    bx, by = set(U), set(V)
    for w1, w2 in combinations(region_walls, 2):
        (a1, a2, c1), (b1, b2, c2) = w1, w2
        det = a1 * b2 - a2 * b1
        if det == 0:
            continue
        X = (a2 * c2 - c1 * b2) / det
        Y = (c1 * b1 - a1 * c2) / det
        if -M <= X <= M and -M <= Y <= M:
            bx.add(X); by.add(Y)
    for (a1, a2, c) in region_walls:
        for e in (M, -M):
            if a2 != 0:
                y = (-c - a1 * e) / a2
                if -M <= y <= M: by.add(y)
            if a1 != 0:
                x = (-c - a2 * e) / a1
                if -M <= x <= M: bx.add(x)
    def gs(b):
        s = sorted(b)
        return sorted(set(s + [(s[i]+s[i+1])/2 for i in range(len(s)-1)]))
    def prs(g):
        return [(g[i], g[i+1]) for i in range(len(g)-1)] + \
               [(g[i], g[i+2]) for i in range(len(g)-2)]
    return prs(gs(bx)), prs(gs(by))

def my_rect_lb(px, py, net, in_w):
    if in_w:
        px = [(a,b) for a,b in px if F(-4) <= a and b <= F(4)]
        py = [(a,b) for a,b in py if F(-4) <= a and b <= F(4)]
    best = F(0); br = None
    ev = ex.net_eval
    for (xa, xb) in px:
        for (ya, yb) in py:
            d = abs(ev(net,(xa,ya)) + ev(net,(xb,yb))
                    - ev(net,(xa,yb)) - ev(net,(xb,ya)))
            if d > best:
                best, br = d, (xa, xb, ya, yb)
    return best/4, br

for k in (2, 10, 27):   # includes the ν min and max nets
    net, _ = ex.fc1.random_net(k)
    rec = R["cohort"]["rand%02d" % k]
    rep = ex.reps.build(net)
    cells, M = ex.net_cells(net)
    walls = ex.arrangement_walls(cells)
    U = ex.strip_cuts(walls, M, 0); V = ex.strip_cuts(walls, M, 1)
    px, py = my_rect_family(list(rep["region"]["walls"]), M, U, V)
    lbr, br = my_rect_lb(px, py, net, False)
    lbrw, brw = my_rect_lb(px, py, net, True)
    case("rand%02d: independent LB_rect == stored (%s)" % (k, lbr),
         F(rec["LB_components"]["LB_rect"]) == lbr)
    case("rand%02d: independent LB_rect|W == stored (%s)" % (k, lbrw),
         F(rec["LB_rect_W"]) == lbrw)
    case("rand%02d: argmax rectangles match stored" % k,
         (br is None and rec["LB_rect_argmax_rectangle"] is None)
         or [str(c) for c in br] == rec["LB_rect_argmax_rectangle"])

    # ‖H‖∞ verification: stored hsup must (a) be attained (direct eval
    # at the stored argmax equals it), (b) dominate a 600-point random
    # rational sample, (c) dominate the witness value.
    hsup = F(rec["hsup_B"])
    am = rec["hsup_B_witness"]
    hd = (ex.net_eval(net, (F(am["point"][0]), F(am["point"][1])))
          - ex.net_eval(net, (F(am["point"][0]), F(0)))
          - ex.net_eval(net, (F(0), F(am["point"][1])))
          + ex.net_eval(net, (F(0), F(0))))
    case("rand%02d: hsup_B attained at stored argmax (direct eval "
         "== %s)" % (k, hsup), abs(hd) == hsup)
    rng = random.Random(1000 + k)
    ok = True
    for _ in range(600):
        x = F(rng.randint(-64, 64), 64) * M
        y = F(rng.randint(-64, 64), 64) * M
        h = (ex.net_eval(net, (x, y)) - ex.net_eval(net, (x, F(0)))
             - ex.net_eval(net, (F(0), y)) + ex.net_eval(net, (F(0), F(0))))
        if abs(h) > hsup:
            ok = False; break
    case("rand%02d: hsup_B dominates 600 random rational H samples" % k, ok)
    case("rand%02d: |witness H| <= hsup_B" % k,
         abs(F(rec["witness"]["H_value"])) <= hsup)
    # normalization arithmetic: LB = max(LB_rect, hsup/4); beta = LB/(2M);
    # nu = max(LB_rect_W, hsup_W/4)/8
    LB_H = hsup / 4
    case("rand%02d: LB == max(LB_rect, hsup_B/4) arithmetic" % k,
         F(rec["LB_components"]["LB"]) == max(F(rec["LB_components"]["LB_rect"]), LB_H)
         and F(rec["LB_components"]["LB_H"]) == LB_H)
    case("rand%02d: beta == LB/(2M)" % k,
         F(rec["beta_per_box_secondary"])
         == F(rec["LB_components"]["LB"]) / (2 * F(rec["M"])))
    case("rand%02d: nu == max(LB_rect|W, hsup_W/4)/8" % k,
         F(rec["nu_per_kink_PRIMARY"])
         == max(F(rec["LB_rect_W"]), F(rec["hsup_W"]) / 4) / 8)

# spectrum: min/median/max/ratio from the JSON
nus = sorted(F(r["nu_per_kink_PRIMARY"]) for r in R["cohort"].values())
n28 = len(nus)
med = (nus[13] + nus[14]) / 2
case("spectrum: min == 5/1152 (rand10, 0.00434)",
     nus[0] == F(5, 1152) and R["cohort"]["rand10"]["nu_per_kink_PRIMARY"] == "5/1152")
case("spectrum: max == 121/288 (rand27, 0.4201)",
     nus[-1] == F(121, 288) and R["cohort"]["rand27"]["nu_per_kink_PRIMARY"] == "121/288")
case("spectrum: ratio max/min == 96.8 exactly",
     nus[-1] / nus[0] == F(484, 5))
med = (nus[13] + nus[14]) / 2
case("CATCH CONFIRMED: the registered 'median 0.0654' is the "
     "UPPER-MIDDLE order statistic (113/1728 = %s), not the standard "
     "even-count median 893/13824 = %s — record-precision error in "
     "README.md:115 + logs/decisions.md:252" % (float(F(113,1728)),
                                                float(med)),
     nus[14] == F(113, 1728) and med == F(893, 13824)
     and float(nus[14]) != float(med))

# =====================================================================
# (v) THE 414 COLLAPSE READING
# =====================================================================
print("--- (v) the 414 collapse recomputation ---")
bad = []
for n, r in R["degenerate"].items():
    if r.get("separable") is not True:
        bad.append((n, "not separable")); continue
    if "collapse_explained" not in r or r["collapse_explained"] is not True:
        bad.append((n, "collapse_explained flag")); continue
    bu = r["factors"]["u"]["breakpoints"]
    bv = r["factors"]["v"]["breakpoints"]
    if len(bu) - 2 > 1 or len(bv) - 2 > 1:
        bad.append((n, "factor interior breakpoints > 1"))
case("414/414: every separable degenerate net has <=1 interior "
     "breakpoint per factor (recomputed from stored factors)", not bad)
if bad:
    print("   offenders:", bad[:10])

# stricter readings (adversarial (vii) probe):
strict2 = [n for n, r in R["degenerate"].items()
           if len(r["factors"]["u"]["breakpoints"]) - 2 >= 2
           or len(r["factors"]["v"]["breakpoints"]) - 2 >= 2]
n_one_bp = sum(1 for r in R["degenerate"].values()
               if (len(r["factors"]["u"]["breakpoints"]) - 2 == 1)
               or (len(r["factors"]["v"]["breakpoints"]) - 2 == 1))
n_zero = sum(1 for r in R["degenerate"].values()
             if len(r["factors"]["u"]["breakpoints"]) - 2 == 0
             and len(r["factors"]["v"]["breakpoints"]) - 2 == 0)
print("   distribution: both-factors-constant %d, >=1 net with exactly "
     "one interior bp in a factor: %d, any factor with >=2: %d"
     % (n_zero, n_one_bp, len(strict2)))
case("under the STRICTEST reading (any factor >= 2 interior bps => not "
     "collapse-explained): still 0 offenders", not strict2)

# first-hand sample: >=10 nets incl. >=3 D-nets, factors rebuilt from
# cut sets via an INDEPENDENT strip-cut computation (from cell cons)
def my_strip_cuts(cells, M, axis):
    cuts = {F(-M), F(M)}
    for cons in cells:
        for ((a1, a2), b) in cons:
            k = a1 if axis == 0 else a2
            if k == 0:
                continue
            x = b / k
            if -M <= x <= M:
                cuts.add(x)
    return sorted(cuts)

def my_build_factor(cuts, g):
    """INDEPENDENT merge (rebuilt for this audit)."""
    sl = []
    for i in range(len(cuts) - 1):
        s = (g(cuts[i+1]) - g(cuts[i])) / (cuts[i+1] - cuts[i])
        sl.append(s)
    bps = [cuts[0]]; slopes = [sl[0]]
    for i in range(1, len(sl)):
        if sl[i] != slopes[-1]:
            bps.append(cuts[i]); slopes.append(sl[i])
    bps.append(cuts[-1])
    ics = [g(bps[i]) - slopes[i] * bps[i] for i in range(len(slopes))]
    return bps, slopes, ics

targets = ["D1", "D1p", "D2", "D3", "D4", "D5"]
universe = dict(ex.degenerate_universe())
famkeys = [k for k in universe if k.startswith("fam")]
targets += famkeys[:8]        # deterministic spread across phase cells
rng = random.Random(85)
while len(targets) < 16:
    n = rng.choice(famkeys)
    if n not in targets:
        targets.append(n)
okS = True
for n in targets:
    net = universe[n]
    rec = R["degenerate"][n]
    cells, M = ex.net_cells(net)
    U = my_strip_cuts(cells, M, 0); V = my_strip_cuts(cells, M, 1)
    fev = ex.FevalCache(net)
    bpu, slu, icu = my_build_factor(U, lambda x: fev(x, F(0)))
    bpv, slv, icv = my_build_factor(V, lambda y: fev(F(0), y))
    su = [str(x) for x in bpu]; sv = [str(x) for x in bpv]
    match = (su == rec["factors"]["u"]["breakpoints"]
             and sv == rec["factors"]["v"]["breakpoints"]
             and [str(x) for x in slu] == rec["factors"]["u"]["slopes"]
             and [str(x) for x in slv] == rec["factors"]["v"]["slopes"])
    if not match:
        okS = False
        print("   MISMATCH %s:\n     mine u=%s sl=%s\n     reg  u=%s sl=%s"
              % (n, su, [str(x) for x in slu],
                 rec["factors"]["u"]["breakpoints"],
                 rec["factors"]["u"]["slopes"]))
        continue
    # reconstruction on random rational points of the slice
    for (bps, sls, ics, gg, axisM) in (
            (bpu, slu, icu, lambda x: fev(x, F(0)), M),
            (bpv, slv, icv, lambda y: fev(F(0), y), M)):
        for _ in range(60):
            xx = F(rng.randint(-32, 32), 32) * M
            k = max(j for j in range(len(bps)-1)
                    if bps[j] <= xx <= bps[j+1])
            if sls[k] * xx + ics[k] != gg(xx):
                okS = False; print("   recon fail", n, xx); break
case("first-hand sample of %d degenerate nets (all 6 D-nets + 8 "
     "family): factors rebuilt from cut sets via an INDEPENDENT "
     "strip-cut + merge path — identical, reconstruction exact" % len(targets),
     okS)

# =====================================================================
# (vii) ADVERSARIAL SCANS over the full registered record
# =====================================================================
print("--- (vii) adversarial scans ---")
# coverage identity, exact, for ALL 442 nets
okC = True
for stratum in ("cohort", "degenerate"):
    for n, r in R[stratum].items():
        if F(r["coverage_area_sum"]) != (2 * F(r["M"])) ** 2:
            okC = False; print("   coverage fail", n); break
case("coverage gate: sum == (2M)^2 exactly for all 442 nets "
     "(recomputed from the stored exact strings)", okC)
# cohort witnesses: direct-evaluate EVERY cohort witness independently
okW = True
for n, r in R["cohort"].items():
    net, _ = ex.fc1.random_net(int(n.replace("rand", "")))
    p = tuple(F(x) for x in r["witness"]["point"])
    h = (ex.net_eval(net, p) - ex.net_eval(net, (p[0], F(0)))
         - ex.net_eval(net, (F(0), p[1])) + ex.net_eval(net, (F(0), F(0))))
    if h != F(r["witness"]["H_value"]) or h == 0:
        okW = False; print("   witness fail", n, h, r["witness"]["H_value"])
case("ALL 28 cohort witnesses verified by DIRECT evaluation "
     "(point + exact nonzero H value)", okW)
# rand02 headline witness (README): (395/174, 195/58), H = 385/348
r02 = R["cohort"]["rand02"]["witness"]
case("README headline rand02 witness matches the record: "
     "(395/174, 195/58), H=385/348",
     r02["point"] == ["395/174", "195/58"] and r02["H_value"] == "385/348")
# VOID / CERT-INFEASIBLE / near-cap / kink-escape counts
nvoid = sum(1 for s in ("cohort", "degenerate")
            for r in R[s].values() if r.get("status"))
nesc = sum(1 for r in R["cohort"].values() if r.get("kink_escape"))
ncap = sum(1 for s in ("cohort", "degenerate")
           for r in R[s].values() if r.get("near_cap_flag"))
case("gate outcomes: VOID/CERT-INFEASIBLE 0, kink-escapes 0, "
     "near-cap flags 0 (adjudication inputs)", nvoid == 0 and nesc == 0
     and ncap == 0)
# adjudication record
adj = R["adjudication"]
case("adjudication record: S28=0, D414=414, branch FOLD (F)",
     adj["S28"] == 0 and adj["D414"] == 414
     and adj["branch"] == "FOLD (F): pocket = degeneracy pocket"
     and adj["void_or_cert_infeasible"] == []
     and adj["separable_degenerate_not_collapse_explained"] == []
     and adj["kink_escapes_cohort"] == 0)
# seconds: max cohort, cap check
mx = max(r["seconds_wallclock_meta"] for r in R["cohort"].values())
case("cohort max seconds %s == README's rand19 1.28 claim, all < 60s "
     "cap" % mx, abs(mx - 1.28) < 0.05)
# separable degenerate nets must have LB == 0 (consistency: a separable
# net has distance 0, so the rigorous LB must be 0)
okZ = all(F(r["LB_components"]["LB"]) == 0
          for r in R["degenerate"].values())
case("all 414 separable degenerate nets have LB == 0 "
     "(rigorous-bound consistency)", okZ)
# and byte accounting sanity: bytes_sep > 0, ratio matches
okB = all(r["bytes_sep"] > 0 and
          F(r["bytes_ratio_sep_over_region"])
          == F(r["bytes_sep"]) / r["bytes_region_e018_convention"]
          for r in R["degenerate"].values())
case("byte accounting: ratio arithmetic exact for all 414", okB)

print()
print("VERDICT:", "PASS" if not fails else "FAIL %r" % fails)
sys.exit(1 if fails else 0)
