#!/usr/bin/env python3
"""(lambda64) adjudicate the X5 reversed-perm mean-path discrepancy.
results.json records mean_path 52/17 for X5's perm (7,6,...,0);
README/PREREG/E-FD026-a claim 68/17 = 4. Hypothesis: run_fd27.route_grid
uses region['walls'][level] — correct ONLY for the identity wall order;
for a permuted trie, level i tests wall perm[i]. Recompute both ways."""
import json, hashlib, itertools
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
def perm_table(table, W, perm):
    nt = {}
    for q, p in table.items():
        nq = 0
        for j in range(W):
            nq = (nq << 1) | ((q >> (W - 1 - perm[j])) & 1)
        nt[nq] = p
    return nt

def meanpath(nodes, root, walls, wpos, term_of):
    """wpos[level] = index of the wall that level ACTUALLY tests."""
    lo, hi, step = F(-4), F(4), F(1, 2)
    n = int((hi - lo) / step)
    tt = 0; pts = 0; fails = 0
    for i in range(n + 1):
        x1 = lo + i * step
        for j in range(n + 1):
            x2 = lo + j * step
            nid = root; t = 0
            while nodes[nid][0] == "N":
                _, il, loid, hiid = nodes[nid]
                a1, a2, c = walls[wpos[il]]
                nid = hiid if a1*x1 + a2*x2 + c >= 0 else loid
                t += 1
            ((t0, t1), tb) = term_of(nodes[nid][1])
            if t0*x1 + t1*x2 + tb != rp.forward(net, (x1, x2))[0][0]:
                fails += 1
            tt += t; pts += 1
    return F(tt, pts), fails

X5 = rp.Net([2, 8, 8, 1], [
    ([[F(1), F(0)]] * 8, [F(0), F(-1,4), F(-1,2), F(-3,4), F(-1),
                          F(-5,4), F(-3,2), F(-7,4)]),
    ([[F(int(i == j)) for j in range(8)] for i in range(8)], [F(0)] * 8),
    ([[F(c) for c in (1,-1,1,-1,1,-1,1,-1)]], [F(0)])])
net = X5
rep = reps.build(net)
reg = rep["region"]
W, walls, table, terms = len(reg["walls"]), reg["walls"], reg["table"], reg["terms"]
print("walls (canonical order):", [str(w) for w in walls])
perm = tuple(range(7, -1, -1))
ntab = perm_table(table, W, perm)
hA, rA = con_A(ntab, W, lambda p: p)

mp_correct, fails = meanpath(hA.lst, rA, walls, list(perm), lambda v: terms[v])
mp_wrong, fails_w = meanpath(hA.lst, rA, walls, list(range(W)), lambda v: terms[v])
rec = next(r for r in json.load(
    open(REPO + "/experiments/exp-027-reduced-wall-dags/results.json"))
    if r["name"] == "X5")
rpm = [p for p in rec["modes"]["piece"]["perms"] if p["perm"] == list(perm)][0]
print(f"reversed perm: CORRECT mapping (walls[perm[level]]) -> {mp_correct} "
      f"(eval fails {fails})")
print(f"reversed perm: WRONG mapping (walls[level])       -> {mp_wrong} "
      f"(eval fails {fails_w})")
print(f"results.json recorded: {rpm['mean_path']}; "
      f"README/PREREG/E-FD026-a claim: 68/17 = {F(68,17)}")
# also the identity order sanity: should be 89/17
hI, rI = con_A(table, W, lambda p: p)
mp_id, f_id = meanpath(hI.lst, rI, walls, list(range(W)), lambda v: terms[v])
print(f"identity order mean path: {mp_id} (registered 89/17), fails {f_id}")

# scope: how many recorded perm mean_paths are affected?
D = json.load(open(REPO + "/experiments/exp-027-reduced-wall-dags/results.json"))
bad = 0; tot = 0
for r in D:
    if r["W"] >= 2:
        for m in ("piece", "term"):
            for pm in r["modes"][m]["perms"]:
                tot += 1
print(f"perm records with a mean_path field (non-identity): {tot} "
      f"(all computed with the WRONG wall mapping)")
