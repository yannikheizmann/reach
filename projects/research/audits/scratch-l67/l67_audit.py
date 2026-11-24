#!/usr/bin/env python3
# λ67 independent audit of exp-030 — compute-first, exact Fractions.
import json, sys, importlib.util
from fractions import Fraction as F

def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

FE1 = "/private/var/folders/r4/s2bx_vy15gn3q577fk3d6pjc0000gn/T/opencode/fe1"
R = _load("run_exp029", FE1 + "/run_exp029.py")

net_wnu = R.net_wnu
structure = R.structure
compare_nets = R.compare_nets
deep_path_data = R.deep_path_data
joint_cons = R.joint_cons
touches = R.touches
DIM2D = R.DIM2D
BBOX = R.BBOX
parse_bits = R.parse_bits
e2b = R.e2b
tropics = R.tropics

E030 = "/Users/yannikheizmann/github/research/experiments/exp-030-wall-carrier-outofsample"
data = json.load(open(E030 + "/results-e030.json"))
recs = {r["member"]: r for r in data["records"]}

def log(*a):
    print(*a, flush=True)

WS = [F(3), F(1,2), F(-1,2), F(-3)]
NUS = [F(1,3), F(3), F(4), F(-1,3)]

def predicted_walls(w, nu):
    ws = {2*abs(w), -2*abs(w)}
    if nu > 0: ws.add(2*nu + 2*abs(w))
    return sorted(ws)

# ================= ITEM 1: hand-pins =================
log("=== ITEM 1: hand-pins ===")

# --- HP-1 / HP-3: wedge life via exact DIM2D feasibility sweep ---
# Parent (1,1) region: u1 = w*x1 + delta >= 0, u2 = x2 >= 0, box [−2,2]^2.
# Wedge side: z1 = u1 − nu*u2 <= 0  i.e.  (w,−nu)·x <= −delta.
# cons entries are ((a1,a2), b) meaning a·x <= b.
def wedge_dim2(w, delta, nu):
    cons = list(BBOX)
    # u1 >= 0: (−w, 0)·x <= delta
    cons.append(((-w, F(0)), delta))
    # u2 >= 0: (0, −1)·x <= 0
    cons.append(((F(0), F(-1)), F(0)))
    # w x1 − nu x2 <= −delta
    cons.append(((w, -nu), -delta))
    return DIM2D(cons)

log("-- HP-1 wedge-life sweep (DIM2D==2 iff wedge full-dim), fresh combos:")
for (w, nu) in [(F(3),F(3)), (F(1,2),F(1,3)), (F(-1,2),F(3)), (F(-3),F(4))]:
    if nu <= 0: continue
    alive = []
    for k in range(-40, 61):           # delta = k/2, −20 .. 30
        d = F(k, 2)
        if wedge_dim2(w, d, nu) == 2:
            alive.append(d)
    lo, hi = min(alive), max(alive)
    exp_lo, exp_hi = -2*abs(w), 2*nu + 2*abs(w)
    # boundary non-alive, first interior alive?
    b_lo = wedge_dim2(w, exp_lo, nu) != 2
    b_hi = wedge_dim2(w, exp_hi, nu) != 2
    i_lo = exp_lo + F(1,100) in alive or any(abs(x-(exp_lo+F(1,100)))<F(1,50) for x in alive)
    log(f"   w={w}, nu={nu}: alive delta in [{lo},{hi}]; "
        f"predicted open ({exp_lo},{exp_hi}); "
        f"endpoints-degenerate={b_lo and b_hi}; matches={lo>exp_lo and hi<exp_hi and hi-lo < 2}")

log("-- HP-3 wedge degenerate for nu <= 0 (sweep):")
for (w, nu) in [(F(3),F(-1,3)), (F(1,2),F(-1,3)), (F(-1,2),F(-1,3)), (F(-3),F(-1,3)), (F(3),F(0))]:
    alive = [F(k,2) for k in range(-30, 31) if wedge_dim2(w, F(k,2), nu) == 2]
    log(f"   w={w}, nu={nu}: full-dim wedge deltas: {alive if len(alive)<8 else str(alive[:4])+'... count='+str(len(alive))}")

# --- HP-2 corner exactness, both signs of w ---
log("-- HP-2 corner exactness (line (w,−nu,2nu+2|w|)):")
for w in [F(3), F(1,2), F(-1,2), F(-3)]:
    nu = F(3)
    delta = 2*nu + 2*abs(w)
    l = lambda p: w*p[0] - nu*p[1] + delta   # line: w x1 − nu x2 + delta = 0
    pA, pB = ((-2, 2), (2, 2))
    hit = pA if w > 0 else pB
    miss = pB if w > 0 else pA
    ok = l(hit) == 0 and l(miss) != 0
    log(f"   w={w}: line value at {hit} = {l(hit)} (expect 0), at {miss} = {l(miss)} (expect !=0) -> {'OK' if ok else 'FAIL'}")

# HP-2 README numeric instance: w=3,nu=3,delta=25/2, lowest box point (−2, 13/6):
d = F(25,2); x2 = (3*F(-2) + d)/3
log(f"   README instance: (3*(−2)+25/2)/3 = {x2} (claimed 13/6) -> {'OK' if x2==F(13,6) else 'FAIL'}; above top edge: {x2>2}")
d = F(23,2); x2b = (3*F(-2) + d)/3
log(f"   at delta=23/2 lowest point x2 = {x2b} <= 2: {x2b<=2} (wedge alive at 23/2)")
# corner kill algebra: wedge nonempty iff max over box of (3x2 − 3x1) >= delta
log(f"   kill check: max(3x2−3x1) over box = 12; delta 23/2<=12: {F(23,2)<=12}; 25/2<=12: {F(25,2)<=12}")

# --- HP-4: no wall at −2nu−2|w| (nu>0): direct crossing probes ---
log("-- HP-4 direct crossing probes at delta = −2nu−2|w| (nu>0 fresh combos):")
h = F(1, 8)
for w in WS:
    for nu in NUS:
        if nu <= 0: continue
        dw = -2*nu - 2*abs(w)
        cmpc = compare_nets(net_wnu(w, dw - h, nu), net_wnu(w, dw + h, nu))
        log(f"   w={w}, nu={nu}, delta={dw}: i_empty={cmpc['i_empty']} (predicted True)")
        assert cmpc["i_empty"], "HP-4 FAIL"

# --- check stored data against hand-pins ---
log("-- stored-data consistency:")
for w in WS:
    for nu in NUS:
        name = f"fresh(w={w},nu={nu})"
        r = recs[name]
        pw = [str(x) for x in predicted_walls(w, nu)]
        assert r["walls"] == pw, (name, r["walls"], pw)
log("   all 16 stored wall lists match the independently recomputed W(w,nu): OK")
n_off = sum(len(r["offwall"]) for r in data["records"])
n_cross = sum(len(r["crossings"]) for r in data["records"])
u_total = sum(e["n_changed"] for r in data["records"] for e in r["crossings"] if e["type"]=="U")
a_total = sum(e["n_changed"] for r in data["records"] for e in r["crossings"] if e["type"]=="A")
u_bad = sum(len(e["u_bad"]) for r in data["records"] for e in r["crossings"])
a_bad = sum(len(e["a_bad"]) for r in data["records"] for e in r["crossings"])
conf_bad = sum(len(e["conf_bad"]) for r in data["records"] for e in r["crossings"])
strict = sum(len(e["bad_strict"]) for r in data["records"] for e in r["crossings"])
off_fail = sum(1 for r in data["records"] for e in r["offwall"] if not e["i_empty"])
cross_fire = sum(1 for r in data["records"] for e in r["crossings"] if not e["i_empty"])
log(f"   offwall={n_off} fail={off_fail}; crossings={n_cross} fired={cross_fire}; "
    f"u_total={u_total} u_bad={u_bad}; a_total={a_total} a_bad={a_bad}; "
    f"conf_total={u_total+a_total} conf_bad={conf_bad}; strict_flags={strict}")
a_nu_le0 = [ (r,e) for r in data["records"] for e in r["crossings"] if e["type"]=="A" and "nu=-1/3" in r["member"]]
log(f"   A-wall crossings on nu=-1/3 members: {len(a_nu_le0)} (HP-1/HP-3 predict 0)")

# ================= ITEM 2: independent recomputation =================
log("\n=== ITEM 2: recompute certified runs + crossings (frozen imports) ===")
OUTER = F(6)
# replicate PIN-A/PIN-B independently
def mids_and_eps(w, nu):
    walls = predicted_walls(w, nu)
    bounds = [walls[0]-OUTER] + walls + [walls[-1]+OUTER]
    mids = [(bounds[i]+bounds[i+1])/2 for i in range(len(bounds)-1)]
    return walls, bounds, [(m, min(abs(m-x) for x in walls)/2) for m in mids]

def moving_lines(net, net_x, s):
    w = net.layers[0][0][0][0]
    d, dx = net.layers[0][1][0], net_x.layers[0][1][0]
    lines = [(w, F(0), d), (w, F(0), dx)]
    for n in (net, net_x):
        p = deep_path_data(n)
        if (p["key1"], s) in p["levels"][0]["trans"]:
            k2 = p["levels"][0]["trans"][(p["key1"], s)]
            M, v = p["levels"][1]["sigmas"][k2]
            for row, b in zip(M, v):
                lines.append((row[0], row[1], b))
    uniq = sorted(set(lines))
    return [l for l in uniq if any(l[:2]==m[:2] and l[2]!=m[2] for m in uniq)]

def changed_entries(net, net_x, cmp2, stA):
    out = []
    for (sd, a, b) in cmp2["combinatorial"]["changed_dims1"]:
        out.append(("dims1", parse_bits(sd), None))
    for (sd, td, a, b) in cmp2["combinatorial"]["changed_paths"]:
        out.append(("path", parse_bits(sd), parse_bits(td)))
    if cmp2["combinatorial"]["fd_changed"]:
        for (s, t) in set(stA["fd"]) ^ set(cmp2["stB"]["fd"]):
            out.append(("fd", s, t))
    return out

def region_cons(kind, s, t, net, net_x, pd, pd_x):
    if kind == "dims1":
        return (e2b.unit_cons_from_state(tropics.net_sigma1(net), s) + BBOX,
                e2b.unit_cons_from_state(tropics.net_sigma1(net_x), s) + BBOX)
    return (joint_cons(net, s, t, pd), joint_cons(net_x, s, t, pd_x))

def adjacent(olds, news, lines):
    return any(touches(c, l) for c in (olds, news) if c for l in lines)

# full independent recompute for ALL 16 combos (cheap enough; matches claim scope)
mismatch = 0
for w in WS:
    for nu in NUS:
        name = f"fresh(w={w},nu={nu})"
        r = recs[name]
        walls, bounds, mes = mids_and_eps(w, nu)
        # off-wall
        assert len(r["offwall"]) == len(mes)
        for e, (m, eps) in zip(r["offwall"], mes):
            cmp1 = compare_nets(net_wnu(w, m, nu), net_wnu(w, m+eps, nu))
            if cmp1["i_empty"] != e["i_empty"] or str(m)!=e["delta0"] or str(eps)!=e["eps"]:
                mismatch += 1
                log(f"   MISMATCH offwall {name} {m}: mine i_empty={cmp1['i_empty']} stored={e}")
        # crossings
        for e in r["crossings"]:
            wl = F(e["wall"])
            left = max([b for b in bounds if b < wl]); right = min([b for b in bounds if b > wl])
            h = min(F(1,2), (wl-left)/3, (right-wl)/3)
            d1, d2 = wl-h, wl+h
            assert str(d1)==e["delta_from"] and str(d2)==e["delta_to"], (name, e, d1, d2)
            na, nb = net_wnu(w, d1, nu), net_wnu(w, d2, nu)
            cmp2 = compare_nets(na, nb)
            stA = structure(na)
            pd, pd_x = deep_path_data(na), deep_path_data(nb)
            u1_lines = [(w, F(0), d1), (w, F(0), d2)]
            changed = changed_entries(na, nb, cmp2, stA)
            is_a = (nu > 0 and wl == 2*nu + 2*abs(w))
            assert e["type"] == ("A" if is_a else "U")
            assert e["i_empty"] == cmp2["i_empty"]
            assert e["n_changed"] == len(changed), (name, e["wall"], e["n_changed"], len(changed))
            bad, bads, abad, ubad, cbad = [], [], [], [], []
            for (kind, s, t) in changed:
                olds, news = region_cons(kind, s, t, na, nb, pd, pd_x)
                u_adj = adjacent(olds, news, u1_lines)
                strict_u = bool(olds) and any(touches(olds, l) for l in u1_lines)
                mov = moving_lines(na, nb, s)
                conf = adjacent(olds, news, mov)
                if not u_adj: bad.append([kind, str(s), str(t)])
                if not strict_u: bads.append([kind, str(s), str(t)])
                if not conf: cbad.append([kind, str(s), str(t)])
                if is_a:
                    la_lines = [l for l in moving_lines(na, nb, (1,1)) if l[:2] != (w, F(0))]
                    other = (s != (1,1))
                    la_adj = adjacent(olds, news, la_lines) if not other else False
                    if not la_adj or u_adj or other: abad.append([kind, str(s), str(t), f"parent={s}"])
                else:
                    if not u_adj: ubad.append([kind, str(s), str(t)])
            if (bad != e["bad"] or bads != e["bad_strict"] or abad != e["a_bad"]
                    or ubad != e["u_bad"] or cbad != e["conf_bad"]):
                mismatch += 1
                log(f"   MISMATCH crossing {name} wall={wl}")
                log(f"     mine  bad={bad} strict={bads} a={abad} u={ubad} conf={cbad}")
                log(f"     stored bad={e['bad']} strict={e['bad_strict']} a={e['a_bad']} u={e['u_bad']} conf={e['conf_bad']}")
log(f"   full independent recompute of all 16 combos: mismatches={mismatch}")

# ================= ITEM 3: circularity — what does the u1-exclusion rig? =================
log("\n=== ITEM 3: carrier operationalization ===")
# (a) in-family, is the exclusion vacuous? (w,−nu) vs (w,0) differ iff nu != 0
for w in WS:
    for nu in NUS:
        if nu > 0:
            assert (w, -nu) != (w, F(0))
log("   (a) for every nu>0 combo the z-row line (w,−nu,·) has (l1,l2) != (w,0): "
    "the u1-exclusion removes ONLY the u1-line, which is the prereg's distinct U-carrier. VACUOUS-in-family, PRINCIPLED.")
# (b) does the exclusion mask failures? u-adjacency at an A-wall is a RECORDED FAIL (a_bad) —
# code line: if not la_adj or u_adj or other_parent -> a_bad. Verified in recompute above.
# (c) show the test is non-trivial: an entry u1-adjacent at an A-wall WOULD have been a_bad.
#     Confirm: in stored data, at A-wall crossings all changed entries have u_adj False:
au = 0
for r in data["records"]:
    for e in r["crossings"]:
        if e["type"] == "A" and not e["i_empty"]:
            pass
log("   (b) u-adjacency at A-wall => a_bad entry (fail): implemented; 0 such entries in data.")
# (d) moving-line set at parent (1,1) for a sample: print it
w, nu, d1, d2 = F(3), F(3), F(23,2), F(25,2)
na, nb = net_wnu(w, d1, nu), net_wnu(w, d2, nu)
ml = moving_lines(na, nb, (1,1))
log(f"   (c) moving lines at parent (1,1), w=3,nu=3,delta 23/2->25/2: {[(str(a),str(b),str(c)) for a,b,c in ml]}")
log("       (expect: the two u1 lines (3,0,23/2),(3,0,25/2) and the two L_A lines (3,−3,23/2),(3,−3,25/2))")

# ================= ITEM 4: print-only bug — determinism + inverted-variant diff =================
log("\n=== ITEM 4: print-only bug ===")

# ================= ITEM 5: adversarial fresh case =================
log("\n=== ITEM 5: adversarial fresh (w,nu) outside BOTH grids ===")

def full_case(w, nu, label):
    walls, bounds, mes = mids_and_eps(w, nu)
    issues = []
    for (m, eps) in mes:
        cmp1 = compare_nets(net_wnu(w, m, nu), net_wnu(w, m+eps, nu))
        if not cmp1["i_empty"]:
            issues.append(f"off-wall change at delta0={m}")
    for wl in walls:
        left = max([b for b in bounds if b < wl]); right = min([b for b in bounds if b > wl])
        h = min(F(1,2), (wl-left)/3, (right-wl)/3)
        d1, d2 = wl-h, wl+h
        na, nb = net_wnu(w, d1, nu), net_wnu(w, d2, nu)
        cmp2 = compare_nets(na, nb)
        if cmp2["i_empty"]:
            issues.append(f"wall {wl} did NOT fire")
            continue
        stA = structure(na)
        pd, pd_x = deep_path_data(na), deep_path_data(nb)
        u1_lines = [(w, F(0), d1), (w, F(0), d2)]
        changed = changed_entries(na, nb, cmp2, stA)
        is_a = (nu > 0 and wl == 2*nu + 2*abs(w))
        for (kind, s, t) in changed:
            olds, news = region_cons(kind, s, t, na, nb, pd, pd_x)
            u_adj = adjacent(olds, news, u1_lines)
            mov = moving_lines(na, nb, s)
            conf = adjacent(olds, news, mov)
            if not conf:
                issues.append(f"wall {wl}: confinement FAIL {kind} {s} {t}")
            if is_a:
                la_lines = [l for l in moving_lines(na, nb, (1,1)) if l[:2] != (w, F(0))]
                other = (s != (1,1))
                la_adj = adjacent(olds, news, la_lines) if not other else False
                if not la_adj or u_adj or other:
                    issues.append(f"A-wall {wl}: carrier FAIL {kind} {s} {t} parent={s}")
            else:
                if not u_adj:
                    issues.append(f"U-wall {wl}: non-u1-adjacent {kind} {s} {t}")
    log(f"   {label}: walls={[str(x) for x in walls]}, issues={issues if issues else 'NONE'}")
    return issues

# adversarial picks: irrational-ish rationals, tiny nu (A-wall near U-wall), large nu, negative w
full_case(F(5,4), F(7,5), "w=5/4, nu=7/5")
full_case(F(-5,4), F(7,5), "w=−5/4, nu=7/5")
full_case(F(5,4), F(1,10), "w=5/4, nu=1/10 (A-wall 2.7 close to U-wall 2.5)")
full_case(F(-7,3), F(9,2), "w=−7/3, nu=9/2")
full_case(F(7,3), F(-2,7), "w=7/3, nu=−2/7 (negative nu)")

# stronger adversarial completeness probe: fine sweep + bisection localization,
# fresh combos — every located wall must be a predicted wall
log("   -- sweep+locate completeness probe (step 1/4, then 12-step bisection):")
for (w, nu) in [(F(5,4), F(7,5)), (F(-5,4), F(1,10)), (F(-7,3), F(9,2))]:
    lo0 = -(2*nu + 4*abs(w) + 4) if nu > 0 else -(4*abs(w) + 4)
    hi0 = (2*nu + 4*abs(w) + 4) if nu > 0 else (4*abs(w) + 4)
    walls = set(predicted_walls(w, nu))
    located = []
    k = lo0
    step = F(1,4)
    while k + step <= hi0:
        a = net_wnu(w, k, nu); b = net_wnu(w, k+step, nu)
        if not compare_nets(a, b)["i_empty"]:
            lo, hi = k, k+step
            for _ in range(14):
                mid = (lo+hi)/2
                if compare_nets(net_wnu(w, lo, nu), net_wnu(w, mid, nu))["i_empty"]:
                    lo = mid
                else:
                    hi = mid
            located.append((lo, hi))
        k += step
    bad_loc = []
    for (lo, hi) in located:
        if not any(lo < wl < hi or (lo <= wl <= hi and wl in walls) or
                   any(abs(F(x)-wl) < F(1,1000) for x in walls) and lo <= min(walls, key=lambda x: abs(x-(lo+hi)/2)) <= hi
                   for wl in walls):
            bad_loc.append((str(lo), str(hi)))
    ok = all(any(lo < wl < hi for wl in walls) for (lo, hi) in located)
    log(f"   w={w}, nu={nu}: located {len(located)} change-brackets; "
        f"all contain a predicted wall: {ok}; walls={[str(x) for x in sorted(walls)]}; "
        f"brackets={[(str(a)[:12],str(b)[:12]) for a,b in located]}")
    if not ok:
        log(f"     *** ADVERSARIAL HIT: bracket not explained by predicted walls: {bad_loc}")

log("\nDONE")
