#!/usr/bin/env python3
# L66-B item (5): hand-derivation of the L_A mechanism at w=1, nu=1, d: 3->5.
# Independent re-derivation of every coordinate claim in the README hand-pin.
import importlib.util, os
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location(
    "run_exp029", "/Users/yannikheizmann/github/research/experiments/"
    "exp-029-terminal-sheaf-census/run_exp029.py")
R = importlib.util.module_from_spec(spec)
spec.loader.exec_module(R)
e2b, tropics, e4 = R.e2b, R.tropics, R.e4

ok = []
def check(name, cond):
    ok.append((name, bool(cond)))
    print(("PASS " if cond else "FAIL ") + name)

# ---- hand-derivation of the net form (from net_wnu source, re-derived here)
# u1 = ReLU(w*x1 + d), u2 = ReLU(x2)
# z1_pre = z2_pre = u1 - nu*u2, z3_pre = u2
# at parent s=(1,1): u1 = w*x1+d, u2 = x2, so
#   z1_pre = w*x1 - nu*x2 + d   -> kink line L_A: w*x1 - nu*x2 + d = 0
# w=1, nu=1: x1 - x2 + d = 0, i.e. x2 = x1 + d.  [README claim]
w, nu, d, dx = F(1), F(1), F(3), F(5)
check("closed-form L_A at (1,1), d=3 is x2=x1+3",
      (w, -nu, d) == (F(1), F(-1), F(3)))
check("2*nu+2*|w| = 4 (tilted wall)", 2*nu + 2*abs(w) == 4)

net, net_x = R.net_wnu(w, d, nu), R.net_wnu(w, dx, nu)
pd, pd_x = R.deep_path_data(net), R.deep_path_data(net_x)

# ---- machine extraction of L_A from deep_path_data at parent (1,1)
def lines_at(pd_, net_):
    out = []
    k2 = pd_["levels"][0]["trans"][(pd_["key1"], (1, 1))]
    M, v = pd_["levels"][1]["sigmas"][k2]
    for row, b in zip(M, v):
        out.append((row[0], row[1], b))
    return sorted(set(out))

Lold, Lnew = lines_at(pd, net), lines_at(pd_x, net_x)
print("sigma2 lines at parent (1,1), d=3:", Lold)
print("sigma2 lines at parent (1,1), d=5:", Lnew)
check("d=3: z-row lines = {(1,-1,3),(0,1,0)} (L_A=(1,-1,3), z3-line fixed)",
      set(Lold) == {(F(1), F(-1), F(3)), (F(0), F(1), F(0))})
check("d=5: z-row lines = {(1,-1,5),(0,1,0)}",
      set(Lnew) == {(F(1), F(-1), F(5)), (F(0), F(1), F(0))})
check("z3-line (0,1,0) is d-INDEPENDENT (fixed)",
      (F(0), F(1), F(0)) in set(Lold) and (F(0), F(1), F(0)) in set(Lnew))

# ---- u1-line: w*x1 + d = 0 -> x1 = -3 and x1 = -5, outside the box
check("u1-line d=3: (1,0,3) does NOT touch the box",
      not R.touches(R.BBOX, (F(1), F(0), F(3))))
check("u1-line d=5: (1,0,5) does NOT touch the box",
      not R.touches(R.BBOX, (F(1), F(0), F(5))))
# general: u1-line outside box iff |d| >= 2|w| (line x1=-d/w, box edge at 2)
check("at the tilted wall |d|=2nu+2|w| >= 2|w| always (nu=1>0)",
      2*nu + 2*abs(w) >= 2*abs(w))

# ---- L_A crossing the box at d=3: segment (-2,1)->(-1,2)
eqA = [((F(1), F(-1)), F(-3)), ((F(-1), F(1)), F(3))]  # x2-x1-3=0 doubled
segA = R.corners_of_cell(R.BBOX + eqA)
print("L_A ^ box at d=3, corners:", sorted(segA))
check("L_A^box at d=3 is the segment (-2,1)-(-1,2)",
      sorted(segA) == [(F(-2), F(1)), (F(-1), F(2))])
# at d=5: x2 = x1+5 >= 3 > 2 for x1 >= -2  -> empty
eqB = [((F(1), F(-1)), F(-5)), ((F(-1), F(1)), F(5))]
check("L_A^box at d=5 is EMPTY", R.corners_of_cell(R.BBOX + eqB) == set())
# at the wall d=4: passes exactly through corner (-2,2)
eqW = [((F(1), F(-1)), F(-4)), ((F(-1), F(1)), F(4))]
segW = R.corners_of_cell(R.BBOX + eqW)
print("L_A^box at d=4, corners:", sorted(segW))
check("L_A^box at d=4 is exactly the corner point (-2,2)",
      sorted(segW) == [(F(-2), F(2))])
check("corner algebra: 2 = -2 + 4", F(2) == F(-2) + 4)

# ---- the changed path (1,1),(0,0,1): region at d=3 = triangle, at d=5 empty
jold = R.joint_cons(net, (1, 1), (0, 0, 1), pd)
jnew = R.joint_cons(net_x, (1, 1), (0, 0, 1), pd_x)
print("joint cons (1,1),(0,0,1) d=3:", jold)
print("joint cons (1,1),(0,0,1) d=5:", jnew)
tri = R.corners_of_cell(jold)
print("region corners at d=3:", sorted(tri))
check("region at d=3 is the triangle (-2,1),(-2,2),(-1,2)",
      sorted(tri) == [(F(-2), F(1)), (F(-2), F(2)), (F(-1), F(2))])
check("region at d=3 has dim 2", R.DIM2D(jold) == 2)
check("region at d=5 is EMPTY (or None)",
      (jnew is None) or (R.DIM2D(jnew) is None))
check("region boundary contains L_A (touches (1,-1,3))",
      R.touches(jold, (F(1), F(-1), F(3))))
check("region does NOT touch the u1-line at d=3",
      not R.touches(jold, (F(1), F(0), F(3))))
check("region does NOT touch the u1-line at d=5",
      not R.touches(jold, (F(1), F(0), F(5))))

# ---- full changed-entry census for this member, d 3->5
stA, stB = R.structure(net), R.structure(net_x)
ch_dims = [s for s in stA["dims1"] if stA["dims1"][s] != stB["dims1"][s]]
ch_paths = [(s, t) for (s, t) in stA["paths"]
            if stA["paths"][(s, t)] != stB["paths"].get((s, t))]
b_only = [(s, t) for (s, t) in stB["paths"] if (s, t) not in stA["paths"]]
ch_fd = sorted(set(stA["fd"]) ^ set(stB["fd"]))
print("changed dims1:", ch_dims, " changed paths:", ch_paths,
      " B-only paths:", b_only, " fd-symdiff:", ch_fd)

mov = [(F(1), F(0), F(3)), (F(1), F(0), F(5)),       # u1-line old/new
       (F(1), F(-1), F(3)), (F(1), F(-1), F(5))]     # L_A old/new
for (kind, s, t) in ([("dims1", s, None) for s in ch_dims]
                     + [("path", s, t) for (s, t) in ch_paths]):
    if kind == "dims1":
        olds = e2b.unit_cons_from_state(tropics.net_sigma1(net), s) + R.BBOX
        news = e2b.unit_cons_from_state(tropics.net_sigma1(net_x), s) + R.BBOX
    else:
        olds = R.joint_cons(net, s, t, pd)
        news = R.joint_cons(net_x, s, t, pd_x)
    touch = {str(l): [R.touches(c, l) for c in (olds, news) if c]
             for l in mov}
    la = any(R.touches(c, l) for c in (olds, news) if c
             for l in mov[2:])
    u1 = any(R.touches(c, l) for c in (olds, news) if c
             for l in mov[:2])
    print(f"  {kind} {s},{t}: LA-adjacent={la} u1-adjacent={u1}")
    check(f"{kind} {s},{t}: L_A-adjacent and NOT u1-adjacent",
          la and not u1)

print(f"\n{sum(1 for _, c in ok if c)}/{len(ok)} checks pass")
if not all(c for _, c in ok):
    print("FAILURES:", [n for n, c in ok if not c])
