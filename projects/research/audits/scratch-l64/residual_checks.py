#!/usr/bin/env python3
"""(lambda64) final residual checks:
- identity-order mean paths for X1..X5 vs registered (722/289,722/289,27/17,47/17,89/17)
- family/D-class mean paths == W (P4 REFUTED on designed universe)
- perm N,L + digests vs results.json records (recomputed, not trusting flags)
- 'designed universe mean path = W exactly on 414/414'"""
import json
from fractions import Fraction as F
import importlib.util

REPO = "/Users/yannikheizmann/github/research"
EXP = REPO + "/experiments"
def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m

e7 = _load("e7", EXP + "/exp-007-deep-frontier/run_exp007.py")
rp = e7.e4.rp
reps = _load("reps", EXP + "/exp-018-exact-rep-efficiency/reps.py")
e13 = _load("e13", EXP + "/exp-013-nu-family-phase-diagram/run_exp013.py")
e16 = _load("e16", EXP + "/exp-016-fourth-mechanism-probe/run_exp016.py")

DEAD = -1
class HC:
    def __init__(self): self.tab = {}; self.lst = []
    def node(self, key):
        if key not in self.tab:
            self.tab[key] = len(self.lst); self.lst.append(key)
        return self.tab[key]
def _red(hc, lvl, lo, hi):
    if lo == DEAD and hi == DEAD: return DEAD
    if lo == DEAD: return hi
    if hi == DEAD: return lo
    if lo == hi: return lo
    return hc.node(("N", lvl, lo, hi))
def con_A(table, W, val):
    hc = HC()
    def rec(lvl, p):
        if lvl == W:
            return hc.node(("L", val(table[p]))) if p in table else DEAD
        return _red(hc, lvl, rec(lvl+1, p<<1), rec(lvl+1, (p<<1)|1))
    return hc, rec(0, 0)
def cser(nodes, nid):
    k = nodes[nid]
    if k[0] == "L": return f"L{k[1]}"
    return f"N{k[1]}({cser(nodes,k[2])},{cser(nodes,k[3])})"
def sha(nodes, nid):
    import hashlib
    return hashlib.sha1(cser(nodes, nid).encode()).hexdigest()[:12]
def NL(nodes):
    return (sum(1 for k in nodes if k[0] == "N"),
            sum(1 for k in nodes if k[0] == "L"))
def perm_table(table, W, perm):
    nt = {}
    for q, p in table.items():
        nq = 0
        for j in range(W):
            nq = (nq << 1) | ((q >> (W - 1 - perm[j])) & 1)
        nt[nq] = p
    return nt

def meanpath(nodes, root, walls, term_of, W):
    lo, hi, step = F(-4), F(4), F(1, 2)
    n = int((hi - lo) / step)
    tt = pts = fails = 0
    for i in range(n + 1):
        x1 = lo + i * step
        for j in range(n + 1):
            x2 = lo + j * step
            nid = root; t = 0
            while nodes[nid][0] == "N":
                _, il, loid, hiid = nodes[nid]
                a1, a2, c = walls[il]
                nid = hiid if a1*x1 + a2*x2 + c >= 0 else loid
                t += 1
            ((t0, t1), tb) = term_of(nodes[nid][1])
            if t0*x1 + t1*x2 + tb != rp.forward(net, (x1, x2))[0][0]:
                fails += 1
            tt += t; pts += 1
    return F(tt, pts), fails

def Xnet(rows, b1, outw):
    n1 = len(rows)
    return rp.Net([2, n1, n1, 1], [
        ([[F(a) for a in r] for r in rows], [F(v) for v in b1]),
        ([[F(int(i == j)) for j in range(n1)] for i in range(n1)], [F(0)] * n1),
        ([[F(c) for c in outw]], [F(0)])])

XN = {"X1": Xnet([[1,0],[0,1],[1,1]], [0,0,0], (1,1,1)),
      "X2": Xnet([[1,0],[0,1],[1,1]], [0,0,0], (1,1,-1)),
      "X3": Xnet([[1,0],[1,0]], [0,-1], (1,-1)),
      "X4": Xnet([[1,0]]*4, [0,F(-1,2),-1,F(-3,2)], (1,-1,-1,1)),
      "X5": Xnet([[1,0]]*8, [0,F(-1,4),F(-1,2),F(-3,4),-1,F(-5,4),F(-3,2),F(-7,4)],
                 (1,-1,1,-1,1,-1,1,-1))}
want_mp = {"X1": F(722,289), "X2": F(722,289), "X3": F(27,17),
           "X4": F(47,17), "X5": F(89,17)}
RES = {r["name"]: r for r in json.load(
    open(REPO + "/experiments/exp-027-reduced-wall-dags/results.json"))}
bad = []
for name, net in XN.items():
    reg = reps.build(net)["region"]
    walls, table, terms = reg["walls"], reg["table"], reg["terms"]
    W = len(walls)
    hA, rA = con_A(table, W, lambda p: p)
    mp, fl = meanpath(hA.lst, rA, walls, lambda v: terms[v], W)
    if mp != want_mp[name] or fl: bad.append((name, "identity mean", mp, fl))
    # perms: recompute N, L, digest; compare with records
    import itertools
    perms = (list(itertools.permutations(range(W))) if W <= 4 else
             [tuple(range(W)), tuple(range(W-1,-1,-1)),
              tuple(range(1,W))+(0,), tuple(range(2,W))+(0,1),
              tuple(range(3,W))+(0,1,2), tuple(range(4,W))+(0,1,2,3),
              (0,2,4,6,1,3,5,7), (7,5,3,1,6,4,2,0)])
    recs = RES[name]["modes"]["piece"]["perms"]
    for pm in perms:
        if pm == tuple(range(W)): continue
        ntab = perm_table(table, W, pm)
        hP, rP = con_A(ntab, W, lambda p: p)
        N, L = NL(hP.lst); dg = sha(hP.lst, rP)
        r0 = [x for x in recs if tuple(x["perm"]) == tuple(pm)]
        assert len(r0) == 1, (name, pm)
        r0 = r0[0]
        if (N, L) != (r0["N"], r0["L"]) or dg != r0["digest"]:
            bad.append((name, "perm", pm, (N, L, dg), (r0["N"], r0["L"], r0["digest"])))
        # same_NL flag vs base
        if r0["same_NL"] != ((N, L) == NL(hA.lst)):
            bad.append((name, "same_NL flag", pm))
print("X1..X5 identity means + perm records: FAILS:", bad if bad else "none")

# family + six: mean path == W (P4 designed-universe REFUTED claim)
badf = []
for nm, net in ([(f"six-{n}", e16.NETS[n]) for n in ("D1","D1p","D2","D3","D4","D5")]
                + [("fam(1,-7,-2)", e13.net_wnu(1,-7,-2)),
                   ("fam(-1,0,-2)", e13.net_wnu(-1,0,-2)),
                   ("fam(2,7,-2)", e13.net_wnu(2,7,-2))]):
    reg = reps.build(net)["region"]
    walls, table, terms = reg["walls"], reg["table"], reg["terms"]
    W = len(walls)
    if W == 0: continue
    hA, rA = con_A(table, W, lambda p: p)
    mp, fl = meanpath(hA.lst, rA, walls, lambda v: terms[v], W)
    if mp != W or fl: badf.append((nm, mp, fl))
    # check the recorded mean_path matches
    if F(RES[nm]["modes"]["piece"]["mean_path"]) != mp:
        badf.append((nm, "recorded", RES[nm]["modes"]["piece"]["mean_path"], mp))
print("six/family sample mean path == W: FAILS:", badf if badf else "none")
# full-census recorded mean_path == W for designed universe (data check)
D = json.load(open(REPO + "/experiments/exp-027-reduced-wall-dags/results.json"))
viol = [r["name"] for r in D
        if r["name"].startswith(("fam(", "six-"))
        and F(r["modes"]["piece"]["mean_path"]) != r["W"]]
print("designed-universe recorded mean_path == W:", 414 - len(viol), "/414",
      ("VIOLATIONS " + str(viol[:5])) if viol else "")
